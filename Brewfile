# Brewfile — tudo que o Homebrew instala.
# Uso: brew bundle --file=Brewfile
# Alguns casks (Karabiner) pedem senha de administrador: rode no Terminal.app, não por um agente.
# Cada item tem um handoff em docs/.

# ---------------------------------------------------------------- Taps
tap "cameroncooke/axe"       # docs/axe.md
tap "libracoder/kiri"        # docs/kiri.md
tap "stripe/stripe-cli"      # docs/stripe-cli.md
tap "stablyai/orca"          # docs/orca.md (o cask "orca" sem tap é outro app, do Plotly)
# tap "can1357/tap"          # omp: o tap exige `brew trust` (docs/omp.md)

# ---------------------------------------------------------------- Shell
brew "starship"                         # docs/shell.md
brew "zsh-autosuggestions"              # docs/shell.md
brew "zsh-syntax-highlighting"          # docs/shell.md
cask "font-jetbrains-mono-nerd-font"    # docs/shell.md

# ---------------------------------------------------------------- Dev
brew "gh"                               # docs/git-github.md
brew "mise"                             # docs/mise.md
brew "mas"                              # docs/app-store.md
brew "ninja"                            # docs/build-tools.md
brew "railway"                          # docs/railway.md
brew "rtk"                              # docs/rtk.md
brew "stripe/stripe-cli/stripe"         # docs/stripe-cli.md
cask "libracoder/kiri/kiri"             # docs/kiri.md (substitui o Docker Desktop)
cask "homebrew-app"                     # docs/homebrew.md (interface gráfica oficial)
cask "stablyai/orca/orca"               # docs/orca.md
cask "tailscale-app"                    # docs/tailscale.md (pede sudo)

# ---------------------------------------------------------------- Mobile
brew "cameroncooke/axe/axe"             # docs/axe.md
cask "android-studio"                   # docs/android.md
cask "android-commandlinetools"         # docs/android.md
# brew "openjdk@17"                     # docs/android.md: instalado no Mac de referência, mas nada usa

# ---------------------------------------------------------------- Produtividade
cask "wispr-flow"                       # docs/wispr-flow.md
cask "karabiner-elements"               # docs/karabiner.md (pede sudo)
cask "google-chrome"                    # docs/google-chrome.md
cask "crest-browser"                    # docs/crest.md (o cask "crest" é outro app)
cask "whatsapp"                         # docs/whatsapp.md

# ---------------------------------------------------------------- App Store (precisa estar logado na App Store)
mas "Xcode", id: 497799835              # docs/app-store.md
mas "Keynote", id: 361285480
mas "Numbers", id: 361304891
mas "Pages", id: 361309726
mas "GarageBand", id: 682658836
mas "iMovie", id: 408981434
