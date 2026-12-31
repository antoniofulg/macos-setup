# T3 Code

> **Categoria:** orquestração de agentes / IDE de threads · **Instalação:** download oficial (DMG) · **Precisa do humano:** login nos providers, GitHub e T3 Connect

## Por que usamos

Interface focada em threads e orquestração multi-provider (Antigravity, Claude Code, Codex) com worktrees, monitoramento de recursos, acompanhamento de uso por conta e acesso remoto entre Macs via T3 Connect.

## Pontos positivos

- Suporte nativo a vários providers na mesma interface, com troca de provider/conta via handoff dentro da thread.
- Permite configurar uma segunda conta do Claude (`Claude 2`) com `CLAUDE_CONFIG_DIR` isolado, compartilhando as configurações da `~/.claude`.
- Monitor de recursos nativo (**Diagnostics → Resource monitor**) com CPU, RAM, I/O, árvore de processos e estado térmico.
- **Fast worktree checkout**, **Background compaction**, **Thread groups**, limpeza automática de logs/artefatos e **Delete old tool calls**.
- Integração nativa com GitHub (PRs, templates, Review guides) e pareamento entre máquinas.

## Alternativas para reavaliar

| Alternativa | Quando faria sentido trocar |
|---|---|
| [Orca](orca.md) | Já instalado; mais forte em terminal real, CLI scriptável (`orca`), plugins, Linear e automações de terminal |
| Conductor | Se quiser outro cliente focado em worktrees paralelos |
| Claude Code Desktop | Se usar apenas Claude Code sem outros providers |

## Instalação (como está no Mac de referência)

Baixar o app desktop (DMG) pelo site/distribuição oficial do T3 Code (Beta) e arrastar para `/Applications`.

Versão de referência: `0.1.18` (`/Applications/T3 Code (Beta).app`).

## Configuração

As configurações compartilháveis ficam versionadas em [`agents/t3-code/settings.json`](../agents/t3-code/settings.json) e [`agents/t3-code/client-settings.json`](../agents/t3-code/client-settings.json) e são aplicadas por `./agents/apply.sh` (fazendo merge com `~/.t3/userdata/settings.json` e `~/.t3/userdata/client-settings.json`, preservando backup `.bak-<timestamp>`).

O que o script configura automaticamente:

1. **Preferências do servidor T3 Code (`~/.t3/userdata/settings.json`):**
   - Pasta base ao adicionar projetos: `~/Developer/projects` (`addProjectBaseDirectory`).
   - Branches semânticas sem prefixo (`branchNamingMode: "semantic"`, `branchNamePrefix: ""`).
   - Modelo padrão (`antigravity` / `gemini-4-neon`), fallback (`claudeAgent` / `claude-opus-5-6` com `effort: high`) e favoritos.
   - Compactação ociosa (`idleCompaction: "onReturn"`), `backgroundCompactionEnabled`, `fastWorktreeCheckout`, `threadGroupsEnabled`, `deleteOldToolCalls`, `autoUpdateProviders`, `sidebarAutoSettleKeepPullRequests`, suporte a devices e limpeza de logs/artefatos de browser após 8 dias.
   - Instâncias de providers habilitadas: `antigravity`, `claudeAgent`, `codex` e `claudeAgent_2` (`Claude 2`, com `homePath: "~/.claude-2"`).
2. **Preferências de interface (`~/.t3/userdata/client-settings.json`):**
   - `boringSidebarEnabled` (agrupa threads por pastas de projeto), `boringSidebarMultilineRows`, `sidebarThreadGroupTint`, `threadPopoutWindowsEnabled`, agrupamento por repositório e links abrindo no navegador do sistema (`browserLinkTarget: "system"`).
