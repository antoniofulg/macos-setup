# QuotaBar

> **Categoria:** monitoramento de assinaturas de IA (barra de menu) · **Instalação:** build local via Swift (`github.com/antoniofulg/quotabar`) · **Precisa do humano:** adicionar nos Itens de Início (opcional)

## Por que usamos

Permite acompanhar em zero cliques, direto na barra de menu do macOS (ou num painel compacto flutuante), os limites restantes, contagem regressiva de reset, banco de reset semanal e uso dos últimos 7 dias de todas as contas de IA configuradas no T3 Code (**Claude 1**, **Claude 2**, **Codex/OpenAI** e **Antigravity**) sem precisar abrir a tela de Usage dentro do T3 Code.

## Pontos positivos

- App nativo em Swift 6 + SwiftUI + AppKit (~0% CPU em repouso, ~0,2% RAM).
- Barra de menu com logos oficiais dos provedores e percentual restante em tempo real (com alerta amarelo configurável em `5%`, `10%`, `15%` ou `20%` restante e vermelho quando esgotado).
- **Window Pace Tick:** traço vertical em cada barra indicando o percentual decorrido da janela (`5h` / `7d`) para saber na hora se o consumo está dentro ou acima do ritmo.
- **Banco de reset semanal:** mostra créditos de reset manual reportados pela conta (ex.: `resetCredits` do Codex).
- **Conformidade com ToS:** não faz chamadas diretas às APIs dos provedores nem lê cookies/Keychain/OAuth; lê somente o cache local do servidor do T3 Code via `t3 usage limits` e `t3 usage tokens` (fallback `agy usage --json` desligado por padrão).
- **Multilíngue automático:** segue o idioma do macOS (`English`, `Português`, `Español`).

## Alternativas para reavaliar

| Alternativa | Quando faria sentido trocar |
|---|---|
| Tela Usage nativa do [T3 Code](t3-code.md) | Se no futuro o T3 Code adicionar item nativo configurável na barra de menu do macOS |
| CodexBar (`steipete/CodexBar`) | Se quiser métricas extras sem depender do T3 Code rodando localmente (reavaliar antes as regras de OAuth/ToS de cada provider) |

## Instalação (como está no Mac de referência)

Pré-requisitos: Xcode Command Line Tools (`swift`) e [T3 Code](t3-code.md) instalado.

```sh
git clone https://github.com/antoniofulg/quotabar.git ~/Developer/projects/quotabar
cd ~/Developer/projects/quotabar
swift test
./scripts/bundle-app.sh
rm -rf /Applications/QuotaBar.app
cp -R dist/QuotaBar.app /Applications/QuotaBar.app
codesign --verify --deep --strict /Applications/QuotaBar.app
mkdir -p "$HOME/.local/bin"
printf '#!/bin/sh\nexec open /Applications/QuotaBar.app "$@"\n' > "$HOME/.local/bin/quotabar"
chmod +x "$HOME/.local/bin/quotabar"
open /Applications/QuotaBar.app
```

> Agentes podem seguir diretamente o [`AGENTS.md`](https://github.com/antoniofulg/quotabar/blob/main/AGENTS.md) do repositório (inclui o registro do projeto + botão **Open QuotaBar** no T3 Code).

Para atualizar no futuro:

```sh
cd ~/Developer/projects/quotabar
git pull
./scripts/bundle-app.sh
pkill -x QuotaBar || true
rm -rf /Applications/QuotaBar.app
cp -R dist/QuotaBar.app /Applications/QuotaBar.app
codesign --verify --deep --strict /Applications/QuotaBar.app
mkdir -p "$HOME/.local/bin"
printf '#!/bin/sh\nexec open /Applications/QuotaBar.app "$@"\n' > "$HOME/.local/bin/quotabar"
chmod +x "$HOME/.local/bin/quotabar"
open /Applications/QuotaBar.app
```

> Agentes podem seguir diretamente o [`AGENTS.md`](https://github.com/antoniofulg/quotabar/blob/main/AGENTS.md) do repositório (inclui o registro do projeto + botão **Open QuotaBar** no T3 Code).

## Configuração

Todas as preferências ficam salvas via `UserDefaults` (`dev.quotabar.app`) e são ajustáveis pelo menu no rodapé do app:

- **Idioma:** `Automático (Sistema)` (padrão — segue `English`, `Português` ou `Español` do macOS).
- **Barra de menu:** `Ícones + %` (padrão), `Barras` ou `Texto`.
- **Exibição:** `Restante` (padrão) ou `Usado`.
- **Alerta amarelo:** `≤ 20%` restante (padrão; configurável em `5%`, `10%`, `15%`, `20%`).
- **Atualização:** `30s` (padrão; configurável em `30s`, `1m`, `2m`, `5m`).
- **Fallback Antigravity CLI:** desligado por padrão (opt-in).

## Verificação

```sh
ls -d /Applications/QuotaBar.app
codesign --verify --deep --strict /Applications/QuotaBar.app
pgrep -fl QuotaBar
t3 usage limits | head -c 200
```

## Passos manuais

1. Garantir que o [T3 Code](t3-code.md) esteja aberto e com as contas conectadas.
2. (Opcional) Adicionar `QuotaBar` para abrir com o macOS em **Ajustes do Sistema → Geral → Itens de Início e Extensões**:
   ```sh
   open "x-apple.systempreferences:com.apple.LoginItems-Settings.extension"
   ```

## Histórico

- 2026-12-30: criado em Swift 6 + SwiftUI (`github.com/antoniofulg/quotabar`) e adicionado ao setup para acompanhar limites, banco de reset e atividade semanal das contas Claude, Codex e Antigravity na barra de menu.
