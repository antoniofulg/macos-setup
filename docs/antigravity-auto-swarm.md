# Antigravity: skill auto-swarm

> **Categoria:** configuração dos agentes (skill do Antigravity / Gemini) · **Instalação:** `agents/apply.sh` · **Precisa do humano:** login no `agy` antes

## Por que usamos

O [Antigravity CLI](antigravity.md) (`agy`) tem um **Swarm** nativo: vários workers, cada um podendo usar um modelo diferente, coordenados num quadro de mensagens compartilhado. Sem esta skill, ele só entra em ação quando eu digito `/swarm`. Com ela, o agente usa o `swarm` por conta própria quando faz sentido.

A skill fica em [`agents/antigravity/skills/auto-swarm/SKILL.md`](../agents/antigravity/skills/auto-swarm/SKILL.md) e vale para todas as pastas (escopo global).

## Quando o agente usa o Swarm

- **Modelo específico:** quando eu peço um modelo para um papel, por exemplo "use o Carbon High no design" ou "o Opus revisa". O agente confere o ID com `swarm{action:"models"}` e fixa o modelo no worker.
- **Vários papéis ou fatias em paralelo:** autor + revisor independente, designer + auditoria do Frontend Craft em rodadas, módulos sem sobreposição.

**Não usa** para perguntas, conversas de planejamento, edições pequenas num arquivo ou consultas rápidas. Nesses casos o agente faz direto, ou usa `invoke_subagent`.

## Pontos positivos

- Não preciso lembrar de digitar `/swarm`.
- Workers herdam o modelo atual, a menos que eu peça outro, o que evita custo surpresa.
- O procedimento já cobre o monitor de travamento (`swarm_monitor`), o `plan.json` do painel, o tipo de workspace de cada worker (`share`/`branch`/`inherit`) e o `[done]` final que silencia o monitor.

## Alternativas para reavaliar

| Alternativa | Quando faria sentido trocar |
|---|---|
| Digitar `/swarm` à mão | Se o agente abrir swarms sem necessidade (custo, ruído) |
| `invoke_subagent` do próprio `agy` | Tarefas de um papel só, sem modelo específico |
| Orquestração do [Orca](orca.md) (workers em worktrees, inclusive de outros agentes) | Quando a tarefa misturar agentes diferentes (Claude + Codex + agy) |
| Workflows / subagentes do [Claude Code](claude-code.md) | Quando o agente principal for o Claude |

## Instalação (como está no Mac de referência)

Depois de instalar o `agy` e fazer login (é o login que cria `~/.gemini/config/config.json`):

```sh
./agents/apply.sh
```

Para o Antigravity, o script:

1. Copia a skill para `~/.gemini/config/skills/auto-swarm/`.
2. Liga o plugin embutido do Swarm em `~/.gemini/config/config.json` (`plugins.swarm.enabled = true`), com backup se precisar mudar.
3. Instala o [Checklist de fechamento](checklist-de-fechamento.md) em `~/.gemini/config/hooks.json`.

## Configuração

- **Skill global:** `~/.gemini/config/skills/<nome>/SKILL.md`.
- **Plugin Swarm:** vem embutido no `agy` (`~/.gemini/antigravity-cli/builtin/plugins/swarm`). Só precisa estar ligado no `config.json`.
- Ao editar a skill, edite **aqui no repositório** e rode `./agents/apply.sh`. O script substitui a cópia local.

## Verificação

```sh
ls ~/.gemini/config/skills/auto-swarm/SKILL.md
jq '.plugins.swarm.enabled' ~/.gemini/config/config.json      # true
diff -r agents/antigravity/skills/auto-swarm ~/.gemini/config/skills/auto-swarm && echo igual
```

Dentro do `agy`, a skill deve aparecer na lista de skills. Um teste prático: "use dois workers, um escreve e outro revisa com outro modelo". Ele deve abrir o swarm sem `/swarm` e terminar o turno com a linha `open_board`.

## Passos manuais

Fazer login no `agy` antes de rodar o `apply.sh`.

## Histórico

- 2026-12-05: skill criada localmente e versionada aqui.
