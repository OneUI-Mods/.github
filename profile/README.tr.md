# OneUI Mods

[日本語](https://github.com/OneUI-Mods/.github/blob/main/profile/README.md) · [English](https://github.com/OneUI-Mods/.github/blob/main/profile/README.en.md) · [한국어](https://github.com/OneUI-Mods/.github/blob/main/profile/README.ko.md) · [简体中文](https://github.com/OneUI-Mods/.github/blob/main/profile/README.zh-CN.md) · [繁體中文](https://github.com/OneUI-Mods/.github/blob/main/profile/README.zh-TW.md) · [Русский](https://github.com/OneUI-Mods/.github/blob/main/profile/README.ru.md) · [Português (Brasil)](https://github.com/OneUI-Mods/.github/blob/main/profile/README.pt-BR.md) · [Bahasa Indonesia](https://github.com/OneUI-Mods/.github/blob/main/profile/README.id.md) · Türkçe · [Español](https://github.com/OneUI-Mods/.github/blob/main/profile/README.es.md)

Samsung Galaxy / One UI odaklı resmi olmayan özelleştirme uygulamaları ve modülleri: ana ekran, durum çubuğu, cam efektleri, kamera, ekran yakalama, ses ve bağlantı, performans ayarı ve tanılama (bazı modüller Galaxy dışı Android cihazlarda da çalışır).

[Uygulamaları yönet](https://github.com/OneUI-Mods/OneUIModsManager/releases/latest) · [F-Droid üzerinden edin](https://oneui-mods.github.io/fdroid/) · [Tüm depolar](https://github.com/orgs/OneUI-Mods/repositories)

[Geliştirici hızlı güncellemeleri ve kapsam](../development/hot-reload/README.en.md)

## Başlarken

[OneUI Mods Manager](https://github.com/OneUI-Mods/OneUIModsManager), genel katalogdaki tüm 30 uygulamayı, kurulum durumlarını ve her deponun GitHub Releases sürümlerini gösterir. Kararlı/önizleme kanallarını, sürüm notlarını, `release-metadata.json` otomatik doğrulamasını (imza sertifikası, SHA-256, `versionCode`) ve tekli/toplu güncellemeleri destekler; yöneticinin kendisi root veya Vector gerektirmez.

Arayüzlü tüm uygulamalar **10 dili** destekler (English, 日本語, 한국어, 简体中文, 繁體中文, Русский, Português (Brasil), Bahasa Indonesia, Türkçe ve Español; Secure Folder Bridge ayrıca Deutsch ve Français ile **12 dil** sunar). Dil, Android 13+ uygulama bazlı dil ayarlarından veya uygulama içi seçicilerden değiştirilebilir.

Tekil kurulum için ilgili uygulamanın README dosyasını inceleyip Releases sayfasından imzalı release APK'yı indirin.

## Ana ekran ve görünüm

| Uygulama | Ne yapar |
| --- | --- |
| [Galaxy Adaptive Bar](https://github.com/OneUI-Mods/galaxy-adaptive-statusbar) | Arka plana uyumlu durum çubuğu renkleri ve animasyonları |
| [One UI Home Tweaks](https://github.com/OneUI-Mods/OneUIHomeTweaks) | Ana ekran etiketleri, Son Kullanılanlar, canlı duvar kağıdı, ses paneli ve Hızlı Panel ayarları |
| [Galaxy Glass Tools](https://github.com/OneUI-Mods/GalaxyGlassTools) | One UI Home, bildirimler, Hızlı Panel, sistem uygulamaları ve Samsung Capture için cam efektleri |
| [Simeji Clean](https://github.com/OneUI-Mods/simeji-clean) | Simeji içindeki belirli reklam ve öneri panellerini gizler |

## Kamera ve yakalama

| Uygulama | Ne yapar |
| --- | --- |
| [Galaxy Camera Tools](https://github.com/OneUI-Mods/GalaxyCameraTools) | Samsung Camera, Camera Assistant ve Expert RAW için özellik ve başlatma optimizasyonları |
| [Galaxy Capture Tools](https://github.com/OneUI-Mods/GalaxyCaptureTools) | Ekran kaydı ve ekran görüntüsü genişletmeleri |
| [Galaxy Shutter Mute Manager](https://github.com/OneUI-Mods/galaxy-shutter-mute-manager) | Deklanşör sesi ayarlarını yönetir |
| [Galaxy Shutter Mute](https://github.com/OneUI-Mods/galaxy-shutter-mute) | Kamera deklanşör sesini ayarlar |

## Bağlantı, ses ve paylaşım

| Uygulama | Ne yapar |
| --- | --- |
| [HomePod Bridge](https://github.com/OneUI-Mods/HomePodBridge) | Android 15–17 cihazlardan (Galaxy ve AOSP) HomePod / HomePod mini'ye AirPlay 2 üzerinden düşük/ultra düşük gecikmeli ses aktarımı |
| [Galaxy Codec Tools](https://github.com/OneUI-Mods/GalaxyCodecTools) | Snapdragon Galaxy'de Bluetooth ses genişletme: aptX HD, aptX Adaptive / Lossless (QHS), LHDC v5 (Android 17 düzeltmesi ve bit hızı seçici), Opus, SBC XQ (EDR 3M Dual Channel 618/648 kbps'e kadar), Snapdragon ADSP offload, A2DP Sink (SBC / AAC / Opus), LE Audio / Auracast / HFP 32 kHz SWB ve VoIP yüksek ses kalitesi |
| [Galaxy Downmixer](https://github.com/OneUI-Mods/GalaxyDownmixer) | Apple Music Dolby Atmos (7.1.4ch / 12ch PCM) içeriğini stereoya dönüştürür |
| [OneDrive Gallery Bridge](https://github.com/OneUI-Mods/OneDriveGalleryBridge) | OneDrive fotoğraf ve video albümlerini doğrudan Samsung Galeri içinde akışla gösterir |
| [Secure Folder Bridge](https://github.com/OneUI-Mods/secure-folder-bridge) | Güvenli Klasör dosyalarını normal ve iş profili dosya yöneticilerinden okur/yazar |
| [SIM Pilot](https://github.com/OneUI-Mods/sim-pilot) | Çift SIM arasında mobil veri geçişini kolaylaştırır |

## Cihaz, performans ve tanılama

| Uygulama | Ne yapar |
| --- | --- |
| [Galaxy Settings Tools](https://github.com/OneUI-Mods/GalaxySettingsTools) | Samsung Ayarlar hızlandırma, uygulama bazlı ses kontrolü, hızlı tema/gezinme geçişi ve 0,01 adımlı animasyon ölçekleri |
| [Galaxy Charge Monitor](https://github.com/OneUI-Mods/GalaxyChargeMonitor) | Şarj durumu, termal sınırlar ve şarj ayarlarının salt okunur izlenmesi |
| [Galaxy Game Monitor](https://github.com/OneUI-Mods/GalaxyGameMonitor) | Game Booster'da CPU/GPU yükü ve bellek göstergesi, ayrıca GOS GPU saat sınırı ve GMU hedef FPS |
| [Galaxy Memory Diet](https://github.com/OneUI-Mods/galaxy-memory-diet) | Özellik kaybı olmadan ZRAM, VM, THP ve izleme ayarı yapan KernelSU modülü ve yöneticisi |
| [Galaxy Game Diet](https://github.com/OneUI-Mods/galaxy-game-diet) | Yalnızca oyun sırasında otomatik CPU, VM/I/O ve RAM optimizasyonu uygulayan KernelSU modülü ve yöneticisi |
| [Galaxy DIAG](https://github.com/OneUI-Mods/galaxy-diag) | Modem ölçüm ve tanılama bağlantısını hazırlar |
| [Galaxy Service Panel](https://github.com/OneUI-Mods/galaxy-service-panel) | Samsung Service Mode görünümünü düzenler |
| [Galaxy Update Guard](https://github.com/OneUI-Mods/galaxy-update-guard) | Galaxy OS güncellemelerini durdurur ve geri yükler |
| [Galaxy Reload](https://github.com/OneUI-Mods/galaxy-reload) | SystemUI'yi yeniden yükler |
| [SleepStore](https://github.com/OneUI-Mods/SleepStore) | Derin uykudaki uygulamaların mağaza güncellemelerini göstermeye yardımcı olur |

## Pil, uyumluluk ve çalışma zamanı

| Uygulama | Ne yapar |
| --- | --- |
| [Accessibility Keeper](https://github.com/OneUI-Mods/accessibility-keeper) | Zorla durdurmadan sonra erişilebilirlik iznini korur |
| [App Battery Tools](https://github.com/OneUI-Mods/app-battery-tools) | Desteklenen uygulamalarda gereksiz pil tüketimini azaltır |
| [DexPilot](https://github.com/OneUI-Mods/DexPilot) | Kurulum anında DEX optimizasyonu, derleme durumu ve CPU çekirdek sınırlarını yönetir |
| [Vector Broadcast Guard](https://github.com/OneUI-Mods/VectorBroadcastGuard) | Bağlantısı kopan Vector yayın alıcılarını temizler ve artımlı kurulumlarda modül APK'larını eşitler |

## Kardeş proje: Android Mods Tools

Galaxy / One UI ile sınırlı olmayan genel Android araçları [Android Mods Tools](https://github.com/Android-Mods-Tools) altında yayımlanır ve [Android Mods Manager](https://github.com/Android-Mods-Tools/AndroidModsManager) ile yönetilebilir.

> **Taşıma duyurusu:** **Package Installer Compatibility** (`package-installer-compat`) OneUI-Mods'tan [Android Mods Tools](https://github.com/Android-Mods-Tools/package-installer-compat) altına taşınmıştır. Geçiş sürecinde OneUI Mods Manager kataloğunda yer almaya devam etse de yeni kurulumlar ve güncellemeler için Android Mods Tools / Android Mods Manager kullanın.

| Uygulama | Ne yapar |
| --- | --- |
| [Dark App Tools](https://github.com/Android-Mods-Tools/DarkAppTools) | Sesame, povo ve UgreenConnect için koyu görünüm |
| [Tail ADB](https://github.com/Android-Mods-Tools/tail-adb) | Tailscale üzerinden ADB bağlantısı |
| [Package Installer Compatibility](https://github.com/Android-Mods-Tools/package-installer-compat) | Yerel yükleyicide eski target SDK, sürüm düşürme ve imza değişikliği uyumluluk denetimi (OneUI-Mods'tan taşındı) |
| [Legacy Game Tools](https://github.com/Android-Mods-Tools/legacy-game-tools) | Desteklenen eski deneme oyunlarının başlatma uyumluluğunu iyileştirir |
| [Rain Compatibility Tools](https://github.com/Android-Mods-Tools/rain-compatibility-tools) | Rain başlatma hatalarını tanılar ve eksik kaynakları onarır |
| [Profile Tools](https://github.com/Android-Mods-Tools/ProfileTools) | Dhizuku cihazları için Android profil oluşturma denetimleri |
| [Speaker Sound Tools](https://github.com/Android-Mods-Tools/SpeakerSoundTools) | arrows telefonlar için yalnızca hoparlöre özel Dolby kontrolü |

## Dağıtım ve gereksinimler

- **GitHub Releases:** sürüm notları, `release-metadata.json` ve imzalı release APK'lar.
- **OneUI Mods Manager:** [genel kataloğu](https://github.com/OneUI-Mods/OneUIModsManager/blob/main/catalog/apps.json) (30 uygulama) çeker ve sürümleri doğrudan denetler.
- **Özel F-Droid deposu:** [kurulum ve uygulama listesi](https://oneui-mods.github.io/fdroid/) (resmi F-Droid'den ayrıdır).

Desteklenen Android sürümleri uygulamaya göre değişir: çoğu Android 15 (API 35)+ isterken bazıları Android 16 veya Android 17 (API 37)+ gerektirir; Galaxy Codec Tools, Galaxy Shutter Mute, SIM Pilot, Simeji Clean ve Galaxy Downmixer daha eski sürümleri de destekler.

## Hata bildirimi ve geliştirme

Hata ve önerilerinizi ilgili deponun Issues bölümüne uygulama sürümü, cihaz modeli, Android / One UI sürümü ve yeniden üretme adımlarıyla birlikte iletin.

Geliştiren ve sürdüren: ryuya0124. Samsung ile bağlantısı olmayan resmi olmayan bir projedir.
