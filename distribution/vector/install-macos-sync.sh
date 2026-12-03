#!/bin/sh
set -eu

tools_dir=$(CDPATH='' cd -- "$(dirname -- "$0")" && pwd)
work_dir="$HOME/Library/Application Support/OneUI Mods/Vector Sync"
label=net.ryuya-dev.vector-sync
plist="$HOME/Library/LaunchAgents/$label.plist"
log="$HOME/Library/Logs/OneUI-Mods/Vector-Sync.log"
sdk="${ANDROID_HOME:-$HOME/Library/Android/sdk}"
build_tools="$sdk/build-tools/36.1.0"
java=$(/usr/libexec/java_home -v 21)
python=$(command -v python3)
github_cli=$(command -v gh)
service="gui/$(id -u)"

test -x "$build_tools/aapt2"
test -x "$build_tools/apksigner"
gh auth status --hostname github.com

umask 077
mkdir -p "$work_dir" "$(dirname "$plist")" "$(dirname "$log")"
touch "$log"
install -m 600 "$tools_dir/sync.py" "$tools_dir/modules.json" "$work_dir"

"$python" - "$plist" "$label" "$python" "$github_cli" "$java" "$build_tools" "$work_dir" "$log" <<'PY'
import os
import plistlib
import sys
from pathlib import Path
from tempfile import NamedTemporaryFile

plist, label, python, github_cli, java, build_tools, work_dir, log = sys.argv[1:]
settings = {
    'Label': label,
    'ProgramArguments': [
        python, '-u', str(Path(work_dir) / 'sync.py'),
        '--all', '--publish', '--build-tools', build_tools,
        '--skip-cache', str(Path(work_dir) / 'skipped-prereleases.json'),
    ],
    'WorkingDirectory': work_dir,
    'EnvironmentVariables': {
        'PATH': f'{Path(github_cli).parent}:/usr/bin:/bin:/usr/sbin:/sbin',
        'JAVA_HOME': java,
    },
    'StartInterval': 900,
    'RunAtLoad': True,
    'StandardOutPath': log,
    'StandardErrorPath': log,
}
with NamedTemporaryFile(dir=Path(plist).parent, delete=False) as stream:
    plistlib.dump(settings, stream)
os.replace(stream.name, plist)
PY
/usr/bin/plutil -lint "$plist"
if /bin/launchctl print "$service/$label" >/dev/null 2>&1; then
    /bin/launchctl bootout "$service/$label"
fi
/bin/launchctl bootstrap "$service" "$plist"
printf 'Vector sync log: %s\n' "$log"
