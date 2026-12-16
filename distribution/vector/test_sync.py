"""ネットワークや実際の公開を使わずに、同期と追跡通知を検査する。"""

from argparse import Namespace
from contextlib import redirect_stdout
from copy import deepcopy
from datetime import datetime, timedelta, timezone
from hashlib import sha256
from io import StringIO
import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch
from urllib.error import HTTPError
from zipfile import ZipFile

import notify
import sync

DATE = datetime(2026, 12, 15, tzinfo=timezone.utc)
MODULE = sync.load_catalog()['net.ryuya_dev.galaxycodectools']
ASSET = dict(id=5, name='module.apk', size=3, state='uploaded', digest='sha256:' + sha256(b'apk').hexdigest())


def release(version='4-1.0', pre=False, draft=False):
    return dict(id=1, tag_name=version, assets=[ASSET.copy()], draft=draft, prerelease=pre,
                published_at=DATE.isoformat(), created_at=DATE.isoformat(), body='', html_url='')


class NetworkTests(unittest.TestCase):
    def test_pages(self):
        with patch('sync.github', side_effect=[list(range(100)), [100]]) as api:
            self.assertEqual(sync.releases('org/r'), list(range(101)))
            api.assert_called_with('repos/org/r/releases?per_page=100&page=2')

    @patch('sync.time.sleep')
    def test_retry(self, sleep):
        for code in (429, 500, 502, 503, 504, 408, 403):
            with self.subTest(code=code):
                error = sync.http_error(code, {'retry-after': '3'})
                with patch('sync.gh', side_effect=[error, (b'[]', {})]):
                    self.assertEqual(sync.github('test'), [])
                self.assertGreaterEqual(sleep.call_args.args[0], 3 if code in (403, 429) else 1)
        for code in (401, 403, 404):
            with patch('sync.gh', side_effect=sync.http_error(code, {})) as gh:
                with self.assertRaisesRegex(sync.Failure, f'http_{code}'):
                    sync.github('test')
                gh.assert_called_once()

    @patch('sync.time.sleep')
    def test_timeout_and_headers(self, sleep):
        response = subprocess.CompletedProcess([], 0, b'HTTP/2.0 200 OK\r\nTest: x\r\n\r\n[]', b'')
        with patch('subprocess.run', side_effect=[subprocess.TimeoutExpired([], 10), response]):
            self.assertEqual(sync.api('test'), ([], {'test': 'x'}))
            sleep.assert_called_once()

    def test_bad_credentials_are_not_logged(self):
        result = subprocess.CompletedProcess([], 1, b'HTTP/2.0 401 Bad\r\n\r\nprivate', b'private')
        with patch('subprocess.run', return_value=result), patch.dict(os.environ, GH_TOKEN='unused'):
            self.assertEqual(sync.auth_report(), dict(status='invalid_or_expired', reason='http_401'))

    def test_auth_missing(self):
        with patch.dict(os.environ, {}, clear=True):
            self.assertEqual(sync.auth_report()['status'], 'missing')

    @patch('sync.now', return_value=DATE)
    def test_expiry(self, clock):
        with patch.dict(os.environ, GH_TOKEN='unused'):
            for days, status in [(0, 'expired'), (14, 'expiring'), (15, 'valid'), (None, 'valid')]:
                headers = {}
                if days is not None:
                    expiry = (DATE + timedelta(days=days)).strftime('%Y-%m-%d %H:%M:%S UTC')
                    headers['github-authentication-token-expiration'] = expiry
                with patch('sync.api', return_value=({'login': 'tester'}, headers)):
                    self.assertEqual(sync.auth_report()['status'], status)

    def test_candidates(self):
        old, latest, pre = release('old'), release('latest'), release('beta', True)
        old.update(published_at='2025-01-01T00:00:00Z')
        latest.update(published_at=None)
        with patch('sync.releases', return_value=[old, pre, release(draft=True), latest]):
            self.assertEqual(sync.candidates('repo'), [latest, pre])

    @patch('sync.time.sleep')
    def test_missing_apk(self, sleep):
        missing = dict(release(), assets=[])
        with patch('sync.releases', return_value=[missing]):
            with self.assertRaisesRegex(sync.Failure, 'missing_apk'):
                sync.candidates('repo')
            self.assertEqual(sleep.call_count, 3)
        with patch('sync.releases', side_effect=[[missing], [release()]]):
            self.assertEqual(sync.candidates('repo'), [release()])

    @patch('sync.now', return_value=DATE)
    def test_index(self, clock):
        item = release()
        entry = dict(tagName=item['tag_name'], isPrerelease=False, releaseAssets=[ASSET])
        self.assertEqual(sync.index_status([entry], item), 'up_to_date')
        with patch('sync.urlopen', side_effect=HTTPError('', 404, '', {}, None)):
            self.assertEqual(sync.fetch_index(MODULE['package']), [])
        item.update(published_at=(DATE - timedelta(hours=72)).isoformat())
        self.assertEqual(sync.index_status([], item), 'index_pending')
        item.update(published_at=(DATE - timedelta(hours=73)).isoformat())
        entry['isPrerelease'] = True
        self.assertEqual(sync.index_status([entry], item), 'index_stale')


class FileTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.path = self.root / ASSET['name']
        self.path.write_bytes(b'apk')

    def test_tools(self):
        root = self.root / 'build-tools'
        with patch.dict(os.environ, ANDROID_HOME=str(self.root)):
            for version in ('9.0.1', '37.0.0', '38.0.0', '36.1.0'):
                tools = root / version
                tools.mkdir(parents=True)
                for name in ['aapt2', 'apksigner']:
                    (tools / name).touch(mode=0o755)
                if version == '38.0.0':
                    (tools / 'apksigner').unlink()
                    self.assertEqual(sync.build_tools().name, '37.0.0')
                else:
                    self.assertEqual(sync.build_tools(), tools)

    def test_catalog(self):
        self.assertEqual(sync.load_catalog()[MODULE['package']], MODULE)
        with patch('sync.DIRECTORY', self.root):
            for data in ([MODULE, MODULE], [dict(MODULE, certificates=['bad'])],
                         [dict(MODULE, source='../invalid')], [], [dict(MODULE, title='')]):
                (self.root / 'modules.json').write_text(json.dumps(data))
                with self.assertRaises(sync.Failure):
                    sync.load_catalog()

    def test_inspection(self):
        badging = f"package: name='{MODULE['package']}' versionCode='4' versionName='1.0'"
        cert = 'Signer #1 certificate SHA-256 digest: ' + MODULE['certificates'][0]
        for entry in sync.ENTRY_POINTS:
            with ZipFile(self.path, 'w') as archive:
                archive.writestr(entry, 'entry')
            with patch('sync.command', side_effect=[badging, cert]):
                self.assertEqual(sync.inspect_apk(self.path, MODULE, self.root, False), ('4-1.0', '1.0'))
        for commands, error in [(['bad'], 'package_mismatch'), ([badging, ''], 'signer_mismatch'),
                                ([badging, cert + '\n' + cert], 'signer_mismatch'),
                                ([badging.replace('1.0', 'a/b')], 'invalid_version'),
                                ([badging, cert], 'missing_entry_point')]:
            with ZipFile(self.path, 'w') as archive:
                archive.writestr('META-INF/xposed/module.prop', 'data')
            with patch('sync.command', side_effect=commands), self.assertRaisesRegex(sync.Failure, error):
                sync.inspect_apk(self.path, MODULE, self.root, False)

    @patch('sync.time.sleep')
    def test_download(self, sleep):
        def write(*args, output):
            output.write(b'apk')
        with patch('sync.gh', side_effect=write):
            self.assertEqual(sync.download(ASSET, 'r', self.root), (self.path, ASSET['digest']))
            for changed, code in [(dict(size=9), 'size_mismatch'), (dict(digest='wrong'), 'digest_mismatch'),
                                  (dict(name='../bad.apk'), 'invalid_filename')]:
                with self.assertRaisesRegex(sync.Failure, code):
                    sync.download(dict(ASSET, **changed), 'r', self.root)

    def test_no_digest(self):
        mirror = release()
        del mirror['assets'][0]['digest']
        with patch('sync.download', return_value=(self.path, ASSET['digest'])) as download:
            self.assertTrue(sync.verified_asset('r', mirror, self.path, ASSET['digest']))
            download.assert_called_once()
        self.assertEqual(self.path.read_bytes(), b'apk')

    def test_empty_destination_and_prerelease(self):
        row = dict(releases=[], index={})
        with (patch('sync.candidates', return_value=[release(), release('3-beta', True)]),
              patch('sync.releases', return_value=[]), patch('sync.download', return_value=(self.path, 'hash')),
              patch('sync.inspect_apk', side_effect=[('4-1.0', '1.0'), ('3-beta', 'beta')]),
              patch('sync.publish_release') as publish):
            sync.sync(MODULE, self.root, False, True, row)
            self.assertEqual(row['status'], 'drift')
            self.assertIsNone(row['destination'])
            self.assertEqual(row['skipped'], 'superseded_prerelease')
            publish.assert_not_called()

    def test_downgrade(self):
        with self.assertRaisesRegex(sync.Failure, 'downgrade'):
            sync.mirror_for([release('5-new'), release('2-old')], '4-1.0')

    def test_immutable(self):
        for draft in (False, True):
            for asset in [dict(ASSET, digest='wrong'), dict(ASSET, state='starter', size=1),
                          dict(ASSET, state='starter', size=0, name='other.apk')]:
                mirror = dict(release(draft=draft), assets=[asset])
                with self.assertRaisesRegex(sync.Failure, 'asset_conflict'):
                    sync.verified_asset('r', mirror, self.path, ASSET['digest'])
        with self.assertRaisesRegex(sync.Failure, 'asset_conflict'):
            sync.verified_asset('r', dict(release(), assets=[]), self.path, ASSET['digest'])

    @patch('sync.time.sleep')
    def test_resume_interrupted_writes(self, sleep):
        for interrupted in ('POST', 'upload', 'PATCH', 'DELETE', 'GET', None):
            with self.subTest(interrupted=interrupted):
                state = []
                writes = []
                if interrupted == 'DELETE':
                    state.append(dict(release(draft=True), assets=[dict(ASSET, state='starter', size=0)]))

                def record(method):
                    writes.append(method)
                    if method == interrupted and writes.count(method) == 1:
                        raise sync.Failure('timeout', True)

                def api(endpoint, method='GET', **kwargs):
                    if method == 'POST':
                        state.append(dict(release(draft=True), assets=[]))
                    elif method == 'PATCH':
                        self.assertTrue(state[0]['draft'])
                        self.assertEqual(state[0]['assets'], [ASSET])
                        state[0]['draft'] = False
                    elif method == 'DELETE':
                        self.assertTrue(state[0]['draft'])
                        state[0]['assets'] = []
                    record(method)
                    return deepcopy(state[0])

                def upload(*args):
                    self.assertTrue(state[0]['draft'])
                    self.assertFalse(state[0]['assets'])
                    state[0]['assets'].append(ASSET)
                    record('upload')

                with (patch('sync.github', side_effect=api), patch('sync.gh', side_effect=upload),
                      patch('sync.releases', side_effect=lambda repo: deepcopy(state))):
                    for _ in range(2):
                        result = sync.publish_release('r', '4-1.0', '1.0', release(), self.path, ASSET['digest'])
                        self.assertFalse(result['draft'])
                self.assertEqual(writes.count('upload'), 1)
                self.assertEqual(writes.count('PATCH'), 1)
                self.assertEqual(writes.count('POST'), int(interrupted != 'DELETE'))
                self.assertEqual(writes.count('DELETE'), int(interrupted == 'DELETE'))

    def publish_with_delay(self, listings, upload_404=False):
        draft = dict(release(draft=True), assets=[])
        self.writes = []

        def api(endpoint, method='GET', **kwargs):
            if method != 'GET':
                self.writes.append(method)
            if method != 'POST':
                self.assertEqual(endpoint, 'repos/r/releases/1')
            if method == 'PATCH':
                self.assertTrue(draft['draft'])
                self.assertEqual(draft['assets'], [ASSET])
                draft['draft'] = kwargs['draft']
            return deepcopy(draft)

        def upload(*args):
            self.writes.append('upload')
            if upload_404 and self.writes.count('upload') == 1:
                raise sync.http_error(404, {})
            draft['assets'].append(ASSET)

        with (patch('sync.github', side_effect=api), patch('sync.gh', side_effect=upload),
              patch('sync.releases', side_effect=listings)):
            return sync.publish_release('r', '4-1.0', '1.0', release(), self.path, ASSET['digest'])

    @patch('sync.time.sleep')
    def test_release_listing_recovers(self, sleep):
        result = self.publish_with_delay([[], [], [], [release(draft=True)]])
        self.assertFalse(result['draft'])
        self.assertEqual(self.writes, ['POST', 'upload', 'PATCH'])
        sleep.assert_called_once()

    @patch('sync.time.sleep')
    def test_release_not_listed(self, sleep):
        with self.assertRaisesRegex(sync.Failure, 'release_not_listed') as caught:
            self.publish_with_delay(lambda repo: [])
        self.assertTrue(caught.exception.transient)
        self.assertEqual(self.writes, ['POST', 'upload'])
        self.assertEqual(sleep.call_count, 3)

    @patch('sync.time.sleep')
    def test_release_id_conflict(self, sleep):
        other = [dict(release(draft=True), id=2)]
        for listings in ([[], other], [[], [], other]):
            with self.subTest(listings=listings):
                sleep.reset_mock()
                with self.assertRaisesRegex(sync.Failure, 'release_conflict') as caught:
                    self.publish_with_delay(listings)
                self.assertFalse(caught.exception.transient)
                self.assertEqual(self.writes, ['POST', 'upload'])
                self.assertEqual(sleep.call_count, len(listings) - 2)

    @patch('sync.time.sleep')
    def test_upload_404_recovers(self, sleep):
        result = self.publish_with_delay([[], [], [release(draft=True)]], upload_404=True)
        self.assertFalse(result['draft'])
        self.assertEqual(self.writes, ['POST', 'upload', 'upload', 'PATCH'])
        sleep.assert_called_once()

    def test_report_isolation(self):
        def check(module, tools, publish, index, row):
            if module == MODULE:
                raise RuntimeError('private')
            row['status'] = 'drift'

        options = Namespace(all=True, publish=False, check_auth=False, check_index=True, build_tools=None,
                            json_report=self.root / 'report.json', markdown_summary=self.root / 'summary.md')
        captured = StringIO()
        with (patch('sync.sync', side_effect=check), patch('sync.build_tools'),
              patch.dict(os.environ, VECTOR_TOKEN_MISSING='true'), redirect_stdout(captured)):
            self.assertEqual(sync.run(options), 1)
        report = json.loads(options.json_report.read_text())
        self.assertEqual(len(report['modules']), len(sync.load_catalog()))
        self.assertEqual(report['counts']['error'], 1)
        self.assertEqual(report['auth']['status'], 'missing')
        self.assertNotIn('private', captured.getvalue() + str(report) + options.markdown_summary.read_text())


