#!/bin/zsh
# Aplica as configurações compartilhadas dos agentes (README, seção "Configuração dos agentes").
# Rode DEPOIS de instalar e logar nos agentes. Pode rodar de novo: é idempotente.
#   1. Checklist de fechamento: Stop hook no Claude Code, Codex e Antigravity + extensão no omp.
#   2. Antigravity: skill auto-swarm e plugin Swarm ligado.
#   3. Modelos dos subagentes: busca num modelo barato, análise num intermediário (docs/modelos-dos-subagentes.md).
#      Regra em ~/.agents/AGENTS.md, agentes do Claude/Antigravity/omp, papéis do omp e CLAUDE_CODE_SUBAGENT_MODEL.
# Agente que não estiver instalado é pulado. Cada config alterada ganha um backup .bak-<timestamp>.
set -euo pipefail
here="${0:A:h}"
orca_profiles="$HOME/Library/Application Support/orca/claude-profiles"

echo "==> Checklist de fechamento: script compartilhado"
mkdir -p "$HOME/.agents/hooks"
cp "$here/hooks/turn-checklist.py" "$HOME/.agents/hooks/turn-checklist.py"
chmod +x "$HOME/.agents/hooks/turn-checklist.py"

if [ -d "$HOME/.omp/agent" ]; then
  echo "==> omp: extensão"
  mkdir -p "$HOME/.omp/agent/extensions"
  cp "$here/omp/turn-checklist.ts" "$HOME/.omp/agent/extensions/turn-checklist.ts"
else
  echo "    omp não encontrado (~/.omp/agent): pulei."
fi

if [ -d "$HOME/.gemini/config" ]; then
  echo "==> Antigravity: skill auto-swarm"
  mkdir -p "$HOME/.gemini/config/skills"
  rm -rf "$HOME/.gemini/config/skills/auto-swarm"
  cp -R "$here/antigravity/skills/auto-swarm" "$HOME/.gemini/config/skills/auto-swarm"
fi

echo "==> Modelos dos subagentes: regra em ~/.agents/AGENTS.md (lida pelos quatro agentes)"
/usr/bin/python3 -I - "$here/shared/subagent-models.md" "$HOME/.agents/AGENTS.md" <<'EOF'
import os, re, shutil, sys, time
src, dst = sys.argv[1], sys.argv[2]
start, end = "<!-- macos-setup:subagent-models -->", "<!-- /macos-setup:subagent-models -->"
block = f"{start}\n{open(src, encoding='utf-8').read().strip()}\n{end}\n"
text = open(dst, encoding="utf-8").read() if os.path.exists(dst) else ""
if start in text:
    new = re.sub(re.escape(start) + r".*?" + re.escape(end) + r"\n?", lambda _: block, text, flags=re.S)
else:
    new = text.rstrip("\n") + ("\n\n" if text.strip() else "") + block
if new != text:
    if text:
        shutil.copy2(dst, f"{dst}.bak-{time.strftime('%Y%m%d-%H%M%S')}")
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    open(dst, "w", encoding="utf-8").write(new)
print(f"    {dst}: bloco ok")
EOF

