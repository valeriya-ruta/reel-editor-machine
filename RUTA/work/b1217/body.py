# -*- coding: utf-8 -*-
"""Shared body of the batch-1217 hook reels (H1, H2, H3; the silent reel reuses
BODY for its screen part). Only the hook clip changes per reel: each reel's
mkcut.py does  CLIPS = [hook] + BODY + [CTA]  and its build.py imports SUBS,
FOCUS and SFX_RAW from here.

Round 2 (Ruta, Dec 17 19:31): gaps between steps tightened to ~0.1 s before /
~0.2 s after her voice, the «нова вкладка» step removed, «а сюди нік клієнтки»
= her second (correct) take only, loading bar removed entirely (no speed-up),
CTA lead-in trimmed (starts on her first word).
Speech on/offsets measured from the raw audio envelope (10 ms RMS), text from
faster-whisper large-v3 run on each phrase.
"""
SCREEN, END = "20261217_143849", "20261217_144157"

BODY = [  # (source, src_in, src_out, speed, what) — screen tutorial, all 1x
    (SCREEN, 0.78, 3.22, 1, "Відкрий сторінку свого конкурента."),
    (SCREEN, 4.22, 5.85, 1, "Скопіюй посилання."),
    (SCREEN, 17.02, 19.00, 1, "І зайди на ось цей сайт."),
    (SCREEN, 20.72, 23.05, 1, "Тепер натискай «нік конкурента»."),
    (SCREEN, 34.06, 36.32, 1, "Сюди встав посилання на конкурента. (take 2)"),
    (SCREEN, 50.18, 51.88, 1, "А сюди нік клієнтки. (take 2 only)"),
    (SCREEN, 56.70, 57.85, 1, "Натискай сюди."),
    (SCREEN, 70.98, 74.38, 1, "І ти отримуєш повний аналіз цього конкурента,"),
    (SCREEN, 76.85, 80.00, 1, "який розбирає формат найкращих рілсів."),
    (SCREEN, 80.80, 83.48, 1, "Пояснює, що взяти саме тобі."),
    (SCREEN, 87.40, 89.45, 1, "І кожен з цих рілсів"),
    (SCREEN, 97.40, 99.38, 1, "розбирається на формат,"),
    (SCREEN, 102.77, 106.62, 1, "з чого ти можеш написати свою версію під свій акаунт."),
    (SCREEN, 110.06, 113.78, 1, "навіть дає поради для зйомки та питання в коментарях."),
]
CTA = (END, 1.45, 5.83, 1, "CTA take 1: Пиши слово аналіз, щоб отримати посилання. І це безкоштовно.")

S, E = SCREEN[-6:], END[-6:]
# (source, raw start, text); None = the chunk before it ends there
SUBS = [
    (S, 0.90, u"відкрий сторінку"), (S, 1.96, u"свого конкурента"), (S, 3.05, None),
    (S, 4.34, u"скопіюй посилання"), (S, 5.70, None),
    (S, 17.15, u"і зайди"), (S, 17.68, u"на ось цей сайт"), (S, 18.88, None),
    (S, 20.85, u"тепер натискай"), (S, 21.82, u"«нік конкурента»"), (S, 22.92, None),
    (S, 34.18, u"сюди встав посилання"), (S, 35.40, u"на конкурента"), (S, 36.15, None),
    (S, 50.30, u"а сюди"), (S, 50.72, u"нік клієнтки"), (S, 51.75, None),
    (S, 56.82, u"натискай сюди"), (S, 57.70, None),
    (S, 71.11, u"і ти отримуєш"), (S, 72.04, u"повний аналіз"), (S, 73.20, u"цього конкурента,"), (S, 74.25, None),
    (S, 76.97, u"який розбирає"), (S, 77.98, u"формат найкращих"), (S, 79.30, u"рілсів"), (S, 79.90, None),
    (S, 81.30, u"пояснює, що"), (S, 82.04, u"взяти саме тобі"), (S, 83.35, None),
    (S, 87.51, u"і кожен"), (S, 88.25, u"з цих рілсів"), (S, 89.32, None),
    (S, 97.52, u"розбирається"), (S, 98.40, u"на формат,"), (S, 99.25, None),
    (S, 102.89, u"з чого ти"), (S, 103.50, u"можеш написати"), (S, 104.20, u"свою версію"),
    (S, 105.52, u"під свій акаунт"), (S, 106.50, None),
    (S, 110.19, u"навіть дає"), (S, 110.76, u"поради для зйомки"), (S, 111.90, u"та питання"),
    (S, 112.78, u"в коментарях"), (S, 113.65, None),
]

# screen clip src_in -> (start scale, end scale, focus x, focus y) in plate px:
# each screen clip lands slightly in and pushes smoothly onto what she points at
FOCUS = {
    0.78: (1.10, 1.22, 540, 950), 4.22: (1.15, 1.32, 480, 930), 17.02: (1.12, 1.28, 560, 760),
    20.72: (1.12, 1.28, 560, 990), 34.06: (1.12, 1.26, 600, 950), 50.18: (1.10, 1.24, 560, 950),
    56.70: (1.12, 1.28, 600, 1100), 70.98: (1.10, 1.20, 560, 900), 76.85: (1.12, 1.26, 600, 780),
    80.80: (1.12, 1.26, 560, 800), 87.40: (1.08, 1.18, 540, 1060), 97.40: (1.10, 1.24, 600, 900),
    102.77: (1.10, 1.24, 600, 860), 110.06: (1.10, 1.24, 600, 820),
}

# raw screen-file times of the click / success SFX
SFX_RAW = {"mouse": (22.10, 57.20), "culin": (72.10,)}


# ---------------------------------------------------------------- round 3 (Ruta, Dec 17 13:11 UTC)
# "the body could be even tighter, almost overlapping, but not actually, maybe 1.1x".
# Each BODY clip is cut down to its speech: 0.06 s before her first sound, 0.08 s
# after the last; pauses >= 0.26 s inside a clip collapse to 0.10 s (envelope of the
# raw audio, 10 ms RMS frames, -40 dBFS; noise floor is ~-60). The whole plate then
# plays at SPEED (setpts + atempo, pitch kept). (parent src_in, [(in, out), ...])
SPEED = 1.1
BODY3 = [
    (0.78, [(1.09, 3.07)]), (4.22, [(4.29, 5.67)]), (17.02, [(17.10, 18.86)]),
    (20.72, [(21.08, 22.88)]), (34.06, [(34.12, 36.18)]), (50.18, [(50.24, 51.72)]),
    (56.70, [(56.77, 57.69)]), (70.98, [(71.06, 74.20)]), (76.85, [(76.91, 79.87)]),
    (80.80, [(81.13, 83.37)]), (87.40, [(87.46, 89.32)]), (97.40, [(97.46, 99.15)]),
    (102.77, [(102.84, 105.18), (105.47, 106.48)]), (110.06, [(110.13, 112.05), (112.23, 113.60)]),
]
# CTA = her LAST take (double-take rule): «І це безкоштовно. Пиши слово аналіз, щоб
# отримати посилання.» raw 4.82-7.70 (take 1 «Пиши слово аналіз, щоб отримати
# посилання.» 1.6-4.15 is dropped). Starts on her first sound, no lead-in.
CTA3 = (END, 4.76, 7.80)
