// Checklist de fechamento: when a run that used tools ends, ask the agent once to
// check the request item by item and end with "Pulei / Falhou / Assumi sem checar".
// omp twin of ~/.agents/hooks/turn-checklist.py (Claude Code, Codex, Antigravity).
// Set TURN_CHECKLIST=off to disable it for a session.
const MARKER = 'Checklist de fechamento'
const TEXT = `${MARKER}: antes de entregar, confira o pedido do usuário item por item. Se algo do pedido ficou por fazer e você consegue fazer agora, faça antes de entregar. Depois termine a resposta com:

- Pulei: o que foi pedido e não fiz, e por quê.
- Falhou: o que tentei e não deu certo, com o erro.
- Assumi sem checar: o que dei como certo sem conferir na fonte.

Escreva "nada" no item que não se aplicar. Seja breve e não repita a resposta anterior.`

type Part = { type?: string; text?: string }
type Msg = { role?: string; content?: string | Part[] }

const textOf = (m: Msg): string =>
  typeof m.content === 'string'
    ? m.content
    : Array.isArray(m.content)
      ? m.content.map((p) => (p?.type === 'text' ? p.text ?? '' : '')).join('\n')
      : ''

export default function (pi: any) {
  // Set while our own follow-up runs, so its agent_end never asks again.
  let continuing = false

  pi.on('agent_end', async (event: any, ctx: any) => {
    if (event?.willContinue === true) return
    if (continuing) {
      continuing = false
      return
    }
    if (/^(off|0|false)$/i.test(process.env.TURN_CHECKLIST ?? '')) return
    if (ctx?.hasUI === false) return // print mode and headless runs

    const messages: Msg[] = Array.isArray(event?.messages) ? event.messages : []
    if (messages.some((m) => m?.role === 'user' && textOf(m).includes(MARKER))) return

    const usedTools = messages.some(
      (m) =>
        m?.role === 'toolResult' ||
        (m?.role === 'assistant' && Array.isArray(m.content) && m.content.some((p) => p?.type === 'toolCall')),
    )
    if (!usedTools) return

    const lastAssistant = [...messages].reverse().find((m) => m?.role === 'assistant')
    if (lastAssistant && textOf(lastAssistant).includes('Assumi sem checar')) return

    continuing = true
    // Defer: agent_end handlers are awaited, and the follow-up starts a new run.
    setTimeout(() => {
      Promise.resolve()
        .then(() => pi.sendUserMessage(TEXT))
        .catch(() => {
          continuing = false
        })
    }, 0)
  })
}
