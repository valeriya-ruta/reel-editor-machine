# -*- coding: utf-8 -*-
"""Reel 73 — «Зараз буде весела історія» (TikTok leads I never answered).
Raw 20261201_175909, improvised (no app script): captions are what she said.

Her brief (2026-12-01): barely any animations, keep her funny facial
expressions in. So: her take uncut, word captions, and three of her own
screenshots as small cards above her head — nothing else (no behind-me word,
no memes, no half/full screens; her face is the comedy here).

Beats: IG insights (8,425 views / 71 follows) on «8 тисяч … 70 підписників»
-> TikTok grid with her red circles on «тікток, це рілс на 10 тисяч»
-> the «+» comments on «купа коментарів … плюс писали».

usage: python3 build.py
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "tools"))
from gstyle import G, Words, load_caps  # noqa: E402

NN = "73"
DUR = 69.483           # (2085 plate frames - 0.5) / 30
g = G(dur=DUR, reel=NN)
CAPS = load_caps(NN)
W = Words(CAPS)
S, E = W.s, W.e

F, J = [], []
EXTRA = u'''
    .shot { position: absolute; left: 0; right: 0; margin: auto; top: 70px; padding: 12px;
            background: #fff; border-radius: 30px;
            box-shadow: 0 1px 3px rgba(36,25,25,.10), 0 12px 36px rgba(36,25,25,.18); }
    .shot img { display: block; width: 100%; border-radius: 20px; }
'''
SHOTS = [
    ("ig", 960, S(u"8", 35.0) - 0.15, E(u"підписників,", 38.2) + 0.6),
    ("tt", 1000, S(u"тікток,", 51.3) - 0.1, S(u"У", 57.6) + 0.1),
    ("cm", 780, S(u"коментарів,", 58.8) - 0.1, E(u"писали.", 62.1) + 0.6),
]
for name, w, a, b in SHOTS:
    F.append(u'        <div id="s_%s" class="shot hid" style="width:%dpx"><img src="assets/shots/%s.png"></div>' % (name, w, name))
    J.append(u'  rise("#s_%s", %.3f); sink("#s_%s", %.3f);' % (name, a, name, b))


def main():
    chunks = g.chunks(CAPS)
    doc = g.document(title=u"Reel 73 — ліди в тіктоці", plate="assets/base.mp4",
                     front="\n".join(F), js="\n".join(J), chunks=chunks, extra_css=EXTRA)
    g.write(HERE, doc)
    print("index.html  %d caption chunks" % len(chunks))


main()
