# Shell: zsh + Oh My Zsh + Starship

> **Categoria:** terminal · **Instalação:** `bootstrap.sh shell` + Brewfile · **Precisa do humano:** nada

## Por que usamos

Um shell produtivo sem muita configuração:
- **Oh My Zsh:** dá os aliases do git e o sistema de completions.
- **Starship:** desenha o prompt (branch, versão do runtime, status).
- **zsh-autosuggestions:** sugere comandos a partir do histórico.
- **zsh-syntax-highlighting:** colore o comando enquanto tu digita.

## Pontos positivos

- **Starship é rápido** (feito em Rust) e funciona bem com o tema padrão, sem arquivo de configuração.
- **Oh My Zsh só com o plugin `git`,** sem tema. O carregamento continua leve.
- **Os dois plugins vêm do Homebrew,** então atualizam com o resto.
- **JetBrains Mono Nerd Font** traz os ícones que o Starship usa.

## Alternativas para reavaliar

| Alternativa | Quando faria sentido trocar |
|---|---|
| zinit, antidote, sheldon | Se o Oh My Zsh deixar a abertura do terminal lenta |
| Powerlevel10k | Se quiser um prompt mais configurável (está em modo de manutenção) |
| fish | Se aceitar perder a compatibilidade com POSIX em troca de bons padrões |

## Instalação (como está no Mac de referência)

```sh
brew install starship zsh-autosuggestions zsh-syntax-highlighting
brew install --cask font-jetbrains-mono-nerd-font
RUNZSH=no CHSH=no KEEP_ZSHRC=yes sh -c "$(curl -fsSL https://raw.githubusercontent.com/ohmyzsh/ohmyzsh/master/tools/install.sh)"
cp dotfiles/zshrc ~/.zshrc
```

O `./bootstrap.sh shell` faz os dois últimos passos e cria um backup do `.zshrc` anterior.

## Configuração

- O [`dotfiles/zshrc`](../dotfiles/zshrc) é a fonte de verdade. A ordem importa: o mise vem depois do Oh My Zsh, e o syntax-highlighting vem por último.
- O Starship usa o tema padrão. Não existe `~/.config/starship.toml`.
- O gitignore global fica em `~/.config/git/ignore` ([`dotfiles/git/ignore`](../dotfiles/git/ignore)). Ele ignora `**/.claude/settings.local.json`.
- **Instaladores escrevem no `.zshrc`:** Kiri, Bun e Antigravity acrescentam linhas. Depois de instalar algo, rode `diff ~/.zshrc dotfiles/zshrc` e traga o que for útil.
- Configure a fonte do terminal como "JetBrains Mono Nerd Font" para os ícones aparecerem.

## Verificação

```sh
zsh -i -c 'echo $ZSH; command -v starship; echo ok'
```

## Histórico

- 2026-12-05: documentado.
