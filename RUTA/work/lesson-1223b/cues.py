import json, re, os
_W = json.load(open(os.path.join(os.path.dirname(__file__), "clean_words.json"), encoding="utf-8"))["words"]
def _n(s): return re.sub(r"[^\w']", "", s.lower().replace("ʼ", "'"))
_N = [_n(w["w"]) for w in _W]
def cue(phrase, after=0.0, end=False):
    """Clean-cut time of the first word of `phrase` (or end of its last word) after `after`."""
    ps = [_n(p) for p in phrase.split()]
    for i in range(len(_W) - len(ps) + 1):
        if _W[i]["s"] < after: continue
        if all(_N[i + k].startswith(ps[k]) for k in range(len(ps))):
            return _W[i + len(ps) - 1]["e"] if end else _W[i]["s"]
    raise KeyError(f"{phrase!r} after {after}")
