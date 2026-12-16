# Screenshot library: real proof for Ruta's reels

31 files, all in this folder as `NN-slug.jpg`, pulled from her Google Drive folder
`Screenshots` (and, once she fills it, `RUTA app screenshots`). The NN is stable, don't
renumber. Read this index and pick by **use**; never browse the images, never retype a
number from them into a card (her rule: proof is her real screenshot, see `RUTA/CHECKLIST.md`).

## She is still uploading: keep this index in sync

```
python3 RUTA/assets/screenshots/sync.py
```

It downloads every Drive file not yet in `drive-ids.tsv` as `NN-new-<name>.jpg` and prints it.
For each NEW file: look at it (downscale first), rename `-new-<name>` to a short slug in both
the file name and `drive-ids.tsv`, add a row below, fix the count at the top, commit.
**Run it at the start of every reel build that needs a screenshot.** Last synced 2026-12-16
07:45 UTC; `RUTA app screenshots` was still empty then (current app screens due ~09:00 UTC).

## Rules

- **RUTA app UI:** only from the `RUTA app screenshots` section below (current app). The old
  blue «Дай мені ідеї» UI is retired. Section empty or no screen fits = stop and ask her.
  The admin screens (18-20) are her real numbers, not the user-facing app.
- **Proof stays a screenshot.** Show it as an image (card/half/full screen per STYLE.md), crop
  or zoom to the number she's saying; don't rebuild it as an animated stat card.
- **Match the number she says.** If she says "300 views", use a tile whose count is close
  (24, 27); if she quotes a total, use the summary whose number she says. No number on screen
  that she doesn't say or that contradicts her.
- **Privacy:** 16 and 17 show a client name (Аня) and blurred links; 15/16 show her Claude
  chat. Check with her before using them outside a reel about that exact story.
- Sizes: 24-28 are small crops (~360 px wide): fine in a card, blurry full screen.
- Duplicates: 01-03 are the same files as `RUTA/app-screenshots/widgets/` (ig-followers,
  launch-countdown, reels-today). Prefer this folder.

## Index

### Her Instagram reels grid ("this is what my reels look like")
Single reel tiles from her profile, white shirt, beige room, title + eye/view count. Use
together as a row/grid when she points at her reels or talks about ~300-500 views.
| # | file | title on tile | views |
|---|---|---|---|
| 24 | reel-cover-ai-agent-277-views | AI-агент … ВІДРІЗНЯЄТЬСЯ | 277 |
| 25 | reel-cover-crm-471-views | CRM | 471 |
| 26 | reel-cover-claude-551-views | Claude | 551 |
| 27 | reel-cover-agents-24-7-353-views | Агенти 24/7 — це міф | 353 |
| 28 | reel-cover-claude-chinese-418-views | Claude … КИТАЙСЬКОЇ | 418 |

### Her Instagram account stats ("this is my statistic")
Insights → Summary cards (Views with chart, Followers, Net followers).
| # | file | period | views | followers | net |
|---|---|---|---|---|---|
| 29 | ig-summary-90d-187k-views | 90 d (Sep 16-Dec 15) | 187,585 (+29.6%) | 2,779 (+34.3%) | +669 |
| 30 | ig-summary-60d-137k-views | 60 d (Oct 16-Dec 15) | 137,732 (+90.9%) | 2,779 (+24.5%) | +510 |
| 31 | ig-summary-30d-91k-views | 30 d (Nov 15-Dec 15) | 91,018 (+93.1%) | 2,779 (+17.4%) | +382 |
| 10 | ig-summary-30d-47k-views | 30 d (Nov 1-30), older | 47,611 (-18.8%) | 2,506 (+7.1%) | +142 |

Use 29-31 for "now" (Dec 2026); 10 is the November snapshot (views went down then).

