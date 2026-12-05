# memlog (script próprio)

> **Categoria:** diagnóstico · **Instalação:** `bootstrap.sh bin` · **Precisa do humano:** nada

## Por que usamos

Registra o uso de memória a cada 10 s (pressão, swap, apps que mais gastam) em `~/Library/Logs/memlog/`. Serve para investigar lentidão depois. É possível pedir ao Claude para analisar os logs.

## Pontos positivos

- É somente leitura e leve.
- Guarda os logs por 30 dias.
- Pode iniciar sozinho no login com um LaunchAgent.

## Alternativas para reavaliar

| Alternativa | Quando faria sentido trocar |
|---|---|
| Activity Monitor | Para olhar na hora, sem histórico |
| iStat Menus, Stats | Para monitorar continuamente na barra de menus |

## Instalação (como está no Mac de referência)

```sh
./bootstrap.sh bin     # copia bin/memlog para ~/.local/bin
```

## Configuração

Uso: `memlog start | stop | status | tail | autostart on|off`. O intervalo muda com a variável `MEMLOG_INTERVAL`.

## Verificação

```sh
memlog status
```

## Passos manuais

Nenhum.

## Histórico

- 2026-12-05: documentado.
