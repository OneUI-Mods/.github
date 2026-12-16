#!/usr/bin/env python3
"""署名済みの配布元 APK と Vector の配布状況を照合し、明示指定時だけ同期する。"""

import argparse
from collections import Counter
from datetime import datetime, timedelta, timezone
import hashlib
from http.client import HTTPException
import json
import os
from pathlib import Path
import random
import re
import subprocess
import tempfile
import time
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen
from zipfile import ZipFile

DIRECTORY = Path(__file__).resolve().parent
ENTRY_POINTS = {
    'META-INF/xposed/java_init.list',
    'META-INF/xposed/native_init.list',
    'assets/xposed_init',
}
VERSION_TAG = re.compile(r'([1-9][0-9]*)-[A-Za-z0-9._+-]+')
STATUS_ORDER = ('error', 'drift', 'index_stale', 'index_pending', 'published', 'up_to_date')


class Failure(Exception):
    """外部コマンドの出力を含めず、安全な分類名だけを報告する。"""

    def __init__(self, code, transient=False, delay=0):
        super().__init__(code)
        self.transient = transient
        self.delay = delay


def now():
    return datetime.now(timezone.utc)


def timestamp(value):
    return datetime.fromisoformat(value.replace('Z', '+00:00').replace(' UTC', '+00:00'))


def retry(operation):
    for attempt in range(4):
        try:
            return operation()
        except Failure as error:
            if not error.transient or attempt == 3 or error.delay > 60:
                raise
            time.sleep(max(2 ** attempt, error.delay) + random.random())


def http_error(status, headers, message=''):
    limited = status == 429 or (status == 403 and (
        headers.get('x-ratelimit-remaining') == '0' or 'retry-after' in headers
        or 'rate limit' in message.lower()))
    if limited:
        wait = headers.get('retry-after', '0')
        delay = int(wait) if wait.isdigit() else 0
        if headers.get('x-ratelimit-remaining') == '0':
            delay = max(delay, int(headers.get('x-ratelimit-reset', 0)) - time.time())
        return Failure('rate_limit', True, delay)
    return Failure(f'http_{status}', status == 408 or 500 <= status < 600)


def gh(*args, payload=None, include=False, output=subprocess.PIPE):
    env = os.environ.copy()
    if env.get('VECTOR_SYNC_TOKEN'):
        env['GH_TOKEN'] = env.pop('VECTOR_SYNC_TOKEN')
    env.pop('GH_DEBUG', None)
    env['GH_PROMPT_DISABLED'] = '1'
    try:
        result = subprocess.run(
            ['gh', *args], input=payload, stdout=output, stderr=subprocess.PIPE,
            env=env, timeout=120)
    except subprocess.TimeoutExpired:
        raise Failure('github_timeout', True) from None
    data = result.stdout or b''
    headers = {}
    status = None
    if include and data.startswith(b'HTTP/'):
        separator = b'\r\n\r\n' if b'\r\n\r\n' in data else b'\n\n'
        head, _, data = data.partition(separator)
        lines = head.decode(errors='replace').splitlines()
        status = int(lines[0].split()[1])
        headers = {key.lower(): value.strip() for key, value in
                   (line.split(':', 1) for line in lines[1:] if ':' in line)}
    if result.returncode or (status and status >= 400):
        message = result.stderr.decode(errors='replace')
        if not status and (match := re.search(r'HTTP(?:/\S+)? (\d{3})', message, re.I)):
            status = int(match[1])
        if status and status >= 400:
            raise http_error(status, headers, message)
        if 'rate limit' in message.lower():
            raise Failure('rate_limit', True)
        if re.search('permission denied|bad credentials|authentication required', message, re.I):
            raise Failure('github_auth')
        raise Failure('github_transport', True)
    return data, headers


def api(endpoint, method='GET', **fields):
    """書き込みの再試行は、最新状態を照合できる呼び出し元で行う。"""
    def request():
        args = ['api', '--include', '--method', method, endpoint]
        payload = None
        if fields:
            args += ['--input', '-']
            payload = json.dumps(fields).encode()
        data, headers = gh(*args, payload=payload, include=True)
        try:
            return json.loads(data) if data.strip() else None, headers
        except json.JSONDecodeError:
            raise Failure('invalid_github_response', True) from None
    return retry(request) if method == 'GET' else request()


