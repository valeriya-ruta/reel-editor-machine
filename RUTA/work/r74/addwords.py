# DNS / RLS / MCP were cut as "hold" spans (cut-fix.json), so tools/cut.py
# leaves them out of words.json: put them back on the plate timeline.
# usage (after every tools/cut.py 74 run): python3 work/r74/addwords.py
import io, json, os
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "words.json")
d = json.load(io.open(p, encoding="utf-8"))
ws = [w for w in d["words"] if w["w"] not in ("DNS", "RLS", "MCP")]
ws += [{"w": "DNS", "s": 9.49, "e": 10.13}, {"w": "RLS", "s": 20.69, "e": 21.33},
       {"w": "MCP", "s": 22.89, "e": 23.49}]
ws.sort(key=lambda w: w["s"])
d["words"], d["text"] = ws, " ".join(w["w"] for w in ws)
json.dump(d, io.open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(ws), "words")
