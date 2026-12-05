# ego lite / ego-browser

> **Categoria:** navegador para agentes · **Instalação:** DMG oficial · **Precisa do humano:** login nos sites que os agentes vão usar

## Por que usamos

Navegador Chromium em que pessoas e agentes trabalham ao mesmo tempo. Os agentes usam o CLI `ego-browser` (e a skill) com os logins do usuário, cada um num Space isolado.

## Pontos positivos

- Vários agentes em paralelo, sem tomar as abas do usuário.
- Snapshots de página em texto estruturado.
- Funciona com qualquer CLI de agente através do `ego-browser`.

## Alternativas para reavaliar

| Alternativa | Quando faria sentido trocar |
|---|---|
| Claude in Chrome | Se a automação pelo Chrome bastar |
| Playwright / Chrome DevTools MCP | Para automação sem os logins do usuário |
| Browserbase/Stagehand | Para navegadores na nuvem |

## Instalação (como está no Mac de referência)

Não há cask oficial. DMG para Apple Silicon:

```sh
curl -fL -o /tmp/egolite.dmg https://cdn.ego.app/setup/macos/arm64/egolite-Y7MbxKIuhzFB.dmg && open /tmp/egolite.dmg
```

O CLI fica em `~/.local/share/ego/active_version_dir/Helpers/ego-browser`, com link em `~/.local/bin/ego-browser`. Só a skill, para agentes: `npx skills add citrolabs/ego-lite`. Versão de referência: 0.6.4.

## Configuração

Nenhuma versionada.

## Verificação

```sh
ego-browser --help | head -3
```

## Passos manuais

Fazer login nos sites que os agentes vão usar.

Atenção: há um bug relatado em agosto de 2026 que apagou os logins do workspace principal durante uma limpeza.

## Histórico

- 2026-12-05: documentado.
