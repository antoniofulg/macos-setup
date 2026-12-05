# mise: Node, Bun, Python, Rust

> **Categoria:** versões de runtime · **Instalação:** `brew install mise` · **Precisa do humano:** nada

## Por que usamos

Uma ferramenta só para gerenciar as versões de todas as linguagens, no lugar de nvm, pyenv, rustup avulso e similares. Cada projeto declara a versão, e o mise troca automaticamente ao entrar na pasta.

## Pontos positivos

- **Uma ferramenta para todas as linguagens,** sem um gerenciador por linguagem.
- **Lê os arquivos que os projetos já usam:** `.nvmrc`, `.bun-version`, `.tool-versions`, `mise.toml`.
- **Rápido,** feito em Rust. Funciona por `activate` no shell e também por shims.
- **Também faz variáveis de ambiente e tarefas por projeto,** se um dia precisar.

## Alternativas para reavaliar

| Alternativa | Quando faria sentido trocar |
|---|---|
| asdf | Equivalente, mais antigo e mais lento |
| fnm, Volta | Se só Node importar |
| uv | Para Python; pode conviver com o mise, que até o usa por baixo |
| Nix, devbox | Se quiser ambientes 100% reproduzíveis por projeto |

## Instalação (como está no Mac de referência)

```sh
brew install mise
mkdir -p ~/.config/mise && cp dotfiles/mise/config.toml ~/.config/mise/config.toml
mise install
```

O `.zshrc` ativa o mise com `eval "$(/opt/homebrew/bin/mise activate zsh)"`.

## Configuração

Config global ([`dotfiles/mise/config.toml`](../dotfiles/mise/config.toml)): o Node fica em `latest` como padrão global, e o Bun é lido de arquivos de versão dos projetos (`idiomatic_version_file_enable_tools = ["bun"]`).

Versões instaladas no Mac de referência:

| Runtime | Versões | Como entrou |
|---|---|---|
| node | 26.x (`latest`) | Config global |
| bun | 1.4.x | Arquivos dos projetos |
| python | 3.12 | Projetos |
| rust | 1.99 / 1.100 | mise, usando o `~/.rustup` por baixo |

Extras do Rust: `wasm-bindgen` está em `~/.cargo/bin`. Para reinstalar: `cargo install wasm-bindgen-cli`.

Existe também `~/.bun` (completions do Bun, que o `.zshrc` carrega), mas o binário `bun` em uso vem do mise.

Se quiser Python, Bun e Rust sempre disponíveis fora de projetos:

```sh
mise use -g python@3.12 bun@latest rust@latest
```

## Verificação

```sh
mise ls
node -v && bun -v && python3 -V && rustc -V
```

## Histórico

- 2026-12-05: documentado.
