# OneUI Mods

[日本語](https://github.com/OneUI-Mods/.github/blob/main/profile/README.md) · [English](https://github.com/OneUI-Mods/.github/blob/main/profile/README.en.md) · [한국어](https://github.com/OneUI-Mods/.github/blob/main/profile/README.ko.md) · 简体中文 · [繁體中文](https://github.com/OneUI-Mods/.github/blob/main/profile/README.zh-TW.md) · [Русский](https://github.com/OneUI-Mods/.github/blob/main/profile/README.ru.md) · [Português (Brasil)](https://github.com/OneUI-Mods/.github/blob/main/profile/README.pt-BR.md) · [Bahasa Indonesia](https://github.com/OneUI-Mods/.github/blob/main/profile/README.id.md) · [Türkçe](https://github.com/OneUI-Mods/.github/blob/main/profile/README.tr.md) · [Español](https://github.com/OneUI-Mods/.github/blob/main/profile/README.es.md)

以 Samsung Galaxy / One UI 为核心的非官方定制应用与模块合集，覆盖主屏幕、状态栏、玻璃效果、相机与录屏、音频与连接、性能调优及系统诊断（部分模块同样适用于非 Galaxy 的 Android 设备）。

[统一管理应用](https://github.com/OneUI-Mods/OneUIModsManager/releases/latest) · [通过 F-Droid 获取](https://oneui-mods.github.io/fdroid/) · [全部仓库](https://github.com/orgs/OneUI-Mods/repositories)

[开发用热更新与适配状态](../development/hot-reload/README.en.md)

## 快速开始

通过 [OneUI Mods Manager](https://github.com/OneUI-Mods/OneUIModsManager) 可查看公开目录中的全部 30 款应用、本机安装状态与各仓库的 GitHub Releases，支持稳定版/预览版切换、更新日志查看、`release-metadata.json` 自动校验（签名证书、SHA-256、`versionCode`）以及单个/批量下载更新；管理器本身无需 root 或 Vector。

所有带界面的应用均已支持 **10 种语言**（English、日本語、한국어、简体中文、繁體中文、Русский、Português (Brasil)、Bahasa Indonesia、Türkçe、Español；Secure Folder Bridge 另含 Deutsch 与 Français 共 **12 种语言**），可通过 Android 13+ 单应用语言设置或应用内语言选择器切换。

单独安装时，请先阅读对应应用的 README 确认系统与权限要求，再从 Releases 下载已签名的 release APK。

## 主屏幕与外观

| 应用 | 功能简介 |
| --- | --- |
| [Galaxy Adaptive Bar](https://github.com/OneUI-Mods/galaxy-adaptive-statusbar) | 随背景自适应的状态栏配色与动画 |
| [One UI Home Tweaks](https://github.com/OneUI-Mods/OneUIHomeTweaks) | 主屏文字配色、最近任务、动态壁纸联动、音量面板与快捷面板调整 |
| [Galaxy Glass Tools](https://github.com/OneUI-Mods/GalaxyGlassTools) | 为 One UI 主屏、通知、快捷面板、系统应用及截屏界面添加玻璃效果 |
| [Simeji Clean](https://github.com/OneUI-Mods/simeji-clean) | 隐藏 Simeji 特定广告与推荐面板 |

## 相机与捕获

| 应用 | 功能简介 |
| --- | --- |
| [Galaxy Camera Tools](https://github.com/OneUI-Mods/GalaxyCameraTools) | 三星相机、Camera Assistant 与 Expert RAW 功能扩展与启动优化 |
| [Galaxy Capture Tools](https://github.com/OneUI-Mods/GalaxyCaptureTools) | 屏幕录制与截屏功能扩展 |
| [Galaxy Shutter Mute Manager](https://github.com/OneUI-Mods/galaxy-shutter-mute-manager) | 管理相机快门音设置 |
| [Galaxy Shutter Mute](https://github.com/OneUI-Mods/galaxy-shutter-mute) | 调整相机快门音 |

## 连接、音频与共享

| 应用 | 功能简介 |
| --- | --- |
| [HomePod Bridge](https://github.com/OneUI-Mods/HomePodBridge) | 将 Android 15–17（Galaxy / 类原生）媒体音频通过 AirPlay 2 低延迟/超低延迟传输至 HomePod / HomePod mini |
| [Galaxy Codec Tools](https://github.com/OneUI-Mods/GalaxyCodecTools) | 为骁龙 Galaxy 扩展蓝牙音频：解锁 aptX HD、aptX Adaptive / Lossless（QHS）、LHDC v5（Android 17 修复与码率选择）、Opus、SBC XQ（EDR 3M 双声道最高 618/648 kbps）、骁龙 ADSP 卸载、A2DP 接收（SBC / AAC / Opus）、LE Audio / Auracast / HFP 32 kHz SWB 与 VoIP 高音质保持 |
| [Galaxy Downmixer](https://github.com/OneUI-Mods/GalaxyDownmixer) | 将 Apple Music 杜比全景声（7.1.4ch / 12ch PCM）下混为立体声 |
| [OneDrive Gallery Bridge](https://github.com/OneUI-Mods/OneDriveGalleryBridge) | 在三星相册中直接流式浏览 OneDrive 照片与视频相册 |
| [Secure Folder Bridge](https://github.com/OneUI-Mods/secure-folder-bridge) | 在常规与工作资料文件管理器中直接读写安全文件夹 |
| [SIM Pilot](https://github.com/OneUI-Mods/sim-pilot) | 辅助双卡移动数据切换 |

## 设备工具、性能与诊断

| 应用 | 功能简介 |
| --- | --- |
| [Galaxy Settings Tools](https://github.com/OneUI-Mods/GalaxySettingsTools) | 三星设置加速、按应用音频播放控制、主题/导航切换轻量化及 0.01 步进动画倍率 |
| [Galaxy Charge Monitor](https://github.com/OneUI-Mods/GalaxyChargeMonitor) | 只读监控充电状态、温控限制与充电设置 |
| [Galaxy Game Monitor](https://github.com/OneUI-Mods/GalaxyGameMonitor) | 游戏助推器 CPU/GPU 负载与内存显示，及 GOS GPU 频率上限与 GMU 目标帧率设置 |
| [Galaxy Memory Diet](https://github.com/OneUI-Mods/galaxy-memory-diet) | 不削减功能前提下调优 ZRAM、VM、THP 与常驻跟踪的 KernelSU 模块与管理应用 |
| [Galaxy Game Diet](https://github.com/OneUI-Mods/galaxy-game-diet) | 仅在游戏运行时自动启用 CPU 热预算集中、防卡顿 VM/I/O 与安全内存保障的 KernelSU 模块与管理应用 |
| [Galaxy DIAG](https://github.com/OneUI-Mods/galaxy-diag) | 准备基带测量与诊断连接 |
| [Galaxy Service Panel](https://github.com/OneUI-Mods/galaxy-service-panel) | 整理三星 Service Mode 信息显示 |
| [Galaxy Update Guard](https://github.com/OneUI-Mods/galaxy-update-guard) | 停用与恢复 Galaxy 系统更新 |
| [Galaxy Reload](https://github.com/OneUI-Mods/galaxy-reload) | 重载 SystemUI |
| [SleepStore](https://github.com/OneUI-Mods/SleepStore) | 辅助应用商店显示深度休眠应用的更新 |

## 省电、兼容性与运行维护

| 应用 | 功能简介 |
| --- | --- |
| [Accessibility Keeper](https://github.com/OneUI-Mods/accessibility-keeper) | 强制停止后仍保持无障碍权限 |
| [App Battery Tools](https://github.com/OneUI-Mods/app-battery-tools) | 抑制受支持应用的非必要耗电 |
| [DexPilot](https://github.com/OneUI-Mods/DexPilot) | 管理安装时 DEX 优化、编译状态与 CPU 核心上限 |
| [Vector Broadcast Guard](https://github.com/OneUI-Mods/VectorBroadcastGuard) | 清理已断开的 Vector 广播接收器并在增量安装时同步模块 APK |

## 姊妹项目：Android Mods Tools

不限于 Galaxy / One UI 的通用 Android 工具发布于 [Android Mods Tools](https://github.com/Android-Mods-Tools)，可使用 [Android Mods Manager](https://github.com/Android-Mods-Tools/AndroidModsManager) 统一管理。

> **迁移公告**：**Package Installer Compatibility**（`package-installer-compat`）已从 OneUI-Mods 迁移至 [Android Mods Tools](https://github.com/Android-Mods-Tools/package-installer-compat)。过渡期内仍保留于 OneUI Mods Manager 目录中，新安装与后续更新请优先使用 Android Mods Tools / Android Mods Manager。

| 应用 | 功能简介 |
| --- | --- |
| [Dark App Tools](https://github.com/Android-Mods-Tools/DarkAppTools) | Sesame、povo、UgreenConnect 深色显示 |
| [Tail ADB](https://github.com/Android-Mods-Tools/tail-adb) | 通过 Tailscale 建立 ADB 连接 |
| [Package Installer Compatibility](https://github.com/Android-Mods-Tools/package-installer-compat) | 原生安装器旧版 target SDK、降级与签名变更兼容控制（自 OneUI-Mods 迁移） |
| [Legacy Game Tools](https://github.com/Android-Mods-Tools/legacy-game-tools) | 改善受支持老旧试玩版游戏的启动兼容性 |
| [Rain Compatibility Tools](https://github.com/Android-Mods-Tools/rain-compatibility-tools) | 诊断 Rain 启动失败并有限修复缺失资源 |
| [Profile Tools](https://github.com/Android-Mods-Tools/ProfileTools) | Dhizuku 环境下的 Android 配置文件创建控制 |
| [Speaker Sound Tools](https://github.com/Android-Mods-Tools/SpeakerSoundTools) | arrows 机型扬声器专用 Dolby 控制 |

## 分发渠道与系统要求

- **GitHub Releases**：提供各应用更新日志、`release-metadata.json` 与已签名 release APK。
- **OneUI Mods Manager**：从 [公开目录](https://github.com/OneUI-Mods/OneUIModsManager/blob/main/catalog/apps.json)（共 30 款应用）拉取清单并直连各仓库检查更新。
- **专用 F-Droid 仓库**：查看 [添加方法与收录情况](https://oneui-mods.github.io/fdroid/)（独立于官方 F-Droid）。

各应用支持的 Android 版本有所不同，多数需要 Android 15（API 35）及以上，部分模块需要 Android 16 或 Android 17（API 37）及以上；Galaxy Codec Tools、Galaxy Shutter Mute、SIM Pilot、Simeji Clean、Galaxy Downmixer 等也支持更早版本。

## 问题反馈与开发

请在对应仓库的 Issues 中提交问题或建议，并附上应用版本、机型、Android / One UI 版本及复现步骤。

开发与维护：ryuya0124。本项目为非官方项目，与三星无关。
