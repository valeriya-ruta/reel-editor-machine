# Saving tokens on a reel (or any long agent job)

Cost is `calls × context`, plus whatever each fresh helper has to read before
its first useful edit. This file holds the rules that cut that, the evidence
behind each, and a block to paste into a client's `CLAUDE.md` or system prompt.

## How sure each claim is

| Tag | Meaning |
|---|---|
| **measured** | counted from a real transcript or usage record |
| **repo note** | a figure already written in `RUTA/README.md` / the reel skill; no raw log is in the repo |
| **reported** | numbers from another chat that ran reels 95-97; its own counts for helpers, estimates for the rest |
| **practice** | standard prompt-caching / agent practice, not measured here |

## Evidence

- **Fixed overhead is large (measured).** One cloud session on this repo, 10 API
  calls: call 1 already carried 125k tokens of context before any work, and the
  session ended at 193k. About 65% of the final context was that fixed part
  (system prompt, connector tool lists, skills). It is re-read on every call.
  Totals: 1.50M cache-read, 192k cache-write, 7.5k output; about $0.71 at Sonnet
  5.5 rates, about $1.41 at Opus 5.5 rates. This was a Q&A session, not a reel run,
  and the overhead is specific to that environment (~30 connectors).
- **Long sessions go quadratic (repo note).** Reels 4+5 in one 7.8 h session:
  2,214 calls, mean context 474k, 1.05B cache-read tokens; the last hour cost
  about 15x the first for the same work.
- **Where a reel batch's tokens went (reported, mostly estimated).**
  Helpers reading the style guide, kit and old builds before editing: ~40%
  (60-100k tokens each). Redos and fix rounds: ~30% (reel 95 built four times;
  96 and 97 three). The main thread re-reading history, including wake-ups: ~20%.
  Connector overhead and big outputs: ~10%. Measured helper counts, this round:
  reel 95 redo ~218k, reel 96 ~254k, reel 97 ~295k.
- **Expected effect (reported estimate, not measured).** A reel at ~250k tokens
  today should land around 100-130k when right the first time.
- **Dollars are not tokens.** Cached and fresh tokens are priced very
  differently. Get real dollars with `npx ccusage@latest session` on the machine
  that ran the sessions (third-party tool, reads `~/.claude/projects/`) or the
  Console Usage page filtered by model.

## Rules, in order of expected payoff

1. **Write the client's rules down once** (`CLAUDE.md` / the skill): look,
   banned edits, safe zones, wording. Every redo in the reported batch traced to
   a rule that was not written down. *(reported, ~25-30%)*
2. **Give helpers a one-page "how to build one here" cheat sheet** so a fresh
   helper never re-reads the whole style guide, kit and old builds. *(reported, ~20-30%)*
3. **One session per batch**, started from a brief file, closed when the batch
   is done. No multi-day threads. Scheduled runs start a fresh small session.
   *(repo note + reported, ~15%)*
4. **Connect only the tools the job needs.** Every connector's tool list rides
   along on every call. Reels need Drive, Cloudinary, Notion, Buffer and RUTA.
   *(measured overhead; share of a long batch reported ~10%)*
5. **Check before delivering:** one frame sheet, reviewed against the written
   rules by a cheap-model helper (`reel-verify` is already on Haiku), so the
   client does not find the problem. *(practice)*
6. **Keep big outputs out of the conversation:** full lists, a whole page
   returned when a publish is refused, Buffer listings. Ask for counts, IDs or
   the changed part. *(reported)*
7. **Do not wake the main thread** for helper reports, finished background jobs
   or reminders unless a decision is needed. After a long idle gap the prompt
   cache may have expired and the whole history is rewritten, not read; verify
   the cache lifetime against real usage. *(reported + practice, unverified)*
8. **Measure instead of viewing; edit instead of rewriting.** A numeric probe is
   ~50 tokens, a screenshot ~1.6k and is re-read on every later call; a full
   `build.py` rewrite parks 10-24k tokens in context for good. *(repo note)*

## Paste-in block

```
Token discipline (cost = calls × context + start-up reading):
1. Write the client's rules down once, in CLAUDE.md or the skill (look, banned
   edits, safe zones, wording). Redos cost more than any other item, and
   every one traced back to an unwritten rule.
2. Give helpers a one-page "how to build one here" cheat sheet. Never make a
   fresh helper re-read the full style guide, kit and old builds.
3. One session per batch, started from a brief file, closed when the batch is
   done. No multi-day threads. Scheduled runs start a fresh small session.
4. Connect only the tools the task needs; every connector's text rides along
   on every call.
5. Check before delivering: one frame sheet reviewed against the written
   rules by a cheap helper, not discovered later by the client.
6. Keep big outputs out of the conversation (full lists, whole pages
   returned on a refused publish). Ask for counts, IDs, or the changed part.
7. Don't wake the main thread for helper reports, finished jobs or reminders
   unless something needs a decision.
8. Measure instead of viewing: numeric probes, not screenshots, except once
   at the end. Edit in place, never rewrite a whole file.
```

## Still to do

- Run `ccusage` on the machine that built the reels and replace the *reported*
  shares above with measured ones.
- Write the helper cheat sheet (rule 2); it is the largest unmeasured saving.
