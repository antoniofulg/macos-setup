# macOS Setup

Este repositório descreve o meu Mac de desenvolvimento, para recriar o mesmo ambiente quando eu trocar ou resetar a máquina. Um agente (Claude Code, Codex…) conduz a instalação seguindo os handoffs em [`docs/`](docs/).

Cada ferramenta tem um handoff com:
- **como foi instalada e configurada** no Mac de referência;
- **por que a escolhemos e quais alternativas existem**, para revisar as escolhas daqui a um ou dois anos, quando o cenário mudar.

## Começo rápido (Mac zerado)

```sh
xcode-select --install          # se pedir; depois rode de novo
git clone https://github.com/antoniofulg/macos-setup.git ~/Developer/projects/macos-setup
cd ~/Developer/projects/macos-setup
./bootstrap.sh                  # rode no Terminal.app: pede senha de administrador
```

Depois, abra um agente nesta pasta e peça: **"siga o AGENTS.md e me ajude a terminar o setup"**. O que só tu pode fazer (senhas, permissões, logins) está em [`docs/manual-steps.md`](docs/manual-steps.md).

## O que tem aqui

| Arquivo | Para quê |
|---|---|
| [`AGENTS.md`](AGENTS.md) | Instruções para o agente (o `CLAUDE.md` aponta para ele) |
| [`bootstrap.sh`](bootstrap.sh) | Command Line Tools → Homebrew → Brewfile → shell → mise → Karabiner → ajustes do macOS |
| [`Brewfile`](Brewfile) | Tudo que vem do Homebrew e da App Store |
| [`dotfiles/`](dotfiles/) | `.zshrc`, config do mise, gitignore global |
| [`agents/`](agents/) | Configurações compartilhadas dos agentes (hooks, extensões, skills) + `apply.sh` |
| [`karabiner/`](karabiner/) | Regra do Fn: tocar abre emojis, segurar ativa o Wispr Flow |
| [`macos/defaults.sh`](macos/defaults.sh) | Ajustes do sistema |
| [`bin/`](bin/) | Scripts próprios (`memlog`, `t3-quota`) |
| [`docs/`](docs/) | Um handoff por ferramenta |

## Ferramentas

### Base e terminal
| Ferramenta | Para quê | Como instala |
|---|---|---|
| [Homebrew](docs/homebrew.md) | Gerenciador de pacotes (+ app gráfico) | `bootstrap.sh` |
| [Shell](docs/shell.md) | zsh + Oh My Zsh + Starship + plugins + Nerd Font | Brewfile + `bootstrap.sh` |
| [mise](docs/mise.md) | Versões de Node, Bun, Python e Rust | Brewfile |
| [Git + gh](docs/git-github.md) | Versionamento e GitHub CLI | Brewfile |
| [Orca](docs/orca.md) | Terminal e orquestração de agentes em worktrees | Brewfile |
| [T3 Code](docs/t3-code.md) | Orquestração multi-provider em threads, worktrees e diagnóstico | DMG |
| [QuotaBar](docs/quotabar.md) | Limites, resets e uso semanal das assinaturas de IA na barra de menu | Swift build (`github.com/antoniofulg/quotabar`) |
| [Tailscale](docs/tailscale.md) | Rede WireGuard privada e pareamento multi-Mac no Orca | Brewfile (`sudo`) |

### Agentes de IA
| Ferramenta | Para quê | Como instala |
|---|---|---|
| [Claude Code](docs/claude-code.md) | Agente principal | Instalador nativo |
| [Codex](docs/codex.md) | Segundo agente, para revisão cruzada | Instalador standalone |
| [Antigravity CLI](docs/antigravity.md) | Agente do Google (`agy`) | Instalador |
| [omp](docs/omp.md) | Agente experimental com a IDE embutida | Instalador |
| [ego lite](docs/ego-browser.md) | Navegador compartilhado com agentes | DMG |
| [agentes.chat](docs/agentes-chat.md) | Chat de equipe com agentes | DMG |

### Configuração dos agentes

Ajustes que valem para os agentes acima. Ficam em [`agents/`](agents/) e são instalados com `./agents/apply.sh` (idempotente; pula o agente que não estiver instalado).

