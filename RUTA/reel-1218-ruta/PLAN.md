# Reel 1218-ruta — «Що ж таке мій застосунок RUTA» (app ad), raw 20261218_161326

**Rework 12-18** (her review of the 59 s cut: over-cut, choppy, the expert setup gone, «наприклад» cut to «на»):
cut 150 s -> 110.5 s by `work/r1218-ruta/recut.py` (explicit KEEP spans in raw seconds, checked against
`raw-words.json`, a fresh faster-whisper pass; utt.jsonl times were off by ~0.7 s there). Captions: align.py, then fixcaps.py.
Still left out: 96.5-110.6 «дуже-дуже багато маленьких функцій» + the daily reminder, 127.6-140.9 the MCP aside.
The old cut-fix.json / tools/cut.py path is no longer used for this reel.

Build: `python3 work/r1218-ruta/clips.py`, `python3 work/r1218-ruta/recut.py --render`, `python3 build.py`, `tools/sfx.py mix 1218-ruta`.

| time | layer | what |
|---|---|---|
| 0–4.6 | top | app icon (assets/brand/ruta-icon-512.png) + «що таке RUTA» (cover frame) |
| 4.9–7.5 | above | card «$130 MRR» |
| 15.0–22.4 | full 1 | RUTA wordmark + «застосунок для створення контенту», home screen 57, voice chip |
| 22.8–28.9 | above | pills «ти — експерка», «вебінари годинами» |
| 31.2–34.6 | shuffle | рілс / карусель / Threads / сторіс; meme 43 on «губишся» |
| 39.1–42.0 | above | pill icon + «голосові → контент» («Так от, RUTA крутиться навколо голосових») |
| 42.1–64.9 | full 2 | 1 voice -> reel (rec 144) + checklist; 2 carousel styles flip + «8»; 3 Threads; 4 stories pan |
| 70.1–74.3 | full 3 | competitor analysis + reel scan (rec 149) |
| 74.7–82.0 | above | pills «найкращий аналіз конкурентів», «✓ гарантую» |
| 81.8–89.8 | full 4 | Інсайти weekly recap (rec 148) |
| 92.7–96.9 | above | pill icon + «рішення для експерток» |
| 105.8– | CTA | gift «14 днів безкоштовно»; static «пиши в коментарі / RUTA / і отримай посилання» |

**12-18 later edit:** 6 comment screenshots (assets/screenshots 152-157) shuffle above her chest on «всі питали в коментарях… А що це таке?» (10.5-14.9 s); subtitle now «Мєжду прочім,» exactly as she says it. Cut unchanged. Fresh-container render needs assets/emoji/wrapped-gift.png (gitignored; iamcal img-apple-160/1f381.png) copied to reel-1218-ruta/assets/emoji/.