def github(endpoint, method='GET', **fields):
    return api(endpoint, method, **fields)[0]


def pages(endpoint):
    separator = '&' if '?' in endpoint else '?'
    page = 1
    while True:
        items = github(f'{endpoint}{separator}per_page=100&page={page}')
        yield from items
        if len(items) < 100:
            return
        page += 1


def releases(repo):
    return list(pages(f'repos/{repo}/releases'))


def auth_report():
    if not (os.getenv('VECTOR_SYNC_TOKEN') or os.getenv('GH_TOKEN')):
        return {'status': 'missing'}
    try:
        user, headers = api('user')
        if not user or not user.get('login'):
            return {'status': 'invalid'}
        expiry = headers.get('github-authentication-token-expiration')
        result = {'status': 'valid', 'expires_at': None}
        if expiry:
            expires = timestamp(expiry)
            remaining = expires - now()
            result['expires_at'] = expires.isoformat()
            if remaining <= timedelta():
                result['status'] = 'expired'
            elif remaining <= timedelta(days=14):
                result['status'] = 'expiring'
        return result
    except Failure as error:
        return {'status': 'invalid_or_expired' if str(error) == 'http_401' else 'error',
                'reason': str(error)}
    except Exception:
        return {'status': 'error', 'reason': 'auth_check_failed'}


def build_tools(explicit=None):
    def usable(directory):
        return all((directory / name).is_file() and os.access(directory / name, os.X_OK)
                   for name in ('apksigner', 'aapt2'))

    if explicit:
        if usable(explicit):
            return explicit
        raise Failure('missing_build_tools')
    root = Path(os.environ.get('ANDROID_HOME', '.')) / 'build-tools'
    preferred = root / '36.1.0'
    if usable(preferred):
        return preferred
    versions = [d for d in root.glob('*')
                if re.fullmatch(r'\d+(?:\.\d+)*(?:-.*)?', d.name) and usable(d)]
    if not versions:
        raise Failure('missing_build_tools')
    return max(versions, key=lambda d: (tuple(map(int, d.name.split('-')[0].split('.'))),
                                        '-' not in d.name, d.name))


def load_catalog():
    items = json.loads((DIRECTORY / 'modules.json').read_text(encoding='utf-8'))
    catalog = {}
    if not isinstance(items, list) or not items:
        raise Failure('invalid_catalog')
    for item in items:
        package = item['package']
        certs = item['certificates']
        if (not re.fullmatch(r'net\.ryuya_dev\.[a-z0-9_]+', package) or package in catalog
                or not re.fullmatch(r'(OneUI-Mods|Android-Mods-Tools)/[\w.-]+', item['source'])
                or not isinstance(item['title'], str) or not item['title'].strip()
                or not isinstance(certs, list) or not certs or len(set(certs)) != len(certs)
                or not all(re.fullmatch('[a-f0-9]{64}', cert) for cert in certs)
                or ('previousPackage' in item and not re.fullmatch(
                    r'[\w]+(?:\.[\w]+)+', item['previousPackage']))):
            raise Failure('invalid_catalog')
        catalog[package] = item
    return catalog


def command(*args):
    env = {key: value for key, value in os.environ.items()
           if key not in ('GH_TOKEN', 'VECTOR_SYNC_TOKEN', 'GITHUB_TOKEN')}
    try:
        return subprocess.run(args, capture_output=True, text=True, check=True,
                              timeout=120, env=env).stdout
    except subprocess.SubprocessError:
        raise Failure(f'{Path(args[0]).name}_failed') from None


def inspect_apk(path, module, tools, prerelease):
    badging = command(str(tools / 'aapt2'), 'dump', 'badging', str(path))
    package = re.search(
        r"^package: name='([^']+)' versionCode='(\d+)' versionName='([^']*)'", badging, re.M
    )
    if package and prerelease and package[1] == module.get('previousPackage'):
        return None
    if not package or package[1] != module['package']:
        raise Failure('package_mismatch')
    version = f"{package[2]}-{package[3].replace(' ', '_')}"
    if not VERSION_TAG.fullmatch(version):
        raise Failure('invalid_version')
    certificates = command(str(tools / 'apksigner'), 'verify', '--print-certs', str(path))
    signers = re.findall(r'^Signer #\d+ certificate SHA-256 digest: ([0-9a-f]{64})$',
                         certificates, re.M)
    if len(signers) != 1 or signers[0] not in module['certificates']:
        raise Failure('signer_mismatch')
    with ZipFile(path) as archive:
        entries = ENTRY_POINTS.intersection(archive.namelist())
        if not any(archive.read(entry).strip() for entry in entries):
            raise Failure('missing_entry_point')
    return version, package[3]