| Configuração | Para quê | Agentes |
|---|---|---|
| [Checklist de fechamento](docs/checklist-de-fechamento.md) | Review tool-assisted work privately and report only new, material exceptions | Claude Code, Codex, Antigravity, omp |
| [Modelos dos subagentes](docs/modelos-dos-subagentes.md) | Buscas delegadas rodam num modelo barato e análises num intermediário; a sessão principal fica no modelo escolhido | Claude Code, Codex, Antigravity, omp |
| [Antigravity: auto-swarm](docs/antigravity-auto-swarm.md) | O `agy` usa o Swarm nativo sozinho quando a tarefa pede vários papéis ou um modelo específico | Antigravity |
| [RTK](docs/rtk.md) | Condensa saídas de comandos (`git`, `ls`, `grep`, testes) via hook/extensão para economizar tokens (`Brewfile` + `apply.sh`) | Claude Code, Codex, Antigravity, omp |
| [Caveman](docs/caveman.md) | Skill via `skills.sh` + regra ativa no `AGENTS.md` para respostas curtas e diretas, mantendo código e dados literais | Claude Code, Codex, Antigravity, omp |
| [CLAUDE.md global](docs/claude-md.md) | Arquivo próprio que importa o `~/.agents/AGENTS.md` e acrescenta regras só do Claude Code (ex.: `rm` com caminho absoluto, sem `cd` junto) | Claude Code |
| [Regras do Orca](docs/orca.md#regras-condicionais-para-os-agentes) | Bloco condicional no `AGENTS.md` para usar `orca worktree` em workspaces do Orca e renomear a aba correta dentro do terminal do Orca | Claude Code, Codex, Antigravity, omp |
| [Roteamento multi-máquina](docs/tailscale.md#roteamento-de-projetos-entre-máquinas) | Gatilho curto no `AGENTS.md` apontando para `~/.agents/machines.md` local (fora do repo público) com o mapa de hosts e projetos | Claude Code, Codex, Antigravity, omp |
| [T3 Code + Claude 2 + Quota Guard](docs/t3-code.md#configuração) | Preferências globais do T3 Code, modo daemon, segunda conta Claude (`~/.claude-2`), CLI `t3-quota`, trava `PreToolUse` (0% bloqueia, 1–4% curto, >=5% livre) e watchdog `com.user.t3-watchdog` | T3 Code, Claude Code, Codex, Antigravity |

### Produtividade
| Ferramenta | Para quê | Como instala |
|---|---|---|
| [Wispr Flow](docs/wispr-flow.md) | Ditado por voz (push-to-talk no Fn) | Brewfile |
| [Karabiner-Elements](docs/karabiner.md) | Fn: tocar abre emojis, segurar ativa o Wispr | Brewfile + `karabiner/apply.sh` |
| [CopyCat](docs/copycat.md) | Histórico do clipboard | DMG |
| [Volumist](docs/volumist.md) | Volume por app | zip do GitHub |
| [Vitals](docs/vitals.md) | Monitor nativo de CPU, Memória, Storage e Processos na barra de menu (Liquid Glass) | zip do GitHub (`github.com/antoniofulg/vitals`) |
| [Crest](docs/crest.md) | Navegador com Spaces isolados | Brewfile |
| [Google Chrome](docs/google-chrome.md) | Navegador e DevTools | Brewfile |
| [WhatsApp](docs/whatsapp.md) | Mensagens | Brewfile |
| [memlog](docs/memlog.md) | Log de uso de memória | `bin/` |

### Desenvolvimento
| Ferramenta | Para quê | Como instala |
|---|---|---|
| [Kiri](docs/kiri.md) | Containers, no lugar do Docker Desktop | Brewfile |
| [Xcode e apps da Apple](docs/app-store.md) | iOS/macOS, Keynote, Pages… | Brewfile (`mas`) |
| [AXe](docs/axe.md) | Agentes controlando o iOS Simulator | Brewfile |
| [Android](docs/android.md) | Android Studio, SDK (e a questão do OpenJDK) | Brewfile |
| [Stripe CLI](docs/stripe-cli.md) | Webhooks e testes de pagamento | Brewfile |
| [Railway CLI](docs/railway.md) | Deploy | Brewfile |
| [Mapbox CLI](docs/mapbox.md) | Mapas, tilesets e tokens | Instalador |
| [Ninja](docs/build-tools.md) | Build para CMake e gyp | Brewfile |

## Revisar as escolhas

Cada handoff tem uma seção **"Alternativas para reavaliar"**. De tempos em tempos, peça ao agente: *"revise as escolhas do docs/ e me diga o que mudou no mercado"*. Ele deve pesquisar o estado atual antes de recomendar e registrar a decisão no "Histórico" do handoff.

## Privacidade

O repositório é público. Nada de e-mails, tokens, chaves, histórico do shell ou configurações com login. Cada máquina guarda os seus dados localmente.
