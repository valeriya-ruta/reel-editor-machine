# -*- coding: utf-8 -*-
"""Rework cut of reel 1218-ruta (Ruta's 12-18 review: the 59 s cut lost the story).

The first cut ran tools/cut.py on utt.jsonl, whose word times are off by up to ~0.7 s in places
(it cut «наприклад» to «на»). This cut is explicit: KEEP spans in raw seconds (checked against
raw-words.json, a fresh faster-whisper pass, and the audio envelope), silences inside a span
shrunk to GAP, hard cuts, base framing (no zooms), same as the first plate.

    python3 recut.py            # plan -> words.json, cut.json, cut.txt
    python3 recut.py --render   # + reel-1218-ruta/assets/voice.mp4

Then: python3 ../../tools/align.py words.json script.txt captions.json (+ RUTA spelling fix below).
"""
import json
import os
import subprocess
import sys
import wave

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
SRC = os.path.join(ROOT, "work", "inbox-1218", "20261218_161326.mp4")
SCR = os.environ.get("CUT_SCRATCH", "/tmp/cutw") + "/r1218-ruta"
FPS = 30

KEEP = [  # raw seconds — what she says
    (0.30, 15.45),    # Що ж таке… MRR. Між прочим, я записала рілс… що таке RUTA. А що це таке за застосунок? Тому розповідаю.
    (15.65, 36.95),   # RUTA – це застосунок… голосових. Коли ти експерка… вебінари… довго. Але коли треба… або ще щось, то ти губишся.
    (37.08, 60.20),   # Я про це знаю… експерка, яка постійно губиться. Так от, RUTA… голосових. Ти розповідаєш… вісім дизайнів, які я сама дизайнила і обирала.
    (60.55, 67.25),   # Або пише тобі Threads, або… сторіс… на декілька днів підряд.
    (67.45, 73.62),   # І оце все і є мій застосунок RUTA. Звичайно, там є додаткові класні функції. Наприклад,
    (75.55, 86.25),   # аналіз конкурентів або аналіз рілсів… Ну, я гарантую. (a breath blip at 74.2 stays out)
    (88.35, 96.35),   # І звичайно… статистика… що робити далі.
    (111.70, 126.95),  # Коротше, RUTA – найкраще рішення для експерток… кожного божого дня.
    (142.70, 149.45),  # Тому, якщо тобі цікаво, то я дарую 14 днів… посилання.
]
# left out (her other lines): 96.5-110.6 «дуже-дуже багато маленьких функцій» + daily reminder; 127.6-140.9 MCP aside
GAP = 0.28        # a silence inside a span is shrunk to this
MIN_SIL = 0.45    # ... if it is longer than this
THR = 0.012       # RMS (float, 0..1) below this = silence


def audio48():
    os.makedirs(SCR, exist_ok=True)
    wav = os.path.join(SCR, "full48.wav")
    if not os.path.exists(wav):
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", SRC, "-vn", "-ac", "2", "-ar", "48000",
                        "-c:a", "pcm_s16le", wav], check=True)
    with wave.open(wav) as f:
        a = np.frombuffer(f.readframes(f.getnframes()), np.int16).reshape(-1, 2).astype(np.float32)
    return a


def plan(audio):
    sr, hop = 48000, 480
    mono = audio.mean(1) / 32768
    n = len(mono) // hop
    rms = np.sqrt((mono[:n * hop].reshape(n, hop) ** 2).mean(1))
    sil = rms < THR
    segs = []
    for a, b in KEEP:
        i0, i1 = int(a * 100), int(b * 100)
        cur = a
        i = i0
        while i < i1:
            if sil[i]:
                j = i
                while j < i1 and sil[j]:
                    j += 1
                if (j - i) / 100 > MIN_SIL and i > i0 and j < i1:
                    cut_a = i / 100 + GAP / 2
                    cut_b = j / 100 - GAP / 2
                    segs.append((cur, cut_a))
                    cur = cut_b
                i = j
            else:
                i += 1
        segs.append((cur, b))
    clips, tl = [], 0
    for a, b in segs:
        fr = int(round((b - a) * FPS))
        clips.append({"tl": round(tl / FPS, 3), "src_in": round(a, 3), "frames": fr, "dur": round(fr / FPS, 3)})
        tl += fr
    return clips, tl / FPS


