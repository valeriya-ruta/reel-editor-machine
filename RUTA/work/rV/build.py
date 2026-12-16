"""VLOG-1215 build: edl.json -> per-segment extracts -> concat -> phrase captions -> audio (pad bed + loudnorm -14) -> final + 720p preview.
Intermediates go to $SCRATCH (default /tmp/vlog1215). Run: python3 work/rV/build.py"""
import json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
TMP = os.environ.get("SCRATCH", "/tmp/vlog1215"); os.makedirs(TMP, exist_ok=True)
E = json.load(open(os.path.join(HERE, "edl.json"), encoding="utf-8"))
def run(a): print(" ".join(a)[:300], flush=True); subprocess.run(a, check=True)
def raw(s): return os.path.join(HERE, "raw", s + ".mp4")

def lufs(path, ss, t, af=""):
    r = subprocess.run(["ffmpeg", "-nostats", "-ss", str(ss), "-t", str(t), "-i", path, "-vn", "-af",
                        (af + "," if af else "") + "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    return float(r.split("Integrated loudness:")[1].split("I:")[1].split("LUFS")[0])

# 1) per-source speech gain -> -16 LUFS (static gain, keeps her dynamics), ambience -> -34
gains = {}
for r in E["ranges"]:
    if r["audio"] == "mute": continue
    key = (r["src"], r["audio"])
    if key in gains: continue
    rs = [x for x in E["ranges"] if (x["src"], x["audio"]) == key]
    L = lufs(raw(rs[0]["src"]), rs[0]["start"], rs[0]["end"] - rs[0]["start"])
    gains[key] = max(-12, min(18, (-16 if r["audio"] == "speech" else -34) - L))
    print("gain", key, "%.1f LUFS -> %+.1f dB" % (L, gains[key]))

# 2) per-segment extract (1080x1920@30, 30 ms audio fades), PCM audio for lossless concat
segs, off, words = [], 0.0, []
for i, r in enumerate(E["ranges"]):
    sp = r["speed"]; src_len = r["end"] - r["start"]; d = round(src_len / sp * 30) / 30
    out = os.path.join(TMP, "seg%02d.mkv" % i); segs.append(out)
    vf = "setpts=(PTS-STARTPTS)/%g,fps=30,scale=1080:1920:flags=lanczos,setsar=1,format=yuv420p" % sp
    fade = "afade=t=in:st=0:d=0.03,afade=t=out:st=%.3f:d=0.03" % (d - 0.03)
    if r["audio"] == "mute":
        a = ["-f", "lavfi", "-t", "%.3f" % d, "-i", "anullsrc=r=48000:cl=stereo"]; amap = "1:a"; af = "anull"
    else:
        a = []; amap = "0:a"; af = "volume=%.2fdB,%s" % (gains[(r["src"], r["audio"])], fade)
    if not os.path.exists(out):
        run(["ffmpeg", "-v", "error", "-y", "-ss", str(r["start"]), "-t", "%.3f" % src_len, "-i", raw(r["src"])] + a +
            ["-map", "0:v", "-map", amap, "-vf", vf, "-af", af + ",aresample=48000,apad", "-t", "%.3f" % d,
             "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-r", "30", "-c:a", "pcm_s16le", "-ac", "2", out])
    r["out_start"], r["out_dur"] = off, d
    if r["audio"] == "speech":
        fix = E["caption_fix"].get(r["src"], {})
        for w in json.load(open(os.path.join(HERE, "asr", r["src"] + ".json"), encoding="utf-8"))["words"]:
            if not (r["start"] < (w["s"] + w["e"]) / 2 < r["end"]): continue
            w = dict(w, s=max(w["s"], r["start"]))
            t = w["w"]; k = "%s@%g" % (t, round(w["s"], 2))
            if k in fix: t = fix[k]
            elif t in fix: t = fix[t]
            if t is None: continue
            words.append({"w": t, "s": round(w["s"] - r["start"] + off, 3), "e": round(min(w["e"], r["end"]) - r["start"] + off, 3)})
    off += d
json.dump({"words": words}, open(os.path.join(HERE, "words_out.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=0)
json.dump([{k: r[k] for k in ("src", "start", "end", "speed", "beat", "out_start", "out_dur")} for r in E["ranges"]],
          open(os.path.join(HERE, "timeline.json"), "w"), indent=1)
print("TOTAL %.3f s" % off)

# 3) concat (stream copy)
lst = os.path.join(TMP, "list.txt"); open(lst, "w").write("".join("file '%s'\n" % s for s in segs))
base = os.path.join(TMP, "base.mkv")
run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", base])

# 4) captions (her phrase style; no trim)
capd = os.path.join(TMP, "cap.mkv")
run([sys.executable, os.path.join(HERE, "caps_notrim.py"), base, capd, "--words", os.path.join(HERE, "words_out.json")])

# 5) audio: soft pad bed under the B-roll stretches, then 2-pass loudnorm to -14 LUFS / -1.5 dBTP
broll = []
for r in E["ranges"]:
    if r["audio"] != "speech":
        s, e = r["out_start"], r["out_start"] + r["out_dur"]
        if broll and abs(broll[-1][1] - s) < 0.01: broll[-1][1] = e
        else: broll.append([s, e])
print("B-roll windows", broll)
# A-major-7 pad (A2 E3 C#4 G#4) with slow tremolo, low-passed; enabled only in B-roll windows with 0.6 s ramps
ramp = "+".join("clip((t-%.2f)/0.6,0,1)*clip((%.2f-t)/0.6,0,1)" % (s, e) for s, e in broll)
pad = ("aevalsrc='(0.30*sin(2*PI*110*t)+0.22*sin(2*PI*164.81*t)+0.16*sin(2*PI*277.18*t)+0.10*sin(2*PI*415.30*t))"
       "*(0.75+0.25*sin(2*PI*0.25*t))*(%s)':s=48000:d=%.3f,lowpass=f=1800,aformat=channel_layouts=stereo,volume=-20dB" % (ramp, off))
pre = "[0:a][1:a]amix=inputs=2:normalize=0:duration=first[m]"
r1 = subprocess.run(["ffmpeg", "-nostats", "-i", capd, "-f", "lavfi", "-i", pad, "-filter_complex",
                     pre + ";[m]loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"],
                    capture_output=True, text=True).stderr
m = json.loads(r1[r1.rindex("{"):r1.rindex("}") + 1])
ln = ("loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=%s:measured_TP=%s:measured_LRA=%s:measured_thresh=%s:offset=%s:linear=true"
      % (m["input_i"], m["input_tp"], m["input_lra"], m["input_thresh"], m["target_offset"]))
final = os.path.join(HERE, "VLOG-1215.mp4")
run(["ffmpeg", "-v", "error", "-y", "-i", capd, "-f", "lavfi", "-i", pad, "-filter_complex", pre + ";[m]" + ln + ",aresample=48000[a]",
     "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", final])
run(["ffmpeg", "-v", "error", "-y", "-i", final, "-vf", "scale=720:1280:flags=lanczos", "-c:v", "libx264", "-crf", "28",
     "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart",
     os.path.join(HERE, "VLOG-1215-PREVIEW-720p.mp4")])
print("DONE", final)
