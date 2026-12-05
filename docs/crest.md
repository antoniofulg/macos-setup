# Crest (navegador)

> **Categoria:** navegador · **Instalação:** `brew install --cask crest-browser` · **Precisa do humano:** nada

## Por que usamos

Navegador com "Spaces" isolados (cookies, senhas e permissões separados) e acesso controlado para agentes de código.

## Pontos positivos

- Cada Space tem cookies, senhas e permissões próprios.
- Usa Chromium com extensões da Chrome Web Store, e cada site pode abrir em WebKit.
- Split View, Peek e bloqueio de rastreadores.
- Código aberto (MPL-2.0), sem conta e sem analytics.

## Alternativas para reavaliar

| Alternativa | Quando faria sentido trocar |
|---|---|
| Arc/Dia | Ideia parecida de Spaces |
| Zen, Vivaldi | Se o Crest sair do acesso antecipado sem evoluir |

## Instalação (como está no Mac de referência)

```sh
brew install --cask crest-browser
```

O cask `crest` é outro app (crestnotch). Versão de referência: 0.12.0, requer macOS 15 ou superior.

## Configuração

Nenhuma versionada.

## Verificação

```sh
ls /Applications | grep -i crest
```

## Passos manuais

Nenhum.

## Histórico

- 2026-12-05: documentado.
