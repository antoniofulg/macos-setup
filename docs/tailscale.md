# Tailscale

> **Categoria:** rede privada (mesh VPN) / multi-máquina · **Instalação:** `brew install --cask tailscale-app` (pede `sudo`) · **Precisa do humano:** aprovar extensão/VPN do macOS e login na conta Tailscale

## Por que usamos

Liga os Macs (e celular) numa rede WireGuard privada com IP fixo (`100.x.y.z`) e MagicDNS, sem abrir porta no roteador nem conflitar com o Orca Relay. Com isso o Orca opera worktrees, agentes e simuladores entre máquinas de qualquer rede.

## Pontos positivos

- Conexão direta P2P criptografada entre Macs, dentro ou fora da mesma rede.
- O Orca aceita endereços `100.64.0.0/10` nativamente via `orca pair --address <ip-tailscale>`.
- Libera extras nativos do macOS sobre a mesma rede: Taildrop (`tailscale file cp`), SSH, Screen Sharing (`vnc://`) e File Sharing (`smb://`).

## Alternativas para reavaliar

| Alternativa | Quando faria sentido trocar |
|---|---|
| ZeroTier | Se precisar de rede L2 (broadcast) entre máquinas |
| WireGuard puro | Se já mantiver um servidor VPS fixo e não quiser conta gerenciada |
| Headscale | Se quiser auto-hospedar o control plane do Tailscale |

## Instalação (como está no Mac de referência)

Instale o app standalone pelo Homebrew (o `.pkg` instala o System Extension de VPN e pede senha de administrador — rode no Terminal.app):

```sh
brew install --cask tailscale-app
```

### CLI no `PATH` (wrapper, não symlink)

Invocar o binário dentro de `Tailscale.app` por symlink falha no macOS com `BundleIdentifiers.swift: Fatal error: The current bundleIdentifier is unknown to the registry`. Crie um wrapper executável em `/opt/homebrew/bin/tailscale`:

```sh
printf '#!/bin/sh\nexec /Applications/Tailscale.app/Contents/MacOS/Tailscale "$@"\n' > /opt/homebrew/bin/tailscale
chmod +x /opt/homebrew/bin/tailscale
```

## Configuração

### Mac estacionário (sempre acessível em viagem)

Para impedir o Mac principal de dormir quando estiver na tomada (mantendo o desligamento de tela e o comportamento na bateria):

```sh
sudo pmset -c sleep 0
```

### Pareamento bidirecional no Orca

Em cada Mac, gere o código apontando para o próprio IPv4 Tailscale (`tailscale ip -4`):

```sh
orca pair --address <ip-tailscale-local> --grant-desktop-control --json
```

No outro Mac, salve o ambiente:

```sh
orca environment add --name <apelido-do-host> --pairing-code '<orca://pair?code=...>' --json
orca status --environment <apelido-do-host> --json
```

### Roteamento de projetos entre máquinas

O bloco `<!-- macos-setup:machine-topology -->` no `~/.agents/AGENTS.md` (aplicado via [`agents/apply.sh`](../agents/apply.sh)) instrui os agentes a lerem `~/.agents/machines.md` antes de despachar trabalho remoto. Esse arquivo fica **apenas local** em cada Mac (fora deste repositório público) com a lista privada de hosts, projetos por domínio e restrições de cada máquina.

## Verificação

```sh
tailscale status
orca host list
```

## Passos manuais

1. Aprovar a extensão de sistema / configuração de VPN do Tailscale no macOS e fazer login.
2. *(Opcional)* Em *Ajustes do Sistema → Geral → Compartilhamento*, ativar **Acesso Remoto (SSH)** e **Compartilhamento de Tela** como fallback em viagem.
3. Criar `~/.agents/machines.md` com o mapa local de hosts e projetos.

## Histórico

- 2026-12-25: documentado com wrapper do CLI, `pmset -c sleep 0`, pareamento bidirecional no Orca e gatilho de roteamento multi-máquina (`~/.agents/machines.md`).
