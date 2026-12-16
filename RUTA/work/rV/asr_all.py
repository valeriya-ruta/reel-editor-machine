# Transcribe all raw clips (Ukrainian, word-level) with openai-whisper; cached per clip.
import whisper, json, sys, os, glob
m = whisper.load_model(sys.argv[1] if len(sys.argv) > 1 else "medium")
for f in sorted(glob.glob(os.path.join(os.path.dirname(__file__), "raw", "*.mp4"))):
    out = os.path.join(os.path.dirname(__file__), "asr", os.path.basename(f)[:-4] + ".json")
    if os.path.exists(out): continue
    r = m.transcribe(f, language="uk", word_timestamps=True, verbose=False, condition_on_previous_text=False)
    w = [{"w": x["word"].strip(), "s": round(float(x["start"]), 3), "e": round(float(x["end"]), 3)}
         for s in r["segments"] for x in s.get("words", [])]
    json.dump({"text": r["text"].strip(), "words": w}, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("DONE", f, len(w), flush=True)
