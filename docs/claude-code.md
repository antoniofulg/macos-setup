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

Para usar uma segunda assinatura em paralelo no [T3 Code](t3-code.md), o `./agents/apply.sh` também cria `~/.claude-2` com symlinks para as configurações de `~/.claude`, mantendo login, sessões e histórico isolados.

## Verificação

```sh
claude --version
```

## Passos manuais

Fazer login (`claude` e seguir as instruções).

## Histórico

- 2026-12-28: documentado o perfil secundário `~/.claude-2` (symlinks de config + login/sessões isolados) para uso paralelo no [T3 Code](t3-code.md).
- 2026-12-05: documentado.
