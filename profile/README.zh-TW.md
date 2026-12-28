# OneUI Mods

[日本語](https://github.com/OneUI-Mods/.github/blob/main/profile/README.md) · [English](https://github.com/OneUI-Mods/.github/blob/main/profile/README.en.md) · [한국어](https://github.com/OneUI-Mods/.github/blob/main/profile/README.ko.md) · [简体中文](https://github.com/OneUI-Mods/.github/blob/main/profile/README.zh-CN.md) · 繁體中文 · [Русский](https://github.com/OneUI-Mods/.github/blob/main/profile/README.ru.md) · [Português (Brasil)](https://github.com/OneUI-Mods/.github/blob/main/profile/README.pt-BR.md) · [Bahasa Indonesia](https://github.com/OneUI-Mods/.github/blob/main/profile/README.id.md) · [Türkçe](https://github.com/OneUI-Mods/.github/blob/main/profile/README.tr.md) · [Español](https://github.com/OneUI-Mods/.github/blob/main/profile/README.es.md)

以 Samsung Galaxy / One UI 為核心的非官方客製化應用程式與模組集合，涵蓋主螢幕、狀態列、玻璃效果、相機與錄影、音訊與連線、效能調校與診斷工具（部分模組亦支援非 Galaxy Android 裝置）。

[集中管理應用程式](https://github.com/OneUI-Mods/OneUIModsManager/releases/latest) · [透過 F-Droid 取得](https://oneui-mods.github.io/fdroid/) · [所有儲存庫](https://github.com/orgs/OneUI-Mods/repositories)

[開發用熱更新與支援狀況](../development/hot-reload/README.en.md)

## 開始使用

透過 [OneUI Mods Manager](https://github.com/OneUI-Mods/OneUIModsManager) 可瀏覽公開目錄中的全部 30 款應用程式、安裝狀態與各專案的 GitHub Releases，支援穩定版／預覽版切換、更新紀錄檢視、`release-metadata.json` 自動驗證（簽署憑證、SHA-256、`versionCode`）以及單獨／批次更新；管理器本身不需 root 或 Vector。

所有具備介面的應用程式均支援 **10 種語言**（English、日本語、한국어、简体中文、繁體中文、Русский、Português (Brasil)、Bahasa Indonesia、Türkçe、Español；Secure Folder Bridge 另含 Deutsch 與 Français 共 **12 種語言**），可透過 Android 13+ 單一應用程式語言設定或應用程式內語言選擇器切換。

單獨安裝前請先參閱各應用程式 README 確認系統需求與步驟，再由 Releases 下載已簽署的 release APK。

## 主螢幕與外觀

| 應用程式 | 功能說明 |
| --- | --- |
| [Galaxy Adaptive Bar](https://github.com/OneUI-Mods/galaxy-adaptive-statusbar) | 依背景自適應的狀態列配色與動畫 |
| [One UI Home Tweaks](https://github.com/OneUI-Mods/OneUIHomeTweaks) | 主螢幕文字色彩、最近使用、動態桌布連動、音量面板與快速面板調整 |
| [Galaxy Glass Tools](https://github.com/OneUI-Mods/GalaxyGlassTools) | 為 One UI 主螢幕、通知、快速面板、系統應用程式與截圖介面套用玻璃效果 |
| [Simeji Clean](https://github.com/OneUI-Mods/simeji-clean) | 隱藏 Simeji 特定廣告與推薦面板 |

## 相機與擷取

| 應用程式 | 功能說明 |
| --- | --- |
| [Galaxy Camera Tools](https://github.com/OneUI-Mods/GalaxyCameraTools) | Samsung Camera、Camera Assistant 與 Expert RAW 功能擴充與啟動最佳化 |
| [Galaxy Capture Tools](https://github.com/OneUI-Mods/GalaxyCaptureTools) | 螢幕錄影與截圖功能擴充 |
| [Galaxy Shutter Mute Manager](https://github.com/OneUI-Mods/galaxy-shutter-mute-manager) | 管理快門音設定 |
| [Galaxy Shutter Mute](https://github.com/OneUI-Mods/galaxy-shutter-mute) | 調整相機快門音 |

## 連線、音訊與分享

| 應用程式 | 功能說明 |
| --- | --- |
| [HomePod Bridge](https://github.com/OneUI-Mods/HomePodBridge) | 將 Android 15–17（Galaxy 與 AOSP 系）媒體音訊透過 AirPlay 2 低延遲／超低延遲串流至 HomePod / HomePod mini |
| [Galaxy Codec Tools](https://github.com/OneUI-Mods/GalaxyCodecTools) | 為 Snapdragon Galaxy 擴充藍牙音訊：aptX HD、aptX Adaptive / Lossless（QHS）、LHDC v5（Android 17 修正與位元率選擇）、Opus、SBC XQ（EDR 3M 雙聲道最高 618/648 kbps）、Snapdragon ADSP 卸載、A2DP 接收（SBC / AAC / Opus）、LE Audio / Auracast / HFP 32 kHz SWB 與 VoIP 高音質維持 |
| [Galaxy Downmixer](https://github.com/OneUI-Mods/GalaxyDownmixer) | 將 Apple Music Dolby Atmos（7.1.4ch / 12ch PCM）下混為立體聲 |
| [OneDrive Gallery Bridge](https://github.com/OneUI-Mods/OneDriveGalleryBridge) | 於三星媒體瀏覽器直接串流檢視 OneDrive 相片與影片相簿 |
| [Secure Folder Bridge](https://github.com/OneUI-Mods/secure-folder-bridge) | 在一般與工作檔案管理器中直接讀寫安全資料夾 |
| [SIM Pilot](https://github.com/OneUI-Mods/sim-pilot) | 協助雙 SIM 行動網路切換 |

## 裝置工具、效能與診斷

| 應用程式 | 功能說明 |
| --- | --- |
| [Galaxy Settings Tools](https://github.com/OneUI-Mods/GalaxySettingsTools) | 三星設定加速、個別應用程式音訊播放管理、主題／導覽切換輕量化與 0.01 刻度動畫倍率 |
| [Galaxy Charge Monitor](https://github.com/OneUI-Mods/GalaxyChargeMonitor) | 唯讀監控充電狀態、溫控限制與充電設定 |
| [Galaxy Game Monitor](https://github.com/OneUI-Mods/GalaxyGameMonitor) | 遊戲加速器 CPU/GPU 負載與記憶體顯示，以及 GOS GPU 時脈上限與 GMU 目標 FPS 設定 |
| [Galaxy Memory Diet](https://github.com/OneUI-Mods/galaxy-memory-diet) | 不減損功能下調整 ZRAM、VM、THP 與常駐追蹤的 KernelSU 模組與管理應用程式 |
| [Galaxy Game Diet](https://github.com/OneUI-Mods/galaxy-game-diet) | 僅在遊戲期間自動套用 CPU 熱預算集中、防卡頓 VM/I/O 與安全記憶體保留的 KernelSU 模組與管理應用程式 |
| [Galaxy DIAG](https://github.com/OneUI-Mods/galaxy-diag) | 準備數據機量測與診斷連線 |
| [Galaxy Service Panel](https://github.com/OneUI-Mods/galaxy-service-panel) | 整理 Samsung Service Mode 資訊顯示 |
| [Galaxy Update Guard](https://github.com/OneUI-Mods/galaxy-update-guard) | 停用與復原 Galaxy 系統更新 |
| [Galaxy Reload](https://github.com/OneUI-Mods/galaxy-reload) | 重新載入 SystemUI |
| [SleepStore](https://github.com/OneUI-Mods/SleepStore) | 協助商店顯示深層休眠應用程式的更新 |

## 省電、相容性與執行期

| 應用程式 | 功能說明 |
| --- | --- |
| [Accessibility Keeper](https://github.com/OneUI-Mods/accessibility-keeper) | 強制停止後仍保留無障礙權限 |
| [App Battery Tools](https://github.com/OneUI-Mods/app-battery-tools) | 抑制支援應用程式的不必要耗電 |
| [DexPilot](https://github.com/OneUI-Mods/DexPilot) | 管理安裝時 DEX 最佳化、編譯狀態與 CPU 核心上限 |
| [Vector Broadcast Guard](https://github.com/OneUI-Mods/VectorBroadcastGuard) | 清理已斷開的 Vector 廣播接收器並於增量安裝時同步模組 APK |

## 姊妹專案：Android Mods Tools

不限於 Galaxy / One UI 的通用 Android 工具發佈於 [Android Mods Tools](https://github.com/Android-Mods-Tools)，可透過 [Android Mods Manager](https://github.com/Android-Mods-Tools/AndroidModsManager) 集中管理。

> **移轉公告**：**Package Installer Compatibility**（`package-installer-compat`）已由 OneUI-Mods 移轉至 [Android Mods Tools](https://github.com/Android-Mods-Tools/package-installer-compat)。過渡期間仍列於 OneUI Mods Manager 目錄中，新安裝與後續更新請使用 Android Mods Tools / Android Mods Manager。

| 應用程式 | 功能說明 |
| --- | --- |
| [Dark App Tools](https://github.com/Android-Mods-Tools/DarkAppTools) | Sesame、povo、UgreenConnect 深色外觀 |
| [Tail ADB](https://github.com/Android-Mods-Tools/tail-adb) | 透過 Tailscale 進行 ADB 連線 |
| [Package Installer Compatibility](https://github.com/Android-Mods-Tools/package-installer-compat) | 原廠安裝程式舊版 target SDK、降級與簽章變更相容控制（自 OneUI-Mods 移轉） |
| [Legacy Game Tools](https://github.com/Android-Mods-Tools/legacy-game-tools) | 改善支援舊款體驗版遊戲的啟動相容性 |
| [Rain Compatibility Tools](https://github.com/Android-Mods-Tools/rain-compatibility-tools) | 診斷 Rain 啟動失敗並有限度修補缺少資源 |
| [Profile Tools](https://github.com/Android-Mods-Tools/ProfileTools) | Dhizuku 環境下的 Android 設定檔建立控制 |
| [Speaker Sound Tools](https://github.com/Android-Mods-Tools/SpeakerSoundTools) | arrows 裝置喇叭專用 Dolby 控制 |

## 散佈與系統需求

- **GitHub Releases**：提供各應用程式更新紀錄、`release-metadata.json` 與已簽署 release APK。
- **OneUI Mods Manager**：從 [公開目錄](https://github.com/OneUI-Mods/OneUIModsManager/blob/main/catalog/apps.json)（共 30 款）取得清單並直接檢查各儲存庫發佈。
- **專用 F-Droid 儲存庫**：參閱 [加入方式與收錄狀態](https://oneui-mods.github.io/fdroid/)（獨立於官方 F-Droid）。

各應用程式支援的 Android 版本不一，多數支援 Android 15（API 35）以上，部分模組需 Android 16 或 Android 17（API 37）以上；Galaxy Codec Tools、Galaxy Shutter Mute、SIM Pilot、Simeji Clean、Galaxy Downmixer 等亦支援較舊版本。

## 問題回報與開發

請於對應儲存庫的 Issues 回報錯誤或建議，並附上應用程式版本、機型、Android / One UI 版本與重現步驟。

開發與維護：ryuya0124。本專案為非官方專案，與三星無關。
