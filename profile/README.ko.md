# OneUI Mods

[日本語](https://github.com/OneUI-Mods/.github/blob/main/profile/README.md) · [English](https://github.com/OneUI-Mods/.github/blob/main/profile/README.en.md) · 한국어 · [简体中文](https://github.com/OneUI-Mods/.github/blob/main/profile/README.zh-CN.md) · [繁體中文](https://github.com/OneUI-Mods/.github/blob/main/profile/README.zh-TW.md) · [Русский](https://github.com/OneUI-Mods/.github/blob/main/profile/README.ru.md) · [Português (Brasil)](https://github.com/OneUI-Mods/.github/blob/main/profile/README.pt-BR.md) · [Bahasa Indonesia](https://github.com/OneUI-Mods/.github/blob/main/profile/README.id.md) · [Türkçe](https://github.com/OneUI-Mods/.github/blob/main/profile/README.tr.md) · [Español](https://github.com/OneUI-Mods/.github/blob/main/profile/README.es.md)

Samsung Galaxy / One UI를 중심으로 한 비공식 커스터마이징 앱 및 모듈 모음입니다. 홈 화면, 상태 표시줄, 글래스 효과, 카메라, 화면 녹화, 오디오·연결, 성능 최적화, 진단 등 목적에 맞게 필요한 앱을 선택할 수 있습니다(일부 모듈은 Galaxy 외 Android 기기도 지원).

[앱 통합 관리](https://github.com/OneUI-Mods/OneUIModsManager/releases/latest) · [F-Droid로 받기](https://oneui-mods.github.io/fdroid/) · [전체 저장소](https://github.com/orgs/OneUI-Mods/repositories)

[개발용 핫 업데이트 및 지원 현황](../development/hot-reload/README.en.md)

## 시작하기

[OneUI Mods Manager](https://github.com/OneUI-Mods/OneUIModsManager)에서 공개 카탈로그에 등록된 총 30개 앱 목록, 설치 상태, 각 저장소의 GitHub Releases를 한눈에 확인할 수 있습니다. 안정판/프리뷰 전환, 변경 내역 확인, `release-metadata.json` 자동 검증(서명 인증서·SHA-256·`versionCode`), 개별 및 일괄 APK 업데이트를 지원하며 관리자 앱 자체는 root나 Vector가 필요하지 않습니다.

모든 UI 앱은 **10개 언어**(English, 日本語, 한국어, 简体中文, 繁體中文, Русский, Português (Brasil), Bahasa Indonesia, Türkçe, Español; Secure Folder Bridge는 Deutsch·Français 포함 **12개 언어**)를 지원하며, Android 13 이상 앱별 언어 설정이나 앱 내 언어 선택기로 변경할 수 있습니다.

개별 설치 시 각 앱 README에서 지원 환경과 설치 방법을 확인한 뒤 Releases에서 서명된 release APK를 다운로드하세요.

## 홈 · 화면 표시

| 앱 | 주요 기능 |
| --- | --- |
| [Galaxy Adaptive Bar](https://github.com/OneUI-Mods/galaxy-adaptive-statusbar) | 배경에 맞춘 상태 표시줄 색상 및 애니메이션 |
| [One UI Home Tweaks](https://github.com/OneUI-Mods/OneUIHomeTweaks) | 홈 글자색, 최근 실행 앱, 라이브 배경화면 연동, 볼륨 패널, 빠른 설정창 조정 |
| [Galaxy Glass Tools](https://github.com/OneUI-Mods/GalaxyGlassTools) | One UI 홈, 알림, 빠른 설정창, 시스템 앱, 삼성 캡처 UI의 글래스 효과 |
| [Simeji Clean](https://github.com/OneUI-Mods/simeji-clean) | Simeji의 특정 광고 및 추천 패널 숨기기 |

## 카메라 · 캡처

| 앱 | 주요 기능 |
| --- | --- |
| [Galaxy Camera Tools](https://github.com/OneUI-Mods/GalaxyCameraTools) | Samsung Camera, Camera Assistant, Expert RAW 기능 확장 및 실행 최적화 |
| [Galaxy Capture Tools](https://github.com/OneUI-Mods/GalaxyCaptureTools) | 화면 녹화 및 스크린샷 기능 확장 |
| [Galaxy Shutter Mute Manager](https://github.com/OneUI-Mods/galaxy-shutter-mute-manager) | 셔터음 설정 관리 |
| [Galaxy Shutter Mute](https://github.com/OneUI-Mods/galaxy-shutter-mute) | 카메라 셔터음 조정 |

## 연결 · 오디오 · 공유

| 앱 | 주요 기능 |
| --- | --- |
| [HomePod Bridge](https://github.com/OneUI-Mods/HomePodBridge) | Android 15~17 기기(Galaxy·AOSP)에서 HomePod / HomePod mini로 AirPlay 2 저지연~초저지연 오디오 전송 |
| [Galaxy Codec Tools](https://github.com/OneUI-Mods/GalaxyCodecTools) | Snapdragon 탑재 Galaxy에서 aptX HD, aptX Adaptive / Lossless(QHS), LHDC v5(Android 17 수정 및 비트레이트 선택), Opus, SBC XQ(EDR 3M 듀얼 채널 최대 618/648 kbps), ADSP 오프로드, A2DP 수신(SBC/AAC/Opus), LE Audio / Auracast / HFP 32 kHz SWB 및 VoIP 고음질 유지 확장 |
| [Galaxy Downmixer](https://github.com/OneUI-Mods/GalaxyDownmixer) | Apple Music Dolby Atmos(7.1.4ch / 12ch PCM)를 스테레오로 다운믹스 |
| [OneDrive Gallery Bridge](https://github.com/OneUI-Mods/OneDriveGalleryBridge) | Samsung 갤러리에서 OneDrive 사진·동영상 앨범 스트리밍 표시 |
| [Secure Folder Bridge](https://github.com/OneUI-Mods/secure-folder-bridge) | 일반·직장 파일 관리자에서 보안 폴더 직접 읽기/쓰기 |
| [SIM Pilot](https://github.com/OneUI-Mods/sim-pilot) | 듀얼 SIM 모바일 데이터 회선 전환 지원 |

## 기기 · 성능 · 진단

| 앱 | 주요 기능 |
| --- | --- |
| [Galaxy Settings Tools](https://github.com/OneUI-Mods/GalaxySettingsTools) | 설정 앱 고속화, 앱별 오디오 재생 관리, 테마·내비게이션 전환 경량화, 애니메이션 배율 0.01 단위 조정 |
| [Galaxy Charge Monitor](https://github.com/OneUI-Mods/GalaxyChargeMonitor) | 충전 상태·온도 제한·충전 설정 읽기 전용 모니터링 |
| [Galaxy Game Monitor](https://github.com/OneUI-Mods/GalaxyGameMonitor) | 게임 부스터 CPU/GPU 부하·메모리 표시 및 GOS GPU 클럭 상한·GMU 목표 FPS 설정 |
| [Galaxy Memory Diet](https://github.com/OneUI-Mods/galaxy-memory-diet) | 기능 축소 없이 ZRAM 압축·VM·THP·상시 트레이스를 관리하는 KernelSU 모듈 및 관리 앱 |
| [Galaxy Game Diet](https://github.com/OneUI-Mods/galaxy-game-diet) | 게임 실행 중에만 CPU 열 예산 집중·스터터 방지 VM/I/O·안전 메모리 확보를 자동 적용하는 KernelSU 모듈 및 관리 앱 |
| [Galaxy DIAG](https://github.com/OneUI-Mods/galaxy-diag) | 모뎀 측정·진단 연결 준비 |
| [Galaxy Service Panel](https://github.com/OneUI-Mods/galaxy-service-panel) | Samsung Service Mode 정보 정리 |
| [Galaxy Update Guard](https://github.com/OneUI-Mods/galaxy-update-guard) | Galaxy OS 업데이트 중지 및 복원 |
| [Galaxy Reload](https://github.com/OneUI-Mods/galaxy-reload) | SystemUI 재시작 |
| [SleepStore](https://github.com/OneUI-Mods/SleepStore) | 초절전 상태 앱의 스토어 업데이트 표시 지원 |

## 절전 · 호환성 · 런타임

| 앱 | 주요 기능 |
| --- | --- |
| [Accessibility Keeper](https://github.com/OneUI-Mods/accessibility-keeper) | 강제 종료 후에도 접근성 권한 유지 |
| [App Battery Tools](https://github.com/OneUI-Mods/app-battery-tools) | 지원 앱의 불필요한 배터리 소모 억제 |
| [DexPilot](https://github.com/OneUI-Mods/DexPilot) | 앱 설치 시 DEX 최적화, 컴파일 상태, CPU 코어 상한 관리 |
| [Vector Broadcast Guard](https://github.com/OneUI-Mods/VectorBroadcastGuard) | 끊어진 Vector 브로드캐스트 수신 등록 정리 및 증분 설치 시 APK 동기화 |

## 자매 프로젝트: Android Mods Tools

Galaxy / One UI에 국한되지 않는 범용 Android 도구는 [Android Mods Tools](https://github.com/Android-Mods-Tools)에서 공개하며 [Android Mods Manager](https://github.com/Android-Mods-Tools/AndroidModsManager)로 관리할 수 있습니다.

> **이전 안내**: **Package Installer Compatibility**(`package-installer-compat`)는 OneUI-Mods에서 [Android Mods Tools](https://github.com/Android-Mods-Tools/package-installer-compat)로 이전되었습니다. 전환 기간 동안 OneUI Mods Manager 카탈로그에도 유지되지만 신규 설치와 최신 업데이트는 Android Mods Tools / Android Mods Manager를 이용하세요.

| 앱 | 주요 기능 |
| --- | --- |
| [Dark App Tools](https://github.com/Android-Mods-Tools/DarkAppTools) | Sesame, povo, UgreenConnect 다크 표시 |
| [Tail ADB](https://github.com/Android-Mods-Tools/tail-adb) | Tailscale 경유 ADB 연결 |
| [Package Installer Compatibility](https://github.com/Android-Mods-Tools/package-installer-compat) | 순정 설치 프로그램의 구버전 target SDK·다운그레이드 등 호환성 제어(OneUI-Mods에서 이전) |
| [Legacy Game Tools](https://github.com/Android-Mods-Tools/legacy-game-tools) | 구형 체험판 게임 실행 호환성 개선 |
| [Rain Compatibility Tools](https://github.com/Android-Mods-Tools/rain-compatibility-tools) | Rain 실행 실패 진단 및 리소스 보수 |
| [Profile Tools](https://github.com/Android-Mods-Tools/ProfileTools) | Dhizuku 환경의 Android 프로필 생성 제어 |
| [Speaker Sound Tools](https://github.com/Android-Mods-Tools/SpeakerSoundTools) | arrows 기기용 스피커 전용 Dolby 제어 |

## 배포 및 지원 환경

- **GitHub Releases**: 각 앱의 변경 내역, `release-metadata.json`, 서명된 release APK를 제공합니다.
- **OneUI Mods Manager**: [공개 카탈로그](https://github.com/OneUI-Mods/OneUIModsManager/blob/main/catalog/apps.json)(30개 앱)를 가져와 각 저장소 릴리스를 직접 확인합니다.
- **전용 F-Droid 저장소**: [추가 방법 및 현황](https://oneui-mods.github.io/fdroid/)을 확인하세요(공식 F-Droid와 별도).

지원 Android 버전은 앱마다 다릅니다. 대부분 Android 15(API 35) 이상을 지원하며 일부 모듈은 Android 16 또는 Android 17(API 37) 이상이 필요합니다. Galaxy Codec Tools, Galaxy Shutter Mute, SIM Pilot, Simeji Clean, Galaxy Downmixer 등은 이전 버전도 지원합니다.

## 버그 제보 및 개발

버그 제보와 기능 제안은 해당 저장소의 Issues에 앱 버전, 기기명, Android/One UI 버전, 재현 절차와 함께 등록해 주세요.

개발·관리: ryuya0124. Samsung과 무관한 비공식 프로젝트입니다.