### Single-reel insights (likes/comments/reposts/shares/saves + Summary)
Use when she talks about one reel doing well/badly, saves, shares, watch time.
| # | file | views | viewers | avg watch | follows | likes / comments / shares / saves |
|---|---|---|---|---|---|---|
| 11 | ig-reel-insights-8425-views | 8,425 | 6,534 | 24 s | 71 | 193 / 11 / 124 / 375 |
| 21 | ig-reel-insights-7953-views | 7,953 | 6,326 | 23 s | 76 | 191 / 8 / 79 / 367 |
| 12 | ig-reel-insights-3334-views | 3,334 | 2,816 | 19 s | 29 | 80 / 0 / 39 / 134 |
| 22 | ig-reel-insights-2005-views | 2,005 | 1,535 | 16 s | 8 | 53 / 8 / 17 / 91 |
| 14 | ig-reel-insights-1687-views | 1,687 | 1,157 | 38 s | 5 | 41 / 6 / 8 / 34 |
| 23 | ig-reel-insights-1337-views | 1,337 | 1,071 | 15 s | 14 | 44 / 2 / 5 / 30 |
| 13 | ig-reel-insights-1103-views | 1,103 | 747 | 25 s | 4 | 45 / 16 / 2 / 20 |

Which reel each one is isn't shown in the shot; ask her if it matters.

### Claude home-screen widgets (her phone, Ukrainian)
| # | file | shows | use when… |
|---|---|---|---|
| 01 | widget-new-followers-169 | dark card «New followers this week +169», views +25%, reach +37%, green chart | widgets, "Claude tracks my growth" |
| 02 | widget-launch-countdown-13-days | «До запуску «Claude для блогерок» 13 днів», $6 600 of $9 000, 22 of 30 seats, task list | launch countdown, course launch progress |
| 03 | widget-reels-today-3 | pink «Вівторок, 15 грудня · 3 рілси · 2 з 3 готово» + reel titles | daily reel plan widget, content routine |

### Phone screen time (Digital Wellbeing)
| # | file | total | top apps |
|---|---|---|---|
| 04 | screentime-8h26 | 8 h 26 m (day, partial week) | Instagram 4h35, Claude 52m, Threads 43m |
| 05 | screentime-10h07 | 10 h 7 m (day) | Instagram 8h14, Claude 54m, Airbnb 27m |
| 06 | screentime-7h04 | 7 h 4 m (day, full week) | Instagram 2h47, Threads 1h08, Telegram 42m |
| 07 | screentime-9h33 | 9 h 33 m (day, full week) | Instagram 5h49, Threads 1h17, Claude 1h |

Use when she talks about how long she's on her phone / Instagram, doom-scrolling, "work is the phone".

### RUTA admin dashboard (her business numbers, not the user app)
| # | file | shows |
|---|---|---|
| 18 | ruta-admin-users-23-active | Активні 23 з 120 · Нові сьогодні 0 · Платять 18 |
| 19 | ruta-admin-mrr-120 | MRR зараз $120 · MRR якщо всі тріали заплатять $375 (36 in trial) |
| 20 | ruta-admin-costs-month | costs this month $47 (OpenRouter + Supabase/Vercel), $1.02 per active user, payments $95, payments minus costs +$45.63, own usage $3, Anthropic $9.86 |

Use for "how much my app earns / costs", MRR, how many people pay.

### Claude doing her admin (chat + DM)
| # | file | shows | use when… |
|---|---|---|---|
| 15 | claude-cant-open-reel-link | she pastes an IG reel link «Хочу такий рілс повторити», Claude says it can't open Instagram, asks for topic/hook/CTA or a screenshot | Claude's limits, "it can't watch reels" |
| 16 | claude-confirmed-call-ops-calendar | Claude confirmed a call with Аня (Tue 24.11, 11:30 Kyiv): Ops deal moved, Google Calendar + Meet, IG confirmation sent | Claude books calls / runs her CRM |
| 17 | ig-dm-ai-assistant-call-invite | purple IG DM bubble: thanks, invite on email, Meet link + payment link (blurred), signed «— AI-асистентка Рути» | the AI assistant answering DMs for her |

### GitHub: founder-skill repo
| # | file | shows | use when… |
|---|---|---|---|
| 08 | github-founder-skill-header | Jakeschincariol / founder-skill, Public, 13 issues, 7 PRs | naming the repo |
| 09 | github-founder-skill-about | same repo: Watch 40, Fork 865, About: «Eleven free Claude skills that test a business before you launch…» | the founder/business-test skills reel (see also `RUTA/app-screenshots/founder/`) |

### RUTA app screenshots (current app)
_Empty: Drive folder `RUTA app screenshots` had no files on 2026-12-16 07:45 UTC. Run `sync.py`
once she uploads, then catalog each screen here (what screen, what it shows, which reel line)._
