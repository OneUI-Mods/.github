#!/usr/bin/env python3
"""Mirror signed GitHub release APKs into the repository indexed by Vector."""

import argparse
from datetime import datetime
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile
from urllib.parse import quote
from urllib.request import Request, urlopen
from zipfile import ZipFile

DIRECTORY = Path(__file__).resolve().parent
ENTRY_POINTS = {
    'META-INF/xposed/java_init.list',
    'META-INF/xposed/native_init.list',
    'assets/xposed_init',
}
VERSION_TAG = re.compile(r'([1-9][0-9]*)-[A-Za-z0-9._+-]+')


def command(*args, payload=None):
    return subprocess.run(
        args, input=payload, text=True, check=True, timeout=120, stdout=subprocess.PIPE
    ).stdout


def github(endpoint, method=None, **data):
    if method:
        return json.loads(command(
            'gh', 'api', '--method', method, endpoint, '--input', '-',
            payload=json.dumps(data)
        ))
    return json.loads(command('gh', 'api', endpoint))


def releases(repo):
    return github(f'repos/{repo}/releases?per_page=100')


def apk_assets(release):
    return [asset for asset in release['assets']
            if asset['state'] == 'uploaded' and asset['name'].lower().endswith('.apk')]


def sha256(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def inspect_apk(path, module, tools, prerelease):
    badging = command(str(tools / 'aapt2'), 'dump', 'badging', str(path))
    package = re.search(
        r"^package: name='([^']+)' versionCode='(\d+)' versionName='([^']*)'", badging, re.M
    )
    if package and prerelease and package[1] == module.get('previousPackage'):
        return None
    if not package or package[1] != module['package']:
        raise ValueError('APK package does not match the catalog')
    version = f"{package[2]}-{package[3].replace(' ', '_')}"
    if not VERSION_TAG.fullmatch(version):
        raise ValueError(f'Unsupported Vector release tag {version!r}')
    certificates = command(str(tools / 'apksigner'), 'verify', '--print-certs', str(path))
    signers = re.findall(r'^Signer #\d+ certificate SHA-256 digest: ([0-9a-f]{64})$',
                         certificates, re.M)
    if len(signers) != 1 or signers[0] not in module['certificates']:
        raise ValueError(f'APK signer does not match the catalog for {module["package"]}')
    with ZipFile(path) as archive:
        entries = ENTRY_POINTS.intersection(archive.namelist())
        if not any(archive.read(entry).strip() for entry in entries):
            raise ValueError('APK does not contain a Vector or Xposed entry point')
    return version, package[3]


def download(asset, repo, release, directory):
    name = asset['name']
    if name != Path(name).name:
        raise ValueError('Invalid APK file name')
    tag = quote(release['tag_name'], safe='')
    url = f'https://github.com/{repo}/releases/download/{tag}/{quote(name, safe="")}'
    path = directory / name
    with urlopen(Request(url, headers={'User-Agent': 'OneUI-Mods-Vector-Sync'}), timeout=60) as response:
        remaining = asset['size']
        with path.open('wb') as stream:
            while chunk := response.read(1024 * 1024):
                remaining -= len(chunk)
                if remaining < 0:
                    raise ValueError(f'APK exceeds declared size for {repo}')
                stream.write(chunk)
    if remaining:
        raise ValueError(f'APK is shorter than declared for {repo}')
    digest = 'sha256:' + sha256(path)
    if asset.get('digest') and digest != asset['digest']:
        raise ValueError(f'GitHub asset digest does not match for {repo}')
    return path, digest


def matching_asset(release, digest):
    assets = apk_assets(release)
    return len(assets) == 1 and assets[0].get('digest') == digest


def find_mirrored(mirrors, asset, source):
    digest = asset.get('digest')
    if not digest:
        return None
    for mirror in mirrors:
        if (not mirror['draft'] and mirror['prerelease'] == source['prerelease']
                and VERSION_TAG.fullmatch(mirror['tag_name']) and matching_asset(mirror, digest)):
            return mirror
    return None


def publish_release(repo, version, name, source, path, digest, mirrors):
    collection = f'repos/{repo}/releases'
    mirror = next((item for item in mirrors if item['tag_name'] == version), None)
    body = f"{source['body'] or ''}\n\n[Original GitHub release]({source['html_url']})".lstrip()
    if mirror is None:
        mirror = github(collection, 'POST', tag_name=version, name=name, body=body,
                        draft=True, prerelease=source['prerelease'])
    endpoint = f"{collection}/{mirror['id']}"
    if not apk_assets(mirror) and mirror['draft']:
        command('gh', 'release', 'upload', version, str(path), '--repo', repo)
        mirror = github(endpoint)
    if not matching_asset(mirror, digest):
        raise ValueError(f'{repo} already has different APK assets at {version}')
    if mirror['draft'] or mirror['prerelease'] != source['prerelease']:
        github(endpoint, 'PATCH', draft=False, prerelease=source['prerelease'],
               name=name, body=body, make_latest='false' if source['prerelease'] else 'true')


def sync(module, tools, publish, skipped=None):
    repo = module['source']
    package = module['package']
    destination = f'Xposed-Modules-Repo/{package}'
    visible = [item for item in releases(repo) if not item['draft'] and apk_assets(item)]
    if not visible:
        raise ValueError(f'{repo} has no published APK releases')
    mirrors = releases(destination) if publish else []
    stable_code = 0
    for prerelease in (False, True):
        source = next((item for item in visible
                       if item['prerelease'] == prerelease), None)
        if not source:
            continue
        assets = apk_assets(source)
        if len(assets) != 1:
            raise ValueError(f'{repo} {source["tag_name"]} has {len(assets)} APKs')
        asset_digest = assets[0].get('digest')
        if prerelease and skipped is not None and asset_digest:
            cached = skipped.get(package, {})
            old_package = cached.get('previousPackage')
            old_code = cached.get('versionCode')
            if cached.get('digest') == asset_digest and (
                (old_package and old_package == module.get('previousPackage'))
                or (isinstance(old_code, int) and old_code <= stable_code)
            ):
                print(f'{package}: {source["tag_name"]} was already checked and skipped')
                continue
        if existing := find_mirrored(mirrors, assets[0], source):
            version_code = int(existing['tag_name'].split('-', 1)[0])
            if not prerelease:
                stable_code = version_code
            print(f'{destination} {existing["tag_name"]} already mirrors {source["html_url"]}')
            continue
        with tempfile.TemporaryDirectory() as temp:
            path, digest = download(assets[0], repo, source, Path(temp))
            inspected = inspect_apk(path, module, tools, prerelease)
            if inspected is None:
                if skipped is not None:
                    skipped[package] = {'digest': digest, 'previousPackage': module['previousPackage']}
                print(f'{package}: {source["tag_name"]} uses the previous package')
                continue
            version, name = inspected
            code = int(version.split('-', 1)[0])
            if not prerelease:
                stable_code = code
            elif code <= stable_code:
                if skipped is not None:
                    skipped[package] = {'digest': digest, 'versionCode': code}
                print(f'{package} {version}: prerelease is superseded by stable {stable_code}')
                continue
            if publish:
                publish_release(destination, version, name, source, path, digest, mirrors)
            print(f'{destination} {version} {digest} from {source["tag_name"]}')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    selection = parser.add_mutually_exclusive_group(required=True)
    selection.add_argument('--module', action='append')
    selection.add_argument('--all', action='store_true', help='Sync the entire module catalog')
    default_tools = Path(os.environ.get('ANDROID_HOME', '.')) / 'build-tools' / '36.1.0'
    parser.add_argument('--build-tools', type=Path, default=default_tools)
    parser.add_argument('--publish', action='store_true', help='Write to the Xposed module repository')
    parser.add_argument('--skip-cache', type=Path, help='Save verified prereleases excluded from --all')
    options = parser.parse_args()
    modules = {module['package']: module for module in json.loads(
        (DIRECTORY / 'modules.json').read_text(encoding='utf-8')
    )}
    if not options.all and options.publish and len(options.module) != 1:
        parser.error('--publish takes one --module or --all')
    packages = list(modules) if options.all else options.module
    if missing := set(packages) - modules.keys():
        parser.error(f'modules missing from catalog: {", ".join(sorted(missing))}')
    if not options.all:
        for package in packages:
            sync(modules[package], options.build_tools, options.publish)
        return

    skipped = {}
    if options.skip_cache and options.skip_cache.is_file():
        skipped = json.loads(options.skip_cache.read_text(encoding='utf-8'))
    print(f'Vector sync started: {datetime.now().astimezone().isoformat(timespec="seconds")}',
          flush=True)
    failed = []
    for package in packages:
        try:
            sync(modules[package], options.build_tools, options.publish, skipped)
        except (OSError, ValueError, subprocess.SubprocessError) as error:
            failed.append(package)
            print(f'{package}: {error}', flush=True)
    if options.skip_cache:
        with tempfile.NamedTemporaryFile(mode='w', dir=options.skip_cache.parent,
                                         encoding='utf-8', delete=False) as state:
            json.dump(skipped, state)
        os.replace(state.name, options.skip_cache)
    print(f'Vector sync finished: {len(packages) - len(failed)}/{len(packages)} modules', flush=True)
    if failed:
        raise SystemExit(f'Failed modules: {", ".join(failed)}')


if __name__ == '__main__':
    main()
