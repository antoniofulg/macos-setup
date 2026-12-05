# Android: Android Studio, command-line tools e OpenJDK

> **Categoria:** mobile · **Instalação:** Brewfile · **Precisa do humano:** assistente do Android Studio

## Por que usamos

Para desenvolvimento Android e React Native/Expo. O Android Studio traz o SDK, o emulador e um JDK próprio (JBR).

## Pontos positivos

- Os casks deixam o Android Studio e o `sdkmanager` atualizados pelo Homebrew.
- O JDK embutido no Android Studio dispensa instalar Java à parte na maioria dos casos.

## Alternativas para reavaliar

| Alternativa | Quando faria sentido trocar |
|---|---|
| Só command-line tools + emulador | Se não usar a IDE |
| Zulu/Temurin JDK 17 | Se algum build exigir `JAVA_HOME` fora do Android Studio |

## Instalação (como está no Mac de referência)

```sh
brew install --cask android-studio android-commandlinetools
```

## Configuração

**Sobre o OpenJDK 17:** no Mac de referência, o `openjdk@17` foi instalado de propósito, mas nada depende dele:
- é *keg-only* e não está linkado;
- não há `JAVA_HOME` configurado;
- o `/usr/libexec/java_home` não encontra nenhum Java.

Provavelmente foi instalado por algum guia de React Native. Por isso está comentado no Brewfile. Se um build reclamar de Java, a configuração é:

```sh
brew install openjdk@17
export JAVA_HOME="$(brew --prefix openjdk@17)/libexec/openjdk.jdk/Contents/Home"
```

## Verificação

```sh
ls /Applications | grep -i 'android studio'
/usr/libexec/java_home -V
```

## Passos manuais

Abrir o Android Studio, rodar o assistente (SDK, emulador) e aceitar as licenças.

## Histórico

- 2026-12-05: documentado.
