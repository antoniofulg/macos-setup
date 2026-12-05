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

Limitação conhecida: o painel de emojis (Ctrl+Cmd+Espaço) não abre no terminal do Orca. Ver [Karabiner](karabiner.md).

## Verificação

```sh
orca --version
```

## Passos manuais

Fazer login. Dar Acessibilidade e Gravação de Tela só se for usar o computer use.

## Histórico

- 2026-12-05: documentado.
