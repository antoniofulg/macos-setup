# Volumist

> **Categoria:** áudio · **Instalação:** zip do GitHub · **Precisa do humano:** Gravação de Tela e Áudio do Sistema; abrir app não notarizado

## Por que usamos

Mixer de volume por app na barra de menus, para baixar uma call sem baixar a música e vice-versa.

## Pontos positivos

- Volume de 0 a 150% por app, com balanço e equalizador.
- Saída de áudio diferente por app.
- Abaixa os outros apps durante chamadas.
- Não instala driver e não coleta analytics; código aberto.

## Alternativas para reavaliar

| Alternativa | Quando faria sentido trocar |
|---|---|
| SoundSource (Rogue Amoeba) | Mais completo, pago |
| Background Music, eqMac | Gratuitos |

## Instalação (como está no Mac de referência)

Não há cask. Baixe o `Volumist-x.y.z.zip` em https://github.com/jpdominguez/volumist/releases/latest e mova para /Applications. O app não é notarizado:

```sh
xattr -dr com.apple.quarantine /Applications/Volumist.app
```

Versão de referência: 1.4.1, requer macOS 14.2 ou superior.

## Configuração

Ativar o início automático no login, se quiser.

## Verificação

```sh
ls /Applications | grep -i volumist
```

## Passos manuais

- Permitir a abertura ("Abrir Mesmo Assim") ou rodar o `xattr` acima.
- Liberar "Gravação de Tela e Áudio do Sistema".

## Histórico

- 2026-12-05: documentado.
