# Claude Code

> **Categoria:** agente de código · **Instalação:** instalador nativo · **Precisa do humano:** login

## Por que usamos

É o agente de código principal. Também é quem segue os handoffs deste repositório.

## Pontos positivos

- O instalador nativo se atualiza sozinho.
- Ecossistema de skills, MCP e hooks.
- Funciona no terminal, no desktop e no Orca.

## Alternativas para reavaliar

| Alternativa | Quando faria sentido trocar |
|---|---|
| [Codex](codex.md), [Antigravity CLI](antigravity.md), [omp](omp.md) | Já instalados; comparar periodicamente |
| OpenCode | Se quiser um agente aberto e com vários provedores |

## Instalação (como está no Mac de referência)

Instalador nativo (o binário fica em `~/.local/bin/claude`, apontando para `~/.local/share/claude/versions/<versão>`):

```sh
curl -fsSL https://claude.ai/install.sh | bash
```

Alternativa: `brew install --cask claude-code`, que não se atualiza sozinho.

## Configuração

As configurações ficam em `~/.claude/`. Não versionar aqui, porque têm dados pessoais.

Configurações compartilhadas, versionadas em `agents/` e instaladas com `./agents/apply.sh`: [Checklist de fechamento](checklist-de-fechamento.md).

## Verificação

```sh
claude --version
```

## Passos manuais

Fazer login (`claude` e seguir as instruções).

## Histórico

- 2026-12-05: documentado.
