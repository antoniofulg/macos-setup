// Check completion privately and report only material exceptions.
// omp twin of ~/.agents/hooks/turn-checklist.py (Claude Code, Codex, Antigravity).
// Set TURN_CHECKLIST=off to disable the fallback for a session.
import { readFileSync } from 'node:fs'
import { homedir } from 'node:os'
import { join } from 'node:path'

const MARKER = '[internal completion check]'

function readConfig(path: string): string {
  try {
    return readFileSync(join(homedir(), path), 'utf8')
  } catch {
    return ''
  }
}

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

    if (readConfig('.omp/agent/AGENTS.md').includes('<!-- macos-setup:turn-checklist -->')) return
    const rule = readConfig('.agents/hooks/turn-checklist.md').trim()
    if (!rule) return
    const prompt = `${MARKER} ${rule}\nThe answer has already been sent. If nothing new needs reporting, end silently.`
    continuing = true
    // Defer: agent_end handlers are awaited, and the follow-up starts a new run.
    setTimeout(() => {
      Promise.resolve()
        .then(() => pi.sendUserMessage(prompt))
        .catch(() => {
          continuing = false
        })
    }, 0)
  })
}
