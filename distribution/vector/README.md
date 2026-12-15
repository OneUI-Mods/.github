# Vector への配布

[中央の Actions](https://github.com/OneUI-Mods/.github/actions/workflows/vector-sync.yml) が毎時17分・47分に [一覧](modules.json) の全モジュールを検査します。OneUI-Mods と Android-Mods-Tools の各アプリの GitHub Releases が配布元で、公開先は `Xposed-Modules-Repo/<パッケージ名>` です。Vector は [公開インデックス](https://modules.lsposed.org/) を参照します。

配布先組織では Actions の実行に制限があります。[旧 caller](caller.yml) の新規設置は不要です。既存の呼び出しは移行案内を出して終了します。配布先の定期実行は削除できます。

## 確認と公開

- **確認だけ**なら中央の **Run workflow** で `mode=check-only` を選択します。`module` が空なら全件、指定すればそのパッケージだけを検査します。公開用の認証情報は使用しません。通常は Issue も変更しません。
- **自動公開を有効にする前に** 全件の Job Summary を確認してください。公開用シークレットを登録すると次回の定期実行から、未同期の全件が公開対象になります。手動実行の既定値も `sync` です。
- **未設定時**の定期実行と `sync` は読み取り専用に切り替え、結果を記録してから失敗として通知します。明示的な `check-only` は未設定や同期漏れだけでは失敗しません。検証・通信エラーがあれば全件の処理後に失敗します。
- 全件の定期実行・`sync` では、エラー、未設定、期限警告、同期漏れ、72時間超の反映遅延を [追跡 Issue](https://github.com/OneUI-Mods/.github/issues?q=is%3Aissue+label%3Avector-sync) にまとめます。全件の `check-only` も `notify` で更新できます。単体検査では更新せず、認証も確認できた全件正常時にコメントして閉じます。Issues が無効なら Job Summary に警告します。
- 各実行の `vector-report` から JSON と Markdown を14日間ダウンロードできます。`drift` は配布先に対象版がない状態、`index_pending` は公開から72時間以内の反映待ち、`index_stale` はそれを超えた状態です。インデックスはタグ・先行版区分・APK 名とサイズで照合します。公開直後は個別のリリース結果が `published` でも、全体判定は反映待ちになる場合があります。

## 公開用シークレットの登録・更新

1. 各配布先の招待を承諾し、書き込み権限を確認します。外部コラボレーターのため [Personal access tokens (classic)](https://github.com/settings/tokens) で期限を設定し、`public_repo` を選びます。この権限は対象アカウントが書き込める他の公開リポジトリにも及びます。[GitHub の制約](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens)
2. **OneUI-Mods/.github だけ**で [Settings → Secrets and variables → Actions](https://github.com/OneUI-Mods/.github/settings/secrets/actions) の **New repository secret** から `VECTOR_SYNC_TOKEN` を登録します。各アプリや配布先には置きません。値をログや Issue に貼らないでください。
3. 有効期限まで14日以内の警告が出たら、同じ条件で新しく発行して **Update secret** で入れ替えます。次の `sync` で認証・配布結果を確認後、旧トークンを失効させます。期限ヘッダーが無い場合は日付を別途管理してください。401 では失効と期限切れを区別できません。
4. 公開を止める場合はシークレットを削除します。すでに開始した実行も確認してください。

## 新規モジュールとリリース

1. [登録手順](https://github.com/Xposed-Modules-Repo/submission) に従ってパッケージ名を申請し、招待を承諾します。配布先の Description にアプリ名を設定し、`README.md`、`SUMMARY`、`SOURCE_URL` を整えます。
2. 信頼できる署名済み APK を `apksigner verify --print-certs` で検査し、[一覧](modules.json) に `package`、`source`、`title`、`certificates`（小文字の SHA-256 の配列）を追加します。旧パッケージの先行版を除外するときだけ `previousPackage` を指定します。マージ前に下記のテストと単体検査を行います。
3. 配布元の安定版・先行版にはそれぞれ署名済み APK を1つ添付します。各区分の公開日時が最新のものを対象とし、先行版は安定版の versionCode を超える場合だけ配布します。最新の APK が未添付なら `missing_apk` となります。
4. APK のサイズ、提供されているダイジェスト、パッケージ名、署名、エントリーポイントを検査し、`versionCode-versionName` のタグで配布します。配布先のダイジェストが無ければ再取得して照合します。同一タグの差し替え・後退は拒否します。再実行時は下書きから再開し、公開済みリリースは変更しません。訂正は新しい versionCode で行ってください。
5. `https://modules.lsposed.org/module/<パッケージ名>.json` と端末で更新表示を確認します。

## 保守

[公開リポジトリでは60日間活動がないと定期実行が停止します](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule)。中央の実行履歴を毎月確認し、停止時は **Enable workflow** で再開して全件を確認してください。停止中はこのワークフロー自身から通知できません。

ローカルでは Python 3.11 以上、ログイン済みの GitHub CLI、Android SDK が必要です。`ANDROID_HOME/build-tools` の 36.1.0 を優先し、なければ aapt2 と apksigner が揃う最新版を使います。`--build-tools` でディレクトリを指定できます。

```sh
python3 -m unittest discover -s distribution/vector -v
python3 distribution/vector/sync.py --module net.ryuya_dev.galaxycodectools --check-index
python3 distribution/vector/sync.py --all --check-index --json-report /tmp/vector.json --markdown-summary /tmp/vector.md
```

`--module` は複数指定できます。`--check-auth` は環境変数 `VECTOR_SYNC_TOKEN` または `GH_TOKEN` で認証と期限を検査します。ローカルでも `--publish` を付けると実際に公開されます。
