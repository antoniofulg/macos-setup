# CopyCat

> **Categoria:** clipboard · **Instalação:** DMG oficial · **Precisa do humano:** licença; provavelmente Acessibilidade

## Por que usamos

É o gerenciador de área de transferência: guarda um histórico pesquisável do que foi copiado e abre com ⌘⇧V.

## Pontos positivos

- Guarda texto, links, cores, imagens, vídeos e arquivos.
- Fixa itens (⌘P), cola rápido com ⌘1–9 e ignora apps escolhidos.
- Pula conteúdo marcado como sensível por gerenciadores de senha.
- 100% local.

## Alternativas para reavaliar

| Alternativa | Quando faria sentido trocar |
|---|---|
| Maccy | Gratuito e de código aberto |
| Paste | Se quiser sincronizar entre dispositivos (pago) |
| Raycast | Se já usar o Raycast para outras coisas |

## Instalação (como está no Mac de referência)

Não há cask no Homebrew nem versão na App Store. Baixe o DMG oficial e arraste para /Applications:

```sh
curl -fL -o /tmp/CopyCat.dmg https://voprexlabs.com/copycat/CopyCat.dmg && open /tmp/CopyCat.dmg
```

Requer macOS 15 ou superior. Versão de referência: 1.0.6. Atualiza sozinho (Sparkle).

## Configuração

Ativar o início automático no login, nas preferências do app.

## Verificação

```sh
ls /Applications | grep -i copycat
```

## Passos manuais

- Ativar a licença (vitalícia, paga).
- Liberar Acessibilidade se o app pedir. Não está documentado, mas é o normal para colar em outros apps.

## Histórico

- 2026-12-05: documentado.