def apk_assets(release):
    return [a for a in release['assets'] if a['name'].lower().endswith('.apk')]


def download(asset, repo, directory):
    name = asset['name']
    if (name != Path(name).name or '#' in name or '\n' in name
            or not name.lower().endswith('.apk')):
        raise Failure('invalid_filename')
    path = directory / name

    def fetch():
        with path.open('wb') as stream:
            gh('api', f"repos/{repo}/releases/assets/{int(asset['id'])}",
               '-H', 'Accept: application/octet-stream', output=stream)
        if path.stat().st_size != asset['size'] or not asset['size']:
            raise Failure('size_mismatch', True)
        with path.open('rb') as stream:
            digest = 'sha256:' + hashlib.file_digest(stream, 'sha256').hexdigest()
        if asset.get('digest') and digest != asset['digest']:
            raise Failure('digest_mismatch')
        return path, digest

    return retry(fetch)


def release_time(release):
    return timestamp(release.get('published_at') or release['created_at'])


def candidates(repo):
    for attempt in range(4):
        visible = sorted((item for item in releases(repo) if not item['draft']),
                         key=release_time, reverse=True)
        if not visible:
            raise Failure('no_source_releases')
        latest = [next((r for r in visible if r['prerelease'] == pre), None)
                  for pre in (False, True)]
        selected = [r for r in latest if r]
        if all(any(a['state'] == 'uploaded' for a in apk_assets(r)) for r in selected):
            return selected
        if attempt < 3:
            time.sleep(2 ** attempt)
    raise Failure('missing_apk')


def stable_mirror(mirrors):
    valid = [r for r in mirrors if not r['draft'] and not r['prerelease']
             and VERSION_TAG.fullmatch(r['tag_name'])]
    return max(valid, key=lambda r: int(r['tag_name'].split('-', 1)[0]), default=None)


def mirror_for(mirrors, version):
    stable = stable_mirror(mirrors)
    if stable and int(stable['tag_name'].split('-', 1)[0]) > int(version.split('-', 1)[0]):
        raise Failure('downgrade')
    same = [item for item in mirrors if item['tag_name'] == version]
    if len(same) > 1:
        raise Failure('duplicate_tag')
    return same[0] if same else None


def verified_asset(repo, mirror, path, digest):
    assets = apk_assets(mirror)
    if mirror['draft'] and not assets:
        return False
    if len(assets) != 1:
        raise Failure('asset_conflict')
    asset = assets[0]
    if (mirror['draft'] and asset['state'] == 'starter'
            and asset['name'] == path.name and asset['size'] == 0):
        return False
    if asset['state'] != 'uploaded' or asset['size'] != path.stat().st_size:
        raise Failure('asset_conflict')
    actual = asset.get('digest')
    if not actual:
        with tempfile.TemporaryDirectory() as temp:
            _, actual = download(asset, repo, Path(temp))
    if actual != digest:
        raise Failure('asset_conflict')
    return True


