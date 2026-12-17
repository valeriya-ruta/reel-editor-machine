# -*- coding: utf-8 -*-
"""Reel 1217-H2's plate, cut by hand (like work/r94/mkcut.py, but from three raw
files): hook H2 to camera (same body as work/r1217h1/mkcut.py), the competitor-analysis screen tutorial with dead air
cut and the loading bar sped up, then end CTA take 1. Raw files in
work/inbox-1217 (CUT_RAW). Writes reel-1217h2/assets/voice.mp4 and
work/r1217h2/cut.json, cut.txt.
    CUT_SCRATCH=/tmp/cutw python3 work/r1217h2/mkcut.py
"""
import json, os, subprocess, wave
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
RAW = os.environ.get("CUT_RAW", os.path.join(ROOT, "work", "inbox-1217"))
SCR = os.path.join(os.environ.get("CUT_SCRATCH", "/tmp/cutw"), "r1217h2")
FPS, SR = 30, 48000
HOOK, SCREEN, END = "20261217_143043", "20261217_143849", "20261217_144157"
CLIPS = [  # (source, src_in, src_out, speed, what)
    (HOOK, 8.05, 12.95, 1, "H2: Цей сайт зробить з тебе дуже дорогу і затребовану СММ-спеціалістку."),
    (SCREEN, 1.00, 3.30, 1, "Відкрий сторінку свого конкурента."),
    (SCREEN, 4.25, 6.00, 1, "Скопіюй посилання."),
    (SCREEN, 9.25, 11.00, 1, "Відкрий нову вкладку"),
    (SCREEN, 17.00, 19.30, 1, "і зайди на ось цей сайт."),
    (SCREEN, 20.45, 23.05, 1, "Тепер натискай «нік конкурента»."),
    (SCREEN, 33.95, 36.35, 1, "Сюди встав посилання на конкурента. (take 2)"),
    (SCREEN, 47.50, 52.75, 1, "А сюди нік клієнтки."),
    (SCREEN, 56.60, 58.20, 1, "Натискай сюди."),
    (SCREEN, 58.20, 70.80, 6, "loading bar, 6x, muted"),
    (SCREEN, 70.90, 74.30, 1, "І ти отримуєш повний аналіз цього конкурента,"),
    (SCREEN, 76.45, 80.00, 1, "який розбирає формат найкращих рілсів."),
    (SCREEN, 80.95, 83.50, 1, "Пояснює, що взяти саме тобі."),
    (SCREEN, 87.30, 89.45, 1, "І кожен з цих рілсів"),
    (SCREEN, 96.50, 99.40, 1, "розбирається на формат,"),
    (SCREEN, 102.70, 106.60, 1, "з чого ти можеш написати свою версію під свій акаунт."),
    (SCREEN, 109.00, 113.75, 1, "Ідеї, відео, поради для зйомки та питання в коментарях."),
    (END, 0.45, 5.85, 1, "CTA take 1: Пиши слово аналіз, щоб отримати посилання. І це безкоштовно."),
]


def main():
    os.makedirs(SCR, exist_ok=True)
    audio = {}
    for stem in (HOOK, SCREEN, END):
        wav = os.path.join(SCR, stem + ".wav")
        if not os.path.exists(wav):
            subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", os.path.join(RAW, stem + ".mp4"), "-vn",
                            "-ac", "2", "-ar", str(SR), "-c:a", "pcm_s16le", wav], check=True)
        with wave.open(wav) as f:
            audio[stem] = np.frombuffer(f.readframes(f.getnframes()), np.int16).reshape(-1, 2).astype(np.float32)
    clips, tl, segs, parts, kinds = [], 0.0, [], [], []
    fade = int(0.012 * SR)
    for i, (stem, a, b, sp, what) in enumerate(CLIPS):
        n = int(round((b - a) / sp * FPS))
        p = os.path.join(SCR, "seg_%02d_%s_%.3f_%d_%d.mp4" % (i, stem[-6:], a, n, sp))
        if not os.path.exists(p):
            vf = "scale=1080:1920:flags=lanczos,fps=30"
            if sp != 1:
                vf = "setpts=PTS/%d,scale=1080:1920:flags=lanczos,fps=30" % sp
            subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", "%.4f" % a, "-i", os.path.join(RAW, stem + ".mp4"),
                            "-an", "-vf", vf, "-frames:v", str(n), "-c:v", "libx264", "-crf", "16", "-preset", "fast",
                            "-pix_fmt", "yuv420p", "-r", "30", p + ".tmp.mp4"], check=True)
            os.replace(p + ".tmp.mp4", p)
        segs.append(p)
        m = int(round(n / FPS * SR))
        if sp == 1:
            a0 = int(round(a * SR))
            seg = audio[stem][a0:a0 + m].copy()
            if len(seg) < m:
                seg = np.vstack([seg, np.zeros((m - len(seg), 2), np.float32)])
            r = np.linspace(0, 1, fade)[:, None]
            seg[:fade] *= r; seg[-fade:] *= r[::-1]
        else:
            seg = np.zeros((m, 2), np.float32)
        parts.append(seg); kinds.append(sp == 1)
        clips.append({"tl": round(tl, 3), "source": stem, "src_in": a, "speed": sp, "dur": round(n / FPS, 3),
                      "frames": n, "text": what})
        tl += n / FPS
    lst = os.path.join(SCR, "list.txt")
    open(lst, "w").write("".join("file '%s'\n" % s for s in segs))
    vcat = os.path.join(SCR, "video.mp4")
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", vcat], check=True)

    def act(x):  # speech loudness: loud 30 % of 20 ms frames
        f = int(0.02 * SR); k = len(x) // f
        r = np.sqrt((x[:k * f].reshape(k, f, 2) ** 2).mean(axis=(1, 2)))
        r = np.sort(r)[::-1]
        return float(r[:max(1, int(len(r) * 0.3))].mean()) + 1e-9
    lv = [act(x) if k else None for x, k in zip(parts, kinds)]
    tgt = float(np.median([l for l in lv if l]))
    parts = [x * min(4.0, tgt / l) if l else x for x, l in zip(parts, lv)]
    vo = np.vstack(parts)
    ow = os.path.join(SCR, "voice.wav")
    with wave.open(ow, "w") as f:
        f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR)
        f.writeframes(np.clip(vo, -32768, 32767).astype(np.int16).tobytes())
    out = os.path.join(ROOT, "reel-1217h2", "assets", "voice.mp4")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", vcat, "-i", ow, "-map", "0:v", "-map", "1:a",
                    "-c:v", "copy", "-af", "loudnorm=I=-15:TP=-1.5:LRA=9", "-ar", "48000", "-c:a", "aac", "-b:a", "192k",
                    "-movflags", "+faststart", out], check=True)
    json.dump({"duration": round(tl, 3), "clips": clips}, open(os.path.join(HERE, "cut.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    with open(os.path.join(HERE, "cut.txt"), "w", encoding="utf-8") as f:
        f.write("plate %.2fs, %d clips (hand cut, mkcut.py)\n\n" % (tl, len(clips)))
        for c in clips:
            f.write("  %6.2f  %s %7.2f x%d %5.2fs  %s\n" % (c["tl"], c["source"][-6:], c["src_in"], c["speed"], c["dur"], c["text"]))
    fr = subprocess.run(["ffprobe", "-v", "error", "-count_packets", "-select_streams", "v", "-show_entries",
                         "stream=nb_read_packets", "-of", "csv=p=0", out], capture_output=True, text=True).stdout.strip()
    print("PLATE FRAMES %s  DUR = %.3f" % (fr, (int(fr) - 0.5) / 30.0))


main()
