# Instruções para agentes

Este repositório reproduz o Mac de referência do dono. Tu és o agente que ajuda a configurar um Mac novo, ou zerado, para ficar igual. Cada ferramenta tem um handoff em `docs/<ferramenta>.md`. Ele diz como ela foi instalada e configurada no Mac de referência, e por que ela foi escolhida.

## Como trabalhar

1. Leia o `README.md` e a lista de ferramentas.
2. Pergunte ao dono o que ele quer agora: o setup completo, só uma ferramenta, ou reavaliar alternativas.
3. Para cada ferramenta, siga o handoff dela **na ordem das seções**: Instalação → Configuração → Verificação. Não improvise outro método de instalação. Se o método documentado falhar, pare, mostre o erro e proponha a alternativa.
4. Rode a **Verificação** de cada handoff e conte o resultado com honestidade.
5. Se algo foi feito de um jeito diferente do documentado, **atualize o handoff** no mesmo commit.

## O que só o humano faz

Avise antes, explique o que ele vai ver e espere a confirmação. Não tente contornar nenhum destes:

- **Senha de administrador (`sudo`).** Agentes não têm terminal interativo. O `bootstrap.sh`, o Homebrew e os casks com `.pkg` (Karabiner) rodam no **Terminal.app**, pelo dono. O prefixo `!` do Claude Code pode falhar do mesmo jeito.
- **Permissões do sistema:** Acessibilidade, Monitoramento de Entrada, Microfone, Extensões de Driver, Itens de Início. Você pode abrir o painel certo (ex.: `open "x-apple.systempreferences:com.apple.LoginItems-Settings.extension"`), mas quem clica é ele.
- **Logins:** App Store, GitHub (`gh auth login`), Wispr Flow, Claude, Codex, Stripe, Railway e os demais apps.

A lista completa, em ordem, está em `docs/manual-steps.md`.

## Regras do repositório

- **O repositório é público.** Nunca escreva e-mail, token, chave, nome de usuário, caminho absoluto com `/Users/<nome>`, histórico do shell ou dados de login. Use `$HOME` e `~`.
- **Projetos pessoais do dono ficam fora.** Exemplo: apps próprios no `~/Applications`.
- **Novos handoffs seguem `docs/_template.md`**, incluindo "Por que usamos" e "Alternativas". O dono quer reavaliar as escolhas com o tempo.
- **Ao reavaliar uma ferramenta**, pesquise o estado atual das alternativas antes de recomendar. Compare com os pontos positivos listados no handoff e registre a decisão na seção "Histórico" dele.
- **Configurações dos agentes** (hooks, extensões, skills) ficam em `agents/` e são instaladas por `agents/apply.sh`. Edite aqui e rode o script; não edite só a cópia em `~/`. Hooks de fim de turno precisam de trava contra loop: veja `docs/checklist-de-fechamento.md`.
- **Mudou o Mac de referência** (instalou ou removeu algo)? Atualize o `Brewfile` ou o handoff, e o índice do `README.md`.

## Inventário rápido do Mac atual

Útil para comparar com o repositório:

```sh
brew leaves; brew list --cask; brew tap; mas list
ls /Applications ~/.local/bin
mise ls
```
