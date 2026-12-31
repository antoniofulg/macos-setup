# CLAUDE.md global

> **Categoria:** configuração dos agentes · **Instalação:** `./agents/apply.sh` · **Precisa do humano:** nada

## Por que usamos

O `~/.claude/CLAUDE.md` é um arquivo próprio, e não um link para o `~/.agents/AGENTS.md`. Ele importa as regras compartilhadas com `@~/.agents/AGENTS.md` e acrescenta abaixo as regras que só servem ao Claude Code. Assim os outros agentes não leem instruções que não se aplicam a eles.

## Pontos positivos

- As regras compartilhadas continuam num lugar só: o `~/.agents/AGENTS.md`.
- Regras do Claude Code não gastam contexto no Codex, no Antigravity nem no omp.
- Os perfis do Orca importam `@~/.claude/CLAUDE.md`, então herdam as duas partes sem cópia.

## Alternativas para reavaliar

| Alternativa | Quando faria sentido trocar |
|---|---|
| Link para o `~/.agents/AGENTS.md` (como era) | Se não houver mais regra exclusiva do Claude Code |
| `~/.claude/rules/*.md` | Se as regras do Claude crescerem e valer separar por assunto |

## Instalação (como está no Mac de referência)

O `apply.sh` copia [`agents/claude/CLAUDE.md`](../agents/claude/CLAUDE.md) para `~/.claude/CLAUDE.md`. Se encontrar o link antigo, troca pelo arquivo. Se encontrar um arquivo diferente, guarda um backup `.bak-<timestamp>` antes.

```sh
./agents/apply.sh
```

## Configuração

Edite [`agents/claude/CLAUDE.md`](../agents/claude/CLAUDE.md) e rode o script de novo; não edite só a cópia em `~`. Regras para todos os agentes vão em `agents/shared/`, como bloco marcado do `~/.agents/AGENTS.md`.

Regras atuais exclusivas do Claude Code:

- **Shell file removal:** o Claude Code pergunta antes de um `rm` cujo alvo ele não consegue resolver (por exemplo `cd pasta; rm captures/*`), mesmo no modo de permissões liberadas. Nenhuma regra de `allow` nem hook desliga essa pergunta; só a variável `CLAUDE_CODE_EVEN_MORE_DANGEROUSLY_SKIP_PERMISSIONS`, que libera qualquer `rm`, inclusive `rm -rf ~`. A regra faz o agente escrever o `rm` com caminho absoluto, sem `cd` junto. Fonte: [permission modes](https://code.claude.com/docs/en/permission-modes.md).

## Verificação

```sh
test -f ~/.claude/CLAUDE.md && ! test -L ~/.claude/CLAUDE.md && head -1 ~/.claude/CLAUDE.md
# esperado: @~/.agents/AGENTS.md
```

## Passos manuais

Nenhum.

## Histórico

- 2026-12-11: `~/.claude/CLAUDE.md` deixa de ser link e passa a importar o `~/.agents/AGENTS.md`, com a primeira regra exclusiva do Claude Code (remoção de arquivos no shell).
