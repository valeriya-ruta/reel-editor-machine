# Screenshot library: real proof for Ruta's reels

157 files, all in this folder as `NN-slug.jpg` (app videos `.mp4`), pulled from her Google Drive folder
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
09:00 UTC (120 current-app files added: 32-151). Convert new PNGs to JPG (1080 wide) when cataloging.

## Rules

- **RUTA app UI:** only from the `RUTA app screenshots` section below (current app). The old
  blue «Дай мені ідеї» UI is retired: NEVER use `RUTA/app-screenshots/app-ruta*` or any blue app shot. Section empty or no screen fits = stop and ask her.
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
| 16 | claude-confirmed-call-ops-calendar | Claude confirmed a call with Аня (Tue 24.11, 11:30 Kyiv): Ops deal moved, Google Calendar + Meet, IG confirmation sent | Claude books calls / runs her CRM |
| 17 | ig-dm-ai-assistant-call-invite | purple IG DM bubble: thanks, invite on email, Meet link + payment link (blurred), signed «— AI-асистентка Рути» | the AI assistant answering DMs for her |

### GitHub: founder-skill repo
| # | file | shows | use when… |
|---|---|---|---|
| 08 | github-founder-skill-header | Jakeschincariol / founder-skill, Public, 13 issues, 7 PRs | naming the repo |
| 09 | github-founder-skill-about | same repo: Watch 40, Fork 865, About: «Eleven free Claude skills that test a business before you launch…» | the founder/business-test skills reel (see also `RUTA/app-screenshots/founder/`) |

### RUTA app screenshots (current app, Dec 16 2026)
Real live app (web.ruta.media) on her own account, Ukrainian UI, captured 2026-12-16. Her own
notes: `151-app-readme-for-editor.md` (read it for what happens in each video). Phone shots
were 1170x2532 PNG, stored here as 1080-wide JPG (`-long` = tall full page, for slow pans);
laptop 1920x1200 JPG; videos 1170x2532 H.264 30 fps, no sound, real speed, grey circle = finger
tap (keep it). No bezel baked in: put phone shots in our own phone mockup. **These replace the
old blue UI everywhere.**

**Videos (best for "this is my app" / demo beats; speed-ramp and zoom as needed)**
| # | file | len | shows |
|---|---|---|---|
| 144 | app-video-01-braindump-to-reel | 33 s | Home, +, «Нова тема…», her dump typed, «Зробити контент →», Рілс, progress %, finished script scrolls. The main story |
| 145 | app-video-02-reel-pull-to-next | 8 s | pull up at end of a script, next planned reel opens |
| 146 | app-video-03-braindump-to-carousel | 22 s | same dump → Карусель, progress %, ready card, «Лишаємо», carousel editor |
| 147 | app-video-04-carousel-styles | 30 s | «Стиль»: same slide flips through all 8 styles |
| 148 | app-video-05-insights-week-recap | 14 s | Інсайти → «Твій тиждень» story-style weekly recap |
| 149 | app-video-06-competitor-and-reel-scan | 22 s | «Аналіз конкурентів» + «Розібрати рілс» (Бери / Не бери) |

**Phone: home + create**
| # | file | shows |
|---|---|---|
| 57 | app-phone-01-home-today | Home: greeting, «Сьогодні» cards, posts counter 88 |
| 58 / 59 | app-phone-02-home-all-content / 02b-home-long | «Весь контент» with filters / whole page for a pan |
| 60 | app-phone-03-create-menu | + menu: Сторіс / Карусель / Рілс / Threads + «Нова тема…» |
| 61-69 | app-phone-04…10b | braindump → reel stills of video 144: 61 empty, 62 typing, 63 full dump + «Зробити контент →», 64 «Що зробимо з цієї ідеї?», 65 Рілс progress %, 66 ready reel card (Лишаємо/Ще раз/Підкрутити), 67 «Готово», 68/69 finished script in reel editor |

