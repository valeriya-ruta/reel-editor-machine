# Download each new raw file, whisper-small its first 25 s, print one line per file.
import json, subprocess, os, sys, whisper
IDS = json.load(open(sys.argv[1]))          # {stem: drive_id}
out = sys.argv[2]; os.makedirs("work/inbox-1215", exist_ok=True)
m = whisper.load_model("small"); res = {}
for stem, fid in IDS.items():
    p = "work/inbox-1215/%s.mp4" % stem
    if not os.path.exists(p):
        subprocess.run(["curl","-sSL","-o",p,"https://drive.usercontent.google.com/download?id=%s&export=download&confirm=t" % fid], check=True)
    subprocess.run(["ffmpeg","-nostdin","-v","error","-y","-t","25","-i",p,"-vn","-ac","1","-ar","16000","/tmp/m.wav"], check=True)
    res[stem] = {"id": fid, "head": m.transcribe("/tmp/m.wav", language="uk")["text"].strip()[:160]}
    json.dump(res, open(out,"w"), ensure_ascii=False, indent=1)
