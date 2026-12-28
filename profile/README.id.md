# OneUI Mods

[日本語](https://github.com/OneUI-Mods/.github/blob/main/profile/README.md) · [English](https://github.com/OneUI-Mods/.github/blob/main/profile/README.en.md) · [한국어](https://github.com/OneUI-Mods/.github/blob/main/profile/README.ko.md) · [简体中文](https://github.com/OneUI-Mods/.github/blob/main/profile/README.zh-CN.md) · [繁體中文](https://github.com/OneUI-Mods/.github/blob/main/profile/README.zh-TW.md) · [Русский](https://github.com/OneUI-Mods/.github/blob/main/profile/README.ru.md) · [Português (Brasil)](https://github.com/OneUI-Mods/.github/blob/main/profile/README.pt-BR.md) · Bahasa Indonesia · [Türkçe](https://github.com/OneUI-Mods/.github/blob/main/profile/README.tr.md) · [Español](https://github.com/OneUI-Mods/.github/blob/main/profile/README.es.md)

Aplikasi dan modul kustomisasi tidak resmi yang berfokus pada Samsung Galaxy / One UI: layar beranda, bilah status, efek kaca, kamera, perekaman layar, audio dan konektivitas, penyetelan performa, serta diagnostik (beberapa modul juga mendukung perangkat Android non-Galaxy).

[Kelola semua aplikasi](https://github.com/OneUI-Mods/OneUIModsManager/releases/latest) · [Dapatkan lewat F-Droid](https://oneui-mods.github.io/fdroid/) · [Semua repositori](https://github.com/orgs/OneUI-Mods/repositories)

[Pembaruan cepat pengembang dan cakupan](../development/hot-reload/README.en.md)

## Memulai

[OneUI Mods Manager](https://github.com/OneUI-Mods/OneUIModsManager) menampilkan seluruh 30 aplikasi dalam katalog publik, status pemasangan, dan GitHub Releases tiap repositori. Mendukung kanal stabil/pratinjau, catatan rilis, verifikasi otomatis `release-metadata.json` (sertifikat penandatanganan, SHA-256, `versionCode`), serta pembaruan satuan maupun massal tanpa membutuhkan root atau Vector pada aplikasinya sendiri.

Semua aplikasi berantarmuka mendukung **10 bahasa** (English, 日本語, 한국어, 简体中文, 繁體中文, Русский, Português (Brasil), Bahasa Indonesia, Türkçe, dan Español; Secure Folder Bridge mendukung **12 bahasa** termasuk Deutsch dan Français), dapat diatur lewat setelan bahasa per aplikasi Android 13+ atau pemilih bahasa di dalam aplikasi.

Untuk pemasangan terpisah, periksa README masing-masing aplikasi dan unduh release APK bertanda tangan dari Releases.

## Layar beranda dan tampilan

| Aplikasi | Fungsi |
| --- | --- |
| [Galaxy Adaptive Bar](https://github.com/OneUI-Mods/galaxy-adaptive-statusbar) | Warna dan animasi bilah status yang menyesuaikan latar belakang |
| [One UI Home Tweaks](https://github.com/OneUI-Mods/OneUIHomeTweaks) | Penyesuaian label beranda, Aplikasi Terbaru, wallpaper hidup, panel volume, dan Panel Cepat |
| [Galaxy Glass Tools](https://github.com/OneUI-Mods/GalaxyGlassTools) | Efek kaca untuk One UI Home, notifikasi, Panel Cepat, aplikasi sistem, dan Samsung Capture |
| [Simeji Clean](https://github.com/OneUI-Mods/simeji-clean) | Menyembunyikan panel iklan dan rekomendasi tertentu di Simeji |

## Kamera dan tangkapan layar

| Aplikasi | Fungsi |
| --- | --- |
| [Galaxy Camera Tools](https://github.com/OneUI-Mods/GalaxyCameraTools) | Fitur tambahan dan optimasi peluncuran Samsung Camera, Camera Assistant, dan Expert RAW |
| [Galaxy Capture Tools](https://github.com/OneUI-Mods/GalaxyCaptureTools) | Ekstensi perekaman layar dan tangkapan layar |
| [Galaxy Shutter Mute Manager](https://github.com/OneUI-Mods/galaxy-shutter-mute-manager) | Mengelola pengaturan suara rana |
| [Galaxy Shutter Mute](https://github.com/OneUI-Mods/galaxy-shutter-mute) | Mengatur suara rana kamera |

## Konektivitas, audio, dan berbagi

| Aplikasi | Fungsi |
| --- | --- |
| [HomePod Bridge](https://github.com/OneUI-Mods/HomePodBridge) | Mengirim audio dari Android 15–17 (Galaxy dan AOSP) ke HomePod / HomePod mini lewat AirPlay 2 dengan latensi rendah hingga sangat rendah |
| [Galaxy Codec Tools](https://github.com/OneUI-Mods/GalaxyCodecTools) | Memperluas audio Bluetooth pada Galaxy Snapdragon: aptX HD, aptX Adaptive / Lossless (QHS), LHDC v5 (perbaikan Android 17 & pemilih bitrate), Opus, SBC XQ (EDR 3M Dual Channel hingga 618/648 kbps), offload ADSP, penerima A2DP Sink (SBC / AAC / Opus), LE Audio / Auracast / HFP 32 kHz SWB, dan kontrol audio VoIP berkualitas tinggi |
| [Galaxy Downmixer](https://github.com/OneUI-Mods/GalaxyDownmixer) | Downmix Apple Music Dolby Atmos (7.1.4ch / 12ch PCM) ke stereo |
| [OneDrive Gallery Bridge](https://github.com/OneUI-Mods/OneDriveGalleryBridge) | Streaming album foto dan video OneDrive langsung di Galeri Samsung |
| [Secure Folder Bridge](https://github.com/OneUI-Mods/secure-folder-bridge) | Membaca dan menulis berkas Secure Folder melalui pengelola berkas profil utama dan kerja |
| [SIM Pilot](https://github.com/OneUI-Mods/sim-pilot) | Membantu perpindahan data seluler antar dua SIM |

## Perangkat, performa, dan diagnostik

| Aplikasi | Fungsi |
| --- | --- |
| [Galaxy Settings Tools](https://github.com/OneUI-Mods/GalaxySettingsTools) | Percepatan Setelan Samsung, kontrol audio per aplikasi, pergantian tema/navigasi lebih ringan, dan skala animasi 0,01 |
| [Galaxy Charge Monitor](https://github.com/OneUI-Mods/GalaxyChargeMonitor) | Pemantauan baca-saja untuk status pengisian, batas suhu, dan pengaturan pengisian |
| [Galaxy Game Monitor](https://github.com/OneUI-Mods/GalaxyGameMonitor) | Beban CPU/GPU dan memori di Game Booster, serta batas clock GPU GOS dan target FPS GMU |
| [Galaxy Memory Diet](https://github.com/OneUI-Mods/galaxy-memory-diet) | Modul KernelSU dan aplikasi pengelola untuk penyetelan ZRAM, VM, THP, dan pelacakan tanpa mengurangi fitur |
| [Galaxy Game Diet](https://github.com/OneUI-Mods/galaxy-game-diet) | Modul KernelSU dan aplikasi pengelola untuk optimasi otomatis CPU, VM/I/O, dan RAM khusus saat bermain game |
| [Galaxy DIAG](https://github.com/OneUI-Mods/galaxy-diag) | Menyiapkan koneksi pengukuran dan diagnostik modem |
| [Galaxy Service Panel](https://github.com/OneUI-Mods/galaxy-service-panel) | Merapikan tampilan Samsung Service Mode |
| [Galaxy Update Guard](https://github.com/OneUI-Mods/galaxy-update-guard) | Menghentikan dan memulihkan pembaruan OS Galaxy |
| [Galaxy Reload](https://github.com/OneUI-Mods/galaxy-reload) | Memuat ulang SystemUI |
| [SleepStore](https://github.com/OneUI-Mods/SleepStore) | Membantu toko aplikasi menampilkan pembaruan untuk aplikasi tidur dalam |

## Hemat daya, kompatibilitas, dan runtime

| Aplikasi | Fungsi |
| --- | --- |
| [Accessibility Keeper](https://github.com/OneUI-Mods/accessibility-keeper) | Menjaga izin aksesibilitas setelah paksa berhenti |
| [App Battery Tools](https://github.com/OneUI-Mods/app-battery-tools) | Mengurangi konsumsi baterai tak perlu pada aplikasi yang didukung |
| [DexPilot](https://github.com/OneUI-Mods/DexPilot) | Mengelola optimasi DEX saat pemasangan, status kompilasi, dan batas inti CPU |
| [Vector Broadcast Guard](https://github.com/OneUI-Mods/VectorBroadcastGuard) | Membersihkan penerima siaran Vector yang terputus dan menyinkronkan APK modul saat pemasangan inkremental |

## Proyek saudara: Android Mods Tools

Alat Android umum yang tidak terbatas pada Galaxy / One UI diterbitkan di [Android Mods Tools](https://github.com/Android-Mods-Tools) dan dapat dikelola melalui [Android Mods Manager](https://github.com/Android-Mods-Tools/AndroidModsManager).

> **Info migrasi:** **Package Installer Compatibility** (`package-installer-compat`) telah dipindahkan dari OneUI-Mods ke [Android Mods Tools](https://github.com/Android-Mods-Tools/package-installer-compat). Aplikasi ini masih tercantum di katalog OneUI Mods Manager selama masa transisi, tetapi pemasangan baru dan pembaruan terbaru sebaiknya mengikuti Android Mods Tools / Android Mods Manager.

| Aplikasi | Fungsi |
| --- | --- |
| [Dark App Tools](https://github.com/Android-Mods-Tools/DarkAppTools) | Mode gelap untuk Sesame, povo, dan UgreenConnect |
| [Tail ADB](https://github.com/Android-Mods-Tools/tail-adb) | Koneksi ADB melalui Tailscale |
| [Package Installer Compatibility](https://github.com/Android-Mods-Tools/package-installer-compat) | Kontrol kompatibilitas target SDK lama, downgrade, dan perubahan tanda tangan di pemasang bawaan (pindah dari OneUI-Mods) |
| [Legacy Game Tools](https://github.com/Android-Mods-Tools/legacy-game-tools) | Meningkatkan kompatibilitas peluncuran gim uji coba lama yang didukung |
| [Rain Compatibility Tools](https://github.com/Android-Mods-Tools/rain-compatibility-tools) | Mendiagnosis kegagalan peluncuran Rain dan memulihkan sumber daya aktivitas yang hilang |
| [Profile Tools](https://github.com/Android-Mods-Tools/ProfileTools) | Kontrol pembuatan profil Android untuk perangkat Dhizuku |
| [Speaker Sound Tools](https://github.com/Android-Mods-Tools/SpeakerSoundTools) | Kontrol Dolby khusus speaker untuk ponsel arrows |

## Distribusi dan persyaratan

- **GitHub Releases:** catatan rilis, `release-metadata.json`, dan release APK bertanda tangan tiap aplikasi.
- **OneUI Mods Manager:** mengambil [katalog publik](https://github.com/OneUI-Mods/OneUIModsManager/blob/main/catalog/apps.json) (30 aplikasi) dan memeriksa rilis secara langsung.
- **Repositori F-Droid khusus:** lihat [panduan penambahan dan daftar aplikasi](https://oneui-mods.github.io/fdroid/) (terpisah dari F-Droid resmi).

Versi Android yang didukung berbeda per aplikasi: sebagian besar mendukung Android 15 (API 35)+, beberapa modul memerlukan Android 16 atau Android 17 (API 37)+, sedangkan Galaxy Codec Tools, Galaxy Shutter Mute, SIM Pilot, Simeji Clean, dan Galaxy Downmixer juga mendukung versi lebih lama.

## Laporan masalah dan pengembangan

Laporkan bug atau saran di Issues repositori terkait beserta versi aplikasi, model perangkat, versi Android / One UI, dan langkah reproduksi.

Dikembangkan dan dikelola oleh ryuya0124. Proyek tidak resmi dan tidak berafiliasi dengan Samsung.