def publish_release(repo, version, name, source, path, digest):
    collection = f'repos/{repo}/releases'
    body = f"{source['body'] or ''}\n\n[Original GitHub release]({source['html_url']})".lstrip()
    pre = source['prerelease']
    created_id = None

    def resume():
        nonlocal created_id
        # 書き込みの応答が途切れた場合も、一覧と個別の再取得からやり直す。
        mirror = mirror_for(releases(repo), version)
        if mirror is None and created_id is None:
            mirror = github(collection, 'POST', tag_name=version, name=name, body=body,
                            draft=True, prerelease=pre)
            created_id = mirror['id']
        elif mirror is not None and created_id is not None and mirror['id'] != created_id:
            raise Failure('release_conflict')
        # 一覧への反映待ちでも、作成済みの下書きは ID で再取得する。
        release_id = created_id if mirror is None else mirror['id']
        endpoint = f'{collection}/{release_id}'

        def refresh():
            current = github(endpoint)
            if current['tag_name'] != version or current['prerelease'] != pre:
                raise Failure('release_conflict')
            return current

        mirror = refresh()
        if not verified_asset(repo, mirror, path, digest):
            # 削除できるのは同じ下書きに残った同名・空の未完了 APK だけ。
            if assets := apk_assets(mirror):
                github(f"{collection}/assets/{assets[0]['id']}", 'DELETE')
                mirror = refresh()
            if mirror['draft'] and not apk_assets(mirror):
                try:
                    gh('release', 'upload', version, str(path), '--repo', repo)
                except Failure as error:
                    if str(error) != 'http_404' or not refresh()['draft']:
                        raise
                    raise Failure('upload_not_ready', True) from None
            mirror = refresh()
            if not verified_asset(repo, mirror, path, digest):
                raise Failure('upload_incomplete', True)
        if mirror['draft']:
            latest = mirror_for(releases(repo), version)
            if latest is None:
                raise Failure('release_not_listed', True)
            if latest['id'] != mirror['id']:
                raise Failure('release_conflict')
            mirror = refresh()
            if not verified_asset(repo, mirror, path, digest):
                raise Failure('upload_incomplete')
            if mirror['draft']:
                github(endpoint, 'PATCH', draft=False, prerelease=pre, name=name,
                       body=body, make_latest='false' if pre else 'true')
                mirror = refresh()
        if mirror['draft'] or not verified_asset(repo, mirror, path, digest):
            raise Failure('publish_incomplete', True)
        return mirror

    return retry(resume)


def fetch_index(package):
    request = Request(f'https://modules.lsposed.org/module/{package}.json',
                      headers={'User-Agent': 'OneUI-Mods-Vector-Sync'})
    try:
        with urlopen(request, timeout=30) as response:
            return json.load(response)['releases']
    except HTTPError as error:
        error.close()
        if error.code == 404:
            return []
        raise http_error(error.code, {k.lower(): v for k, v in error.headers.items()}) from None
    except (URLError, HTTPException, TimeoutError, ConnectionError, json.JSONDecodeError):
        raise Failure('index_transport', True) from None


def index_status(index, mirror):
    asset = apk_assets(mirror)[0]
    for entry in index:
        if (entry['tagName'] == mirror['tag_name'] and not entry.get('isDraft')
                and entry['isPrerelease'] == mirror['prerelease']
                and any(a['name'] == asset['name'] and a['size'] == asset['size']
                        for a in entry['releaseAssets'])):
            return 'up_to_date'
    return 'index_stale' if now() - release_time(mirror) > timedelta(hours=72) else 'index_pending'


def sync(module, tools, publish, check_index, row):
    source_repo = module['source']
    package = module['package']
    destination = f'Xposed-Modules-Repo/{package}'
    sources = candidates(source_repo)
    mirrors = releases(destination)
    stable = stable_mirror(mirrors)
    row['destination'] = stable['tag_name'] if stable else None
    stable_code = int(stable['tag_name'].split('-', 1)[0]) if stable else 0
    targets = {}
    for source in sources:
        pre = source['prerelease']
        assets = apk_assets(source)
        if len(assets) != 1 or assets[0]['state'] != 'uploaded':
            raise Failure('ambiguous_apk')
        with tempfile.TemporaryDirectory() as tmp:
            path, digest = download(assets[0], source_repo, Path(tmp))
            inspected = inspect_apk(path, module, tools, pre)
            if inspected is None:
                row['skipped'] = 'previous_package'
                continue
            version, name = inspected
            code = int(version.split('-', 1)[0])
            if pre and code <= stable_code:
                row['skipped'] = 'superseded_prerelease'
                continue
            if not pre:
                stable_code = code
            detail = {'version': version, 'prerelease': pre, 'digest': digest}
            row['releases'].append(detail)
            mirror = mirror_for(mirrors, version)
            if mirror:
                if mirror['prerelease'] != pre:
                    raise Failure('release_conflict')
                verified_asset(destination, mirror, path, digest)
            if mirror and not mirror['draft']:
                detail['status'] = 'up_to_date'
            elif publish:
                mirror = publish_release(destination, version, name, source, path, digest)
                detail['status'] = 'published'
            else:
                detail['status'] = 'drift'
                if not pre and stable:
                    targets[stable['tag_name']] = stable
                continue
            targets[version] = mirror

    if not row['releases']:
        raise Failure('no_applicable_release')
    if check_index and targets:
        index = retry(lambda: fetch_index(package))
        row['index'] = {tag: index_status(index, mirror) for tag, mirror in targets.items()}
    statuses = {item['status'] for item in row['releases']} | set(row['index'].values())
    row['status'] = next(status for status in STATUS_ORDER if status in statuses)


