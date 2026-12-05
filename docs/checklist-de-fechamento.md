# Checklist de fechamento

> **Categoria:** configuração dos agentes (Stop hook) · **Instalação:** `agents/apply.sh` · **Precisa do humano:** confiar no hook no Codex (`/hooks`)

## Por que usamos

Agentes costumam entregar dizendo "pronto" mesmo quando pularam um item, quando algo falhou no caminho ou quando deram algo como certo sem conferir. O checklist faz o agente prestar contas no fim de cada tarefa, sem eu precisar pedir.

Ao fim de todo turno em que o agente usou ferramentas, um hook pede **uma vez**:

> Antes de entregar, confira o pedido do usuário item por item. Se algo do pedido ficou por fazer e você consegue fazer agora, faça antes de entregar. Depois termine a resposta com:
>
> - **Pulei:** o que foi pedido e não fiz, e por quê.
> - **Falhou:** o que tentei e não deu certo, com o erro.
> - **Assumi sem checar:** o que dei como certo sem conferir na fonte.

O texto exato fica em [`agents/hooks/turn-checklist.py`](../agents/hooks/turn-checklist.py) (`REASON`) e em [`agents/omp/turn-checklist.ts`](../agents/omp/turn-checklist.ts) (`TEXT`). Os dois precisam continuar iguais.

**Origem:** uma thread no X em dez/2026. A ideia original foi do Mayk Brito: terminar todo prompt com "liste o que você pulou, o que falhou e o que assumiu sem checar". O Eduardo Machado sugeriu automatizar isso com um hook. O Lucas Cappellanes escreveu a versão da instrução usada aqui.

## Pontos positivos

- Funciona nos quatro agentes do Mac com uma configuração só.
- O próprio agente costuma achar e fazer o que faltou antes de entregar.
- Respostas simples, sem ferramentas, não disparam o checklist: só turnos que fizeram trabalho.
- Pede uma vez por turno, com três travas contra loop (ver abaixo).
- Desliga por sessão com `TURN_CHECKLIST=off`.

## Alternativas para reavaliar

| Alternativa | Quando faria sentido trocar |
|---|---|
| Só instrução no `AGENTS.md` / `CLAUDE.md` / `GEMINI.md`, sem hook | Se o custo da resposta extra incomodar. O agente esquece mais, mas não gasta um turno a mais |
| Iterar até tudo estar feito (o hook avalia a resposta e pede de novo, com limite de N rodadas) | Se o checklist mostrar com frequência itens em "Pulei" que o agente poderia ter feito. Exige um avaliador (LLM ou regras) e um limite firme, senão vira loop |
| Hook de tipo `prompt` ou `agent` do próprio harness (um LLM julga se a tarefa acabou) | Quando os harnesses suportarem isso no evento de fim de turno de forma estável |
| Recurso nativo de "verificação ao final" do harness | Se algum agente lançar isso pronto, vale trocar o hook por ele |

## Instalação (como está no Mac de referência)

Depois de instalar e logar nos agentes:

```sh
./agents/apply.sh
```

O script é idempotente e pula o agente que não estiver instalado. Ele faz isto:

| Agente | Arquivo | O que entra |
|---|---|---|
| (todos) | `~/.agents/hooks/turn-checklist.py` | O script compartilhado |
| Claude Code | `~/.claude/settings.json` | Grupo em `hooks.Stop` chamando o script com `claude` |
| Codex | `~/.codex/hooks.json` | Grupo em `hooks.Stop` chamando o script com `codex` |
| Antigravity | `~/.gemini/config/hooks.json` | Grupo nomeado `turn-checklist` com evento `Stop` |
| omp | `~/.omp/agent/extensions/turn-checklist.ts` | Extensão no evento `agent_end` |

Cada config alterada ganha um backup `.bak-<timestamp>`. Os hooks que já existiam, como os do Orca, ficam intactos.

## Configuração

### Como cada harness funciona

| Harness | Evento | Trava "já continuei" | Como pede para continuar |
|---|---|---|---|
| Claude Code | `Stop` | `stop_hook_active` | `{"decision":"block","reason":…}` |
| Codex | `Stop` | `stop_hook_active` | `{"decision":"block","reason":…}`. O `reason` vira um novo prompt de usuário |
| Antigravity (`agy`) | `Stop` | `continuationActive` (**não funcionou**, ver abaixo) | `{"decision":"continue","reason":…}`. O `reason` entra como mensagem de sistema |
| omp | `agent_end` (extensão TS) | flag em memória + texto na própria mensagem | `pi.sendUserMessage(...)` |

