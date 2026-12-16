# -*- coding: utf-8 -*-
"""Fit a one-word caption inside the frame (STYLE.md §2b, "Line width").

Her captions are 90 px Product Sans Black, one word at a time, centred on a
1080 px frame. A long compound («INSTAGRAM-СТАТИСТИКИ», 1194 px) runs off both
edges. Reel 81 shipped like that and it had happened before, so the check is
made here, once, for every caption, instead of being eyeballed per reel.

Widths come from tools/capwidth.json: per-glyph advances of the caption face
measured once in Chromium at the caption's own tracking (-0.015em). Summing
them overestimates a real word by 0-3 %, which errs on the safe side.

Rule (her call, 2026-12-16 — either is fine with her):
  1. fits in SAFE_W at full size            -> leave it
  2. has a space/hyphen/slash, both pieces fit -> two lines, split there
     (a hyphen stays at the end of line 1)
  3. otherwise                              -> shrink that word until it fits
"""
import io
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
_W = json.load(io.open(os.path.join(HERE, "capwidth.json"), encoding="utf-8"))["widths"]

FRAME_W = 1080
SAFE_W = 920          # 80 px clear of each edge: inside the plaque's soft rim
MIN_SIZE = 56         # below this it stops reading as her caption
LINE_H = 0.93         # two-line leading, in em: the pair stays out of y 1536+


def width(text, size=90):
    """rendered width in px of `text` (already upper-cased) at `size` px"""
    return sum(_W.get(c, 0.75) for c in text) * size


def max_chars(size=90):
    """rough characters-per-line at `size`, for planning (average cap ~0.62 em)"""
    return int(SAFE_W / (0.62 * size))


def fit(text, size=90, safe=SAFE_W):
    """-> {"lines": [str, ...], "size": int}. One line unless it had to split."""
    if width(text, size) <= safe:
        return {"lines": [text], "size": size}
    parts = [p for p in re.split(u"(?<=[-–/ ])", text) if p]
    if len(parts) > 1:
        # greedy: two lines, balanced at the break nearest the middle
        best = None
        for i in range(1, len(parts)):
            a, b = "".join(parts[:i]).rstrip(), "".join(parts[i:])
            wa, wb = width(a, size), width(b, size)
            if wa <= safe and wb <= safe and (best is None or max(wa, wb) < best[0]):
                best = (max(wa, wb), a, b)
        if best:
            return {"lines": [best[1], best[2]], "size": size}
    return {"lines": [text], "size": max(MIN_SIZE, int(size * safe / width(text, size)))}


def report(words, size=90):
    """words that would break the rule at full size (for auditing old builds)"""
    return [(w, round(width(w.upper(), size))) for w in words if width(w.upper(), size) > SAFE_W]
