# Modelos dos subagentes

> **Categoria:** configuração dos agentes (subagentes) · **Instalação:** `agents/apply.sh` · **Precisa do humano:** nada

## Por que usamos

Quando o agente delega uma leitura para um subagente, o padrão de quase todos os harnesses é o subagente herdar o modelo da sessão. Com a sessão no modelo mais forte, uma busca do tipo "onde está X?" sai tão cara quanto um raciocínio difícil. Aqui a delegação é classificada em dois tipos, cada um com o seu modelo:

| Tipo | Exemplo | Modelo |
|---|---|---|
| **Localizar** | "Onde X é definido ou usado?", achar arquivos, listar chamadas | Barato e rápido |
| **Investigar** | Entender um fluxo, rastrear um bug, comparar implementações, avaliar impacto | Intermediário |

A sessão principal continua no modelo que você escolheu. Leituras pequenas (1 a 3 arquivos conhecidos) o agente faz sozinho, sem delegar.

**Base da decisão (dez/2026):** a doc do Claude Code sugere pôr o `Explore` num modelo mais barato e não dá outra regra. Benchmarks de terceiros mostram o modelo barato perto dos maiores em tarefas simples e bem abaixo em tarefas agênticas complexas (num deles, 39% contra 71%). Por isso o barato só **localiza**: a resposta é verificável (`arquivo:linha`), e o agente principal confere.

## Pontos positivos

- A mesma classificação nos quatro agentes, escrita uma vez só no `~/.agents/AGENTS.md`, com nomes parecidos (`Explore`/`explorer`/`scout` para localizar, `investigator` para investigar).
- Trocar de modelo é editar uma linha: no arquivo do agente (Claude, Antigravity, omp) ou na regra (Codex).
- Os dois agentes são só leitura.
- Não usa `CLAUDE_CODE_SUBAGENT_MODEL_FORCE`, que ignoraria o modelo de cada agente.

## Alternativas para reavaliar

| Alternativa | Quando faria sentido trocar |
|---|---|
| Tudo no modelo da sessão (padrão dos harnesses) | Se as buscas baratas começarem a voltar incompletas com frequência |
| Busca no intermediário também | Se o custo não importar e o barato errar demais |
| Forçar um modelo único para todos os subagentes (`CLAUDE_CODE_SUBAGENT_MODEL_FORCE=1`) | Se quiser previsibilidade de custo acima de escolha por tarefa |
| Roteamento nativo por tipo de tarefa | Se algum harness lançar isso pronto |

## Instalação (como está no Mac de referência)

```sh
./agents/apply.sh
```

| Agente | Localizar | Investigar | Padrão dos demais subagentes |
|---|---|---|---|
| Claude Code | `~/.claude/agents/Explore.md` (substitui o nativo), `haiku` | `~/.claude/agents/investigator.md`, `sonnet` | `env.CLAUDE_CODE_SUBAGENT_MODEL=sonnet` no `settings.json` |
| Codex | `spawn_agent` com `model: "gpt-6-luna"` (regra no `AGENTS.md`) | `spawn_agent` com `model: "gpt-6.2-sol"` (regra no `AGENTS.md`) | Modelo da sessão |
| Antigravity | `~/.gemini/config/agents/explorer.md`, tier `flash_lite` (Gemini 3.5 Flash Lite) | `~/.gemini/config/agents/investigator.md`, tier `pro` (Gemini 4 Hydrogen) | Modelo da sessão |
| omp | `scout` nativo, via `modelRoles.smol = gpt-6-luna` | `~/.omp/agent/agents/investigator.md`, papel `@task` | `modelRoles.task = gpt-6.2-sol` |

Os arquivos ficam em `agents/claude/agents/`, `agents/antigravity/agents/` e `agents/omp/agents/`. A regra de classificação fica em `agents/shared/subagent-models.md`; o script a coloca num bloco marcado (`<!-- macos-setup:subagent-models -->`) no `~/.agents/AGENTS.md`, que os quatro agentes leem (o `~/.codex/AGENTS.md`, o `~/.gemini/config/AGENTS.md` e o `~/.omp/agent/AGENTS.md` são links para ele; o `~/.claude/CLAUDE.md` o importa, veja [`claude-md.md`](claude-md.md)).

## Configuração