### Quando o checklist **não** é pedido

- O turno não usou nenhuma ferramenta (pergunta e resposta simples).
- O checklist já foi pedido neste turno. Essa é a trava principal.
- A última resposta já tem "Assumi sem checar".
- O turno terminou por erro, cancelamento ou limite. No Antigravity, só pede quando `terminationReason` é `NO_TOOL_CALL`.
- omp em modo sem interface (`-p`, subagentes): `ctx.hasUI === false`.
- `TURN_CHECKLIST=off` no ambiente.

### As três travas contra loop

1. **Campo do harness** (`stop_hook_active` / `continuationActive`).
2. **Transcript:** o script volta do fim do transcript até a última mensagem do usuário. Se encontrar o texto "Checklist de fechamento" nesse trecho, não pede de novo.
3. **Entrada inválida:** sem payload legível, o hook libera. Ele nunca bloqueia às cegas.

**Lição aprendida:** no primeiro teste real, o Antigravity entrou em loop e pediu o checklist 10 vezes seguidas. O `continuationActive` não estava vindo como `true` na continuação. A trava 2, pelo transcript, resolveu: no reteste o checklist foi pedido exatamente uma vez. Não confie só no campo do harness.

### Formatos de transcript (para manter o detector)

- **Claude Code:** JSONL. `type:"assistant"` com `content[].type == "tool_use"`. O turno começa num `type:"user"` sem `tool_result`.
- **Codex:** JSONL. `type:"response_item"` com `payload.type` em `function_call`, `custom_tool_call`… O turno começa em `event_msg` com `user_message` ou `task_started`.
- **Antigravity:** `brain/<conversa>/.system_generated/logs/transcript.jsonl`. `type:"PLANNER_RESPONSE"` com `tool_calls`. O turno começa em `type:"USER_INPUT"` (`source:"USER_EXPLICIT"`). A documentação dele avisa que o formato pode mudar.

## Verificação

Teste com dados simulados, sem gastar modelo. O primeiro comando deve imprimir `{}` (a trava funciona) e o segundo, `{"decision": ""}`:

```sh
echo '{"stop_hook_active":true}' | /usr/bin/python3 ~/.agents/hooks/turn-checklist.py claude
echo '{"continuationActive":true}' | /usr/bin/python3 ~/.agents/hooks/turn-checklist.py antigravity
jq '.hooks.Stop[].hooks[].command' ~/.claude/settings.json ~/.codex/hooks.json | grep turn-checklist
jq '.["turn-checklist"]' ~/.gemini/config/hooks.json
ls ~/.omp/agent/extensions/turn-checklist.ts
```

Teste real (gasta um pouco de modelo). A resposta deve terminar com Pulei / Falhou / Assumi sem checar, **uma vez só**:

```sh
mkdir -p /tmp/checklist-test && cd /tmp/checklist-test && touch a b
agy -p "Rode ls neste diretório e me diga quantos arquivos existem."
```

## Passos manuais

- **Codex:** abrir o Codex e usar `/hooks` para revisar e confiar no hook novo. Enquanto ele não for confiado, o Codex não roda o hook. Ao mudar o comando, ele pede para confiar de novo.
- Abrir sessões novas dos agentes depois do `apply.sh`.

## Pontos de atenção

- **Custo:** turnos com ferramentas ganham uma resposta extra.
- **Orca:** ele também escreve nos mesmos arquivos de hooks. Se o checklist sumir depois de uma atualização do Orca, rode `./agents/apply.sh` de novo.
- **Claude Code:** num turno em que o próprio agente escreveu o texto "Checklist de fechamento", por exemplo editando este hook, a trava 2 libera e o checklist não aparece. É esperado.
- **omp:** a extensão foi testada com um `pi` simulado. O formato de `agent_end.messages` veio do binário do omp 19.4.

## Histórico

- 2026-12-05: criado. Instalado no Claude Code, Codex, Antigravity e omp. Loop no Antigravity corrigido com a trava pelo transcript.
