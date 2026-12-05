# Stripe CLI

> **Categoria:** pagamentos / dev · **Instalação:** `brew install stripe/stripe-cli/stripe` · **Precisa do humano:** `stripe login`

## Por que usamos

Para testar integrações com o Stripe localmente: repassar webhooks para o localhost, disparar eventos e consultar a API.

## Pontos positivos

- `stripe listen --forward-to` dispensa túneis para testar webhooks.
- `stripe trigger` simula eventos.
- Tap oficial da Stripe.

## Alternativas para reavaliar

| Alternativa | Quando faria sentido trocar |
|---|---|
| Dashboard + ngrok | Se o fluxo não precisar do CLI |

## Instalação (como está no Mac de referência)

```sh
brew install stripe/stripe-cli/stripe
```

## Configuração

Nenhuma no repositório. As credenciais ficam em `~/.config/stripe` (nunca versionar).

## Verificação

```sh
stripe --version
```

## Passos manuais

Rodar `stripe login`.

## Histórico

- 2026-12-05: documentado.