3. **Segunda conta do Claude (`~/.claude-2`):**
   - Cria `~/.claude-2` com symlinks para as configurações de `~/.claude` (`settings.json`, `CLAUDE.md`, `keybindings.json`, `statusline.sh`, `orca-agent-view.json`, `agents`, `hooks`, `skills`, `themes`, `rm-guard`).
   - Mantém isolados `.claude.json`, credenciais no Keychain, `projects/`, `sessions/`, `history.jsonl`, `cache/` e `plugins/`, para separar login/assinatura, histórico de sessão e medição de **Usage** entre as duas contas.
4. **Proteção de cotas e watchdog de subagentes travados:**
   - CLI `~/.local/bin/t3-quota` (baseado em `~/.agents/hooks/t3_quota_lib.py`) que resume os limites em cache (`t3 usage limits`) ordenados por capacidade livre.
   - Bloco `t3-quota-routing` em `~/.agents/AGENTS.md` orientando os agentes: **0%** nunca delegar; **1%–4%** (`BAIXA`) aceitável apenas para tarefas curtas; **>= 5%** (`OK`) liberado inclusive para tarefas longas.
   - Hook `PreToolUse` (`~/.agents/hooks/t3-quota-guard.py`) plugado no Claude Code, Codex e Antigravity: bloqueia delegações para contas em **0% restante** (devolvendo a conta irmã recomendada) e avisa em **1%–4%** quando há conta com mais cota.
   - LaunchAgent `com.user.t3-watchdog` (`~/.agents/hooks/t3-watchdog.py`, a cada 120s): acorda a thread-pai se um subagente travar em `starting`/`preparing` (`>= 3 min` em conta esgotada ou `>= 8 min` em qualquer conta) e faz failover automático (`t3 thread configure` + `t3 thread send`) quando uma thread raiz estoura 100% no meio de um long run e há conta irmã com `>= 5%` livre.

### Rodar o servidor em daemon (`launchd`)

Para poder fechar, reiniciar e instalar atualizações do app desktop **sem parar os agentes em execução**, instale o serviço oficial em background:

```sh
t3 service install
```

Depois de rodar `t3 service install` com o app já aberto, faça uma única virada para o daemon assumir o lock (em um Terminal fora do T3):

```sh
osascript -e 'quit app "T3 Code (Beta)"' && while pgrep -f 'T3 Code \(Beta\)' >/dev/null; do sleep 1; done && ~/.local/bin/t3 service restart && until grep -qE '"serviceManaged"[[:space:]]*:[[:space:]]*true' ~/.t3/userdata/server-runtime.json 2>/dev/null; do sleep 1; done && open -a "T3 Code (Beta)"
```

> Se o T3 Code já estiver aberto quando rodar `./agents/apply.sh`, reinicie o app para garantir que todas as chaves de `settings.json` sejam recarregadas.

## Verificação

```sh
ls /Applications | grep -i "T3 Code"
ls -la ~/.claude-2
t3 status
t3-quota
launchctl list | grep -E 't3code\.service|t3-watchdog'
grep '"serviceManaged"' ~/.t3/userdata/server-runtime.json
```

## Passos manuais

1. Abrir o T3 Code e conectar os providers em **Settings → Providers** (Antigravity, Claude, Codex).
2. Fazer **Sign in** na instância **Claude 2** com a segunda assinatura (ou rodar `CLAUDE_CONFIG_DIR=~/.claude-2 claude auth login`).
3. Em **Settings → Source Control**, fazer **Sign in with GitHub**.
4. Se usar em mais de um Mac, conectar ao **T3 Connect** / vincular os ambientes.

## Histórico

- 2026-12-30: documentado o modo daemon (`t3 service install`) e adicionados `t3-quota`, `PreToolUse` quota guard (0% bloqueia, 1%–4% curto, >= 5% livre) e LaunchAgent `com.user.t3-watchdog` no `agents/apply.sh`.
- 2026-12-28: documentado e automatizado no `agents/apply.sh` (preferências em `agents/t3-code/settings.json` + segunda conta Claude isolada em `~/.claude-2` com symlinks para `~/.claude`).
