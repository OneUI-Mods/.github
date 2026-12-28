# OneUI Mods

日本語 · [English](https://github.com/OneUI-Mods/.github/blob/main/profile/README.en.md) · [한국어](https://github.com/OneUI-Mods/.github/blob/main/profile/README.ko.md) · [简体中文](https://github.com/OneUI-Mods/.github/blob/main/profile/README.zh-CN.md) · [繁體中文](https://github.com/OneUI-Mods/.github/blob/main/profile/README.zh-TW.md) · [Русский](https://github.com/OneUI-Mods/.github/blob/main/profile/README.ru.md) · [Português (Brasil)](https://github.com/OneUI-Mods/.github/blob/main/profile/README.pt-BR.md) · [Bahasa Indonesia](https://github.com/OneUI-Mods/.github/blob/main/profile/README.id.md) · [Türkçe](https://github.com/OneUI-Mods/.github/blob/main/profile/README.tr.md) · [Español](https://github.com/OneUI-Mods/.github/blob/main/profile/README.es.md)

Samsung Galaxy / One UI を中心とした、非公式のカスタマイズアプリ・モジュールを公開しています。ホーム、ステータスバー、ガラス表示、カメラ、録画、音声・接続、パフォーマンス調整、診断など、目的に合わせて必要なアプリを選べます（一部のモジュールは Galaxy 以外の Android 端末にも対応しています）。

[アプリをまとめて管理](https://github.com/OneUI-Mods/OneUIModsManager/releases/latest) · [F-Droidで入手](https://oneui-mods.github.io/fdroid/) · [全リポジトリ](https://github.com/orgs/OneUI-Mods/repositories)

[開発用のホット更新と対応状況](../development/hot-reload/README.md)

## はじめに

[OneUI Mods Manager](https://github.com/OneUI-Mods/OneUIModsManager)から、公開カタログに登録された全30アプリの一覧、インストール状況、各リポジトリのGitHub Releaseを確認できます。安定版・実験版の切り替え、更新内容の確認、`release-metadata.json` による自動検証（署名証明書・SHA-256・`versionCode`）、APKのダウンロードとまとめ更新に対応しています。管理アプリ自体にroot・Vectorは不要です。

すべてのUI付きアプリは **10言語**（English / 日本語 / 한국어 / 简体中文 / 繁體中文 / Русский / Português (Brasil) / Bahasa Indonesia / Türkçe / Español、さらに Secure Folder Bridge は Deutsch・Français を加えた **12言語**）に対応しており、Android 13 以降のアプリ別言語設定やアプリ内言語ピッカーから切り替えられます。

個別に導入する場合は、各アプリのREADMEで対応環境と導入手順を確認し、Releasesから署名済みrelease APKを入手してください。

## ホーム・表示

| アプリ | できること |
| --- | --- |
| [Galaxy Adaptive Bar](https://github.com/OneUI-Mods/galaxy-adaptive-statusbar) | 背景に合わせたステータスバーの配色とアニメーション |
| [One UI Home Tweaks](https://github.com/OneUI-Mods/OneUIHomeTweaks) | ホームの文字色・アプリ履歴・ライブ壁紙連携・音量パネル・クイックパネルの調整 |
| [Galaxy Glass Tools](https://github.com/OneUI-Mods/GalaxyGlassTools) | ホーム・通知・クイックパネル・システムアプリ・撮影UIのガラス表示 |
| [Simeji Clean](https://github.com/OneUI-Mods/simeji-clean) | Simejiの特定の広告・おすすめパネルを非表示 |

## カメラ・キャプチャ

| アプリ | できること |
| --- | --- |
| [Galaxy Camera Tools](https://github.com/OneUI-Mods/GalaxyCameraTools) | Samsung Camera・Camera Assistant・Expert RAWの機能拡張と起動最適化 |
| [Galaxy Capture Tools](https://github.com/OneUI-Mods/GalaxyCaptureTools) | 画面録画・スクリーンショットの機能拡張 |
| [Galaxy Shutter Mute Manager](https://github.com/OneUI-Mods/galaxy-shutter-mute-manager) | シャッター音の設定を管理 |
| [Galaxy Shutter Mute](https://github.com/OneUI-Mods/galaxy-shutter-mute) | カメラのシャッター音を調整 |

## 接続・音声・共有

| アプリ | できること |
| --- | --- |
| [HomePod Bridge](https://github.com/OneUI-Mods/HomePodBridge) | Android 15〜17端末（Galaxy・AOSP系）のメディア出力からHomePod / HomePod miniへAirPlay 2で低遅延〜超低遅延音声転送 |
| [Galaxy Codec Tools](https://github.com/OneUI-Mods/GalaxyCodecTools) | Snapdragon搭載GalaxyでaptX HD・aptX Adaptive / Lossless（QHS）・LHDC v5（Android 17対応＆ビットレート選択）・Opus・SBC XQ（EDR 3M、最大618/648 kbps）・ADSPオフロード・A2DP受信（SBC・AAC・Opus）・LE Audio / Auracast / HFP 32 kHz SWB / VoIP高音質維持を拡張 |
| [Galaxy Downmixer](https://github.com/OneUI-Mods/GalaxyDownmixer) | Apple MusicのDolby Atmos（7.1.4ch / 12ch PCM）をステレオへダウンミックス |
| [OneDrive Gallery Bridge](https://github.com/OneUI-Mods/OneDriveGalleryBridge) | Samsung ギャラリーでOneDriveの写真・動画アルバムをストリーミング表示 |
| [Secure Folder Bridge](https://github.com/OneUI-Mods/secure-folder-bridge) | 通常側・仕事用のファイルマネージャーからSecure Folderを読み書き |
| [SIM Pilot](https://github.com/OneUI-Mods/sim-pilot) | デュアルSIMの通信回線切り替えを支援 |

## 端末・パフォーマンス・診断

| アプリ | できること |
| --- | --- |
| [Galaxy Settings Tools](https://github.com/OneUI-Mods/GalaxySettingsTools) | 設定アプリの高速化、アプリ別の音声再生管理、切替軽量化、アニメーション倍率の0.01刻み調整 |
| [Galaxy Charge Monitor](https://github.com/OneUI-Mods/GalaxyChargeMonitor) | 充電状態・温度制限・充電設定を読み取り専用で監視 |
| [Galaxy Game Monitor](https://github.com/OneUI-Mods/GalaxyGameMonitor) | ゲームブースターのCPU・GPU負荷・メモリ表示と、GOSのGPUクロック上限・GMU目標FPSの設定 |
| [Galaxy Memory Diet](https://github.com/OneUI-Mods/galaxy-memory-diet) | 機能削減なしでZRAM圧縮・VM・THP・常時トレースを管理するKernelSUモジュールと管理アプリ |
| [Galaxy Game Diet](https://github.com/OneUI-Mods/galaxy-game-diet) | ゲーム起動中だけCPU熱枠集中・スタッター防止VM/I/O・安全メモリ確保を自動適用するKernelSUモジュールと管理アプリ |
| [Galaxy DIAG](https://github.com/OneUI-Mods/galaxy-diag) | モデムの測定・診断用接続を準備 |
| [Galaxy Service Panel](https://github.com/OneUI-Mods/galaxy-service-panel) | Samsung Service Modeの表示を整理 |
| [Galaxy Update Guard](https://github.com/OneUI-Mods/galaxy-update-guard) | GalaxyのOSアップデートを停止・復元 |
| [Galaxy Reload](https://github.com/OneUI-Mods/galaxy-reload) | SystemUIの再読み込み |
| [SleepStore](https://github.com/OneUI-Mods/SleepStore) | ディープスリープ中のアプリのストア更新表示を支援 |

## 省電力・互換性・運用

| アプリ | できること |
| --- | --- |
| [Accessibility Keeper](https://github.com/OneUI-Mods/accessibility-keeper) | 強制終了してもユーザー補助の許可を保つ |
| [App Battery Tools](https://github.com/OneUI-Mods/app-battery-tools) | 対応アプリごとに不要な電池消費を抑制 |
| [DexPilot](https://github.com/OneUI-Mods/DexPilot) | アプリのインストール時のDEX最適化、コンパイル状態、CPU上限を管理 |
| [Vector Broadcast Guard](https://github.com/OneUI-Mods/VectorBroadcastGuard) | 切断済みのVectorブロードキャスト受信登録の整理と差分インストール時のAPK同期 |

## 姉妹プロジェクト（Android Mods Tools）

Galaxy / One UI に限定されない汎用 Android 向けツールは、[Android Mods Tools](https://github.com/Android-Mods-Tools) で公開しています。[Android Mods Manager](https://github.com/Android-Mods-Tools/AndroidModsManager) からまとめて管理できます。

> **移管案内**: **Package Installer Compatibility**（`package-installer-compat`）は OneUI-Mods から [Android Mods Tools](https://github.com/Android-Mods-Tools/package-installer-compat) へ移管しました。移行期間中は OneUI Mods Manager のカタログにも掲載していますが、新規導入・最新版の追跡は Android Mods Tools / Android Mods Manager をご利用ください。

| アプリ | できること |
| --- | --- |
| [Dark App Tools](https://github.com/Android-Mods-Tools/DarkAppTools) | セサミ・povo・UgreenConnectのダーク表示 |
| [Tail ADB](https://github.com/Android-Mods-Tools/tail-adb) | Tailscale経由のADB接続 |
| [Package Installer Compatibility](https://github.com/Android-Mods-Tools/package-installer-compat) | 純正インストーラーでの古いtarget SDK・ダウングレード等の互換性制御（OneUI-Mods から移管） |
| [Legacy Game Tools](https://github.com/Android-Mods-Tools/legacy-game-tools) | 対応する古い体験版ゲームの起動互換性を改善 |
| [Rain Compatibility Tools](https://github.com/Android-Mods-Tools/rain-compatibility-tools) | Rainの起動失敗の診断とリソース生成の限定的な補修 |
| [Profile Tools](https://github.com/Android-Mods-Tools/ProfileTools) | Dhizuku環境でのAndroidプロファイル作成制御 |
| [Speaker Sound Tools](https://github.com/Android-Mods-Tools/SpeakerSoundTools) | arrows端末向けのスピーカー専用Dolby制御 |

## 配布と対応環境

- **GitHub Releases**：各アプリの変更内容、`release-metadata.json`、署名済みrelease APKを公開しています。
- **OneUI Mods Manager**：[公開カタログ](https://github.com/OneUI-Mods/OneUIModsManager/blob/main/catalog/apps.json)（全30アプリ）から一覧を取得し、各リポジトリのリリースを直接確認します。
- **専用F-Droidリポジトリ**：[追加方法と掲載状況](https://oneui-mods.github.io/fdroid/)を確認できます。公式F-Droidへの掲載とは別の配布元です。

対応Androidバージョンはアプリごとに異なります。多くのアプリはAndroid 15（API 35）以降に対応しており、一部モジュールはAndroid 16またはAndroid 17（API 37）以降が必要です。また、Galaxy Codec Tools・Galaxy Shutter Mute・SIM Pilot・Simeji Clean・Galaxy Downmixerなどはより古いAndroidにも対応しています。対象OSごとの機能範囲や、root・Vector・KernelSU・Shizukuなどの導入条件は、各アプリのREADMEを確認してください。

## 不具合報告・開発

不具合や機能の提案は、対象リポジトリのIssuesへお願いします。アプリのバージョン、端末名、Android / One UIのバージョン、再現手順があると調査しやすくなります。

ソースとライセンスは各リポジトリで公開しています。ビルド・実装・検証については、各アプリの開発者向けドキュメントを参照してください。

開発・管理：ryuya0124。Samsungとは無関係の非公式プロジェクトです。
