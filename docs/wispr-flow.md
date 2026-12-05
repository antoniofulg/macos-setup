# Wispr Flow

> **Categoria:** ditado por voz · **Instalação:** `brew install --cask wispr-flow` · **Precisa do humano:** login, Microfone, Acessibilidade

## Por que usamos

Para ditar texto em qualquer app (editor, terminal, chat, e-mail). Ele transcreve e já corrige pontuação e estilo. É o jeito principal de escrever prompts longos para agentes.

## Pontos positivos

- **Funciona em qualquer campo de texto** do sistema, por push-to-talk ou hands-free.
- **Transcrição limpa:** tira vícios de fala e formata o texto.
- **Atalhos configuráveis,** inclusive modificadores sozinhos, como Fn.
- **Tem integração MCP** com notas e reuniões.

## Alternativas para reavaliar

| Alternativa | Quando faria sentido trocar |
|---|---|
| Ditado nativo do macOS | Se ficar bom o bastante e não houver necessidade de pagar |
| Superwhisper, MacWhisper | Se quiser transcrição local, offline |
| Spokenly e outros | Se o preço ou a privacidade pesarem mais |

## Instalação (como está no Mac de referência)

Versão 1.6.x:

```sh
brew install --cask wispr-flow
```

## Configuração

O push-to-talk é o **Fn segurado**, que depende da regra do [Karabiner](karabiner.md). Configure o Karabiner primeiro.

Wispr Flow → Settings → General → Shortcuts:

| Ação | Atalho | No `config.json` |
|---|---|---|
| Push to talk | Fn | `"63": "ptt"` |
| Hands-free (provável) | Fn + Espaço | `"49+63": "popo"` |
| Lens | Ctrl + Fn | `"59+63": "lens"` |
| Cancelar | Esc | `"53": "dismiss"` |

Os atalhos ficam em `~/Library/Application Support/Wispr Flow/config.json`, em `prefs.user.shortcuts`, com keycodes do macOS. Keycodes úteis: 61 Option direito, 58 Option esquerdo, 59 Ctrl, 55 Cmd, 49 Espaço, 63 Fn.

Prefira configurar pela interface. Se um agente precisar editar o arquivo:
1. Feche o app. O `quit` via AppleScript não funcionou; um `kill -TERM` no processo principal fechou normalmente.
2. Faça backup do arquivo.
3. Troque a chave do `ptt`.
4. Atualize a entrada de `ptt` em `prefs.cache.splitKeybinds`.
5. Reabra o app.

## Verificação

```sh
python3 -c "import json,os;print(json.load(open(os.path.expanduser('~/Library/Application Support/Wispr Flow/config.json')))['prefs']['user']['shortcuts'])"
```

Segurar o Fn deve começar a gravar. Um toque rápido não pode ativar o ditado: ele abre os emojis.

## Passos manuais

- Login na conta Wispr.
- Permissões de Microfone e Acessibilidade.
- Gravar o atalho segurando o Fn.

## Histórico

- 2026-12-05: push-to-talk trocado do Option direito para o Fn, com o Karabiner.