echo "==> Modelos dos subagentes: arquivos dos agentes"
if [ -d "$HOME/.claude" ]; then
  mkdir -p "$HOME/.claude/agents"
  cp "$here"/claude/agents/*.md "$HOME/.claude/agents/"
  echo "    Claude Code: ~/.claude/agents"
  # Perfis do Orca usam outro CLAUDE_CONFIG_DIR; ligamos a pasta de agentes à global, como o Orca faz com skills.
  for p in "$orca_profiles"/*/home(N); do
    if [ ! -e "$p/agents" ]; then
      ln -s "$HOME/.claude/agents" "$p/agents"
    elif [ ! -L "$p/agents" ]; then
      cp "$here"/claude/agents/*.md "$p/agents/"
    fi
    echo "    Claude Code (perfil do Orca): ${p#$HOME/}/agents"
  done
fi
if [ -d "$HOME/.omp/agent" ]; then
  mkdir -p "$HOME/.omp/agent/agents"
  cp "$here"/omp/agents/*.md "$HOME/.omp/agent/agents/"
  echo "    omp: ~/.omp/agent/agents"
  current="$(omp config get modelRoles 2>/dev/null || echo '{}')"
  roles="$(/usr/bin/python3 -I -c 'import json,sys
r = json.loads(sys.argv[1] or "{}")
r.update({"smol": "openai-codex/gpt-6-luna", "task": "openai-codex/gpt-6.2-sol"})
print(json.dumps(r))' "$current")"
  if [ "$roles" != "$current" ]; then
    cp "$HOME/.omp/agent/config.yml" "$HOME/.omp/agent/config.yml.bak-$(date +%Y%m%d-%H%M%S)"
    omp config set modelRoles "$roles" >/dev/null
  fi
  echo "    omp: modelRoles = $(omp config get modelRoles)"
fi
if [ -d "$HOME/.gemini/config" ]; then
  mkdir -p "$HOME/.gemini/config/agents"
  cp "$here"/antigravity/agents/*.md "$HOME/.gemini/config/agents/"
  echo "    Antigravity: ~/.gemini/config/agents"
fi

/usr/bin/python3 -I - <<'EOF'
import json, os, shutil, time

HOME = os.path.expanduser("~")
CMD = '/usr/bin/python3 "$HOME/.agents/hooks/turn-checklist.py" '
TS = time.strftime("%Y%m%d-%H%M%S")


def load(path):
    if not os.path.exists(path):
        return {}
    try:
        with open(path, encoding="utf-8-sig") as f:
            return json.load(f)
    except ValueError as e:
        print(f"    {path} não é JSON válido ({e}); não mexi nele.")
        return None


def save(path, data):
    if os.path.exists(path):
        shutil.copy2(path, f"{path}.bak-{TS}")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
        f.write("\n")


def ours(group):
    return any("turn-checklist" in h.get("command", "") for h in group.get("hooks", []))


def add_stop_group(path, harness, extra):
    data = load(path)
    if data is None:
        return
    stop = data.setdefault("hooks", {}).setdefault("Stop", [])
    stop[:] = [g for g in stop if not ours(g)]
    stop.append({"hooks": [{"type": "command", "command": CMD + harness, "timeout": 10, **extra}]})
    save(path, data)
    print(f"    {path}: Stop hook ok")


def set_subagent_model(path):
    data = load(path)
    if data is None:
        return
    env = data.setdefault("env", {})
    if env.get("CLAUDE_CODE_SUBAGENT_MODEL") != "sonnet":
        env["CLAUDE_CODE_SUBAGENT_MODEL"] = "sonnet"
        save(path, data)
    print(f"    {path}: CLAUDE_CODE_SUBAGENT_MODEL=sonnet")


if os.path.isdir(f"{HOME}/.claude"):
    print("==> Claude Code")
    add_stop_group(f"{HOME}/.claude/settings.json", "claude", {})
    set_subagent_model(f"{HOME}/.claude/settings.json")
    profiles = f"{HOME}/Library/Application Support/orca/claude-profiles"
    if os.path.isdir(profiles):
        for name in sorted(os.listdir(profiles)):
            path = f"{profiles}/{name}/home/settings.json"
            if os.path.exists(path):
                set_subagent_model(path)
else:
    print("    Claude Code não encontrado (~/.claude): pulei.")

if os.path.isdir(f"{HOME}/.codex"):
    print("==> Codex")
    add_stop_group(f"{HOME}/.codex/hooks.json", "codex", {"statusMessage": "Checklist de fechamento"})
    print("    Falta confiar no hook: abra o Codex e use /hooks.")
else:
    print("    Codex não encontrado (~/.codex): pulei.")

cfg_dir = f"{HOME}/.gemini/config"
if os.path.isdir(cfg_dir):
    print("==> Antigravity")
    path = f"{cfg_dir}/hooks.json"
    data = load(path)
    if data is not None:
        # Formato do agy: grupos com nome, cada um com eventos -> lista de handlers.
        data["turn-checklist"] = {"Stop": [{"type": "command", "command": CMD + "antigravity", "timeout": 10}]}
        save(path, data)
        print(f"    {path}: Stop hook ok")
    path = f"{cfg_dir}/config.json"
    data = load(path)
    if data is not None and os.path.exists(path):
        swarm = data.setdefault("plugins", {}).setdefault("swarm", {})
        if swarm.get("enabled") is not True:
            swarm["enabled"] = True
            save(path, data)
        print(f"    {path}: plugin Swarm ligado")
    elif data is not None:
        print("    config.json ainda não existe: abra o agy uma vez, faça login e rode este script de novo.")
else:
    print("    Antigravity não encontrado (~/.gemini/config): pulei.")
EOF

echo "Pronto. Abra sessões novas dos agentes para carregar as mudanças."