**Phone: reels, carousels, stories, threads**
| # | file | shows |
|---|---|---|
| 70 | app-phone-11-reels-list | all reels (210+), status + date |
| 71 / 72 | app-phone-12-reel-editor-filled / 12b long | published reel script (OpenRouter, 12K views) |
| 73 | app-phone-14-reel-more-formats | «Ще формати»: reel → carousel / stories / Threads |
| 74 / 75 | app-phone-15-reel-pull-to-next / 15b | pull-up gesture, next reel opened |
| 76 | app-phone-17-carousels-list | carousels with slide thumbnails |
| 77 / 78 | app-phone-18-carousel-editor-ai-models / 19-…-webinar | carousel editor, text slide / photo slide |
| 79-82 | app-phone-20a…20d | editor tabs Стиль / Тип / Текст / Медіа |
| 83 | app-phone-21-carousel-styles-grid | style picker grid |
| 84-87 | app-phone-22a…22d | braindump → carousel stills (video 146) |
| 88-95 | app-phone-22e-style-* | same cover slide in each of 8 styles (fast flip-cut) |
| 96 | app-phone-23-stories-start | Stories start: suggested topics + templates |
| 97-99 | app-phone-24-stories-list, 25-stories-editor, 25b long | stories sequence frame by frame |
| 100 / 101 | app-phone-26-threads-list / 27-threads-editor | Threads |

**Phone: Інсайти, learning from others, ideas/plan/profile**
| # | file | shows |
|---|---|---|
| 102 / 103 | app-phone-28-insights / 28b long | Інсайти home: weekly + monthly recaps, all posts with views |
| 104-114 | app-phone-29-insights-week-recap-01…11 | weekly recap slide by slide (video 148) |
| 115-124 | app-phone-30-insights-month-recap-01…10 | monthly recap slide by slide |
| 125 / 126 | app-phone-31-insights-post-vibecoding / 31b | one post: vibecoding reel 8,677 views, «ХІТ» |
| 127 | app-phone-32-competitor-analysis | «Аналіз конкурентів» start |
| 128 / 129 | app-phone-33-competitor-result / 33b | «Що тут працює» + their top reels |
| 130 | app-phone-34-reel-scan | «Розібрати рілс» start |
| 131 / 132 | app-phone-35-reel-scan-result / 35b | one reel taken apart: «Бери!», why, your version |
| 133 / 134 | app-phone-36-ideas-deck / 37-ideas-inbox | weekly ideas deck (swipe) / «Розбір» |
| 135 / 136 | app-phone-38-plan-calendar / 39-plan-day | План calendar / one day's posts |
| 137 / 138 | app-phone-40-profile / 40b | profile + subscription |
| 139-143 | app-phone-41-rewards, 42-invite-friend, 43-branding-styles, 44-memory, 45-all-content | «Нагороди» (88 posts), «Запроси подругу», branding style, «Пам'ять», «Твій контент» |

**Laptop browser (43-56)**: 43 Home, 44 reels list, 45 reel editor, 46 carousels list, 47/48
carousel editor (text / photo), 49 Інсайти, 50/51 weekly recap slides, 52 План, 53 competitor
analysis, 54 profile, 55 stories, 56 ideas deck. Use for "I built it", desktop/coding beats.

**Empty states, blank test account (32-42)**: 32 Home, 33 reels list, 34 + menu, 35 new empty
reel («Тисни мікрофон і розкажи»), 36 tutorial tip, 37 carousels list, 38 first carousel style
picker, 39 stories list, 40 Threads list, 41 empty calendar, 42 Інсайти. Use for "new user /
onboarding / starts from zero".

**Comments under her viral reel (152-157, Dec 18, dark IG UI, 1080 wide)**: 152 m.mehanik «Що таке рута?», 153 nazar325242 «Що це за додаток?», 154 igorko__romanchuk «Розкажи будь ласка про додаток», 155 aleksandrovich168 (asks about the $100 Anthropic tariff), 156 tolik_dolinskiy «Щоб робить застосунок ?», 157 е3е6 «цікаво що ви навіть не написали що апка робить» + 2 replies (top ~250 px = the main comment). Use for "everyone asked in the comments".
