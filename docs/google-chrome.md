# Google Chrome

> **Categoria:** navegador · **Instalação:** `brew install --cask google-chrome` · **Precisa do humano:** login na conta Google

## Por que usamos

Navegador de referência para desenvolvimento web (DevTools) e para extensões como o Claude in Chrome.

## Pontos positivos

- DevTools completos.
- Compatível com a maioria das extensões e ferramentas de automação.

## Alternativas para reavaliar

| Alternativa | Quando faria sentido trocar |
|---|---|
| [Crest](crest.md) | Já instalado; pode virar o navegador principal |
| Arc/Dia, Zen | Conforme o gosto |

## Instalação (como está no Mac de referência)

No Mac de referência o Chrome foi instalado fora do Homebrew. No Mac novo, usamos o cask:

```sh
brew install --cask google-chrome
```

## Configuração

A sincronização da conta traz extensões e favoritos.

## Verificação

```sh
ls /Applications | grep -i chrome
```

## Passos manuais

Fazer login e ativar a sincronização.

## Histórico

- 2026-12-05: documentado.
