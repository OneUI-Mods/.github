# OneUI Mods

[日本語](https://github.com/OneUI-Mods/.github/blob/main/profile/README.md) · [English](https://github.com/OneUI-Mods/.github/blob/main/profile/README.en.md) · [한국어](https://github.com/OneUI-Mods/.github/blob/main/profile/README.ko.md) · [简体中文](https://github.com/OneUI-Mods/.github/blob/main/profile/README.zh-CN.md) · [繁體中文](https://github.com/OneUI-Mods/.github/blob/main/profile/README.zh-TW.md) · [Русский](https://github.com/OneUI-Mods/.github/blob/main/profile/README.ru.md) · Português (Brasil) · [Bahasa Indonesia](https://github.com/OneUI-Mods/.github/blob/main/profile/README.id.md) · [Türkçe](https://github.com/OneUI-Mods/.github/blob/main/profile/README.tr.md) · [Español](https://github.com/OneUI-Mods/.github/blob/main/profile/README.es.md)

Aplicativos e módulos não oficiais de personalização focados em Samsung Galaxy / One UI: tela inicial, barra de status, efeitos de vidro, câmera, captura, áudio e conectividade, ajuste de desempenho e diagnóstico (vários módulos também funcionam em dispositivos Android que não são Galaxy).

[Gerenciar os aplicativos](https://github.com/OneUI-Mods/OneUIModsManager/releases/latest) · [Obter pelo F-Droid](https://oneui-mods.github.io/fdroid/) · [Todos os repositórios](https://github.com/orgs/OneUI-Mods/repositories)

[Atualizações rápidas para desenvolvedores e cobertura](../development/hot-reload/README.en.md)

## Primeiros passos

O [OneUI Mods Manager](https://github.com/OneUI-Mods/OneUIModsManager) lista todos os 30 aplicativos do catálogo público, seu status de instalação e o GitHub Releases de cada repositório, com canais estável/prévia, notas de versão, verificação automática via `release-metadata.json` (certificado, SHA-256, `versionCode`) e atualizações individuais ou em lote. O próprio gerenciador não exige root nem Vector.

Todos os aplicativos com interface suportam **10 idiomas** (English, 日本語, 한국어, 简体中文, 繁體中文, Русский, Português (Brasil), Bahasa Indonesia, Türkçe e Español; o Secure Folder Bridge suporta **12 idiomas**, incluindo Deutsch e Français), configuráveis pelo idioma por aplicativo do Android 13+ ou pelo seletor interno quando disponível.

Para instalar individualmente, consulte o README de cada aplicativo e baixe o release APK assinado em Releases.

## Tela inicial e aparência

| Aplicativo | O que faz |
| --- | --- |
| [Galaxy Adaptive Bar](https://github.com/OneUI-Mods/galaxy-adaptive-statusbar) | Cores e animações da barra de status adaptadas ao fundo |
| [One UI Home Tweaks](https://github.com/OneUI-Mods/OneUIHomeTweaks) | Ajustes de rótulos na tela inicial, Recentes, papéis de parede animados, painel de volume e Painel Rápido |
| [Galaxy Glass Tools](https://github.com/OneUI-Mods/GalaxyGlassTools) | Efeitos de vidro para One UI Home, notificações, Painel Rápido, apps do sistema e Samsung Capture |
| [Simeji Clean](https://github.com/OneUI-Mods/simeji-clean) | Oculta painéis específicos de anúncios e recomendações do Simeji |

## Câmera e captura

| Aplicativo | O que faz |
| --- | --- |
| [Galaxy Camera Tools](https://github.com/OneUI-Mods/GalaxyCameraTools) | Recursos e otimizações de inicialização para Samsung Camera, Camera Assistant e Expert RAW |
| [Galaxy Capture Tools](https://github.com/OneUI-Mods/GalaxyCaptureTools) | Extensões para gravação de tela e capturas de tela |
| [Galaxy Shutter Mute Manager](https://github.com/OneUI-Mods/galaxy-shutter-mute-manager) | Gerencia as configurações de som do obturador |
| [Galaxy Shutter Mute](https://github.com/OneUI-Mods/galaxy-shutter-mute) | Ajusta o som do obturador da câmera |

## Conectividade, áudio e compartilhamento

| Aplicativo | O que faz |
| --- | --- |
| [HomePod Bridge](https://github.com/OneUI-Mods/HomePodBridge) | Transmite áudio de dispositivos Android 15–17 (Galaxy e AOSP) para HomePod / HomePod mini via AirPlay 2 com baixa a ultrabaixa latência |
| [Galaxy Codec Tools](https://github.com/OneUI-Mods/GalaxyCodecTools) | Expande o áudio Bluetooth em Galaxy com Snapdragon: aptX HD, aptX Adaptive / Lossless (QHS), LHDC v5 (correção para Android 17 e seletor de bitrate), Opus, SBC XQ (EDR 3M Dual Channel até 618/648 kbps), offload ADSP, recepção A2DP Sink (SBC / AAC / Opus), LE Audio / Auracast / HFP 32 kHz SWB e alta qualidade em VoIP |
| [Galaxy Downmixer](https://github.com/OneUI-Mods/GalaxyDownmixer) | Converte Dolby Atmos do Apple Music (7.1.4ch / 12ch PCM) para estéreo |
| [OneDrive Gallery Bridge](https://github.com/OneUI-Mods/OneDriveGalleryBridge) | Exibe álbuns de fotos e vídeos do OneDrive por streaming direto na Galeria Samsung |
| [Secure Folder Bridge](https://github.com/OneUI-Mods/secure-folder-bridge) | Lê e grava arquivos da Pasta Segura em gerenciadores de arquivos do perfil principal e de trabalho |
| [SIM Pilot](https://github.com/OneUI-Mods/sim-pilot) | Auxilia a troca de dados móveis entre dois chips SIM |

## Dispositivo, desempenho e diagnóstico

| Aplicativo | O que faz |
| --- | --- |
| [Galaxy Settings Tools](https://github.com/OneUI-Mods/GalaxySettingsTools) | Aceleração das Configurações da Samsung, áudio por app, troca mais rápida de tema/navegação e escalas de animação em passos de 0,01 |
| [Galaxy Charge Monitor](https://github.com/OneUI-Mods/GalaxyChargeMonitor) | Monitoramento somente leitura do estado de carga, limites térmicos e configurações de carregamento |
| [Galaxy Game Monitor](https://github.com/OneUI-Mods/GalaxyGameMonitor) | Carga de CPU/GPU e memória no Game Booster, além de limite de clock da GPU no GOS e FPS alvo no GMU |
| [Galaxy Memory Diet](https://github.com/OneUI-Mods/galaxy-memory-diet) | Módulo KernelSU e app para ajuste de ZRAM, VM, THP e rastreamento sem perda de recursos |
| [Galaxy Game Diet](https://github.com/OneUI-Mods/galaxy-game-diet) | Módulo KernelSU e app para otimização automática de CPU, VM/I/O e RAM apenas durante jogos |
| [Galaxy DIAG](https://github.com/OneUI-Mods/galaxy-diag) | Prepara conectividade de medição e diagnóstico do modem |
| [Galaxy Service Panel](https://github.com/OneUI-Mods/galaxy-service-panel) | Organiza informações do Samsung Service Mode |
| [Galaxy Update Guard](https://github.com/OneUI-Mods/galaxy-update-guard) | Desativa e restaura atualizações do sistema Galaxy |
| [Galaxy Reload](https://github.com/OneUI-Mods/galaxy-reload) | Recarrega o SystemUI |
| [SleepStore](https://github.com/OneUI-Mods/SleepStore) | Ajuda lojas a exibir atualizações de apps em suspensão profunda |

## Bateria, compatibilidade e tempo de execução

| Aplicativo | O que faz |
| --- | --- |
| [Accessibility Keeper](https://github.com/OneUI-Mods/accessibility-keeper) | Mantém a permissão de acessibilidade após forçar parada |
| [App Battery Tools](https://github.com/OneUI-Mods/app-battery-tools) | Reduz consumo desnecessário de bateria em apps suportados |
| [DexPilot](https://github.com/OneUI-Mods/DexPilot) | Gerencia otimização DEX na instalação, status de compilação e limite de núcleos da CPU |
| [Vector Broadcast Guard](https://github.com/OneUI-Mods/VectorBroadcastGuard) | Remove receptores de broadcast desconectados do Vector e sincroniza APKs em instalações incrementais |

## Projeto irmão: Android Mods Tools

Ferramentas genéricas para Android não restritas a Galaxy / One UI ficam em [Android Mods Tools](https://github.com/Android-Mods-Tools) e podem ser gerenciadas pelo [Android Mods Manager](https://github.com/Android-Mods-Tools/AndroidModsManager).

> **Aviso de migração:** o **Package Installer Compatibility** (`package-installer-compat`) foi transferido do OneUI-Mods para o [Android Mods Tools](https://github.com/Android-Mods-Tools/package-installer-compat). Ele permanece no catálogo do OneUI Mods Manager durante a transição, mas novas instalações e atualizações devem acompanhar o Android Mods Tools / Android Mods Manager.

| Aplicativo | O que faz |
| --- | --- |
| [Dark App Tools](https://github.com/Android-Mods-Tools/DarkAppTools) | Aparência escura para Sesame, povo e UgreenConnect |
| [Tail ADB](https://github.com/Android-Mods-Tools/tail-adb) | Conexões ADB via Tailscale |
| [Package Installer Compatibility](https://github.com/Android-Mods-Tools/package-installer-compat) | Controles de compatibilidade para target SDK antigo, downgrades e troca de assinatura no instalador padrão (transferido do OneUI-Mods) |
| [Legacy Game Tools](https://github.com/Android-Mods-Tools/legacy-game-tools) | Melhora a compatibilidade de inicialização de versões de teste de jogos antigos suportados |
| [Rain Compatibility Tools](https://github.com/Android-Mods-Tools/rain-compatibility-tools) | Diagnostica falhas de inicialização do Rain e recupera recursos ausentes |
| [Profile Tools](https://github.com/Android-Mods-Tools/ProfileTools) | Controle de criação de perfis Android para dispositivos Dhizuku |
| [Speaker Sound Tools](https://github.com/Android-Mods-Tools/SpeakerSoundTools) | Controle Dolby exclusivo para alto-falantes em aparelhos arrows |

## Distribuição e requisitos

- **GitHub Releases:** notas de versão, `release-metadata.json` e release APKs assinados de cada app.
- **OneUI Mods Manager:** consulta o [catálogo público](https://github.com/OneUI-Mods/OneUIModsManager/blob/main/catalog/apps.json) (30 apps) e verifica os lançamentos diretamente.
- **Repositório F-Droid dedicado:** consulte [como adicionar e apps disponíveis](https://oneui-mods.github.io/fdroid/) (independente do F-Droid oficial).

As versões suportadas do Android variam por aplicativo: a maioria exige Android 15 (API 35)+, alguns módulos exigem Android 16 ou Android 17 (API 37)+, enquanto Galaxy Codec Tools, Galaxy Shutter Mute, SIM Pilot, Simeji Clean e Galaxy Downmixer também suportam versões anteriores.

## Problemas e desenvolvimento

Relate bugs ou sugestões nas Issues do repositório correspondente, incluindo versão do app, modelo do aparelho, versão do Android / One UI e passos de reprodução.

Desenvolvido e mantido por ryuya0124. Projeto não oficial sem afiliação à Samsung.
