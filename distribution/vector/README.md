# Vectorへの配布

Vectorは [Xposed Module Repository](https://modules.lsposed.org/) からモジュールの更新を確認します。OneUI ModsとAndroid Mods Toolsの公開モジュールは、各アプリのGitHub Releasesを配布元にします。[対応モジュール一覧](modules.json)に既存のパッケージ名と署名証明書のSHA-256を記録しています。

同期処理はAPKのパッケージ名、署名、Vector／XposedのエントリーポイントとSHA-256を検証します。同一のAPKを `Xposed-Modules-Repo/<パッケージ名>` のリリースへアップロードします。タグはAPKの `versionCode-versionName` を使います。安定版より新しい先行版は、先行版のまま配布します。

## 初回登録

1. [Xposed Module Repositoryの登録手順](https://github.com/Xposed-Modules-Repo/submission)に沿って、既存のパッケージ名を申請します。自動審査は既存の `dev.ryuya.*` に対して `ryuya.dev` の所有確認を求めます。管理ドメインは `ryuya-dev.net` のため、既存のパッケージ名のまま手動審査を依頼します。Simeji Cleanはv0.2.0以降の `dev.ryuya.simejiclean` が同期対象です。
2. 招待を承諾し、登録先リポジトリの説明にアプリ名を設定します。`README.md` と `SUMMARY` に説明、`SOURCE_URL` に元のリポジトリURLを書きます。
3. [caller.yml](caller.yml) を登録先の `.github/workflows/vector-sync.yml` に置き、Actionsの **Sync Vector releases** を手動実行します。以降は2時間ごとに同期します。各登録先は自身の `GITHUB_TOKEN` で書き込むため、共通の書き込みトークンは不要です。
4. `https://modules.lsposed.org/module/<パッケージ名>.json` のリリース・アセットを確認します。署名が同じ旧バージョンを入れた端末で、Vectorに更新が出てダウンロードできることを確認します。

## ローカルでの照合

GitHub CLIのログインとAndroid SDK Build Tools 36.1.0が必要です。APKの取得と検証だけ行います。

```sh
python3 distribution/vector/sync.py --module dev.ryuya.oneuihometweaks
```

登録済みリポジトリへ手動で同期する場合は、対象リポジトリに書き込み権限のあるアカウントで `--publish` を追加します。すでに公開したAPKは同じバージョンのまま差し替えず、新しいバージョンとして公開します。元のGitHub Releaseを取り下げる場合は、登録先に同期済みのリリースも取り下げます。
