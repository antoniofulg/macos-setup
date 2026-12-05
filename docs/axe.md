# AXe (iOS Simulator)

> **Categoria:** mobile / automação · **Instalação:** `brew install cameroncooke/axe/axe` · **Precisa do humano:** nada (exige Xcode)

## Por que usamos

Permite que agentes controlem o iOS Simulator: ler a árvore de acessibilidade, tocar, digitar e tirar screenshots.

## Pontos positivos

- Saída em JSON e modo `--agent`, pensados para agentes.
- Gestos, botões de hardware, gravação e streaming.

## Alternativas para reavaliar

| Alternativa | Quando faria sentido trocar |
|---|---|
| idb (Meta), XcodeBuildMCP, Maestro | Conforme a necessidade de testes ou automação |

## Instalação (como está no Mac de referência)

```sh
brew install cameroncooke/axe/axe
```

## Configuração

Nenhuma. Requer o [Xcode](app-store.md).

## Verificação

```sh
axe --version
```

## Passos manuais

Nenhum.

## Histórico

- 2026-12-05: documentado.
