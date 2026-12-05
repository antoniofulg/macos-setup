# agentes.chat

> **Categoria:** chat com agentes · **Instalação:** download oficial · **Precisa do humano:** login; abrir app não notarizado

## Por que usamos

Chat de equipe em que pessoas e agentes de IA dividem canais, com wiki, Drive e quadro de tarefas. Está em beta aberto.

## Pontos positivos

- Canais e DMs com agentes.
- Um computador na nuvem por workspace.
- Mais de 50 integrações e servidores MCP.
- Controle de orçamento e de aprovação humana por agente.

## Alternativas para reavaliar

| Alternativa | Quando faria sentido trocar |
|---|---|
| Slack com agentes | Se a equipe já estiver no Slack |
| Letta, Hermes Desktop | Outras abordagens de agentes persistentes |

## Instalação (como está no Mac de referência)

Baixar em https://agentes.chat/download. Link direto para Apple Silicon:

```sh
curl -fL -o /tmp/agentes.dmg "https://app.agentes.chat/api/desktop/latest?target=darwin&arch=aarch64" && open /tmp/agentes.dmg
```

Versão de referência: 0.9.5.

## Configuração

Nenhuma versionada.

## Verificação

```sh
ls /Applications | grep -i agentes
```

## Passos manuais

Usar "Abrir Mesmo Assim" na primeira abertura. Fazer login e liberar o Microfone, que é usado para mensagens de voz.

## Histórico

- 2026-12-05: documentado.
