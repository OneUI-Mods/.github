# OneUI Mods

[日本語](https://github.com/OneUI-Mods/.github/blob/main/profile/README.md) · [English](https://github.com/OneUI-Mods/.github/blob/main/profile/README.en.md) · [한국어](https://github.com/OneUI-Mods/.github/blob/main/profile/README.ko.md) · [简体中文](https://github.com/OneUI-Mods/.github/blob/main/profile/README.zh-CN.md) · [繁體中文](https://github.com/OneUI-Mods/.github/blob/main/profile/README.zh-TW.md) · Русский · [Português (Brasil)](https://github.com/OneUI-Mods/.github/blob/main/profile/README.pt-BR.md) · [Bahasa Indonesia](https://github.com/OneUI-Mods/.github/blob/main/profile/README.id.md) · [Türkçe](https://github.com/OneUI-Mods/.github/blob/main/profile/README.tr.md) · [Español](https://github.com/OneUI-Mods/.github/blob/main/profile/README.es.md)

Неофициальные приложения и модули кастомизации для Samsung Galaxy / One UI: главный экран, строка состояния, эффект стекла, камера и захват экрана, аудио и подключения, настройка производительности и диагностика (часть модулей работает и на Android-устройствах других производителей).

[Управлять приложениями](https://github.com/OneUI-Mods/OneUIModsManager/releases/latest) · [Репозиторий F-Droid](https://oneui-mods.github.io/fdroid/) · [Все репозитории](https://github.com/orgs/OneUI-Mods/repositories)

[Горячие обновления для разработчиков и охват](../development/hot-reload/README.en.md)

## Начало работы

[OneUI Mods Manager](https://github.com/OneUI-Mods/OneUIModsManager) отображает все 30 приложений публичного каталога, статус их установки и релизы GitHub каждого репозитория. Поддерживаются стабильные и предварительные каналы, журналы изменений, автоматическая проверка `release-metadata.json` (сертификат подписи, SHA-256, `versionCode`), одиночное и пакетное обновление; самому менеджеру root и Vector не нужны.

Все приложения с графическим интерфейсом переведены на **10 языков** (English, 日本語, 한국어, 简体中文, 繁體中文, Русский, Português (Brasil), Bahasa Indonesia, Türkçe, Español; Secure Folder Bridge дополнительно поддерживает Deutsch и Français — всего **12 языков**). Язык можно настроить отдельно для каждого приложения через системные настройки Android 13+ или встроенный выбор языка.

При отдельной установке проверьте требования и инструкцию в README нужного приложения, а затем скачайте подписанный release APK из раздела Releases.

## Главный экран и оформление

| Приложение | Описание |
| --- | --- |
| [Galaxy Adaptive Bar](https://github.com/OneUI-Mods/galaxy-adaptive-statusbar) | Адаптивная расцветка и анимации строки состояния под фон |
| [One UI Home Tweaks](https://github.com/OneUI-Mods/OneUIHomeTweaks) | Цвета подписей на главном экране, «Недавние», интеграция с живыми обоями, панель громкости и панель быстрых настроек |
| [Galaxy Glass Tools](https://github.com/OneUI-Mods/GalaxyGlassTools) | Эффект стекла для One UI Home, уведомлений, панели быстрых настроек, системных приложений и Samsung Capture |
| [Simeji Clean](https://github.com/OneUI-Mods/simeji-clean) | Скрытие отдельных рекламных и рекомендательных панелей в Simeji |

## Камера и захват экрана

| Приложение | Описание |
| --- | --- |
| [Galaxy Camera Tools](https://github.com/OneUI-Mods/GalaxyCameraTools) | Расширение функций и ускорение запуска Samsung Camera, Camera Assistant и Expert RAW |
| [Galaxy Capture Tools](https://github.com/OneUI-Mods/GalaxyCaptureTools) | Расширенные возможности записи экрана и скриншотов |
| [Galaxy Shutter Mute Manager](https://github.com/OneUI-Mods/galaxy-shutter-mute-manager) | Управление настройками звука затвора |
| [Galaxy Shutter Mute](https://github.com/OneUI-Mods/galaxy-shutter-mute) | Настройка звука затвора камеры |

## Подключения, аудио и обмен

| Приложение | Описание |
| --- | --- |
| [HomePod Bridge](https://github.com/OneUI-Mods/HomePodBridge) | Передача медиазвука с Android 15–17 (Galaxy и AOSP) на HomePod / HomePod mini по AirPlay 2 с низкой и сверхнизкой задержкой |
| [Galaxy Codec Tools](https://github.com/OneUI-Mods/GalaxyCodecTools) | Расширение Bluetooth-аудио на Galaxy с Snapdragon: aptX HD, aptX Adaptive / Lossless (QHS), LHDC v5 (исправление для Android 17 и выбор битрейта), Opus, SBC XQ (EDR 3M Dual Channel до 618/648 кбит/с), аппаратная разгрузка ADSP, приём A2DP Sink (SBC / AAC / Opus), LE Audio / Auracast / HFP 32 кГц SWB и сохранение высокого качества звука в VoIP |
| [Galaxy Downmixer](https://github.com/OneUI-Mods/GalaxyDownmixer) | Даунмикс Apple Music Dolby Atmos (7.1.4ch / 12ch PCM) в стерео |
| [OneDrive Gallery Bridge](https://github.com/OneUI-Mods/OneDriveGalleryBridge) | Потоковый просмотр фото- и видеоальбомов OneDrive прямо в Галерее Samsung |
| [Secure Folder Bridge](https://github.com/OneUI-Mods/secure-folder-bridge) | Чтение и запись файлов Защищённой папки из обычного и рабочего файловых менеджеров |
| [SIM Pilot](https://github.com/OneUI-Mods/sim-pilot) | Помощь в переключении мобильных данных между двумя SIM-картами |

## Устройство, производительность и диагностика

| Приложение | Описание |
| --- | --- |
| [Galaxy Settings Tools](https://github.com/OneUI-Mods/GalaxySettingsTools) | Ускорение «Настроек» Samsung, управление звуком по приложениям, быстрая смена темы/навигации и масштаб анимаций с шагом 0,01 |
| [Galaxy Charge Monitor](https://github.com/OneUI-Mods/GalaxyChargeMonitor) | Мониторинг состояния зарядки, температурных лимитов и настроек зарядки в режиме только чтения |
| [Galaxy Game Monitor](https://github.com/OneUI-Mods/GalaxyGameMonitor) | Загрузка CPU/GPU и память в Game Booster, а также лимит частоты GPU в GOS и целевой FPS в GMU |
| [Galaxy Memory Diet](https://github.com/OneUI-Mods/galaxy-memory-diet) | Модуль KernelSU и приложение для настройки ZRAM, VM, THP и трассировки без урезания функций |
| [Galaxy Game Diet](https://github.com/OneUI-Mods/galaxy-game-diet) | Модуль KernelSU и приложение для автоматической оптимизации CPU, VM/I/O и ОЗУ только во время игр |
| [Galaxy DIAG](https://github.com/OneUI-Mods/galaxy-diag) | Подготовка диагностического подключения модема |
| [Galaxy Service Panel](https://github.com/OneUI-Mods/galaxy-service-panel) | Упорядочивание экрана Samsung Service Mode |
| [Galaxy Update Guard](https://github.com/OneUI-Mods/galaxy-update-guard) | Остановка и восстановление обновлений ОС Galaxy |
| [Galaxy Reload](https://github.com/OneUI-Mods/galaxy-reload) | Перезагрузка SystemUI |
| [SleepStore](https://github.com/OneUI-Mods/SleepStore) | Помогает магазинам показывать обновления для приложений в глубоком сне |

## Энергосбережение, совместимость и среда выполнения

| Приложение | Описание |
| --- | --- |
| [Accessibility Keeper](https://github.com/OneUI-Mods/accessibility-keeper) | Сохраняет разрешение специальных возможностей после принудительной остановки |
| [App Battery Tools](https://github.com/OneUI-Mods/app-battery-tools) | Снижает лишний расход батареи в поддерживаемых приложениях |
| [DexPilot](https://github.com/OneUI-Mods/DexPilot) | Управление DEX-оптимизацией при установке, состоянием компиляции и лимитом ядер CPU |
| [Vector Broadcast Guard](https://github.com/OneUI-Mods/VectorBroadcastGuard) | Очистка отключённых широковещательных приёмников Vector и синхронизация APK модулей при инкрементальной установке |

## Родственный проект: Android Mods Tools

Универсальные инструменты Android, не ограниченные Galaxy / One UI, публикуются в [Android Mods Tools](https://github.com/Android-Mods-Tools) и управляются через [Android Mods Manager](https://github.com/Android-Mods-Tools/AndroidModsManager).

> **Уведомление о переносе:** **Package Installer Compatibility** (`package-installer-compat`) перенесён из OneUI-Mods в [Android Mods Tools](https://github.com/Android-Mods-Tools/package-installer-compat). На переходный период приложение остаётся в каталоге OneUI Mods Manager, но для новых установок и обновлений используйте Android Mods Tools / Android Mods Manager.

| Приложение | Описание |
| --- | --- |
| [Dark App Tools](https://github.com/Android-Mods-Tools/DarkAppTools) | Тёмная тема для Sesame, povo и UgreenConnect |
| [Tail ADB](https://github.com/Android-Mods-Tools/tail-adb) | Подключение ADB через Tailscale |
| [Package Installer Compatibility](https://github.com/Android-Mods-Tools/package-installer-compat) | Управление совместимостью старых target SDK, понижения версий и смены подписей в системном установщике (перенесён из OneUI-Mods) |
| [Legacy Game Tools](https://github.com/Android-Mods-Tools/legacy-game-tools) | Улучшение совместимости запуска старых пробных версий игр |
| [Rain Compatibility Tools](https://github.com/Android-Mods-Tools/rain-compatibility-tools) | Диагностика сбоев запуска Rain и восстановление отсутствующих ресурсов |
| [Profile Tools](https://github.com/Android-Mods-Tools/ProfileTools) | Управление созданием профилей Android на устройствах с Dhizuku |
| [Speaker Sound Tools](https://github.com/Android-Mods-Tools/SpeakerSoundTools) | Управление Dolby только для динамиков на смартфонах arrows |

## Распространение и требования

- **GitHub Releases**: журналы изменений, `release-metadata.json` и подписанные release APK для каждого приложения.
- **OneUI Mods Manager**: загружает [публичный каталог](https://github.com/OneUI-Mods/OneUIModsManager/blob/main/catalog/apps.json) (30 приложений) и проверяет релизы напрямую.
- **Отдельный репозиторий F-Droid**: [инструкция по добавлению и список приложений](https://oneui-mods.github.io/fdroid/) (независимо от официального F-Droid).

Поддерживаемые версии Android зависят от приложения: большинство требуют Android 15 (API 35)+, отдельные модули — Android 16 или Android 17 (API 37)+, а Galaxy Codec Tools, Galaxy Shutter Mute, SIM Pilot, Simeji Clean и Galaxy Downmixer работают и на более старых версиях.

## Сообщения об ошибках и разработка

Ошибки и предложения направляйте в Issues соответствующего репозитория, указав версию приложения, модель устройства, версию Android / One UI и шаги воспроизведения.

Разработка и поддержка: ryuya0124. Неофициальный проект, не связанный с Samsung.
