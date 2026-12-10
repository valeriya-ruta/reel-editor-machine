# -*- coding: utf-8 -*-
"""Reel 96 — «Скрін → CRM: показую наживо» (follow-up to «Скрін переписки → CRM»).
Her take 20261208_215625; client name line cut, phone screen blurred in the plate
(work/r96/priv.py), punch-ins on the phone baked into the plate at 25.0 and 38.4 s.
usage: python3 build.py   (then: sh work/b1021/mattes.sh 96; python3 tools/sfx.py mix 96)"""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "tools"))
from gstyle import G, Words, load_caps  # noqa: E402

NN = "96"
DUR = float(open(os.path.join(HERE, "DUR.txt")).read())
g = G(dur=DUR, reel=NN)
FIX = {k: v for k, v in json.load(open(os.path.join(ROOT, "work", "r96", "fix.json"), encoding="utf-8")).items() if not k.startswith("(")}
FIX[(u"в", 71.3)] = u"в Клоді,"
CAPS = load_caps(NN, FIX)
# The plate was rebuilt unblurred on 2026-12-10 (work/r96/rebuild.py), so the anchor times below are the OLD plate's.
# M() maps an old time onto the new plate through the words both caption lists share.
import difflib, re as _re
_old = json.load(open(os.path.join(ROOT, "work", "r96", "old-captions.json"), encoding="utf-8"))
_n = lambda w: _re.sub(r"[^\w]", "", w.lower().replace("'", ""))
_o = [(_n(p), c["s"]) for c in _old for p in c["w"].split()]
_pairs = []
for blk in difflib.SequenceMatcher(None, [x[0] for x in _o], [_n(c["w"]) for c in CAPS], autojunk=False).get_matching_blocks():
    for k in range(blk.size):
        _pairs.append((_o[blk.a + k][1], CAPS[blk.b + k]["s"]))


def M(t):
    ps = _pairs
    if t <= ps[0][0]:
        return t + ps[0][1] - ps[0][0]
    for (a0, b0), (a1, b1) in zip(ps, ps[1:]):
        if a0 <= t <= a1:
            return b0 + (b1 - b0) * (t - a0) / max(a1 - a0, 1e-6)
    return t + ps[-1][1] - ps[-1][0]


class MW(Words):
    def hit(self, word, near):
        return Words.hit(self, word, M(near))


W = MW(CAPS)
S, E = W.s, W.e
g.cta_start = S(u"то пиши", 71.667)

B, P, F, C, J = [], [], [], [], []
BLACKOUT, PLACE = [], []


def js(s):
    J.append(s)


EXTRA = u"""
    .stp { position: absolute; display: inline-flex; align-items: center; gap: 14px; padding: 14px 26px 14px 20px;
           border-radius: 999px; background: #fff; color: #241919; font-weight: 700; font-size: 38px;
           letter-spacing: -0.01em; white-space: nowrap;
           box-shadow: 0 1px 3px rgba(36,25,25,.10), 0 10px 30px rgba(36,25,25,.14); }
    .stp .ck { width: 38px; height: 38px; border-radius: 50%; background: #7A1424; position: relative; flex: none; }
    .stp .ck::after { content: ""; position: absolute; left: 13px; top: 6px; width: 9px; height: 18px;
                      border: solid #fff; border-width: 0 4px 4px 0; transform: rotate(45deg); }
    .slash { position: absolute; left: 0; right: 0; margin: auto; width: max-content; top: 268px; padding: 12px 34px;
             border-radius: 28px; font-size: 56px; font-weight: 700; color: #241919; letter-spacing: -0.01em; }
    .slash small { display: block; font-size: 26px; font-weight: 500; color: #574142; letter-spacing: 0; margin-bottom: 2px; }
"""

# 1 · BEHIND — the cover hook ---------------------------------------------------------------
t_cov = M(2.7)
F.append(u'        <div id="bw1" class="big" style="top:262px; font-size:104px; line-height:1.02">Скрін → CRM:<br>показую наживо</div>')
js(u'  sink("#bw1", %.3f);' % t_cov)

# 2 · the slash command, rebuilt clean (no client data on it) ---------------------------------
t_sl, e_sl = S(u"slash", 26.767), E(u"call.", 27.167)
F.append(u'        <div id="sl" class="glass slash hid"><small>команда</small>/call</div>')
js(u'  rise("#sl", %.3f); sink("#sl", %.3f);' % (t_sl - 0.05, e_sl + 1.0))
g.sfx("click", t_sl + 0.15); g.sfx("whoosh-short", M(26.767))

# 3 · step labels as the list goes -----------------------------------------------------------
STEPS = [(u"CRM", S(u"CRM-систему,", 40.167), 250, 320), (u"Фінанси", S(u"фінанси.", 44.167) - 0.2, 590, 320),
         (u"Календар", S(u"в Google-календар.", 49.167), 250, 410), (u"SendPulse", S(u"SendPulse", 57.967) - 0.05, 590, 410)]
t_end = S(u"Ось", 62.367) - 0.1
for i, (txt, t, x, y) in enumerate(STEPS):
    F.append(u'        <div id="st%d" class="stp hid" style="left:%dpx; top:%dpx; width:360px; justify-content:center">'
             u'<span class="ck"></span>%s ✓</div>'.replace(u" ✓", u"") % (i, x + 90 - 180, y, txt))
    js(u'  pop("#st%d", %.3f);' % (i, t))
    g.sfx("pop", t)
ids = ",".join('"#st%d"' % i for i in range(len(STEPS)))
js(u'  tl.to([%s], {autoAlpha: 0, y: -30, duration: .35, ease: "power2.in"}, %.3f);' % (ids, t_end))
g.sfx("whoosh-short", M(40.167))

# 4 · meme -----------------------------------------------------------------------------------
g.meme(F, J, "20", E(u"статус.", 47.767) + 0.05, dur=1.1, slot="r")

# 5 · CTA ------------------------------------------------------------------------------------
t_pyshy = S(u"то пиши", 71.667) + 0.25
F.append(u'''        <div id="ctp" class="pill hid" style="left:0; right:0; margin:auto; width:max-content; top:1404px;
             font-size:44px; padding:28px 52px">Пиши «плюс» — запис на консультацію</div>''')
js(u'  pop("#ctp", %.3f);' % (t_pyshy - 0.1))
g.sfx("pop", t_pyshy - 0.1)
BLACKOUT.append((t_pyshy - 0.05, DUR))
BLACKOUT[:] = [b for b in BLACKOUT if b[1] > b[0]]


def main():
    chunks = g.chunks(CAPS, place=PLACE)
    doc = g.document(title=u"Reel 96 — Скрін → CRM наживо", plate="assets/base.mp4",
                     behind="\n".join(B), panel="\n".join(P), front="\n".join(F), cover="\n".join(C),
                     js="\n".join(J), chunks=chunks, blackout=BLACKOUT, extra_css=EXTRA)
    g.write(HERE, doc)
    print("index.html  %d caption chunks, %d sfx cues, %d mattes, %d memes" % (len(chunks), len(g.cues), len(g.mattes), len(g.memes)))


main()
