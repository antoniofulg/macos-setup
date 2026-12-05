# Kiri (containers)

> **Categoria:** containers · **Instalação:** `brew install --cask libracoder/kiri/kiri` · **Precisa do humano:** nada

## Por que usamos

Substitui o Docker Desktop. Roda containers com o mesmo CLI `docker`, Compose e buildx, gastando menos recursos.

## Pontos positivos

- Um único daemon pequeno; a VM dorme quando ociosa.
- Compatível com `docker`, Compose e a Docker API.
- `kiri share` gera URL HTTPS pública; `kiri k8s` sobe um k3s.
- Gratuito (em beta).

## Alternativas para reavaliar

| Alternativa | Quando faria sentido trocar |
|---|---|
| OrbStack | Alternativa mais madura, paga para uso comercial |
| Docker Desktop | Se precisar das ferramentas oficiais da Docker |
| Colima, Apple `container` | Opções abertas e leves |

## Instalação (como está no Mac de referência)

```sh
brew install --cask libracoder/kiri/kiri
```

O Kiri instala os comandos `docker` e `kiri` em `~/.kiri/bin` e acrescenta o `PATH` no `.zshrc`. Isso já está no [`dotfiles/zshrc`](../dotfiles/zshrc).

## Configuração

Para desfazer a integração com o shell: `kiri setup --uninstall`.

## Verificação

```sh
docker version
kiri --version
```

## Passos manuais

Abrir o app uma vez.

## Histórico

- 2026-12-05: documentado.
