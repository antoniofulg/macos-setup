# Git + GitHub CLI (gh)

> **Categoria:** versionamento · **Instalação:** `brew install gh` · **Precisa do humano:** `gh auth login`

## Por que usamos

Usamos o git que vem com as Command Line Tools e o `gh` para PRs, issues e repositórios, inclusive pelos agentes.

## Pontos positivos

- O `gh` faz login pelo keyring, sem token em arquivo.
- Agentes usam o `gh` para abrir PRs e ler issues.
- O gitignore global evita commitar configs locais do Claude.

## Alternativas para reavaliar

| Alternativa | Quando faria sentido trocar |
|---|---|
| GitLab CLI (`glab`) | Se os projetos migrarem de forge |
| lazygit, GitHub Desktop | Se quiser uma interface visual para o git |

## Instalação (como está no Mac de referência)

```sh
brew install gh
mkdir -p ~/.config/git && cp dotfiles/git/ignore ~/.config/git/ignore
```

## Configuração

- O gitignore global está em [`dotfiles/git/ignore`](../dotfiles/git/ignore) e ignora `**/.claude/settings.local.json`.
- No Mac de referência não há `user.name`/`user.email` no `git config --global`. Configure no Mac novo (dados pessoais, fora deste repositório):

```sh
git config --global user.name "Seu Nome"
git config --global user.email "seu@email"
```

## Verificação

```sh
gh auth status
git config --global --list
```

## Passos manuais

Rodar `gh auth login` e configurar nome e e-mail do git.

## Histórico

- 2026-12-05: documentado.
