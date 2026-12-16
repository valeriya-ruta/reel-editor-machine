# -*- coding: utf-8 -*-
"""Reel 94's plate, cut by hand (tools/cut.py is built for talking heads: its
silence-trim would eat the clicks this screen tutorial is about, and it can't
move the CTA). Clips are raw-file seconds, best take of each line; the CTA she
recorded after «Погнали!» goes to the end. Writes the same files cut.py does:
reel-94/assets/voice.mp4, work/r94/cut.json, cut.txt, words.json.
    python3 work/r94/mkcut.py
"""
import json, os, subprocess, wave
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
SRC = os.path.join(os.environ.get("CUT_RAW", os.path.join(ROOT, "work", "inbox-1215")), "20261215_150222.mp4")
SCR = os.path.join(os.environ.get("CUT_SCRATCH", "/tmp/cutw"), "r94")
FPS, SR = 30, 48000
CLIPS = [  # (src_in, src_out, what)
    (1.15, 7.95, "hook: Зараз за 30 секунд ... генерувати картинки за 2 гривні"),   # keep «за 2 гривні» (Ruta 12-16)
    (8.05, 8.62, "Погнали!"),
    (21.85, 25.75, "браузер, openrouter.ai"),
    (28.30, 30.85, "реєструємось, дашборд"),
    (32.75, 34.10, "акаунт"),
    (35.75, 37.75, "Знаходимо Credits"),
    (44.85, 47.95, "кнопка, мінімум 5 доларів (take 2)"),
    (49.70, 52.45, "Claude, Connectors"),
    (54.65, 56.25, "натискаємо на Add"),
    (62.00, 64.55, "друга кнопка Add custom connector (take 2)"),
    (80.15, 82.60, "вставляємо ось це посилання ось сюди (best take)"),
    (88.10, 88.85, "Continue"),
    (95.05, 98.05, "Називаємо OpenRouter і натискаємо Add"),
    (103.15, 105.15, "авторизацію"),
    (114.30, 116.80, "permissions (take 3)"),
    (118.60, 120.25, "Змінюємо Needs approval"),
    (124.45, 127.40, "на Always allow + rows"),
    (9.40, 11.60, "CTA: Якщо було корисно, підпишись (moved to end)"),
]

def main():
    os.makedirs(SCR, exist_ok=True)
    wav = os.path.join(SCR, "full48.wav")
    if not os.path.exists(wav):
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", SRC, "-vn", "-ac", "2", "-ar", str(SR),
                        "-c:a", "pcm_s16le", wav], check=True)
    with wave.open(wav) as f:
        audio = np.frombuffer(f.readframes(f.getnframes()), np.int16).reshape(-1, 2).astype(np.float32)
    utts = [json.loads(l) for l in open(os.path.join(HERE, "utt.jsonl"), encoding="utf-8")]
    words = [w for u in utts for w in u.get("words", [])]
    clips, tl, segs, parts, outw = [], 0.0, [], [], []
    fade = int(0.010 * SR)
    for i, (a, b, what) in enumerate(CLIPS):
        n = int(round((b - a) * FPS))
        p = os.path.join(SCR, "seg_%02d_%.3f_%d.mp4" % (i, a, n))
        if not os.path.exists(p):
            subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", "%.4f" % a, "-i", SRC, "-an",
                            "-vf", "scale=1080:1920:flags=lanczos,fps=30", "-frames:v", str(n), "-c:v", "libx264",
                            "-crf", "16", "-preset", "fast", "-pix_fmt", "yuv420p", "-r", "30", p + ".tmp.mp4"], check=True)
            os.replace(p + ".tmp.mp4", p)
        segs.append(p)
        a0, m = int(round(a * SR)), int(round(n / FPS * SR))
        seg = audio[a0:a0 + m].copy()
        r = np.linspace(0, 1, fade)[:, None]
        seg[:fade] *= r; seg[-fade:] *= r[::-1]
        parts.append(seg)
        bb = a + n / FPS
        for w in words:
            mid = (w["s"] + w["e"]) / 2
            if a <= mid < bb:
                outw.append({"w": w["w"], "s": round(tl + max(w["s"], a) - a, 3), "e": round(tl + min(w["e"], bb) - a, 3)})
        clips.append({"tl": round(tl, 3), "src_in": a, "dur": round(n / FPS, 3), "frames": n, "frame": "base", "text": what})
        tl += n / FPS
    lst = os.path.join(SCR, "list.txt")
    open(lst, "w").write("".join("file '%s'\n" % s for s in segs))
    vcat = os.path.join(SCR, "video.mp4")
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", vcat], check=True)
    # Ruta 12-16: hook and CTA were quieter than the screen steps -> level every
    # clip to the same speech loudness (loud 30 % of 20 ms frames), then loudnorm.
    def act(x):
        f = int(0.02 * SR); k = len(x) // f
        r = np.sqrt((x[:k * f].reshape(k, f, 2) ** 2).mean(axis=(1, 2)))
        r = np.sort(r)[::-1]
        return float(r[:max(1, int(len(r) * 0.3))].mean()) + 1e-9
    lv = [act(x) for x in parts]
    tgt = float(np.median(lv))
    parts = [x * min(4.0, tgt / l) for x, l in zip(parts, lv)]
    vo = np.vstack(parts)
    ow = os.path.join(SCR, "voice.wav")
    with wave.open(ow, "w") as f:
        f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR)
        f.writeframes(np.clip(vo, -32768, 32767).astype(np.int16).tobytes())
    out = os.path.join(ROOT, "reel-94", "assets", "voice.mp4")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", vcat, "-i", ow, "-map", "0:v", "-map", "1:a",
                    "-c:v", "copy", "-af", "loudnorm=I=-15:TP=-1.5:LRA=9", "-ar", "48000", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out], check=True)
    json.dump({"text": " ".join(w["w"] for w in outw), "words": outw},
              open(os.path.join(HERE, "words.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump({"source": SRC, "duration": round(tl, 3), "clips": clips, "no_paint": []},
              open(os.path.join(HERE, "cut.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    with open(os.path.join(HERE, "cut.txt"), "w", encoding="utf-8") as f:
        f.write("raw 131.2s -> plate %.2fs, %d clips (hand cut, mkcut.py)\n\nCLIPS\n" % (tl, len(clips)))
        for c in clips:
            f.write("  %6.2f  src %7.2f  %5.2fs  %s\n" % (c["tl"], c["src_in"], c["dur"], c["text"]))
    fr = subprocess.run(["ffprobe", "-v", "error", "-count_packets", "-select_streams", "v", "-show_entries",
                         "stream=nb_read_packets", "-of", "csv=p=0", out], capture_output=True, text=True).stdout.strip()
    print("PLATE FRAMES %s  DUR = %.3f" % (fr, (int(fr) - 0.5) / 30.0))

main()
