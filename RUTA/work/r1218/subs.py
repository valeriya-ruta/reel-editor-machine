# -*- coding: utf-8 -*-
"""2-3 word subtitle chunks for reel 1218 from plate word times (faster-whisper large-v3
on the cut plate). Spelling fixes below; writes work/r1218/subs.json [[t0, t1, text]].
    python3 work/r1218/subs.py PWORDS.json
"""
import json, os, re, sys
W = [dict(w) for w in json.load(open(sys.argv[1], encoding="utf-8"))["words"]]
M = []
for w in W:                                   # join split words («пов» + «'язана», «веб» + «-сторінку»)
    w["w"] = w["w"].strip()
    if M and w["w"][:1] in "'’-" and not w["w"].startswith("-все") : M[-1]["w"] += w["w"]; M[-1]["e"] = w["e"]
    elif w["w"] == "–": continue
    elif w["w"]: M.append(w)
W = M
FIX = {"40": "14", "Way4Pay,": "WayForPay,", "фонд.": "ФОП.", "Skype.": "Stripe.", "гуглі.": "Google.", "Типу,": "типу,",
       ("в", "мій", "застосунок", "RUTA"): ("мій", "застосунок", "RUTA"),
       ("за", "стосунку"): ("з", "застосунку"), ("повертаєте", "за", "стосунок."): ("повертаєтесь", "у", "застосунок.")}
out, i = [], 0
while i < len(W):
    for k, v in FIX.items():
        if isinstance(k, tuple) and [x["w"] for x in W[i:i + len(k)]] == list(k):
            s, e = W[i]["s"], W[i + len(k) - 1]["e"]; n = len(v)
            for j, t in enumerate(v):
                out.append({"w": t, "s": s + (e - s) * j / n, "e": s + (e - s) * (j + 1) / n})
            i += len(k); break
    else:
        w = W[i]; w["w"] = FIX.get(w["w"], w["w"]); out.append(w); i += 1
W = out
chunks, cur = [], []
SHORT = {"в", "у", "з", "і", "й", "а", "та", "що", "на", "не", "я", "ти", "ми", "бо", "як", "до", "за", "це", "то"}
for k, w in enumerate(W):
    cur.append(w)
    txt = " ".join(x["w"] for x in cur)
    nxt = W[k + 1] if k + 1 < len(W) else None
    end = (re.search(r"[.,?!…]$", w["w"]) and len(cur) >= 2) or len(cur) == 3 or len(txt) > 17 \
        or (nxt and nxt["s"] - w["e"] > 0.35)
    if re.search(r"[.?!]$", w["w"]): end = True
    if end and w["w"].lower() in SHORT and nxt and len(cur) < 3: end = False   # never end on a lone preposition
    if end or not nxt:
        chunks.append(cur); cur = []
S = []
for k, c in enumerate(chunks):
    t0 = c[0]["s"]; t1 = c[-1]["e"] + 0.15
    if k + 1 < len(chunks): t1 = min(t1 + 0.4, chunks[k + 1][0]["s"])
    S.append([round(t0, 3), round(t1, 3), " ".join(x["w"] for x in c)])
json.dump(S, open(os.path.join(os.path.dirname(__file__), "subs.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=0)
for s in S: print("%6.2f %6.2f  %s" % tuple(s))
