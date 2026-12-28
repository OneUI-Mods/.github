# OneUI Mods

[日本語](https://github.com/OneUI-Mods/.github/blob/main/profile/README.md) · [English](https://github.com/OneUI-Mods/.github/blob/main/profile/README.en.md) · [한국어](https://github.com/OneUI-Mods/.github/blob/main/profile/README.ko.md) · [简体中文](https://github.com/OneUI-Mods/.github/blob/main/profile/README.zh-CN.md) · [繁體中文](https://github.com/OneUI-Mods/.github/blob/main/profile/README.zh-TW.md) · [Русский](https://github.com/OneUI-Mods/.github/blob/main/profile/README.ru.md) · [Português (Brasil)](https://github.com/OneUI-Mods/.github/blob/main/profile/README.pt-BR.md) · [Bahasa Indonesia](https://github.com/OneUI-Mods/.github/blob/main/profile/README.id.md) · [Türkçe](https://github.com/OneUI-Mods/.github/blob/main/profile/README.tr.md) · Español

Aplicaciones y módulos no oficiales de personalización centrados en Samsung Galaxy / One UI: pantalla de inicio, barra de estado, efectos de cristal, cámara, captura, audio y conectividad, ajuste de rendimiento y diagnóstico (varios módulos también funcionan en dispositivos Android que no son Galaxy).

[Gestionar las aplicaciones](https://github.com/OneUI-Mods/OneUIModsManager/releases/latest) · [Obtener mediante F-Droid](https://oneui-mods.github.io/fdroid/) · [Todos los repositorios](https://github.com/orgs/OneUI-Mods/repositories)

[Actualizaciones en caliente para desarrolladores y cobertura](../development/hot-reload/README.en.md)

## Primeros pasos

[OneUI Mods Manager](https://github.com/OneUI-Mods/OneUIModsManager) muestra las 30 aplicaciones del catálogo público, su estado de instalación y los lanzamientos de GitHub Releases de cada repositorio. Incluye canales estable/preliminar, notas de versión, verificación automática de `release-metadata.json` (certificado de firma, SHA-256, `versionCode`) y actualizaciones individuales o por lotes; el propio gestor no requiere root ni Vector.

Todas las aplicaciones con interfaz admiten **10 idiomas** (English, 日本語, 한국어, 简体中文, 繁體中文, Русский, Português (Brasil), Bahasa Indonesia, Türkçe y Español; Secure Folder Bridge incluye además Deutsch y Français para un total de **12 idiomas**), configurables desde el idioma por aplicación en Android 13+ o el selector interno cuando está disponible.

Para instalar una app por separado, revisa su README y descarga el release APK firmado desde Releases.

## Pantalla de inicio y apariencia

| Aplicación | Qué hace |
| --- | --- |
| [Galaxy Adaptive Bar](https://github.com/OneUI-Mods/galaxy-adaptive-statusbar) | Colores y animaciones de la barra de estado adaptados al fondo |
| [One UI Home Tweaks](https://github.com/OneUI-Mods/OneUIHomeTweaks) | Ajustes de etiquetas de inicio, Recientes, fondos animados, panel de volumen y Panel rápido |
| [Galaxy Glass Tools](https://github.com/OneUI-Mods/GalaxyGlassTools) | Efectos de cristal para One UI Home, notificaciones, Panel rápido, apps del sistema y Samsung Capture |
| [Simeji Clean](https://github.com/OneUI-Mods/simeji-clean) | Oculta paneles específicos de anuncios y recomendaciones de Simeji |

## Cámara y captura

| Aplicación | Qué hace |
| --- | --- |
| [Galaxy Camera Tools](https://github.com/OneUI-Mods/GalaxyCameraTools) | Funciones y optimizaciones de inicio para Samsung Camera, Camera Assistant y Expert RAW |
| [Galaxy Capture Tools](https://github.com/OneUI-Mods/GalaxyCaptureTools) | Extensiones para grabación de pantalla y capturas |
| [Galaxy Shutter Mute Manager](https://github.com/OneUI-Mods/galaxy-shutter-mute-manager) | Gestiona los ajustes del sonido del obturador |
| [Galaxy Shutter Mute](https://github.com/OneUI-Mods/galaxy-shutter-mute) | Ajusta el sonido del obturador de la cámara |

## Conectividad, audio y uso compartido

| Aplicación | Qué hace |
| --- | --- |
| [HomePod Bridge](https://github.com/OneUI-Mods/HomePodBridge) | Transmite audio desde dispositivos Android 15–17 (Galaxy y AOSP) a HomePod / HomePod mini mediante AirPlay 2 con latencia baja a ultrabaja |
| [Galaxy Codec Tools](https://github.com/OneUI-Mods/GalaxyCodecTools) | Amplía el audio Bluetooth en Galaxy con Snapdragon: aptX HD, aptX Adaptive / Lossless (QHS), LHDC v5 (corrección para Android 17 y selector de tasa de bits), Opus, SBC XQ (EDR 3M Dual Channel hasta 618/648 kbps), descarga ADSP, recepción A2DP Sink (SBC / AAC / Opus), LE Audio / Auracast / HFP 32 kHz SWB y audio de alta calidad en VoIP |
| [Galaxy Downmixer](https://github.com/OneUI-Mods/GalaxyDownmixer) | Mezcla Dolby Atmos de Apple Music (7.1.4ch / 12ch PCM) a estéreo |
| [OneDrive Gallery Bridge](https://github.com/OneUI-Mods/OneDriveGalleryBridge) | Reproduce en streaming álbumes de fotos y vídeos de OneDrive directamente en Galería de Samsung |
| [Secure Folder Bridge](https://github.com/OneUI-Mods/secure-folder-bridge) | Lee y escribe archivos de Carpeta segura desde gestores de archivos normales y de trabajo |
| [SIM Pilot](https://github.com/OneUI-Mods/sim-pilot) | Facilita el cambio de datos móviles entre dos SIM |

## Dispositivo, rendimiento y diagnóstico

| Aplicación | Qué hace |
| --- | --- |
| [Galaxy Settings Tools](https://github.com/OneUI-Mods/GalaxySettingsTools) | Aceleración de Ajustes de Samsung, audio por app, cambio rápido de tema/navegación y escalas de animación en pasos de 0,01 |
| [Galaxy Charge Monitor](https://github.com/OneUI-Mods/GalaxyChargeMonitor) | Supervisión de solo lectura del estado de carga, límites térmicos y ajustes de carga |
| [Galaxy Game Monitor](https://github.com/OneUI-Mods/GalaxyGameMonitor) | Carga de CPU/GPU y memoria en Game Booster, más límite de reloj GPU de GOS y FPS objetivo de GMU |
| [Galaxy Memory Diet](https://github.com/OneUI-Mods/galaxy-memory-diet) | Módulo KernelSU y app para ajustar ZRAM, VM, THP y rastreo sin perder funciones |
| [Galaxy Game Diet](https://github.com/OneUI-Mods/galaxy-game-diet) | Módulo KernelSU y app para optimización automática de CPU, VM/I/O y RAM solo durante juegos |
| [Galaxy DIAG](https://github.com/OneUI-Mods/galaxy-diag) | Prepara la conectividad de medición y diagnóstico del módem |
| [Galaxy Service Panel](https://github.com/OneUI-Mods/galaxy-service-panel) | Organiza la información de Samsung Service Mode |
| [Galaxy Update Guard](https://github.com/OneUI-Mods/galaxy-update-guard) | Detiene y restaura las actualizaciones del sistema Galaxy |
| [Galaxy Reload](https://github.com/OneUI-Mods/galaxy-reload) | Recarga SystemUI |
| [SleepStore](https://github.com/OneUI-Mods/SleepStore) | Ayuda a las tiendas a mostrar actualizaciones de apps en suspensión profunda |

## Batería, compatibilidad y entorno de ejecución

| Aplicación | Qué hace |
| --- | --- |
| [Accessibility Keeper](https://github.com/OneUI-Mods/accessibility-keeper) | Mantiene el permiso de accesibilidad tras forzar la detención |
| [App Battery Tools](https://github.com/OneUI-Mods/app-battery-tools) | Reduce el consumo innecesario de batería en apps compatibles |
| [DexPilot](https://github.com/OneUI-Mods/DexPilot) | Gestiona la optimización DEX al instalar, el estado de compilación y el límite de núcleos de CPU |
| [Vector Broadcast Guard](https://github.com/OneUI-Mods/VectorBroadcastGuard) | Retira receptores de difusión desconectados de Vector y sincroniza los APK de módulos en instalaciones incrementales |

## Proyecto hermano: Android Mods Tools

Las herramientas generales de Android no limitadas a Galaxy / One UI se publican en [Android Mods Tools](https://github.com/Android-Mods-Tools) y se gestionan con [Android Mods Manager](https://github.com/Android-Mods-Tools/AndroidModsManager).

> **Aviso de migración:** **Package Installer Compatibility** (`package-installer-compat`) se trasladó de OneUI-Mods a [Android Mods Tools](https://github.com/Android-Mods-Tools/package-installer-compat). Permanece en el catálogo de OneUI Mods Manager durante la transición, pero las nuevas instalaciones y actualizaciones deben seguir Android Mods Tools / Android Mods Manager.

| Aplicación | Qué hace |
| --- | --- |
| [Dark App Tools](https://github.com/Android-Mods-Tools/DarkAppTools) | Aspecto oscuro para Sesame, povo y UgreenConnect |
| [Tail ADB](https://github.com/Android-Mods-Tools/tail-adb) | Conexiones ADB mediante Tailscale |
| [Package Installer Compatibility](https://github.com/Android-Mods-Tools/package-installer-compat) | Controles de compatibilidad para target SDK antiguo, degradaciones y cambios de firma en el instalador nativo (trasladado desde OneUI-Mods) |
| [Legacy Game Tools](https://github.com/Android-Mods-Tools/legacy-game-tools) | Mejora la compatibilidad de inicio de demos de juegos antiguos compatibles |
| [Rain Compatibility Tools](https://github.com/Android-Mods-Tools/rain-compatibility-tools) | Diagnostica fallos de inicio de Rain y reintenta recursos faltantes |
| [Profile Tools](https://github.com/Android-Mods-Tools/ProfileTools) | Controles de creación de perfiles de Android para dispositivos Dhizuku |
| [Speaker Sound Tools](https://github.com/Android-Mods-Tools/SpeakerSoundTools) | Control Dolby exclusivo para altavoces en teléfonos arrows |

## Distribución y requisitos

- **GitHub Releases:** notas de lanzamiento, `release-metadata.json` y release APK firmados de cada app.
- **OneUI Mods Manager:** obtiene el [catálogo público](https://github.com/OneUI-Mods/OneUIModsManager/blob/main/catalog/apps.json) (30 apps) y comprueba los lanzamientos directamente.
- **Repositorio F-Droid dedicado:** consulta [instrucciones y aplicaciones disponibles](https://oneui-mods.github.io/fdroid/) (independiente del F-Droid oficial).

Las versiones de Android compatibles varían según la app: la mayoría requieren Android 15 (API 35)+, algunos módulos requieren Android 16 o Android 17 (API 37)+, mientras que Galaxy Codec Tools, Galaxy Shutter Mute, SIM Pilot, Simeji Clean y Galaxy Downmixer también admiten versiones anteriores.

## Incidencias y desarrollo

Reporta errores y sugerencias en Issues del repositorio correspondiente indicando versión de la app, modelo de dispositivo, versión de Android / One UI y pasos para reproducirlo.

Desarrollado y mantenido por ryuya0124. Proyecto no oficial sin afiliación con Samsung.
