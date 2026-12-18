# -*- coding: utf-8 -*-
"""Reel 1218a (Anthropic / Claude Console comment answer): hand cut of raw 20261218_161705.

One take, no retakes. Every silence >= MIN_SIL (10 ms RMS envelope, 16 kHz mono) is collapsed:
a piece keeps PRE s before her sound starts and POST s after it ends. Starts on her first
sound (CHECKLIST #22), plays at 1x, voice loudnorm'd.

    CUT_RAW=/tmp/in1218 python3 work/r1218a/cut.py      -> reel-1218a/assets/voice.mp4, work/r1218a/cut.json
"""
import json
import os
import subprocess
import wave

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
STEM = "20261218_161705"
FPS, SR = 30, 48000
MIN_SIL, PRE, POST = 0.25, 0.07, 0.07
# Ruta 12-18: "preferably under a minute" -> only these raw windows are kept (redundant
# repeats dropped: the 2nd/3rd «якщо в тебе підписка за 100 або 200 доларів», «тобто це не
# кешбек…» (said already), «ти можеш робити агентів…» (said already), the list of app
# features, «і взагалі все, що працює з текстом…», «вибрати моделі і так далі», «дякую за перегляд»)
KEEP = [
    (0.50, 7.50),      # hook: це дуже хороше питання … як я.
    (8.75, 16.20),     # це не якийсь кешбек, це окрема функція … 200 доларів.   («так от» dropped)
    (16.70, 26.75),    # у Клода є два продукти … Клод консоль.
    (27.00, 34.32),    # і ось ця Клод консоль … зробити свого агента
    (35.58, 36.76),    # і от туди,
    (38.92, 42.80),    # кожного місяця нараховується безкоштовні 100 доларів.
    (54.88, 62.12),    # і в моєму застосунку RUTA всі AI функції, окрім голосу в текст, основані на ось цьому Anthropic,
    (66.00, 70.92),    # (що я -> dropped, inseparable) витрачаю приблизно 20-30 доларів на місяць на всі AI функції.
    (100.66, 101.60),  # щоб їх знайти,
    (104.08, 105.70),  # переходь на ось це посилання.
    (105.98, 113.28),  # там ти входиш … скільки ти витрачаєш.
    (115.44, 117.12),  # якщо було корисно, то підпишись.
]


def silences(path):
    with wave.open(path) as f:
        x = np.frombuffer(f.readframes(f.getnframes()), np.int16).reshape(-1, 2).astype(float).mean(1)
    h = SR // 100
    k = len(x) // h
    db = 20 * np.log10(np.sqrt((x[:k * h].reshape(k, h) ** 2).mean(1)) + 1)
    thr = np.percentile(db, 20) + 8
    s = db < thr
    out, i = [], 0
    while i < k:
        if s[i]:
            j = i
            while j < k and s[j]:
                j += 1
            if (j - i) * 0.01 >= MIN_SIL:
                out.append((i * 0.01, j * 0.01))
            i = j
        else:
            i += 1
    return out


def main():
    raw = os.path.join(os.environ.get("CUT_RAW", "/tmp/in1218"), STEM + ".mp4")
    scr = os.environ.get("CUT_SCRATCH", "/tmp/cutw/r1218a")
    os.makedirs(scr, exist_ok=True)
    wav = os.path.join(scr, "raw.wav")
    if not os.path.exists(wav):
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", raw, "-vn", "-ac", "2", "-ar", str(SR),
                        "-c:a", "pcm_s16le", wav], check=True)
    allsil = silences(wav)
    pieces = []
    for ka, kb in KEEP:
        t = ka
        for a, b in allsil:
            if a > ka + 0.05 and b < kb - 0.05:     # a pause inside the window: collapse it
                pieces.append((t, a + POST))
                t = b - PRE
        pieces.append((t, kb))
    pieces = [(round(a, 3), round(b, 3)) for a, b in pieces if b - a > 0.15]

    with wave.open(wav) as f:
        aud = np.frombuffer(f.readframes(f.getnframes()), np.int16).reshape(-1, 2).astype(np.float32)
    segs, parts, clips, tl = [], [], [], 0.0
    fade = int(0.008 * SR)
    for i, (a, b) in enumerate(pieces):
        n = int(round((b - a) * FPS))
        p = os.path.join(scr, "seg_%02d_%.3f_%d.mp4" % (i, a, n))
        if not os.path.exists(p):
            subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", "%.4f" % a, "-i", raw, "-an",
                            "-vf", "scale=1080:1920:flags=lanczos,fps=30", "-frames:v", str(n), "-c:v", "libx264",
                            "-crf", "15", "-preset", "fast", "-pix_fmt", "yuv420p", "-r", "30", p + ".tmp.mp4"], check=True)
            os.replace(p + ".tmp.mp4", p)
        segs.append(p)
        m = int(round(n / FPS * SR))
        a0 = int(round(a * SR))
        seg = aud[a0:a0 + m].copy()
        if len(seg) < m:
            seg = np.vstack([seg, np.zeros((m - len(seg), 2), np.float32)])
        r = np.linspace(0, 1, fade)[:, None]
        seg[:fade] *= r
        seg[-fade:] *= r[::-1]
        parts.append(seg)
        clips.append({"tl": round(tl, 4), "src_in": a, "src_out": round(a + n / FPS, 4), "dur": round(n / FPS, 4)})
        tl += n / FPS
    lst = os.path.join(scr, "list.txt")
    open(lst, "w").write("".join("file '%s'\n" % s for s in segs))
    vcat = os.path.join(scr, "video.mp4")
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", vcat],
                   check=True)
    wv = os.path.join(scr, "voice.wav")
    with wave.open(wv, "w") as f:
        f.setnchannels(2)
        f.setsampwidth(2)
        f.setframerate(SR)
        f.writeframes(np.clip(np.vstack(parts), -32768, 32767).astype(np.int16).tobytes())
    out = os.path.join(ROOT, "reel-1218a", "assets", "voice.mp4")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", vcat, "-i", wv, "-filter_complex",
                    "[1:a]loudnorm=I=-15:TP=-1.5:LRA=9,aresample=48000[a]", "-map", "0:v", "-map", "[a]",
                    "-c:v", "libx264", "-crf", "15", "-preset", "fast", "-pix_fmt", "yuv420p", "-r", "30",
                    "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out], check=True)
    fr = int(subprocess.run(["ffprobe", "-v", "error", "-count_packets", "-select_streams", "v", "-show_entries",
                             "stream=nb_read_packets", "-of", "csv=p=0", out], capture_output=True, text=True).stdout.strip())
    json.dump({"frames": fr, "duration": int((fr - 0.5) / FPS * 1000) / 1000.0, "clips": clips},
              open(os.path.join(HERE, "cut.json"), "w"), indent=1)
    print("pieces %d  kept raw %.2f s -> %.2f s  PLATE FRAMES %d" % (len(clips), sum(b - a for a, b in KEEP), tl, fr))


if __name__ == "__main__":
    main()