class NotifyTests(unittest.TestCase):
    def setUp(self):
        self.report = dict(all=True, auth=dict(status='valid'), modules=[dict(status='up_to_date', index={})])
        self.issue = dict(number=7, title=notify.TITLE, body='old')

    def test_alerts(self):
        for status in ('missing', 'invalid', 'expired', 'expiring', 'error'):
            self.assertTrue(notify.needs_attention(dict(self.report, auth=dict(status=status))))
        for status in ('error', 'drift', 'index_stale', 'index_pending', 'up_to_date', 'published'):
            self.report['modules'][0]['status'] = status
            self.assertEqual(notify.needs_attention(self.report), status in ('error', 'drift', 'index_stale'))

    @patch('notify.markdown', return_value='new')
    @patch('notify.github', return_value={'has_issues': True})
    def test_create_or_edit(self, github, markdown):
        self.report['auth']['status'] = 'missing'
        with patch('notify.pages', return_value=[]):
            notify.update(self.report)
            github.assert_any_call(f'{notify.REPO}/labels', 'POST', name=notify.LABEL, color='1d76db')
            github.assert_called_with(f'{notify.REPO}/issues', 'POST', title=notify.TITLE,
                                      labels=[notify.LABEL], body='new')
        with patch('notify.pages', return_value=[self.issue]):
            notify.update(self.report)
            github.assert_called_with(f'{notify.REPO}/issues/7', 'PATCH', body='new')

    @patch('notify.github', return_value={'has_issues': True})
    @patch('notify.markdown', return_value='resolved report')
    def test_resolve(self, markdown, github):
        with patch('notify.pages', side_effect=[[self.issue], []]):
            notify.update(self.report)
            github.assert_any_call(f'{notify.REPO}/issues/7/comments', 'POST', body=notify.RESOLVED)
            markdown.assert_called_once_with(self.report)
            github.assert_called_with(f'{notify.REPO}/issues/7', 'PATCH', body='resolved report',
                                      state='closed', state_reason='completed')

    @patch('notify.warning')
    @patch('notify.github', return_value={'has_issues': False})
    def test_disabled_and_partial(self, github, warning):
        notify.update(dict(self.report, all=False))
        github.assert_not_called()
        notify.update(self.report)
        github.assert_called_once()
        self.assertEqual(warning.call_count, 2)
