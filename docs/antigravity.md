# Google Antigravity CLI (agy)

> **Categoria:** agente de código · **Instalação:** `curl -fsSL https://antigravity.google/cli/install.sh | bash` · **Precisa do humano:** login Google

## Por que usamos

É o agente de código do Google no terminal, para comparar com o Claude Code e o Codex.

## Pontos positivos

- Um login só para o app, o CLI e a IDE Antigravity.
- Login remoto por SSH.
- Modo chave Gemini para CI.

## Alternativas para reavaliar

| Alternativa | Quando faria sentido trocar |
|---|---|
| Gemini CLI, Claude Code, Codex | Comparar periodicamente |

## Instalação (como está no Mac de referência)

```sh
curl -fsSL https://antigravity.google/cli/install.sh | bash
```

O instalador coloca o `agy` em `~/.local/bin` e acrescenta uma linha de `PATH` no `.zshrc`. Essa linha já está coberta pelo [`dotfiles/zshrc`](../dotfiles/zshrc) e pode ser removida.

## Configuração

Configurações compartilhadas, versionadas em `agents/` e instaladas com `./agents/apply.sh`: [Checklist de fechamento](checklist-de-fechamento.md) e a skill [auto-swarm](antigravity-auto-swarm.md), que liga o Swarm nativo.

## Verificação

```sh
agy --version
```

## Passos manuais

Fazer login.

## Histórico

- 2026-12-05: documentado.
