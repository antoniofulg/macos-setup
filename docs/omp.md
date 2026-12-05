# omp (oh-my-pi)

> **Categoria:** agente de código · **Instalação:** `curl -fsSL https://omp.sh/install | sh` · **Precisa do humano:** login nos provedores

## Por que usamos

É um agente de código experimental com a IDE embutida. Fica instalado para comparar com o Claude Code e o Codex.

## Pontos positivos

- Mais de 60 provedores, com modelo diferente por função.
- LSP ligado às edições e debugger via DAP.
- Subagentes com resultados validados por schema.

## Alternativas para reavaliar

| Alternativa | Quando faria sentido trocar |
|---|---|
| Pi, OpenCode, Claude Code | Se o omp não for mais usado, remover |

## Instalação (como está no Mac de referência)

No Mac de referência ele está em `~/.local/bin/omp`, e o tap `can1357/tap` também está adicionado (sem `brew trust`, o que gera aviso). Para evitar o aviso do tap, prefira o script:

```sh
curl -fsSL https://omp.sh/install | sh
```

Alternativas: `brew trust can1357/tap && brew install can1357/tap/omp`, ou `mise use -g github:can1357/oh-my-pi`.

## Configuração

Configurações compartilhadas, versionadas em `agents/` e instaladas com `./agents/apply.sh`: [Checklist de fechamento](checklist-de-fechamento.md) (extensão em `~/.omp/agent/extensions/`).

## Verificação

```sh
omp --version
```

## Passos manuais

Configurar os provedores e chaves no primeiro uso.

## Histórico

- 2026-12-05: documentado.
