# Caveman (skill e modo de concisão)

> **Categoria:** configuração dos agentes (skill + regra global) · **Instalação:** `skills.sh` + `./agents/apply.sh` · **Precisa do humano:** nada

## Por que usamos

Enquanto o [RTK](rtk.md) encurta as **saídas de comandos**, o **Caveman** (`JuliusBrussee/caveman`) encurta as **respostas do agente**: resposta primeiro, sem cumprimentos, rodeios ou fechamentos, mantendo código, caminhos, comandos, números e erros literais — e respeitando o idioma do usuário (inclusive português).

## Pontos positivos

- Markdown puro (`SKILL.md` + bloco no `AGENTS.md`), sem binário, daemon nem dependência em runtime.
- Instalado via `skills.sh` em `~/.agents/skills/caveman` (canônico), sem symlinks redundantes nos agentes que já leem essa pasta.
- Ativo por padrão via bloco `<!-- macos-setup:caveman -->` em `~/.agents/AGENTS.md` (derivado de `src/rules/caveman-activate.md` do repositório oficial); desligável na sessão com `"stop caveman"` ou `"normal mode"`.
- Volta automaticamente para prosa normal em avisos de segurança, confirmações irreversíveis, explicações quando o usuário está confuso, código/docs/commits/PRs, perguntas ao usuário e hooks do harness (compatível com o [Checklist de fechamento](checklist-de-fechamento.md)).
- Instalada **somente a skill**, sem o `install.sh` completo — não conflita com nossos subagentes `investigator` ([Modelos dos subagentes](modelos-dos-subagentes.md)), com a `statusline.sh` do Claude nem com o [RTK](rtk.md).
- Licença Apache-2.0.

## Alternativas para reavaliar

| Alternativa | Quando faria sentido trocar |
|---|---|
| `ultracave` (skill irmã do mesmo repo) | Se quiser compressão mais agressiva (fragmentos sem gramática); no benchmark do repo (`v3.1.0`), `caveman` reduziu ~3% em relação a `"Answer concisely."`, enquanto `ultracave` reduziu ~35% |
| Deixar só sob demanda (remover bloco do `AGENTS.md`) | Se preferir respostas normais por padrão e ativar manualmente com `/caveman` |
| `caveman-commit` / `caveman-review` / `caveman-compress` | Se quiser aplicar o mesmo estilo em commits, revisões de PR ou compactação de `.md` |
| Instalador completo (`install.sh` do `JuliusBrussee/caveman`) | Só se deixar de usar RTK e quiser adotar o ecossistema completo (subagentes Cavecrew, badge na statusline e hooks de persistência) |

## Instalação (como está no Mac de referência)

```sh
./agents/apply.sh
```

Por baixo dos panos, o script chama o `skills.sh` (com `env -u` para o `CLAUDE_CONFIG_DIR`/`CODEX_HOME` do Orca não desviar o destino):

```sh
env -u CLAUDE_CONFIG_DIR -u CODEX_HOME bunx skills add juliusbrussee/caveman --skill caveman -g -y -a codex -a claude-code
```

Passar `-a codex -a claude-code` faz o `skills.sh` gravar a cópia canônica em `~/.agents/skills/caveman` (`universal`) e criar automaticamente o symlink relativo `~/.claude/skills/caveman -> ../../.agents/skills/caveman`.

Versão de referência do repositório: `v5.1.0` (`JuliusBrussee/caveman`).

## Configuração

### Descoberta da skill

- **Codex (global e Orca):** lê `~/.agents/skills/` nativamente (sem symlink em `~/.codex/skills`).
- **Antigravity (`agy` 1.5.26):** lê `~/.agents/skills/` nativamente (se alguma versão futura exigir link, rode com `-a antigravity`).
- **omp:** lê `~/.agents/skills/` nativamente (`skills.enableAgentsUser = true`).
- **Claude Code:** usa o symlink relativo `~/.claude/skills/caveman -> ../../.agents/skills/caveman` criado pelo `skills.sh` (perfis do Orca já têm `skills` como symlink para `~/.claude/skills`).

### Ativação padrão (`AGENTS.md`)

O `agents/apply.sh` injeta [`agents/shared/caveman-mode.md`](../agents/shared/caveman-mode.md) no bloco `<!-- macos-setup:caveman -->` de `~/.agents/AGENTS.md` (lido pelos quatro agentes).

### Modos (v5.1.0)

Desde a v5, os modos antigos **`lite` e `full` foram unificados** em `caveman`:

| Modo atual | Comando | Mapeamento legado | Estilo |
|---|---|---|---|
| `caveman` (padrão) | `/caveman` | `lite`, `full` | Resposta primeiro, sem rodeios, frases legíveis (≤20 palavras por ideia), fatos intactos |
| `ultracave` | `/ultracave` (`/caveman ultra`) | `ultra` | Gramática removida: fragmentos, uma palavra quando basta, cada fato uma vez (skill separada) |
| `megacave` | `/megacave` (`/caveman wenyan`) | `wenyan*` | Chinês clássico (文言文) com termos técnicos literais (skill separada) |

Para desligar na sessão: `"stop caveman"` ou `"normal mode"`.

## Verificação

```sh
env -u CLAUDE_CONFIG_DIR -u CODEX_HOME bunx skills list -g | grep -A1 caveman
ls -la ~/.agents/skills/caveman/SKILL.md ~/.claude/skills/caveman
grep -n 'macos-setup:caveman' ~/.agents/AGENTS.md
```

Para atualizar depois:

```sh
env -u CLAUDE_CONFIG_DIR -u CODEX_HOME bunx skills update -g
```

## Passos manuais

Nenhum. Abra sessões novas dos agentes para carregar a skill e o bloco do `AGENTS.md`.

## Histórico

- 2026-12-08: instalada somente a skill `juliusbrussee/caveman` (`v5.1.0`) via `skills.sh` em `~/.agents/skills/caveman` + symlink relativo apenas no Claude Code, com bloco oficial `caveman-mode.md` ativo em `~/.agents/AGENTS.md`.
