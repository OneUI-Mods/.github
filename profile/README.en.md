# OneUI Mods

[日本語](https://github.com/OneUI-Mods/.github/blob/main/profile/README.md) · English · [한국어](https://github.com/OneUI-Mods/.github/blob/main/profile/README.ko.md) · [简体中文](https://github.com/OneUI-Mods/.github/blob/main/profile/README.zh-CN.md) · [繁體中文](https://github.com/OneUI-Mods/.github/blob/main/profile/README.zh-TW.md) · [Русский](https://github.com/OneUI-Mods/.github/blob/main/profile/README.ru.md) · [Português (Brasil)](https://github.com/OneUI-Mods/.github/blob/main/profile/README.pt-BR.md) · [Bahasa Indonesia](https://github.com/OneUI-Mods/.github/blob/main/profile/README.id.md) · [Türkçe](https://github.com/OneUI-Mods/.github/blob/main/profile/README.tr.md) · [Español](https://github.com/OneUI-Mods/.github/blob/main/profile/README.es.md)

Unofficial customization apps and modules focused on Samsung Galaxy / One UI. Choose the apps you need for the home screen, status bar, glass effects, camera, capture, audio and connectivity, performance tuning, and diagnostics (several modules also work on non-Galaxy Android devices).

[Manage the apps](https://github.com/OneUI-Mods/OneUIModsManager/releases/latest) · [Get them through F-Droid](https://oneui-mods.github.io/fdroid/) · [All repositories](https://github.com/orgs/OneUI-Mods/repositories)

[Developer hot updates and coverage](../development/hot-reload/README.en.md)

## Getting started

[OneUI Mods Manager](https://github.com/OneUI-Mods/OneUIModsManager) shows all 30 apps in the public catalog, their installation status, and each repository's GitHub Releases. It supports stable and prerelease channels, release notes, automatic `release-metadata.json` verification (signing certificate, SHA-256, `versionCode`), and single or batch APK updates. The manager itself does not require root or Vector.

All UI apps support **10 locales** (English, 日本語, 한국어, 简体中文, 繁體中文, Русский, Português (Brasil), Bahasa Indonesia, Türkçe, and Español; Secure Folder Bridge additionally supports Deutsch and Français for **12 locales**), configurable via Android 13+ per-app language settings or in-app pickers where available.

To install an app individually, check its README for requirements and setup instructions, then download its signed release APK from Releases.

## Home screen and appearance

| App | What it does |
| --- | --- |
| [Galaxy Adaptive Bar](https://github.com/OneUI-Mods/galaxy-adaptive-statusbar) | Background-aware status-bar colors and animations |
| [One UI Home Tweaks](https://github.com/OneUI-Mods/OneUIHomeTweaks) | Adjustments to home labels, recent apps, live wallpaper integration, volume panels, and Quick Panel |
| [Galaxy Glass Tools](https://github.com/OneUI-Mods/GalaxyGlassTools) | Glass effects for One UI Home, notifications, Quick Panel, system apps, and Samsung Capture |
| [Simeji Clean](https://github.com/OneUI-Mods/simeji-clean) | Hide specific Simeji advertising and recommendation panels |

## Camera and capture

| App | What it does |
| --- | --- |
| [Galaxy Camera Tools](https://github.com/OneUI-Mods/GalaxyCameraTools) | Features and startup optimizations for Samsung Camera, Camera Assistant, and Expert RAW |
| [Galaxy Capture Tools](https://github.com/OneUI-Mods/GalaxyCaptureTools) | Extensions to screen recording and screenshots |
| [Galaxy Shutter Mute Manager](https://github.com/OneUI-Mods/galaxy-shutter-mute-manager) | Manage shutter-sound settings |
| [Galaxy Shutter Mute](https://github.com/OneUI-Mods/galaxy-shutter-mute) | Adjust the camera shutter sound |

## Connectivity, audio, and sharing

| App | What it does |
| --- | --- |
| [HomePod Bridge](https://github.com/OneUI-Mods/HomePodBridge) | Stream audio from Android 15–17 devices (Galaxy and AOSP-based) to HomePod / HomePod mini over AirPlay 2 with low to ultra-low latency |
| [Galaxy Codec Tools](https://github.com/OneUI-Mods/GalaxyCodecTools) | Expand Bluetooth audio on Snapdragon Galaxy: aptX HD, aptX Adaptive / Lossless (QHS), LHDC v5 (Android 17 fix & bitrate selector), Opus, SBC XQ (EDR 3M Dual Channel up to 618/648 kbps), Snapdragon ADSP offload, A2DP Sink (SBC / AAC / Opus), LE Audio / Auracast / HFP 32 kHz SWB, and VoIP high-quality audio controls |
| [Galaxy Downmixer](https://github.com/OneUI-Mods/GalaxyDownmixer) | Downmix Apple Music Dolby Atmos (7.1.4ch / 12ch PCM) to stereo |
| [OneDrive Gallery Bridge](https://github.com/OneUI-Mods/OneDriveGalleryBridge) | Stream OneDrive photo and video albums directly inside Samsung Gallery |
| [Secure Folder Bridge](https://github.com/OneUI-Mods/secure-folder-bridge) | Read and write Secure Folder files through normal and work-profile file managers |
| [SIM Pilot](https://github.com/OneUI-Mods/sim-pilot) | Assist mobile-data switching between two SIMs |

## Device tools, performance, and diagnostics

| App | What it does |
| --- | --- |
| [Galaxy Settings Tools](https://github.com/OneUI-Mods/GalaxySettingsTools) | Samsung Settings performance improvements, per-app audio playback controls, faster theme/navigation switching, and 0.01-step animation scales |
| [Galaxy Charge Monitor](https://github.com/OneUI-Mods/GalaxyChargeMonitor) | Read-only monitoring of charging state, thermal limits, and charging settings |
| [Galaxy Game Monitor](https://github.com/OneUI-Mods/GalaxyGameMonitor) | Peak-clock CPU/GPU load and memory telemetry in Game Booster, plus GOS GPU clock cap and GMU target FPS controls |
| [Galaxy Memory Diet](https://github.com/OneUI-Mods/galaxy-memory-diet) | KernelSU module and manager app for zero-feature-loss ZRAM, VM, THP, and tracing tuning |
| [Galaxy Game Diet](https://github.com/OneUI-Mods/galaxy-game-diet) | KernelSU module and manager app for automatic zero-touch in-game CPU, VM/I/O, and RAM optimization |
| [Galaxy DIAG](https://github.com/OneUI-Mods/galaxy-diag) | Prepare modem measurement and diagnostic connectivity |
| [Galaxy Service Panel](https://github.com/OneUI-Mods/galaxy-service-panel) | Organize Samsung Service Mode information |
| [Galaxy Update Guard](https://github.com/OneUI-Mods/galaxy-update-guard) | Disable and restore Galaxy OS updates |
| [Galaxy Reload](https://github.com/OneUI-Mods/galaxy-reload) | Reload SystemUI |
| [SleepStore](https://github.com/OneUI-Mods/SleepStore) | Help stores show updates for deep-sleeping apps |

## Battery use, compatibility, and runtime

| App | What it does |
| --- | --- |
| [Accessibility Keeper](https://github.com/OneUI-Mods/accessibility-keeper) | Keep accessibility permission after a force stop |
| [App Battery Tools](https://github.com/OneUI-Mods/app-battery-tools) | Reduce unnecessary battery use in supported apps |
| [DexPilot](https://github.com/OneUI-Mods/DexPilot) | Manage install-time DEX optimization, compilation status, and CPU core limits |
| [Vector Broadcast Guard](https://github.com/OneUI-Mods/VectorBroadcastGuard) | Retire disconnected Vector broadcast receivers and sync module APKs for incremental installs |

## Related project: Android Mods Tools

General-purpose Android tools not limited to Galaxy / One UI are published under [Android Mods Tools](https://github.com/Android-Mods-Tools) and can be managed together through [Android Mods Manager](https://github.com/Android-Mods-Tools/AndroidModsManager).

> **Migration notice:** **Package Installer Compatibility** (`package-installer-compat`) has moved from OneUI-Mods to [Android Mods Tools](https://github.com/Android-Mods-Tools/package-installer-compat). It remains listed in OneUI Mods Manager's catalog during the transition, but new installs and updates should follow Android Mods Tools / Android Mods Manager.

| App | What it does |
| --- | --- |
| [Dark App Tools](https://github.com/Android-Mods-Tools/DarkAppTools) | Dark appearance for Sesame, povo, and UgreenConnect |
| [Tail ADB](https://github.com/Android-Mods-Tools/tail-adb) | ADB connections over Tailscale |
| [Package Installer Compatibility](https://github.com/Android-Mods-Tools/package-installer-compat) | Compatibility controls for older target SDKs, downgrades, and signature changes in the stock installer (moved from OneUI-Mods) |
| [Legacy Game Tools](https://github.com/Android-Mods-Tools/legacy-game-tools) | Improve startup compatibility for supported old game trials |
| [Rain Compatibility Tools](https://github.com/Android-Mods-Tools/rain-compatibility-tools) | Diagnose Rain startup failures and retry missing activity resources |
| [Profile Tools](https://github.com/Android-Mods-Tools/ProfileTools) | Android profile creation controls for Dhizuku devices |
| [Speaker Sound Tools](https://github.com/Android-Mods-Tools/SpeakerSoundTools) | Speaker-only Dolby controls for arrows phones |

## Distribution and requirements

- **GitHub Releases:** each app publishes its release notes, `release-metadata.json`, and signed release APKs.
- **OneUI Mods Manager:** fetches the [public catalog](https://github.com/OneUI-Mods/OneUIModsManager/blob/main/catalog/apps.json) (30 apps) and checks each repository's releases directly.
- **Dedicated F-Droid repository:** see [setup instructions and available apps](https://oneui-mods.github.io/fdroid/). This distribution source is separate from inclusion in official F-Droid.

Supported Android versions vary by app. Most apps support Android 15 (API 35) or later, while some modules require Android 16 or Android 17 (API 37) or later. Apps such as Galaxy Codec Tools, Galaxy Shutter Mute, SIM Pilot, Simeji Clean, and Galaxy Downmixer also support earlier Android versions. Check each app's README for per-version feature coverage, supported devices, and setup requirements such as root, Vector, KernelSU, or Shizuku.

## Issues and development

Report bugs and feature suggestions in the relevant repository's Issues. Include the app version, device model, Android / One UI version, and reproduction steps when available.

Source and licenses are published in each repository. For build instructions, implementation details, and validation, see each app's developer documentation.

Developed and maintained by ryuya0124. This is an unofficial project, unaffiliated with Samsung.
