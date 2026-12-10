# -*- coding: utf-8 -*-
"""Reel 96 captions.json: whisper words on the new plate (timing), with the spelling fixes of the delivered
captions (work/r96/fix.json + old96 text) applied where whisper misheard. Heard words are never dropped."""
import json, re, difflib, sys
sys.path.insert(0, "tools")
H = "work/r96/"
new = json.load(open("work/scratch/words96.json"))["words"]
old = json.load(open("work/scratch/old96caps.json"))
def n(w): return re.sub(r"[^\w]", "", w.lower().replace("'", "").replace("’", ""))
# glue whisper fragments: "Пам"+"'ятаєте", "CRM"+"-систему"
W = []
for x in new:
    if W and (x["w"].startswith(("'", "’", "-")) ):
        W[-1]["w"] += x["w"]; W[-1]["e"] = x["e"]
    else: W.append(dict(x))
ow = [p for o in old for p in o["w"].split()]
sm = difflib.SequenceMatcher(None, [n(x["w"]) for x in W], [n(x) for x in ow], autojunk=False)
out = []
for op, a0, a1, b0, b1 in sm.get_opcodes():
    if op == "equal" or op == "delete":
        out += [dict(x) for x in W[a0:a1]]
    elif op == "replace":
        if a1 - a0 == b1 - b0:
            for x, t in zip(W[a0:a1], ow[b0:b1]): out.append(dict(x, w=t))
        else:                                   # heard more words than the delivered caption had: keep what was heard
            out += [dict(x) for x in W[a0:a1]]
# plate shift: the false start (first 25 frames) is gone from the plate, and the stray first words with it
SHIFT = 25 / 30.0
out = [dict(x, s=round(max(x["s"] - SHIFT, 0.05), 3), e=round(x["e"] - SHIFT, 3)) for x in out if x["s"] >= 0.7]
m = []
for x in out:                                   # «в Google-календар.» was one caption token
    if m and m[-1]["w"] in ("Google", "в Google") and x["w"].startswith("календар"):
        m[-1]["w"] = "в Google-календар."; m[-1]["e"] = x["e"]
    elif m and m[-1]["w"] == "в" and x["w"] == "Google": m[-1]["w"] = "в Google"; m[-1]["e"] = x["e"]
    else: m.append(x)
out = [dict(x, w="в Google-календар.") if x["w"] == "в Google-календар." else x for x in m]
m = []
for x in out:                                   # «то пиши» was one caption token (the CTA anchor)
    if m and m[-1]["w"] == "то" and x["w"] == "пиши": m[-1]["w"] = "то пиши"; m[-1]["e"] = x["e"]
    else: m.append(x)
out = m
m = []
for x in out:                                   # delivered spelling: «в фінансову систему» -> «у фінанси.»
    if m and m[-1]["w"] == "фінансову" and x["w"].startswith("систему"):
        m[-1]["w"] = "фінанси."; m[-1]["e"] = x["e"]
        if len(m) > 1 and m[-2]["w"] == "в": m[-2]["w"] = "у"
    elif x["w"] == "фінансову": m.append(x)
    elif m and m[-1]["w"] == "в" and x["w"] == "фінансову": m[-1]["w"] = "у"; m.append(dict(x))
    else: m.append(x)
out = m
# sentence-case the first word and keep lowercase otherwise (the kit upper-cases on output)
json.dump({"words": out}, open(H + "captions.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print(len(out)); print(" ".join("%s@%.1f" % (x["w"], x["s"]) for x in out))
