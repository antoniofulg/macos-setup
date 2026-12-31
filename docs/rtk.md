# RTK (Rust Token Killer)

> **Categoria:** configuração dos agentes (compressão de saída de comandos) · **Instalação:** `brew install rtk` + `./agents/apply.sh` · **Precisa do humano:** aprovar o hook no Codex (`/hooks`)

## Por que usamos

Saídas longas de terminal (`ls`, `git`, `grep`, testes, builds) enchem a janela de contexto dos agentes com ruído. O RTK atua como proxy de CLI disparado por hook `PreToolUse` (ou extensão no `omp`), condensando a saída antes de ela chegar ao modelo e mantendo a saída completa recuperável via `rtk recall <hash>`.

## Pontos positivos

- Binário nativo único no `homebrew-core` (sem daemon nem proxy de rede).
- Reescrita transparente: o agente continua chamando `git status`, `ls`, `grep`, `bun test` normalmente.
- Suporte nativo aos quatro agentes (`rtk hook claude`, `rtk hook codex`, `rtk hook antigravity` e extensão `rtk.ts` no `omp`).
- `rtk recall <hash>` recupera saídas truncadas e `rtk bypass <cmd>` executa sem filtro quando necessário.
- `rtk gain` acompanha a economia real de tokens; telemetria fica desligada por padrão.
- Licença Apache-2.0.

## Alternativas para reavaliar

| Alternativa | Quando faria sentido trocar |
|---|---|
| Proxy / `caveman-shrink` do [Caveman](caveman.md) | Se unificar compressão de saída e voz numa ferramenta só passar a ser mais simples e estável que o RTK (não usar os dois juntos na saída de comandos para evitar dupla reescrita) |
| Truncamento nativo dos próprios harnesses | Se todos os agentes passarem a resumir saídas de CLI bem por padrão |
| Sem filtro (saída bruta) | Se algum filtro do RTK começar a esconder erros relevantes com frequência |

## Instalação (como está no Mac de referência)

```sh
brew install rtk
./agents/apply.sh
```

Versão de referência: `1.3.0`.

## Configuração

| Agente | Onde fica | Como reescreve |
|---|---|---|
| Claude Code (global) | `~/.claude/settings.json` | `hooks.PreToolUse` (`Bash` → `rtk hook claude`) |
| Claude Code (Orca) | `~/Library/Application Support/orca/claude-profiles/*/home/settings.json` | Mesmo hook — necessário porque o Orca injeta `CLAUDE_CONFIG_DIR` e ignora `~/.claude/settings.json` |
| Codex (global) | `~/.codex/hooks.json` | `hooks.PreToolUse` (`Bash` → `rtk hook codex`), adicionado ao final para preservar o `trusted_hash` do hook do Orca no índice `0` |
| Codex (Orca) | `~/Library/Application Support/orca/codex-accounts/*/home/hooks.json` | Mesmo hook — necessário porque o Orca injeta `CODEX_HOME` e ignora `~/.codex/hooks.json` |
| Antigravity | `~/.gemini/config/plugins/rtk/` (`plugin.json` + `hooks.json`) | `PreToolUse` (`run_command` → `rtk hook antigravity`); a pasta `rules/` do plugin é removida para não duplicar o `AGENTS.md` |
| omp | `~/.omp/agent/extensions/rtk.ts` | Intercepta `tool_call` de `bash` e delega a `rtk rewrite -- <cmd>` (carregado via `legacy-pi-compat`) |
| Instruções (todos) | `~/.agents/AGENTS.md` | Bloco `<!-- rtk:command-output -->` a partir de [`agents/shared/rtk-command-output.md`](../agents/shared/rtk-command-output.md) |

Configuração e histórico locais do RTK ficam em `~/Library/Application Support/rtk/` (`config.toml`, `filters.toml`, `history.db`).

### Pontos de atenção

- **Marcador único no `AGENTS.md`:** não usamos `rtk init -g --codex` diretamente porque ele adiciona `@<CODEX_HOME>/RTK.md` ao `AGENTS.md`, que é compartilhado entre os quatro agentes (três por symlink, o Claude Code por import no `CLAUDE.md`). Por isso `rtk init --show` e `rtk init --codex --show` exibem `[--] Global CLAUDE.md / AGENTS.md: exists but rtk not configured` mesmo com os hooks `[ok]`.
- **Antigravity (`decision: "allow"`):** `rtk hook antigravity` sempre devolve `"decision": "allow"`. Se você sair de `"toolPermission": "always-proceed"`, o hook auto-aprovará comandos `run_command` que casarem.
- **Antigravity (`--show`):** no RTK `1.3.0`, `rtk init --agent antigravity --show` imprime o status do Claude por limitação da CLI; valide com `agy plugin list`.
- **Codex (sandbox `workspace-write`):** o tracking em `history.db` precisa de permissão de escrita em `~/Library/Application Support/rtk`.

## Verificação

```sh
rtk --version
rtk verify
env -u CLAUDE_CONFIG_DIR rtk verify
rtk init --codex --show
env -u CODEX_HOME rtk init --codex --show
rtk init --agent omp --show
agy plugin list
rtk gain
```

## Passos manuais

No Codex, abra uma sessão nova e rode `/hooks` para aprovar o trust do novo hook `PreToolUse` (`rtk hook codex`). Reinicie sessões abertas dos demais agentes.

## Histórico

- 2026-12-08: adicionado com RTK `1.3.0`. Testado ao vivo no Claude Code (via Orca) e no Antigravity `1.5.26`; hooks do Codex `0.174.0` e extensão do `omp` `19.4.8` validados por smoke test local.
