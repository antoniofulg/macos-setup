# Passos manuais (só o humano)

Em ordem, para um Mac zerado. O agente avisa antes de cada um e espera a confirmação.

1. **Entrar na App Store** com o Apple ID, para o `mas` instalar Xcode, Keynote e os outros apps.
2. **Rodar `./bootstrap.sh` no Terminal.app.** Ele pede a senha de administrador para o Homebrew e para o Karabiner.
3. **Karabiner-Elements** ([docs/karabiner.md](karabiner.md)):
   - Ajustes do Sistema → Geral → Itens de Início e Extensões → Extensões de Driver → ligar `Karabiner-DriverKit-VirtualHIDDevice`.
   - Na mesma tela, em "Permitir em Segundo Plano", ligar os itens do Karabiner.
   - Privacidade e Segurança → Monitoramento de Entrada → ligar os componentes do Karabiner.
4. **Wispr Flow** ([docs/wispr-flow.md](wispr-flow.md)): fazer login, liberar Microfone e Acessibilidade, e gravar o push-to-talk segurando o **Fn**.
5. **GitHub:** `gh auth login`.
6. **Xcode:** abrir uma vez, aceitar a licença e instalar os simuladores que for usar.
7. **Instalações fora do Homebrew:** a lista está no README. Cada handoff diz se precisa de login.
8. **Logins nos apps:** Claude Code (e a segunda conta em `CLAUDE_CONFIG_DIR=~/.claude-2 claude auth login` ou pelo T3 Code), Codex, T3 Code (providers, GitHub e T3 Connect), Stripe (`stripe login`), Railway (`railway login`), WhatsApp, Chrome e os demais.
9. **Configuração dos agentes:** depois de logar nos agentes, rodar `./agents/apply.sh` e, no Codex, confiar nos hooks novos pelo `/hooks` ([docs/checklist-de-fechamento.md](checklist-de-fechamento.md), [docs/rtk.md](rtk.md)).
10. **Logout e login** no macOS, para a tecla 🌐 assumir "Não Fazer Nada".
