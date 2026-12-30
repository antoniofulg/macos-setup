# Vitals

> **Categoria:** monitoramento de sistema (barra de menu) · **Instalação:** zip do GitHub (`github.com/antoniofulg/vitals`) · **Precisa do humano:** abrir app não notarizado (`xattr`) e opcionalmente ativar Launch at Login

## Por que usamos

Monitor nativo e ultraleve na barra de menu do macOS 26+ (Liquid Glass) para acompanhar **CPU**, **Memória (RAM)**, **Storage (APFS + I/O)** e **Processos** em tempo real — sem depender de Electron/webview nem rodar subprocessos (`ps`/`top`/`df`/`vm_stat`) em loop.

## Pontos positivos

- App 100% nativo em Swift 6 + SwiftUI (Liquid Glass) + APIs diretas do kernel (`Mach`, `sysctl`, `IOKit`, `libproc`), com ~0,1% CPU em repouso e ~2 ms por coleta completa.
- Barra de menu com **anéis circulares de progresso** coloridos dinamicamente de verde a vermelho (`Rings`, `Rings + %`, `Compact` ou `Icon`) com ícones embutidos (`cpu`, `memorychip`, `internaldrive`) e zero jitter horizontal.
- Popover Liquid Glass ajustado automaticamente ao conteúdo, com **Overview** (sparkline dual-area User/System, barras por núcleo, memória detalhada estilo Monitor de Atividade + Pressão/Swap, Storage APFS com purgeable e Read/Write MB/s, Top 5 processos), aba **Processes** (busca em todos os processos + ordenação por CPU/Memória) e **Settings**.
- Intervalos configuráveis (`1s`, `2s`, `5s`, `10s`, `30s`, `60s`, `100s`), **Pause/Resume**, **Adaptive Background Rate** (suspende varredura de processos com popover fechado), alternância **System / Dark / Light** e **Launch at Login** (`SMAppService.mainApp`).
- Arquitetura desacoplada via protocolo `SystemMetricsProvider` pronta para benchmarks futuros com coletor Rust via FFI.

## Alternativas para reavaliar

| Alternativa | Quando faria sentido trocar |
|---|---|
| Stats (`exelban/stats`) | Se precisar de sensores extras de hardware (temperaturas, ventoinhas, rede detalhada, GPU) prontos sem desenvolver |
| iStat Menus | Mais completo e maduro, porém pago e código fechado |
| Monitor de Atividade (nativo do macOS) | Se não precisar de leitura rápida permanente na barra de menu |

## Instalação (como está no Mac de referência)

Pré-requisitos: **macOS 26.0+** (Apple Silicon / `arm64`) e `gh` autenticado (ou baixar manualmente de https://github.com/antoniofulg/vitals/releases/latest). Não exige Xcode completo.

```sh
TMP="$(mktemp -d)"
gh release download --repo antoniofulg/vitals --pattern 'Vitals-*-arm64.zip' --dir "$TMP"
ditto -x -k "$TMP"/Vitals-*-arm64.zip "$TMP/extract"
pkill -x Vitals || true
rm -rf /Applications/Vitals.app
cp -R "$TMP/extract/Vitals.app" /Applications/Vitals.app
xattr -dr com.apple.quarantine /Applications/Vitals.app 2>/dev/null || true
codesign --verify --deep --strict /Applications/Vitals.app
rm -rf "$TMP"
open /Applications/Vitals.app
```

Versão de referência: `0.1.1`.

### Alternativa: build a partir do código-fonte (exige Xcode completo)

```sh
git clone https://github.com/antoniofulg/vitals.git ~/Developer/projects/vitals
cd ~/Developer/projects/vitals
./scripts/build-app.sh
pkill -x Vitals || true
rm -rf /Applications/Vitals.app
cp -R dist/Vitals.app /Applications/Vitals.app
open /Applications/Vitals.app
```

## Configuração

Todas as preferências ficam salvas via `UserDefaults` (`com.vitals.menubar`) e são ajustáveis direto pelo ícone de engrenagem no popover:

- **Sampling Interval:** `2s` (padrão; opções `1s`, `2s`, `5s`, `10s`, `30s`, `60s`, `100s`).
- **Adaptive Background Rate:** ligado por padrão (relaxa o polling e pausa a varredura de processos quando o popover está fechado).
- **Menu Bar Display:** `Rings` (padrão), `Rings + %`, `Compact` ou `Icon`, com **Color-Coded Usage** (verde → vermelho) ligado por padrão e toggles individuais para CPU %, Memory % e Storage Free.
- **Appearance:** `System`, `Dark` ou `Light`.
- **Launch at Login:** via `SMAppService.mainApp`.

## Verificação

```sh
ls -d /Applications/Vitals.app
codesign --verify --deep --strict /Applications/Vitals.app
/Applications/Vitals.app/Contents/MacOS/Vitals --dump-metrics
pgrep -fl Vitals
```

## Passos manuais

- Como o app usa assinatura ad-hoc (não notarizado pela Apple), rodar o `xattr -dr com.apple.quarantine /Applications/Vitals.app` acima (ou clicar em "Abrir Mesmo Assim" em Ajustes do Sistema → Privacidade e Segurança).
- (Opcional) Ativar **Launch at Login** dentro das configurações do Vitals ou aprovar em **Ajustes do Sistema → Geral → Itens de Início e Extensões**:
  ```sh
  open "x-apple.systempreferences:com.apple.LoginItems-Settings.extension"
  ```

## Histórico

- 2026-12-30: criado em Swift 6 + SwiftUI Liquid Glass (`github.com/antoniofulg/vitals`, release `v0.1.1`) e adicionado ao setup com instalação via release pré-compilada `arm64` (funciona inclusive em Macs só com Command Line Tools).
