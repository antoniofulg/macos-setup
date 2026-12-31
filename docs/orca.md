# Orca

> **Categoria:** orquestração de agentes / terminal · **Instalação:** `brew install --cask stablyai/orca/orca` · **Precisa do humano:** login; Acessibilidade e Gravação de Tela só para o computer use

## Por que usamos

É o ambiente principal de trabalho com agentes: roda Claude Code, Codex e outros em git worktrees paralelos e coordena workers.

## Pontos positivos

- Worktrees isolados por tarefa.
- Revisão de diff e PR e devolução de falhas de CI ao agente.
- CLI `orca` para os agentes se coordenarem.
- Código aberto (MIT).

## Alternativas para reavaliar

| Alternativa | Quando faria sentido trocar |
|---|---|
| Conductor | Alternativa direta |
| Claude Code Desktop | Se o fluxo de worktrees nativo bastar |
| Ghostty/iTerm + tmux | Se quiser só um terminal |

## Instalação (como está no Mac de referência)

No Mac de referência o Orca foi instalado pelo DMG e se atualiza sozinho. No Mac novo, usamos o cask do tap oficial (o cask `orca` sem tap é outro app, do Plotly):

```sh
brew install --cask stablyai/orca/orca
```

O CLI fica em `/Applications/Orca.app/Contents/Resources/bin/orca`, com link em `~/.local/bin/orca`.

## Configuração

### Regras condicionais para os agentes

As regras ficam em duas partes, para não pesar no contexto de quem roda fora do Orca:

- **Gatilho no `~/.agents/AGENTS.md`.** O [`agents/apply.sh`](../agents/apply.sh) grava o bloco `<!-- macos-setup:orca-harness-rules -->` (de [`agents/shared/orca-harness-rules.md`](../agents/shared/orca-harness-rules.md)). São poucas linhas, que só dizem quando ler o arquivo do Orca. Ficam no escopo global porque o Orca não fornece um `AGENTS.md` separado para `omp` nem para Antigravity.
- **Regras completas no `~/.agents/orca.md`.** O `apply.sh` copia [`agents/shared/orca.md`](../agents/shared/orca.md) para lá.

O agente lê o `~/.agents/orca.md` em dois casos:
- **Dentro de um terminal do Orca** (`ORCA_TERMINAL_HANDLE` ou `ORCA_AGENT_PANE` definidos), assim que a tarefa fica clara.
- **Antes de criar ou remover um worktree**, se `orca worktree current` funcionar. Isso evita worktrees avulsos mesmo em terminais externos.

O que o arquivo pede:
- Depois de planejar, renomear a aba (`orca terminal rename --terminal "$ORCA_TERMINAL_HANDLE"`, ou `orca chat rename` numa aba de chat) e dar nome ao worktree (`orca worktree set --display-name`).
- Nunca renomear o checkout principal (`isMainWorktree: true`).
- Sobrescrever os títulos automáticos do Orca, mas manter os que o usuário definiu à mão.
- Usar `orca worktree create/rm` em vez de `git worktree`.

Por que um arquivo nosso: o skill `orca-cli` do Orca documenta esses comandos, mas não diz para usá-los ao começar uma tarefa. Ele só carrega quando a conversa fala de worktree, terminal ou navegador do Orca. O `~/.agents/skills/orca-cli/SKILL.md` instalado é um esboço que o Orca substitui ao atualizar, então não serve para guardar regras nossas.

Limitação conhecida: o painel de emojis (Ctrl+Cmd+Espaço) não abre no terminal do Orca. Ver [Karabiner](karabiner.md).

## Verificação

```sh
orca --version
```

## Passos manuais

Fazer login. Dar Acessibilidade e Gravação de Tela só se for usar o computer use.

## Histórico

- 2026-12-12: regras divididas em gatilho curto no `AGENTS.md` e regras completas em `~/.agents/orca.md`. Agente nomeia aba e worktree depois de planejar e nunca renomeia o checkout principal.
- 2026-12-08: regras condicionais (`agents/shared/orca-harness-rules.md`) versionadas e aplicadas via `agents/apply.sh`, separando regra de workspace (`orca worktree current`) da de aba de terminal (`ORCA_TERMINAL_HANDLE`).
- 2026-12-05: documentado.
