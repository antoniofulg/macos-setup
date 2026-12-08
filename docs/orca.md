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

O [`agents/apply.sh`](../agents/apply.sh) grava o bloco `<!-- macos-setup:orca-harness-rules -->` (de [`agents/shared/orca-harness-rules.md`](../agents/shared/orca-harness-rules.md)) no `~/.agents/AGENTS.md` compartilhado pelos quatro agentes. Ele fica no escopo global — em vez de isolado dentro das pastas do Orca — porque o Orca não fornece um `AGENTS.md` separado para `omp` nem para Antigravity.

A regra é **condicional**:
- **Fora de workspaces e terminais do Orca:** ignorar toda a seção.
- **Dentro de um workspace do Orca** (`orca` no `PATH` e `orca worktree current` com sucesso): usar `orca worktree create/set/rm` (evita criar worktrees avulsos mesmo em terminais externos).
- **Dentro de um terminal do Orca** (`ORCA_TERMINAL_HANDLE` ou `ORCA_AGENT_PANE` definidos): renomear a aba passando `--terminal "$ORCA_TERMINAL_HANDLE"` para não renomear outra aba focada por engano.

Limitação conhecida: o painel de emojis (Ctrl+Cmd+Espaço) não abre no terminal do Orca. Ver [Karabiner](karabiner.md).

## Verificação

```sh
orca --version
```

## Passos manuais

Fazer login. Dar Acessibilidade e Gravação de Tela só se for usar o computer use.

## Histórico

- 2026-12-08: regras condicionais (`agents/shared/orca-harness-rules.md`) versionadas e aplicadas via `agents/apply.sh`, separando regra de workspace (`orca worktree current`) da de aba de terminal (`ORCA_TERMINAL_HANDLE`).
- 2026-12-05: documentado.
