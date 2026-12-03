# Vectorへの配布

Vectorは [Xposed Module Repository](https://modules.lsposed.org/) からモジュールの更新を確認します。OneUI ModsとAndroid Mods Toolsの公開モジュールは、各アプリのGitHub Releasesを配布元にします。[対応モジュール一覧](modules.json)に既存のパッケージ名と署名証明書のSHA-256を記録しています。

同期処理はAPKのパッケージ名、署名、Vector／XposedのエントリーポイントとSHA-256を検証します。同一のAPKを `Xposed-Modules-Repo/<パッケージ名>` のリリースへアップロードします。タグはAPKの `versionCode-versionName` を使います。安定版より新しい先行版は、先行版のまま配布します。

## 初回登録

1. [Xposed Module Repositoryの登録手順](https://github.com/Xposed-Modules-Repo/submission)に沿って、現在の `net.ryuya_dev.*` のパッケージ名を申請します。審査では管理ドメイン `ryuya-dev.net` の所有確認用TXTレコードが使われます。
2. 招待を承諾し、GitHubのブラウザ画面で登録先リポジトリの説明にアプリ名を設定します。`README.md` と `SUMMARY` に説明、`SOURCE_URL` に元のリポジトリURLを書きます。
3. [caller.yml](caller.yml) を登録先の `.github/workflows/vector-sync.yml` に置き、Actionsの **Sync Vector releases** を手動実行します。各登録先は自身の `GITHUB_TOKEN` で書き込みます。
4. `https://modules.lsposed.org/module/<パッケージ名>.json` のリリース・アセットを確認します。署名が同じ旧バージョンを入れた端末で、Vectorに更新が出てダウンロードできることを確認します。

## リリースの運用

元のGitHub Releasesで署名済みAPKを1つ添付した安定版またはプレリリースを公開すると、登録先のActionsが毎時17分・47分に取り込みます。急ぐ場合は登録先のActionsから手動でも同期できます。Vectorに表示されるまで、公開インデックス側の更新時間がかかります。

公開リポジトリの定期実行は60日間リポジトリでの活動がないとGitHubにより停止されます。その場合は登録先のActionsから **Enable workflow** を選んで再開します。[GitHub Actionsのスケジュール仕様](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule)

## macOSからの定期同期

掲載先のGitHub Actionsで実行できない場合は、掲載先への書き込み権限を持つGitHub CLIでログインしたMacから同期できます。Python 3.11以降、JDK 21、Android SDK Build Tools 36.1.0を用意し、このディレクトリで `sh install-macos-sync.sh` を実行します。ログイン中のMacで15分ごとに全モジュールを確認し、実行結果は `~/Library/Logs/OneUI-Mods/Vector-Sync.log` に記録します。

## ローカルでの照合

GitHub CLIのログインとAndroid SDK Build Tools 36.1.0が必要です。APKの取得と検証だけ行います。

```sh
python3 distribution/vector/sync.py --module net.ryuya_dev.oneuihometweaks
```

登録済みリポジトリへ手動で同期する場合は、対象リポジトリに書き込み権限のあるアカウントで `--publish` を追加します。すでに公開したAPKは同じバージョンのまま差し替えず、新しいバージョンとして公開します。元のGitHub Releaseを取り下げる場合は、登録先に同期済みのリリースも取り下げます。
