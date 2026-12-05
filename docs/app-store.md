# App Store (mas): Xcode e apps da Apple

> **Categoria:** apps da Apple · **Instalação:** `mas` pelo Brewfile · **Precisa do humano:** login na App Store; abrir o Xcode

## Por que usamos

O Xcode é obrigatório para desenvolvimento iOS e macOS e para o [AXe](axe.md). Keynote, Numbers, Pages, GarageBand e iMovie vêm da mesma conta.

## Pontos positivos

- O `mas` deixa os apps da App Store declarados no Brewfile.
- Instalar pela App Store mantém as atualizações automáticas.

## Alternativas para reavaliar

| Alternativa | Quando faria sentido trocar |
|---|---|
| xcodes (CLI) / Xcodes.app | Se precisar de várias versões do Xcode lado a lado |

## Instalação (como está no Mac de referência)

Pelo Brewfile (`mas "Xcode", id: 497799835` etc.). Exige login na App Store, senão o `mas` falha.

| App | ID |
|---|---|
| Xcode | 497799835 |
| Keynote | 361285480 |
| Numbers | 361304891 |
| Pages | 361309726 |
| GarageBand | 682658836 |
| iMovie | 408981434 |

## Configuração

Depois de instalar o Xcode, aponte o `xcode-select` para ele (no Mac de referência: `/Applications/Xcode.app/Contents/Developer`):

```sh
sudo xcode-select -s /Applications/Xcode.app/Contents/Developer
sudo xcodebuild -license accept
```

## Verificação

```sh
mas list
xcode-select -p
```

## Passos manuais

- Fazer login na App Store.
- Rodar os comandos `sudo` acima no Terminal.app.
- Abrir o Xcode uma vez para instalar componentes e simuladores.

## Histórico

- 2026-12-05: documentado.
