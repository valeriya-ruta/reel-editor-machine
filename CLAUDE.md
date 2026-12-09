# Working rules for this repo (Ruta's reels)

## Save tokens: hand heavy work to a fresh session
Ruta's usage is limited, and a long thread re-sends its whole history every turn.

- **Fresh session for heavy work.** For a reel build, a batch, or a redo, start a new cloud session with
  `create_session` (same repo, branch `claude/laughing-fermi-7f2jpx`, model sonnet). Give it a compact
  brief and don't do the work in a long thread.
- **What the brief holds:**
  - the reel number(s), raw file paths or Drive IDs, and the planned post date
  - her exact asks, quoted
  - which `RUTA/work/*/` notes to read
  - the delivery steps
  - "minimal usage: one render, one small frame check".
- **Brief file.** Write the brief to `RUTA/work/<topic>/BRIEF.md`, commit and push it, then point the new
  session at that file. That way nothing depends on this thread's memory.
- **Hand off early.** When the current thread is already long, say so in one line and continue in a new
  session with a brief. Don't keep piling on here.
- **Mind the setup cost.** A fresh container has no raw footage, plates, mattes or render tools, which are
  big untracked files. It has to download the raws from Drive and reinstall hyperframes. So hand off a
  whole new reel or batch, not a small fix on a reel whose files exist only in the current container.
- **Stay small for quick jobs.** A single upload, a Notion edit or a one-line answer is cheaper in place.
- **Prefer new over resumed.** A fresh small brief is often cheaper than resuming a big stopped subagent,
  which reloads its whole history.
- **Night runs.** When she says "tonight" or "at night", schedule the new session's work then (one-shot
  scheduled task) so it doesn't use her daytime 5-hour window.

## Her standing rules for every reel (see also .claude/skills/reel/SKILL.md)
- Never cut or censor profanity. Never blur, and never cut a line "for privacy", unless she asks.
- Everything (screen, camera circle, captions, cards) sits inside the IG safe zone: x 60–1020, y 220–1500.
- Captions never overlap a screen recording, the camera circle or a tap target.
- A proof screenshot appears on the exact line where she talks about it.
- «RUTA» in Latin caps.
