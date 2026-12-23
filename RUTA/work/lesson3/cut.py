"""Cleanup cut for chatbot lesson 3 (raw 20261223_165757, Drive 1EUg2D360VDYGgUevIW59eaDTNvUeBakW).

    python3 cut.py <raw.mp4> <out.mp4>      writes cut.json beside this file too

Keeps every spoken word except the retakes/stumbles in DROP, then closes
pauses: words closer than JOIN s stay one piece; longer gaps shrink to
PAD_IN + PAD_OUT of air. Boundaries snap to frames (30 fps); one ffmpeg pass
with select/aselect on frame indices so audio and picture cut together.
"""
import json, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
FPS = 30
JOIN = 0.55      # gaps shorter than this are kept as spoken
PAD_IN, PAD_OUT = 0.12, 0.22

# raw time ranges whose words are removed (retakes keep the LAST clean take
# unless noted)
DROP = [
    (112.80, 118.10, "first 'у нас є наш текст ... на цьому все', redone at 122.8"),
    (266.20, 266.80, "stumble 'Валідувати.'"),
    (359.25, 371.15, "'і пишемо назву. Ми натискаємо на «Створити зміну»' repeat"),
    (520.20, 526.20, "aborted 'Отже, якщо ти хочеш...'"),
    (582.15, 586.50, "aborted 'Тобто, якщо ти хочеш зробити перевірку підписки для...'"),
    (698.20, 707.70, "abandoned 'Після того, як ми тут завершили ...' (twice)"),
    (956.90, 963.60, "first 'І все, ми знаходимось знову в нашому інтерфейсі', redone"),
    (1085.50, 1087.60, "first 'Одна частина – це клод.'"),
    (1141.10, 1151.80, "first take 'І друга частина ... Google Play ... скоро він є'"),
    (1214.70, 1215.80, "stumble 'то додатньо,'"),
    (1223.60, 1226.10, "aborted 'Тому якщо у вас будуть ще якісь питання,'"),
    (1260.35, 1262.40, "second 'Тому я сподіваюся, що ми побачимось знову' (first kept)"),
]


def keeps(words, dur):
    ws = [w for w in words
          if not any(a <= w["s"] and w["e"] <= b + 0.02 for a, b, _ in DROP)]
    runs = []
    for w in ws:
        dropped_between = runs and any(runs[-1][1] <= a and b <= w["s"] + 0.02 for a, b, _ in DROP)
        if runs and w["s"] - runs[-1][1] < JOIN and not dropped_between:
            runs[-1][1] = w["e"]
        else:
            runs.append([w["s"], w["e"]])
    out = []
    for s, e in runs:
        s, e = max(0, s - PAD_IN), min(dur, e + PAD_OUT)
        s, e = round(s * FPS) / FPS, round(e * FPS) / FPS
        if out and s <= out[-1][1]:
            out[-1][1] = e
        else:
            out.append([s, e])
    return out


def split_silences(ks, raw, min_len=0.7, keep_air=0.35):
    """Shrink silent runs (< -50 dBFS, 20 ms frames) longer than min_len that
    whisper folded into a word, so no in-sentence pause runs over keep_air."""
    import numpy as np
    pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", raw, "-f", "s16le", "-ac", "1", "-ar", "16000", "-"],
                         capture_output=True, check=True).stdout
    a = np.frombuffer(pcm, np.int16).astype(np.float32) / 32768
    a = a[:len(a) // 320 * 320].reshape(-1, 320)
    sil = 20 * np.log10(np.sqrt((a ** 2).mean(1)) + 1e-9) < -50
    out = []
    for s, e in ks:
        cur = s
        i, j1 = int(s * 50), int(e * 50)
        while i < j1:
            if sil[i]:
                j = i
                while j < j1 and sil[j]:
                    j += 1
                if (j - i) / 50 > min_len:
                    a0 = round((i / 50 + keep_air / 2) * FPS) / FPS
                    b0 = round((j / 50 - keep_air / 2) * FPS) / FPS
                    out.append([cur, a0]); cur = b0
                i = j
            else:
                i += 1
        out.append([cur, e])
    return out


def main():
    raw, dst = sys.argv[1], sys.argv[2]
    words = json.load(open(os.path.join(HERE, "raw-words.json")))["words"]
    dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                         "-of", "csv=p=0", raw]))
    ks = split_silences(keeps(words, dur), raw)
    total = sum(e - s for s, e in ks)
    json.dump({"raw": os.path.basename(raw), "fps": FPS, "keeps": ks, "dur": round(total, 3),
               "drop": DROP}, open(os.path.join(HERE, "cut.json"), "w"), indent=1, ensure_ascii=False)
    print(f"{len(ks)} pieces, {total:.1f} s of {dur:.1f} s")
    # select by frame index on both streams (audio regrouped into 1600-sample
    # = one-video-frame chunks at 48 kHz) so every cut lands on the same
    # boundary in picture and sound and nothing drifts over 70 joins
    fr = [(round(s * FPS), round(e * FPS) - 1) for s, e in ks]
    expr = "+".join(f"between(n,{a},{b})" for a, b in fr)
    spf = 48000 // FPS
    fil = os.path.join(HERE, ".filter.txt")
    with open(fil, "w") as f:
        f.write(f"[0:v]select='{expr}',setpts=N/{FPS}/TB[v];"
                f"[0:a]aresample=48000,asetnsamples=n={spf}:p=0,aselect='{expr}',asetpts=N/SR/TB[a]")
    subprocess.run(["ffmpeg", "-v", "error", "-stats", "-y", "-i", raw, "-filter_complex_script", fil,
                    "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
                    "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", dst],
                   check=True)
    os.remove(fil)


if __name__ == "__main__":
    main()