def reason(error):
    return str(error) if isinstance(error, Failure) else type(error).__name__


def markdown(report):
    auth = report['auth']
    lines = ['## Vector 同期結果', '',
             f"対象 {len(report['modules'])} 件（{report['mode']}）",
             ' / '.join(f'{key} {value} 件' for key, value in report['counts'].items()),
             '', f"公開用認証  `{auth['status']}`"]
    if auth['status'] == 'missing':
        lines.append('公開用トークンが未設定のため、読み取り専用で検査しました。')
    if auth.get('expires_at'):
        lines.append(f"有効期限 {auth['expires_at']}")
    if auth.get('reason'):
        lines.append(f"認証エラー {auth['reason']}")
    if auth['status'] in ('missing', 'expiring', 'expired', 'invalid_or_expired', 'invalid'):
        lines += ['', 'リポジトリの [Actions Secrets](https://github.com/OneUI-Mods/.github/settings/secrets/actions) '
                  'で `public_repo` 付きの classic PAT を `VECTOR_SYNC_TOKEN` に登録・更新してください。']
    if report.get('error'):
        lines += ['', f"実行エラー {report['error']}"]
    lines += ['', '| モジュール | 配布元 APK | 配布先安定版（開始時） | 判定 | インデックス |',
              '|---|---|---|---|---|']
    for row in report['modules']:
        versions = ', '.join(f"{r['version']} ({r.get('status', 'error')})" for r in row['releases'])
        index = ', '.join(f'{k} {v}' for k, v in row['index'].items())
        result = row['status'] + (' / ' + row['reason'] if row.get('reason') else '')
        lines.append(f"| [{row['title']}](https://github.com/{row['source']}) "
                     f"| {versions or '—'} | {row.get('destination') or '—'} "
                     f"| {result} | {index or '—'} |")
    return '\n'.join(lines) + '\n'


def run(options):
    auth = auth_report() if options.check_auth or options.publish else {
        'status': 'missing' if os.getenv('VECTOR_TOKEN_MISSING') == 'true' else 'unchecked'}
    can_publish = options.publish and auth['status'] in ('valid', 'expiring')
    report = {'mode': 'sync' if can_publish else 'check-only', 'auth': auth,
              'checked_at': now().isoformat(), 'all': options.all, 'modules': []}
    if (auth['status'] not in ('valid', 'expiring', 'unchecked')
            and (options.check_auth or options.publish)):
        report['error'] = 'auth_failed'
        # 無効な公開用認証から、ワークフローの読み取り用認証に戻す。
        if os.getenv('GH_TOKEN'):
            os.environ.pop('VECTOR_SYNC_TOKEN', None)
    try:
        catalog = load_catalog()
        selected = catalog if options.all else dict.fromkeys(options.module)
        if set(selected) - catalog.keys():
            raise Failure('unknown_module')
        for package in selected:
            module = catalog[package]
            row = {key: module[key] for key in ('package', 'source', 'title')}
            row.update(status='error', releases=[], index={})
            report['modules'].append(row)
            try:
                sync(module, build_tools(options.build_tools), can_publish, options.check_index, row)
            except Exception as error:
                row['reason'] = reason(error)
            print(package, row['status'], row.get('reason', ''), flush=True)
    except Exception as error:
        report['error'] = reason(error)
    report['counts'] = dict(Counter(row['status'] for row in report['modules']))
    if options.json_report:
        options.json_report.write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n',
                                       encoding='utf-8')
    if options.markdown_summary:
        options.markdown_summary.write_text(markdown(report), encoding='utf-8')
    print('認証', auth['status'], '集計', report['counts'], report.get('error', ''))
    return int(bool(report.get('error') or report['counts'].get('error')))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--all', action='store_true')
    group.add_argument('--module', action='append')
    parser.add_argument('--build-tools', type=Path)
    parser.add_argument('--publish', action='store_true')
    parser.add_argument('--check-auth', action='store_true')
    parser.add_argument('--check-index', action='store_true')
    parser.add_argument('--json-report', type=Path)
    parser.add_argument('--markdown-summary', type=Path)
    return run(parser.parse_args())


if __name__ == '__main__':
    raise SystemExit(main())
