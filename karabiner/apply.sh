#!/bin/zsh
# Ativa a regra do Fn (tocar = emojis, segurar = Wispr Flow) no perfil selecionado do Karabiner.
# Rode DEPOIS de instalar o Karabiner-Elements e aprovar o driver. Ver docs/karabiner.md.
set -euo pipefail
here="${0:A:h}"
assets="$HOME/.config/karabiner/assets/complex_modifications"
cfg="$HOME/.config/karabiner/karabiner.json"

mkdir -p "$assets"
cp "$here/wispr-fn.json" "$assets/wispr-fn.json"
[ -f "$cfg" ] && cp "$cfg" "$cfg.bak-$(date +%s)"

/usr/bin/python3 -I - "$assets/wispr-fn.json" "$cfg" <<'EOF'
import json, os, sys
rule_file, p = sys.argv[1], sys.argv[2]
rule = json.load(open(rule_file))["rules"][0]
cfg = json.load(open(p)) if os.path.exists(p) else {"profiles": [{"name": "Default profile", "selected": True}]}
prof = next((x for x in cfg["profiles"] if x.get("selected")), cfg["profiles"][0])
rules = prof.setdefault("complex_modifications", {}).setdefault("rules", [])
rules[:] = [r for r in rules if not r.get("description", "").startswith("Fn: tocar")] + [rule]
os.makedirs(os.path.dirname(p), exist_ok=True)
json.dump(cfg, open(p, "w"), indent=2, ensure_ascii=False)
print("Regras ativas:", [r["description"] for r in rules])
EOF
