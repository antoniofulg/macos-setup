# Mapbox CLI

> **Categoria:** mapas / dev · **Instalação:** `curl -fsSL https://cli.mapbox.com/install.sh | sh` · **Precisa do humano:** token Mapbox

## Por que usamos

Para mexer com estilos, tilesets, geocodificação e tokens da Mapbox pelo terminal, inclusive pelos agentes.

## Pontos positivos

- CLI oficial; a saída vira JSON quando vai para pipe ou CI.
- `mapbox --schema` e `generate-skills` são pensados para agentes.
- `mapbox doctor` para diagnóstico.

## Alternativas para reavaliar

| Alternativa | Quando faria sentido trocar |
|---|---|
| API REST da Mapbox ou Mapbox MCP server | Se o CLI não for mais necessário |

## Instalação (como está no Mac de referência)

```sh
curl -fsSL https://cli.mapbox.com/install.sh | sh
```

Instala em `~/.local/bin/mapbox`. Alternativa: `brew install mapbox/tap/mapbox`.

## Configuração

A telemetria vem ligada. Para desligar: `export MAPBOX_CLI_NO_TELEMETRY=1`.

## Verificação

```sh
mapbox --version
```

## Passos manuais

Configurar o token.

## Histórico

- 2026-12-05: documentado.
