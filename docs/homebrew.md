# Homebrew (+ Homebrew.app)

> **Categoria:** gerenciador de pacotes · **Instalação:** `bootstrap.sh brew` · **Precisa do humano:** senha no instalador

## Por que usamos

Instala e atualiza quase tudo deste setup (CLIs, apps, fontes) a partir de um arquivo só, o [`Brewfile`](../Brewfile).

## Pontos positivos

- O `brew bundle` torna o setup declarativo e repetível.
- Os casks cobrem a maior parte dos apps e atualizam com `brew upgrade`.
- O Homebrew.app (`homebrew-app`) é a interface gráfica oficial, para ver e atualizar pacotes sem terminal.
- Os taps de terceiros (Stripe, Kiri, Orca, AXe) entram do mesmo jeito.

## Alternativas para reavaliar

| Alternativa | Quando faria sentido trocar |
|---|---|
| MacPorts | Se precisar de pacotes que o Homebrew não tem |
| Nix + nix-darwin | Se quiser o sistema inteiro declarativo e reproduzível |

## Instalação (como está no Mac de referência)

```sh
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
brew bundle --file=Brewfile
```

No Mac de referência a versão é 7.x, em `/opt/homebrew`.

## Configuração

- **Taps que exigem confiança:** o Homebrew 7 pede `brew trust` para alguns taps. Hoje o `can1357/tap` (do [omp](omp.md)) está sem confiança e gera um aviso a cada comando.
- **Ver o que está fora do Brewfile:** `brew bundle cleanup --file=Brewfile`. Ele só lista; para remover, adicione `--force`.

## Verificação

```sh
brew doctor
brew bundle check --file=Brewfile --verbose
```

## Passos manuais

Digitar a senha de administrador no Terminal.app durante a instalação do Homebrew e dos casks que usam `.pkg`.

## Histórico

- 2026-12-05: documentado.
