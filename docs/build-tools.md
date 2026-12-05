# Ninja

> **Categoria:** build · **Instalação:** `brew install ninja` · **Precisa do humano:** nada

## Por que usamos

É um sistema de build pequeno e rápido. Projetos com CMake e gyp (módulos nativos de Node, React Native) o usam por baixo.

## Pontos positivos

- Builds incrementais muito rápidos.
- Não precisa de configuração: o CMake gera os arquivos dele.

## Alternativas para reavaliar

| Alternativa | Quando faria sentido trocar |
|---|---|
| make | Já vem no macOS; mais lento em projetos grandes |

## Instalação (como está no Mac de referência)

```sh
brew install ninja
```

## Configuração

Nenhuma.

## Verificação

```sh
ninja --version
```

## Passos manuais

Nenhum.

## Histórico

- 2026-12-05: documentado.
