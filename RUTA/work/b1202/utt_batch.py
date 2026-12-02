# Per-utterance ASR for the 2026-12-02 batch (reels 73-94) (faster-whisper port of work/b1005/utt_batch.py).
import json, subprocess, os, re, sys
from faster_whisper import WhisperModel
RAW = "/home/user/raw-1202/"
ORDER = [("r73","20261202_115205"), ("r74","20261202_115428"), ("r75","20261202_115640"), ("r76","20261202_115814"), ("r77","20261202_120712"), ("r78","20261202_121228"), ("r79","20261202_121606"), ("r80","20261202_121850"), ("r81","20261202_122053"), ("r82","20261202_122122"), ("r83","20261202_122257"), ("r84","20261202_123042"), ("r85","20261202_123342"), ("r86","20261202_123503"), ("r87","20261202_123759"), ("r88","20261202_124006"), ("r89","20261202_124354"), ("r90","20261202_124649"), ("r91","20261202_124927"), ("r92","20261202_125204"), ("r93","20261202_125318"), ("r94","20261202_125530")]
if len(sys.argv) > 1: ORDER = [o for o in ORDER if o[0] in sys.argv[1:]]
m = WhisperModel("medium", device="cpu", compute_type="int8", cpu_threads=4)
for rid, stem in ORDER:
    wd = "work/%s" % rid; os.makedirs(wd + "/utt", exist_ok=True)
    src = RAW + stem + ".mp4"
    open(wd + "/SOURCE.txt", "w").write(os.path.abspath(src) + "\n")
    sil_p = wd + "/silences.txt"
    if not os.path.exists(sil_p):
        r = subprocess.run(["ffmpeg","-nostdin","-i",src,"-vn","-af","silencedetect=noise=-30dB:d=0.18","-f","null","-"],
                           capture_output=True, text=True, encoding="utf-8", errors="replace")
        open(sil_p,"w").write(" ".join(re.findall(r"silence_(?:start|end): [\d.]+", r.stderr)))
    toks = open(sil_p).read().split()
    ev = [(toks[i], float(toks[i+1])) for i in range(0, len(toks), 2)]
    dur = float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",src],
                               capture_output=True,text=True).stdout)
    spans, cur = [], 0.0
    for kind, t in ev:
        if kind == "silence_start:":
            if t - cur > 0.15: spans.append((cur, t))
        else: cur = t
    if ev and ev[-1][0] == "silence_end:" and dur - cur > 0.15: spans.append((cur, dur))
    if not ev: spans = [(0, dur)]
    out = wd + "/utt.jsonl"; done = set()
    if os.path.exists(out):
        for line in open(out, encoding="utf-8"): done.add(json.loads(line)["k"])
    for k, (a, b) in enumerate(spans):
        if k in done: continue
        wav = "%s/utt/u%03d.wav" % (wd, k); a0 = max(0, a - 0.12)
        subprocess.run(["ffmpeg","-nostdin","-v","error","-y","-ss","%.3f"%a0,"-to","%.3f"%(b+0.12),"-i",src,
                        "-vn","-ac","1","-ar","16000",wav], check=True)
        import wave as _w, numpy as _np; _f = _w.open(wav); _a = _np.frombuffer(_f.readframes(_f.getnframes()), _np.int16).astype(_np.float32) / 32768
        segs, _ = m.transcribe(_a, language="uk", word_timestamps=True, condition_on_previous_text=False, beam_size=5)
        segs = list(segs)
        words = [{"w": x.word.strip(), "s": round(a0 + x.start,3), "e": round(a0 + x.end,3)}
                 for s in segs for x in (s.words or [])]
        with open(out, "a", encoding="utf-8") as f:
            f.write(json.dumps({"k":k,"a":round(a,3),"b":round(b,3),"text":" ".join(s.text.strip() for s in segs),"words":words}, ensure_ascii=False)+"\n")
        os.remove(wav)
    open(wd + "/.asr-done","w").write("ok")
    print("DONE", rid, len(spans), flush=True)
print("ALL DONE", flush=True)
