#!/usr/bin/env python3
"""全件の同期レポートに基づき、中央の追跡 Issue を一つだけ管理する。"""

import json
import os
from pathlib import Path
import sys

from sync import github, markdown, pages, reason, retry

REPO = 'repos/OneUI-Mods/.github'
TITLE = '[Vector Sync] 自動同期ステータス通知'
LABEL = 'vector-sync'
RESOLVED = '全モジュール正常同期を確認しました。'


def warning(message):
    print(f'::warning::{message}')
    if summary := os.getenv('GITHUB_STEP_SUMMARY'):
        with open(summary, 'a', encoding='utf-8') as stream:
            stream.write(f'\n> [!WARNING]\n> {message}\n')


def needs_attention(report):
    return (report.get('error') or report['auth']['status'] not in ('valid', 'unchecked')
            or any(row['status'] in ('error', 'drift', 'index_stale')
                   or 'index_stale' in row['index'].values() for row in report['modules']))


def update(report):
    if not report['all']:
        warning('単体検査のため、全件の追跡 Issue は変更しません。')
        return
    if not github(REPO)['has_issues']:
        warning('Issues が無効です。結果は Job Summary で確認してください。')
        return
    issues = pages(f'{REPO}/issues?state=open&labels={LABEL}')
    issue = next((i for i in issues if i['title'] == TITLE and 'pull_request' not in i), None)
    if needs_attention(report):
        body = markdown(report)
        if issue:
            if issue['body'] != body:
                github(f"{REPO}/issues/{issue['number']}", 'PATCH', body=body)
            return
        if not any(label['name'] == LABEL for label in pages(f'{REPO}/labels')):
            github(f'{REPO}/labels', 'POST', name=LABEL, color='1d76db')
        github(f'{REPO}/issues', 'POST', title=TITLE, body=body, labels=[LABEL])
    elif issue and report['modules'] and report['auth']['status'] == 'valid':
        endpoint = f"{REPO}/issues/{issue['number']}"
        if not any(c['body'] == RESOLVED for c in pages(f'{endpoint}/comments')):
            github(f'{endpoint}/comments', 'POST', body=RESOLVED)
        body = markdown(report)
        github(endpoint, 'PATCH', body=body, state='closed', state_reason='completed')


def main():
    try:
        report = json.loads(Path(sys.argv[1]).read_text(encoding='utf-8'))
        retry(lambda: update(report))
    except Exception as error:
        warning(f'追跡 Issue を更新できませんでした（{reason(error)}）。')
        return 1
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