def main():
    audio = audio48()
    clips, total = plan(audio)
    raw = json.load(open(os.path.join(HERE, "raw-words.json"), encoding="utf-8"))["words"]
    out = []
    for w in raw:
        mid = (w["s"] + w["e"]) / 2
        for c in clips:
            a, b = c["src_in"], c["src_in"] + c["dur"]
            if a <= mid < b or (w["s"] < a < w["e"] and w["e"] <= b):
                s = c["tl"] + max(w["s"], a) - a
                e = c["tl"] + min(w["e"], b) - a
                out.append({"w": w["w"], "s": round(s, 3), "e": round(e, 3)})
                break
    json.dump({"text": " ".join(w["w"] for w in out), "words": out},
              open(os.path.join(HERE, "words.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump({"source": SRC, "face": [0.5, 0.45], "duration": total, "clips": clips, "no_paint": [], "flags": []},
              open(os.path.join(HERE, "cut.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    with open(os.path.join(HERE, "cut.txt"), "w", encoding="utf-8") as f:
        f.write("raw 150.2s -> plate %.2fs, %d clips (recut.py, explicit KEEP spans)\n\n" % (total, len(clips)))
        for c in clips:
            txt = " ".join(w["w"] for w in raw if c["src_in"] <= (w["s"] + w["e"]) / 2 < c["src_in"] + c["dur"])
            f.write("  %6.2f  src %7.2f  %5.2fs  %s\n" % (c["tl"], c["src_in"], c["dur"], txt))
    print("plan: %d clips, %.2fs" % (len(clips), total))
    if "--render" not in sys.argv:
        return
    segdir = os.path.join(SCR, "segs")
    os.makedirs(segdir, exist_ok=True)
    lst = []
    for c in clips:
        p = os.path.join(segdir, "c_%.3f_%d.mp4" % (c["src_in"], c["frames"]))
        lst.append(p)
        if os.path.exists(p):
            continue
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", "%.4f" % c["src_in"], "-i", SRC, "-an",
                        "-vf", "scale=1080:1920:flags=lanczos,fps=30", "-frames:v", str(c["frames"]),
                        "-c:v", "libx264", "-crf", "17", "-preset", "fast", "-pix_fmt", "yuv420p", "-r", "30", p + ".tmp.mp4"],
                       check=True)
        os.replace(p + ".tmp.mp4", p)
    with open(os.path.join(segdir, "list.txt"), "w") as f:
        for p in lst:
            f.write("file '%s'\n" % p)
    vcat = os.path.join(SCR, "video.mp4")
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i",
                    os.path.join(segdir, "list.txt"), "-c", "copy", vcat], check=True)
    sr, fade = 48000, int(0.008 * 48000)
    parts = []
    for c in clips:
        a0, n = int(round(c["src_in"] * sr)), int(round(c["frames"] / FPS * sr))
        seg = audio[a0:a0 + n].copy()
        ramp = np.linspace(0, 1, fade)[:, None]
        seg[:fade] *= ramp
        seg[-fade:] *= ramp[::-1]
        parts.append(seg)
    vo = np.vstack(parts)
    owav = os.path.join(SCR, "voice.wav")
    with wave.open(owav, "w") as f:
        f.setnchannels(2); f.setsampwidth(2); f.setframerate(sr)
        f.writeframes(np.clip(vo, -32768, 32767).astype(np.int16).tobytes())
    dst = os.path.join(ROOT, "reel-1218-ruta", "assets", "voice.mp4")
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", vcat, "-i", owav, "-map", "0:v", "-map", "1:a",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", dst], check=True)
    fr = subprocess.run(["ffprobe", "-v", "error", "-count_packets", "-select_streams", "v", "-show_entries",
                         "stream=nb_read_packets", "-of", "csv=p=0", dst], capture_output=True, text=True).stdout.strip()
    print("PLATE FRAMES %s  DUR = %.3f" % (fr, (int(fr) - 0.5) / 30.0))


main()
