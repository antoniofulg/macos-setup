# Karabiner-Elements: Fn com toque e segurar

> **Categoria:** teclado · **Instalação:** `brew install --cask karabiner-elements` · **Precisa do humano:** senha, driver, Monitoramento de Entrada

## Por que usamos

Para o Fn fazer duas coisas:
- **Tocar** (menos de 200 ms) abre o painel de emojis.
- **Segurar** (mais de 200 ms) ativa o push-to-talk do [Wispr Flow](wispr-flow.md).

O macOS sozinho não permite isso. Antes, o push-to-talk ficava no Option direito, e segurar o Option enquanto falava atrapalhava outras ações. O F5 (tecla do microfone) foi descartado porque o macOS o reserva para o Ditado e o Wispr não aceita F5 sozinho como atalho.

## Pontos positivos

- **Intercepta as teclas no nível do driver,** antes do sistema. Dá para distinguir toque de segurar, o que nenhuma configuração do macOS faz.
- **Código aberto** ([pqrs-org/Karabiner-Elements](https://github.com/pqrs-org/Karabiner-Elements)), assinado e notarizado pela Apple (Team ID `G43BCU2T37`).
- **Regras em JSON,** versionáveis neste repositório.
- **Tem o EventViewer** para depurar o que cada tecla envia.

## Alternativas para reavaliar

| Alternativa | Quando faria sentido trocar |
|---|---|
| Atalho nativo do Wispr Flow | Se o Wispr passar a separar toque de segurar sozinho, o Karabiner deixa de ser necessário |
| Hammerspoon | Se precisar de automações em Lua além do teclado |
| BetterTouchTool | Se quiser também gestos de trackpad e mouse (é pago) |
| `hidutil` (nativo) | Só para remapeamentos simples de uma tecla para outra; não faz toque/segurar |

## Instalação (como está no Mac de referência)

Versão 17.0.0, pelo Homebrew. O cask roda um `.pkg` com `sudo`, então o **humano roda no Terminal.app**:

```sh
brew install --cask karabiner-elements
```

## Configuração

A regra está em [`karabiner/wispr-fn.json`](../karabiner/wispr-fn.json). Para ativá-la no perfil selecionado (o script faz backup do `karabiner.json`):

```sh
./karabiner/apply.sh
```

Como a regra funciona:
- **Ao apertar o Fn,** liga a variável `fn_tap_hold`.
- **Soltou em até 200 ms sem outra tecla:** `to_if_alone` envia Ctrl+Cmd+Espaço, o atalho do painel de emojis.
- **Segurou 200 ms:** `to_if_held_down` envia Fn até soltar.
- **Enquanto `fn_tap_hold = 1`:** Espaço, Delete, setas e Ctrl esquerdo saem com Fn na hora. Sem isso, Fn+Espaço (o hands-free do Wispr) apertado rápido sairia como Espaço puro.
- **Ajuste fino:** mude os dois valores `200` juntos, por exemplo para 250 ou 300.

Junto com a regra, a tecla 🌐 fica em "Não Fazer Nada" (`macos/defaults.sh`), como a documentação do Wispr recomenda.

## Verificação

```sh
systemextensionsctl list | grep -i karabiner     # deve mostrar [activated enabled]
grep -v "XPC connection invalidated" ~/.local/share/karabiner/log/core_service.log | tail -3   # "is connected"
defaults read com.apple.HIToolbox AppleFnUsageType   # 0
```

Teste no **Karabiner-EventViewer**, aba Main: segurar o Fn mostra `fn`, e tocar mostra Ctrl+Cmd+Espaço. Num campo de texto (navegador, Notas), o toque abre o painel de emojis.

## Passos manuais

1. Abrir o Karabiner-Elements.
2. Ajustes do Sistema → Geral → Itens de Início e Extensões → **Extensões de Driver** (ícone ⓘ) → ligar `Karabiner-DriverKit-VirtualHIDDevice`. Em "Permitir em Segundo Plano", ligar os itens do Karabiner.
3. Privacidade e Segurança → **Monitoramento de Entrada** → ligar os componentes do Karabiner.
4. Se o Karabiner perguntar o tipo de teclado: **ISO** para ABNT2, **ANSI** para padrão americano.

## Problemas conhecidos

| Sintoma | Causa | Solução |
|---|---|---|
| Qualquer toque no Fn ativa o Wispr | Driver em `activated waiting for user` | Aprovar em Extensões de Driver |
| Log cheio de `XPC connection invalidated` | Mesmo motivo | Aprovar o driver |
| Toque não abre emoji no terminal | Terminais em Electron (Orca) não têm "Emoji e Símbolos" no menu Editar | Usar em app nativo ou navegador, ou colar o emoji |
| Toque não abre emoji em lugar nenhum | Nenhum campo de texto focado, ou toque passou de 200 ms | Testar num campo de texto ou aumentar o limiar |

Se o Wispr não reconhecer o Fn enviado pelo Karabiner, troque o `to_if_held_down` para `right_control` e coloque o push-to-talk do Wispr no Ctrl direito.

## Desfazer

- Remover a regra: Karabiner → Complex Modifications.
- Desinstalar: no app, Misc → Uninstall, ou `brew uninstall --cask karabiner-elements`.
- Tecla 🌐: Ajustes do Sistema → Teclado.

## Histórico

- 2026-12-05: configurado. O F5 foi descartado e o Option direito saiu do push-to-talk.
