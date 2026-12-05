#!/bin/zsh
# Ajustes do macOS que fogem do padrão. No Mac de referência só este foi alterado;
# Dock, Finder, teclado e trackpad estão no padrão de fábrica.
set -euo pipefail

# Tecla 🌐/Fn: "Não Fazer Nada". O Fn fica com o Karabiner + Wispr Flow (docs/karabiner.md).
defaults write com.apple.HIToolbox AppleFnUsageType -int 0

echo "Ajustes aplicados. Se a tecla 🌐 não mudar na hora, faça logout e login."
