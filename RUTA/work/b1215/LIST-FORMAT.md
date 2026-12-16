# List reels: her format (2026-12-15). Applies to 74, 85, 87, 90, 92. Overrides the older NOTE.md idea.
Reference: app-screenshots/list-format/reference.jpg (her screenshot of another creator's "40 VISUAL HOOKS").

## Layout (copy the reference)
- Top third: BIG bold caps title (e.g. «40 СЛІВ ДЛЯ ВАЙБКОДИНГУ»), WHITE (her background is blue; not lime),
  slight shadow. Exact title/subtitle text: see TITLES below; if empty for this reel, take it from her script; under it a smaller white subtitle with the key words in bold.
- Below: the numbered list in columns (40 → 3 columns 14/13/13; 30 → 3×10; 10 → 2×5 or one column),
  small white text with a soft shadow, over her footage (no card / box). Her face stays clear in the lower half.
- From the first frame ALL numbers 1..N are on screen but empty; each item's text types in next to its number
  the moment she says it, and stays. Items she never says stay empty numbers (that is the point: people save it).
- Fast paced. No intro slide.

## Illustrations
- 85 (30 rules) and 90 (10 effects): illustrate as many items as possible, ON her video, literally:
  "words behind me" = a real word behind her (matte); "orbiting" = images orbiting her; "safe zone" = highlight the
  IG safe zone on the frame; "zoom" = zoom; etc. Each ~1-2 s, list stays visible (dim it at most).
- 74 (40 vibecoding words): do NOT force one per word. Only the easy ones, small and quick: GitHub = logo,
  RLS = tiny 3-row table with a padlock, Supabase/Vercel = logo, API = two boxes + arrow, etc.
- 92 (40 AI-editing techniques): fewer examples, NOT full-video. Like the reference's bottom row: small mockup cards
  (phone-frame thumbnails, ~1/4 width) popping up in the lower part of the frame for a few items, 1-2 s each.
- 87 (what I automated): NO tool logos (she names no tools). Simple icon animations that say the item literally,
  e.g. "call → CRM" = a phone icon flying into a small table icon; "reminder" = a bell; build in HTML/CSS, quick.
- Images: first the repo (assets/: logos, emoji, memes; app-screenshots/). Then her Google Drive, reachable by link
  with no login: `python3 work/b1215/drive_ls.py 1OlsTGi9HKdvc3t0pkSpf-vUK0FHuEL0A 3` lists everything
  (Memes, Photos, Screenshots, Raw materials...), and
  `curl -sL -o F "https://drive.usercontent.google.com/download?id=ID&export=download&confirm=t"` downloads one.
  Filenames are not descriptive: pick by folder name, download a candidate set, look at ONE contact sheet
  (PIL grid of thumbnails), not image by image. Anything still missing: build it in HTML/CSS.

## Token rule (hers)
No redo loops on these four. If something is really blocking (missing asset, the format will not fit, a check
that keeps failing after one fix), STOP: write work/rNN/BLOCKED.md (one paragraph: what and what is needed from
her), commit + push what exists, end the session. She will give the info later.

## TITLES (her exact text, 12-15). Title in CAPS as given; subtitle below in lowercase as given.
- 74 (12-16): 40 СЛІВ ВАЙБКОДЕРА / які треба знати, щоб створити свій застосунок
- 85 (12-23): 30 ПРАВИЛ AI-МОНТАЖУ / щоб Claude монтував вдвічі швидше
- 87 (12-24): 40 БІЗНЕС-ЗАДАЧ / які економлять мені 15 годин щотижня
- 92 (12-27): 40 ПРИЙОМІВ AI-МОНТАЖУ / у Claude-файлі, який я готую під тебе до консультації
- 90: none given; take it from her script.
