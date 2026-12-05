#!/bin/zsh
# bootstrap.sh — prepara um Mac zerado. Pode rodar de novo: cada passo pula o que já existe.
#
#   ./bootstrap.sh            todos os passos, em ordem
#   ./bootstrap.sh <passo>    só um passo: clt | brew | bundle | shell | mise | karabiner | macos | bin
#
# Rode no Terminal.app: Homebrew e alguns casks pedem senha de administrador.
# Os passos que só um humano faz estão em docs/manual-steps.md.
set -euo pipefail
cd "${0:A:h}"
REPO="$PWD"

say()  { print -P "\n%F{blue}==>%f %B$1%b"; }
skip() { print -P "    %F{8}já feito: $1%f"; }

step_clt() {
  say "Xcode Command Line Tools"
  if xcode-select -p >/dev/null 2>&1; then skip "$(xcode-select -p)"; return; fi
  xcode-select --install || true
  echo "    Conclua a janela de instalação e rode ./bootstrap.sh de novo."; exit 0
}

step_brew() {
  say "Homebrew"
  if [ -x /opt/homebrew/bin/brew ]; then skip "brew"; else
    /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
  fi
  eval "$(/opt/homebrew/bin/brew shellenv)"
}

step_bundle() {
  say "Brewfile (CLIs, apps e App Store)"
  eval "$(/opt/homebrew/bin/brew shellenv)"
  if ! mas account >/dev/null 2>&1; then
    echo "    Aviso: entre na App Store antes, senão os itens 'mas' falham (docs/app-store.md)."
  fi
  brew bundle --file="$REPO/Brewfile" || echo "    Algum item falhou: rode 'brew bundle check --file=Brewfile --verbose'."
}

step_shell() {
  say "Oh My Zsh + .zshrc"
  if [ -d "$HOME/.oh-my-zsh" ]; then skip "Oh My Zsh"; else
    RUNZSH=no CHSH=no KEEP_ZSHRC=yes sh -c "$(curl -fsSL https://raw.githubusercontent.com/ohmyzsh/ohmyzsh/master/tools/install.sh)"
  fi
  if [ -f "$HOME/.zshrc" ] && ! cmp -s "$HOME/.zshrc" "$REPO/dotfiles/zshrc"; then
    cp "$HOME/.zshrc" "$HOME/.zshrc.bak-$(date +%s)"; echo "    Backup do .zshrc anterior criado."
  fi
  cp "$REPO/dotfiles/zshrc" "$HOME/.zshrc"
  mkdir -p "$HOME/.config/git"
  cp "$REPO/dotfiles/git/ignore" "$HOME/.config/git/ignore"
}

step_mise() {
  say "mise (Node, Bun, Python, Rust)"
  mkdir -p "$HOME/.config/mise"
  cp "$REPO/dotfiles/mise/config.toml" "$HOME/.config/mise/config.toml"
  /opt/homebrew/bin/mise install
}

step_karabiner() {
  say "Karabiner: regra do Fn"
  if [ ! -d "/Applications/Karabiner-Elements.app" ]; then
    echo "    Karabiner não instalado. Rode o passo bundle primeiro."; return
  fi
  "$REPO/karabiner/apply.sh"
  echo "    Aprove o driver: docs/karabiner.md, seção 'Passos manuais'."
}

step_macos() { say "Ajustes do macOS"; "$REPO/macos/defaults.sh"; }

step_bin() {
  say "Scripts próprios em ~/.local/bin"
  mkdir -p "$HOME/.local/bin"
  for f in "$REPO"/bin/*; do cp "$f" "$HOME/.local/bin/"; chmod +x "$HOME/.local/bin/${f:t}"; done
}

all=(clt brew bundle shell mise karabiner macos bin)
if [ $# -gt 0 ]; then
  for s in "$@"; do "step_$s"; done
else
  for s in $all; do "step_$s"; done
  say "Pronto. Agora siga docs/manual-steps.md e depois as instalações fora do Homebrew (README)."
fi
