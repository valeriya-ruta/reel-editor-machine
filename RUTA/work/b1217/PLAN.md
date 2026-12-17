# Batch 1217: competitor-analysis screen reels (prep, Dec 17)

Raw clips: Drive folder 1OlsTGi9HKdvc3t0pkSpf-vUK0FHuEL0A, downloaded to work/inbox-1217/ (not in git).
All four are phone video, 1920x1080 with rotation 90 (portrait 1080x1920 after autorotate).

| clip | Drive id | dur | what |
|---|---|---|---|
| 20261217_143043 | 1vZRmfVFLpXwQ7iPeZ6oBmOLRLrumgMwd | 46.1 s | the 3 spoken hooks (desk, holding a USB drive) + silent shocked takes + «Дякую за перегляд» |
| 20261217_143226 | 1fGbWBo21i7t6UFCSa9T2CVlYrdPBs-Rd | 9.3 s | reaction (4th hook): close selfie, hand over mouth, shocked, no speech |
| 20261217_143849 | 1orLwKuVXxi3dhSALPRQo3FIjGMlufI4R | 114.9 s | screen tutorial: laptop filmed by phone, red foam pointer hand, her voiceover |
| 20261217_144157 | 13AMpXPDSrhjMghl6NPMRlccd7zjHKQR4 | 9.7 s | end CTA with keyword «аналіз» (2 takes) |

## Transcripts (faster-whisper large-v3 / medium for screen)
Hooks (143043):
- H1 1.22–5.82 «Якщо ти СММ, яка веде б'юті-експертку, то цей сайт змінить твоє життя.»
- H2 8.12–12.80 «Цей сайт зробить з тебе дуже дорогу і затребовану СММ-спеціалістку.»
- H3 15.32–21.08 «Якщо ти плануєш стати відомою у 2027 році і набрати тисячі(?) підписників, то дивись це відео.» (large-v3 hears «1000», medium «тисячі»; check by ear)
- 21–38 silent shocked takes (hand over mouth), 38.1–45.0 «Дякую за перегляд!» (not used)

Reaction (143226): no speech; best shocked beats around 1.0–3.0 s and 7.5–9.3 s (pick 2 s).

Screen (143849), voiceover lines (medium model; recheck before captions):
- 0.0–3.5 Відкрий сторінку свого конкурента. / 4.6–6.2 Скопіюй посилання.
- 9.6–12.5 Відкрий нову вкладку / 16.7–19.3 і зайди на ось цей сайт.
- 20.4–23.3 Тепер натискай «Ввести конкурента»(?)
- 31.1–36.7 Сюди встав посилання на конкурента. (said twice, take the better one)
- 48.0–51.8 А сюди свій(?) / 56.9–58.1 Натискай сюди.
- 58–70 loading bar (30% → 61%): speed-ramp / cut
- 70.0–84.1 І ти отримуєш повний аналіз цього конкурента, який розбирає формат найкращих рілсів. Пояснює, що взяти саме тобі.
- 87.0–108.1 І кожен з цих рілсів розбирається на формат, з чого ти можеш написати свою версію під свій акаунт.
- 109.8–113.7 Ідеї(?), відео, поради для зйомки та питання в коментарях.

End (144157): take 1 «Пишу слово аналіз, щоб отримати посилання. І це безкоштовно.» 1.58–5.72; take 2 repeats the first sentence 5.72–7.60.

## Build plan (draft, waiting for Ruta's pointers)
Hand cut like work/r94/mkcut.py (cut.py's silence trim would eat clicks). Minimal subtitles: short phrase captions,
not the usual word-by-word style. Follow RUTA/CHECKLIST.md.

A. Speaking reel(s): hook → screen tutorial with voiceover, dead air cut (gaps 23–31, 37–48, 58–70 loading sped up,
   84–87, 100–103) → end CTA take 1 (+ «аналіз» keyword pop). Target ~45–55 s.
   Each of H1/H2/H3 can front its own version (same body), pending Ruta.
B. No-speech reel: reaction 2 s → same screen cut with the voiceover muted → end CTA (?). Audio: music bed + key-mech
   click SFX on the pointer taps (?). Snapchat-style text bar near the bottom (translucent black strip, white centered
   text) over the reaction and/or the whole reel; text comes from Ruta.

## Ruta's pointers (Dec 17, 11:45 UTC)
- One speaking reel per hook (3 reels, same body). Subtitles = her words, 2–3 words at a time.
- Title per reel, on top (or oversized, left-aligned, behind her via person matte; her sketch pending):
  1. «Сайт, що врятує СММ для бьюті» 2. «Кращий друг СММ» 3. «Хочеш набрати підписників в 2027?»
- Style ref: IG reel screenshot, stacked condensed title, first word red, white heavy lines, last line italic,
  small 3-line white subtitle block right-aligned. Rough mock: work/b1217/title_mock.py (Fira Sans Extra Condensed
  Black/BlackItalic, Cyrillic, fonts in work/b1217/fonts).

## Ruta's title sketches (Dec 17, 11:47 UTC; "general vibe, none definite") → work/b1217/ruta-title-sketches.jpg
Replaces the condensed/red mock. Bold white sans, mostly lowercase, LEFT-aligned in the wall space above her head
(y ≈ 300–560 of 1920, x from ≈ 70), no box, light shadow only. Mixed sizes: one key word big.
Proposed per reel (key word big):
1. «сайт, що / ВРЯТУЄ / СММ для бьюті» (+ 💅 emoji optional)
2. «кращий / ДРУГ / СММ»
3. «хочеш набрати / ПІДПИСНИКІВ? / в 2027» (last line right-aligned under the big word, as in her sketch)
Font: her sketches use a Roboto/Google Sans-like bold; use GoogleSans-700 / ProductSans-Black (already in repo).
Subtitles: her own words, 2–3 at a time, small white bold, lower third, no word-by-word highlight.
Title shows only for the hook, ~2–3 s, then disappears (Ruta 11:48).

## More pointers (Dec 17, 11:48 UTC)
- Ringing whoosh at the very start of the reels: 4 candidates from work/b1217/whoosh_gen.py
  (project files batch-1217/whoosh/*.mp3), waiting for her pick.
- Snapchat bar text (no-speech reel): «ЧОМУ МЕНІ НІХТО ЦЕ НЕ ПОКАЗАВ??😭». Look: full-width translucent black strip
  (~92 px, alpha 0.6) at ~70% height, white Google Sans 500 centered, APPLE emoji image (work/b1217/apple-1f62d.png, emoji-datasource-apple 64 px; Ruta 11:50). Mock: batch-1217/snapchat-bar-mock.jpg.
- End CTA keyword (11:50): NOT animated. Static centered text, white bold sans, light shadow, lower middle
  (y ≈ 1380–1620): «пиши в коментарі» (small) / «АНАЛІЗ» (big caps) / «щоб спробувати безкоштовно» (small).
  Ref: work/b1217/ruta-cta-ref.jpg. Shown for the whole CTA clip, replacing the bottom subtitles there.
- SFX (11:55): opening = /mnt/project-files/sfx-lib/metallic-riser.wav (Ruta approved). Library + her usage notes in
  PR 39 (RUTA/assets/sfx-lib/): swish/whoosh = transitions, click = transitions + element appear, pop = elements,
  typing = text appearing, money/"culin" = money/success, camera = transitions + appear. Short synth whooshes and
  riser candidates (b1217/*.mp3) are rejected/fallback only.
