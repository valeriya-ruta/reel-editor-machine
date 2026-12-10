# -*- coding: utf-8 -*-
"""Reel 84: put the warm-up's words back into words.json.

cut-fix.json plays raw 37.99-60.12 as 'hold' clips (her warm-up is the
content, sounds and silences included) and drops the words inside from the
word-cut so the footage is not doubled. This maps those words through the hold
clips onto the plate timeline. Run after every tools/cut.py 84.
"""
import io
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
A, B = 38.0, 60.1

cut = json.load(io.open(os.path.join(HERE, "cut.json"), encoding="utf-8"))
ww = json.load(io.open(os.path.join(HERE, "words.json"), encoding="utf-8"))
holds = [c for c in cut["clips"] if not c["text"].strip()]
add = []
for l in io.open(os.path.join(HERE, "utt.jsonl"), encoding="utf-8"):
    u = json.loads(l)
    for w in u["words"]:
        if not (w["s"] >= A - 0.05 and w["e"] <= B + 0.05):
            continue
        mid = (w["s"] + w["e"]) / 2
        for c in holds:
            a, b = c["src_in"], c["src_in"] + c["dur"]
            if a <= mid < b:
                add.append({"w": w["w"], "s": round(c["tl"] + max(w["s"], a) - a, 3),
                            "e": round(c["tl"] + min(w["e"], b) - a, 3)})
                break
words = [w for w in ww["words"]] + add
words.sort(key=lambda w: w["s"])
json.dump({"text": " ".join(w["w"] for w in words), "words": words},
          io.open(os.path.join(HERE, "words.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("warm-up words added: %d" % len(add))
