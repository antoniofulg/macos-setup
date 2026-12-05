# OpenAI Codex CLI

> **Categoria:** agente de código · **Instalação:** instalador standalone · **Precisa do humano:** login

## Por que usamos

É o segundo agente de código, para comparar respostas e fazer revisões cruzadas com o Claude.

## Pontos positivos

- Login com o plano do ChatGPT ou chave de API.
- Código aberto (Apache-2.0).
- O comando `codex app` abre o app desktop.

## Alternativas para reavaliar

| Alternativa | Quando faria sentido trocar |
|---|---|
| Claude Code, Antigravity, OpenCode | Ver qual está melhor no momento |

## Instalação (como está no Mac de referência)

Instalador standalone oficial (cria `~/.codex/packages/standalone` e os links em `~/.local/bin/codex`):

```sh
curl -fsSL https://chatgpt.com/codex/install.sh | sh
```

Alternativas: `brew install --cask codex` ou `npm install -g @openai/codex`.

## Configuração

As configurações ficam em `~/.codex/`. Não versionar aqui.

Configurações compartilhadas, versionadas em `agents/` e instaladas com `./agents/apply.sh`: [Checklist de fechamento](checklist-de-fechamento.md) (confiar no hook pelo `/hooks`).

## Verificação

```sh
codex --version
```

## Passos manuais

Fazer login.

## Histórico

- 2026-12-05: documentado.
