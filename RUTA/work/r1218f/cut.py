# -*- coding: utf-8 -*-
"""Reel 1218f (own finance tracker, vibe-coding setup): mix of two takes, raw 20261218_220431 (A)
and 20261218_220816 (B, the better one, used for most of the body).

Ruta 12-18: hook without the "everyone laughs at vibe coders" intro, start on «що робити, якщо
ти реально хочеш зробити собі трекер фінансів»; cut over-explaining and mistakes but keep a
logical progression (don't over-cut). Inner pauses >= MIN_SIL are collapsed (PRE/POST kept).
Pieces are [take, raw in, raw out] in raw seconds (16 kHz RMS envelope islands).

    CUT_RAW=/tmp/in1218f python3 work/r1218f/cut.py  -> reel-1218f/assets/voice.mp4, work/r1218f/cut.json
"""
import json
import os
import subprocess
import wave

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
STEMS = {"A": "20261218_220431", "B": "20261218_220816"}
FPS, SR = 30, 48000
MIN_SIL, PRE, POST = 0.25, 0.07, 0.07
KEEP = [
    ("A", 11.665, 17.12),    # hook: що робити, якщо ти реально хочеш … класний дашборд?  (drops «всі сміються з вайб-кодерів … Але»)
    ("A", 17.58, 18.36),    # Розповідаю.
    ("B", 16.40, 26.70),    # Перше – це штучний інтелект … ChatGPT → Codex … Claude → Claude Code.
    ("A", 28.43, 35.88),    # Немає абсолютної різниці … Claude – моя любов.
    ("B", 27.22, 40.30),    # Друге – GitHub … New Repository … Private … створюєш репозиторій.
    ("B", 40.78, 43.04),    # Далі, тобі потрібна база даних.
    ("A", 68.27, 71.28),    # База даних нам потрібна для того, щоб зберігалась інформація.
    ("B", 43.35, 53.20),    # Обираєш або Supabase, або Neon … створюєш там також проєкт
    ("B", 54.80, 57.00),    # зберігаєш API ключ.   (12-18 fix: drawn-out «і/е» filler B 53.8-54.2 dropped; B 57.7-62.4 muddled line dropped)
    ("B", 64.88, 84.20),    # Третє – Hosting … Vercel … GitHub → Vercel сам оновлюється.
    ("B", 85.17, 96.88),    # І четверте – банківські дані … Monobank … ключ API … дані.  (12-18 fix: tired look-away B 96.9-97.5 cut)
    ("B", 121.69, 128.03),  # останній дуже важливий крок – Vercel … Environment Variables.  (3 false starts dropped)
    ("B", 135.45, 141.26),  # І додаєш туди API ключі … як секрет.
    ("B", 141.79, 161.20),  # Claude Code … Він сам все зробить … Ура!
    ("A", 202.82, 210.00),  # На це піде десь година, можливо, дві … дуже просто.
    ("B", 161.69, 168.96),  # І все … офіційна вайб-кодерка … підпишись.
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
    rawdir = os.environ.get("CUT_RAW", "/tmp/in1218f")
    scr = os.environ.get("CUT_SCRATCH", "/tmp/cutw/r1218f")
    os.makedirs(scr, exist_ok=True)
    aud, sil = {}, {}
    for t, stem in STEMS.items():
        wav = os.path.join(scr, t + ".wav")
        if not os.path.exists(wav):
            subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", os.path.join(rawdir, stem + ".mp4"), "-vn",
                            "-ac", "2", "-ar", str(SR), "-c:a", "pcm_s16le", wav], check=True)
        sil[t] = silences(wav)
        with wave.open(wav) as f:
            aud[t] = np.frombuffer(f.readframes(f.getnframes()), np.int16).reshape(-1, 2).astype(np.float32)
    pieces = []
    for tk, ka, kb in KEEP:
        t = ka
        for a, b in sil[tk]:
            if a > ka + 0.05 and b < kb - 0.05:
                pieces.append((tk, t, a + POST))
                t = b - PRE
        pieces.append((tk, t, kb))
    pieces = [(tk, round(a, 3), round(b, 3)) for tk, a, b in pieces if b - a > 0.15]

    segs, parts, clips, tl = [], [], [], 0.0
    fade = int(0.008 * SR)
    for i, (tk, a, b) in enumerate(pieces):
        n = int(round((b - a) * FPS))
        p = os.path.join(scr, "seg_%s_%.3f_%d.mp4" % (tk, a, n))
        if not os.path.exists(p):
            subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", "%.4f" % a,
                            "-i", os.path.join(rawdir, STEMS[tk] + ".mp4"), "-an",
                            "-vf", "scale=1080:1920:flags=lanczos,fps=30", "-frames:v", str(n), "-c:v", "libx264",
                            "-crf", "15", "-preset", "fast", "-pix_fmt", "yuv420p", "-r", "30", p + ".tmp.mp4"], check=True)
            os.replace(p + ".tmp.mp4", p)
        segs.append(p)
        m = int(round(n / FPS * SR))
        a0 = int(round(a * SR))
        seg = aud[tk][a0:a0 + m].copy()
        if len(seg) < m:
            seg = np.vstack([seg, np.zeros((m - len(seg), 2), np.float32)])
        r = np.linspace(0, 1, fade)[:, None]
        seg[:fade] *= r
        seg[-fade:] *= r[::-1]
        parts.append(seg)
        clips.append({"tl": round(tl, 4), "take": tk, "src_in": a, "src_out": round(a + n / FPS, 4), "dur": round(n / FPS, 4)})
        tl += n / FPS
    # level the two takes: match each take's speech RMS to take B (CHECKLIST #20)
    def rms(x):
        y = x.mean(1)
        y = y[:len(y) // 480 * 480]
        v = np.sqrt((y ** 2).reshape(-1, 480).mean(1))
        v = v[v > np.percentile(v, 40)]
        return float(np.sqrt((v ** 2).mean())) if len(v) else 1.0
    ref = rms(np.vstack([p for p, c in zip(parts, clips) if c["take"] == "B"]))
    ga = ref / rms(np.vstack([p for p, c in zip(parts, clips) if c["take"] == "A"]))
    print("take A gain %.2f dB" % (20 * np.log10(ga)))
    parts = [p * ga if c["take"] == "A" else p for p, c in zip(parts, clips)]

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
    out = os.path.join(ROOT, "reel-1218f", "assets", "voice.mp4")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", vcat, "-i", wv, "-filter_complex",
                    "[1:a]loudnorm=I=-15:TP=-1.5:LRA=9,aresample=48000[a]", "-map", "0:v", "-map", "[a]",
                    "-c:v", "libx264", "-crf", "15", "-preset", "fast", "-pix_fmt", "yuv420p", "-r", "30",
                    "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out], check=True)
    fr = int(subprocess.run(["ffprobe", "-v", "error", "-count_packets", "-select_streams", "v", "-show_entries",
                             "stream=nb_read_packets", "-of", "csv=p=0", out], capture_output=True, text=True).stdout.strip())
    json.dump({"frames": fr, "duration": int((fr - 0.5) / FPS * 1000) / 1000.0, "clips": clips},
              open(os.path.join(HERE, "cut.json"), "w"), indent=1)
    print("pieces %d  kept raw %.2f s -> %.2f s  PLATE FRAMES %d" % (len(clips), sum(b - a for _, a, b in KEEP), tl, fr))


if __name__ == "__main__":
    main()