### Claude Code e o Orca

O Orca roda o Claude com outro `CLAUDE_CONFIG_DIR` (`~/Library/Application Support/orca/claude-profiles/<id>/home`), com um `settings.json` próprio. Por isso o script:

- põe a variável no `~/.claude/settings.json` **e** no `settings.json` de cada perfil do Orca;
- liga a pasta `agents` de cada perfil a `~/.claude/agents` com um link simbólico, como o Orca já faz com `skills` e `plugins`.

### Ordem de prioridade do modelo

- **Claude Code:** `model` passado na chamada → `model:` do agente → `CLAUDE_CODE_SUBAGENT_MODEL` → modelo da sessão. A variável sozinha não muda o `Explore` nem o `Plan` nativos; por isso o `Explore.md` próprio.
- **Codex 0.174:** roda o multi-agente v2. O `spawn_agent` aceita `task_name`, `message`, `fork_turns`, `model` e `reasoning_effort`, mas não escolhe um agente por papel: arquivos em `~/.codex/agents/*.toml` foram ignorados no teste (o subagente rodou no modelo da sessão). As instruções do próprio Codex dizem para só passar `model` quando o usuário, o `AGENTS.md` ou uma skill pedir, e com `fork_turns: "none"` (um fork com histórico herda o modelo). Por isso o Codex usa a regra do `AGENTS.md`.
- **Antigravity 1.5.26:** o `invoke_subagent` só aceita tiers (`inherit`, `flash_lite`, `flash`, `pro`), não um modelo exato, e não dá para substituir os nativos (`research` etc.). O tier vira um modelo no servidor do Google, conforme a conta. Nesta conta: `flash_lite` → Gemini 3.5 Flash Lite, `flash` → Gemini 4 Hydrogen (High), `pro` → Gemini 4 Hydrogen (XHigh). Para um modelo exato, só o `swarm`.
- **omp:** `task.agentModelOverrides[nome]` → `model` do agente → modelo da sessão. Papéis (`@smol`, `@task`) vêm de `modelRoles` no `config.yml`; agente do usuário com o mesmo nome substitui o nativo.

## Verificação

```sh
ls ~/.claude/agents ~/.gemini/config/agents ~/.omp/agent/agents
grep -n CLAUDE_CODE_SUBAGENT_MODEL ~/.claude/settings.json
grep -n 'macos-setup:subagent-models' ~/.agents/AGENTS.md
omp config get modelRoles
```

Testes de ponta a ponta feitos em 2026-12-08, pedindo para delegar "onde está definido o Stop hook do checklist":

| Agente | Como foi testado | Modelo do subagente |
|---|---|---|
| Claude Code | `claude -p --output-format stream-json --verbose` | `claude-haiku-5-5` (Explore) |
| Codex | `codex exec --json`, sem citar modelo no pedido | `gpt-6-luna`, `fork_turns: "none"` (seguiu o `AGENTS.md`) |
| Antigravity | `agy --output-format stream-json -p` | Gemini 3.5 Flash Lite (explorer) |
| omp | `omp --mode json -p` | Não verificado: no modo `-p` ele não delegou, nem pedindo o `task` |

Numa sessão interativa do Claude Code, rode `/tasks` durante uma delegação: a linha do subagente mostra o modelo.

## Pontos de atenção

- O `gpt-6-luna` respondeu `agents/apply.sh` (onde o hook é registrado) em vez de `agents/hooks/turn-checklist.py` (onde ele é definido) nos testes do Codex. É o risco conhecido do modelo barato: o agente principal precisa conferir a resposta.
- No Antigravity, o tier depende da conta. Se o Flash Lite deixar de existir nela, o `explorer` passa a outro modelo sem aviso; refaça o teste acima.

## Passos manuais

Nenhum. Abra sessões novas dos agentes para carregar as mudanças.

## Histórico

- 2026-12-08: criado. Claude Code 2.1.339, Codex 0.174.0, omp 19.4.8, agy 1.5.26. Descoberta que motivou: o `Explore` nativo do Claude Code deixou de usar Haiku e passou a herdar o modelo da sessão. No Codex, testei antes `~/.codex/agents/*.toml` e `[agents] default_subagent_model`; o v2 ignorou os dois, e ficou só a regra no `AGENTS.md`.
