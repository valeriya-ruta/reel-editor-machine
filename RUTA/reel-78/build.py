# -*- coding: utf-8 -*-
"""Reel 78 — «Як я відмовляюся від телефона?». Posts Thu 10 Dec 2026.
Batch 2026-12-02 (raw 20261202_121228), level: BARELY ANY (her call): captions, one behind-me
cover, her own cuts and punch-ins, one meme, one proof moment (her Digital Wellbeing screenshot).

Chain: behind «9 годин у телефоні на день» (cover) -> her cuts carry the morning routine ->
meme «СПРАВКА шо в голові вавка» on «голова йде обертом» -> her real screen-time screenshot
(9 h 33 m) on «9 годин телефону на день», slow zoom to the number -> her cuts to the end.
No CTA graphic (she ends on «слідкуй далі за моїми…»).

usage: python3 build.py   (then: sh work/b1021/mattes.sh 78; python3 tools/sfx.py mix 78)
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "tools"))
from gstyle import G, Words, load_caps  # noqa: E402

NN = "78"
DUR = 156.416          # (4693 plate frames - 0.5) / 30, floored
g = G(dur=DUR, reel=NN)

FIX = {
    u"що ставиш.": u"що сталось.", u"да,": u"да,",
    u"Чешу": u"чищу", u"Ми": u"мию", u"зі": None, u"посад.": u"посуд,", u"Гутую": u"готую",
    u"Тобто": u"Тобто", (u"До", 28.9): u"до",
    u"рдук": u"РДУГ", u"десь": u"де",
    u"100": u"100-кілограмову", u"кілограмову": None,
    (u"Я не", 78.7): u"я не", u"Перші": u"перші", u"педагеньку": u"потихеньку",
    u"РИЗНЕЦЮ!": u"різницю",
    u"інстагам,": u"Instagram,", u"постійну": u"постійно", u"блогну.": u"блог.",
    u"Come": u"Ну, come", u"слідку": u"слідкуй", u"й": u"й", u"додали": u"далі",
    u"мої": u"моїми…", u"ми.": None,
}
CAPS = load_caps(NN, FIX)
# her «до» (raw 169.0-169.6) sits in a word-free hold clip of the cut (whisper's word was
# clipped to 0.1 s), so it is put back here by hand: «різницю «до» і «після».
for i, c in enumerate(CAPS):
    if c["w"] == u"різницю":
        c["e"] = 122.78
        CAPS.insert(i + 1, {"w": u"«до»", "s": 122.86, "e": 123.42, "src": "hand"})
        break
for c in CAPS:                        # «слідку й далі» -> «слідкуй далі»
    if c["w"] == u"й" and 153.4 < c["s"] < 153.7:
        c["w"] = None
CAPS = [c for c in CAPS if c["w"]]
W = Words(CAPS)
S, E = W.s, W.e

B, P, F, C, J = [], [], [], [], []
BLACKOUT, PLACE = [], []


def js(s):
    J.append(s)


EXTRA = u""

# 1 · BEHIND — «9 годин у телефоні на день», the cover frame ---------------------------
# her head top is high on this take (≈ y 490 on the wide shot): a big «9 годин» over a
# smaller «у телефоні на день», whose lower edge her hair just overlaps.
B.append(u'        <div id="bw1" class="big hid" data-layout-allow-occlusion style="top:286px; font-size:168px">9 годин<br>'
         u'<span style="font-size:76px; letter-spacing:-0.02em">у телефоні на день</span></div>')
g.matte("b1", 0.0, 3.0)
js(u'  rise("#bw1", %.3f); sink("#bw1", %.3f);' % (0.10, S(u"залежності", 1.8) + 0.4))
g.sfx("whoosh-short", 0.10)

# 2 · MEME — «СПРАВКА шо в голові вавка» on «голова йде обертом» -----------------------
g.meme(F, J, "49", E(u"обертом.", 39.12) + 0.06, dur=1.15)

# 3 · PROOF — her own Digital Wellbeing screenshot, 9 h 33 m, slow zoom to the number ---
p0 = S(u"до", 53.99) - 0.05
p1 = S(u"І,", 56.7) + 0.2
F.append(u'''        <div id="ph" class="card hid" style="left:0; right:0; margin:auto; width:604px; top:280px; padding:12px; border-radius:34px">
          <div id="phw"><img id="phi" src="assets/phone-933.jpg"></div>
        </div>''')
EXTRA += u"""
    #phw { width: 580px; height: 317px; border-radius: 24px; overflow: hidden; }
    #phi { display: block; width: 580px; height: 317px; transform-origin: 4% 10%; }
"""
js(u'  pop("#ph", %.3f);' % p0)
js(u'  tl.fromTo("#phi", {scale: 1}, X({scale: 1.8, duration: %.2f, ease: "power2.inOut"}), %.3f);'
   % (p1 - p0 - 0.6, S(u"9", 54.2) + 0.1))
js(u'  out("#ph", %.3f);' % p1)
g.sfx("pop", p0)


def main():
    chunks = g.chunks(CAPS, place=PLACE)
    doc = g.document(title=u"Reel 78 — як я відмовляюся від телефона", plate="assets/base.mp4",
                     behind="\n".join(B), panel="\n".join(P), front="\n".join(F), cover="\n".join(C),
                     js="\n".join(J), chunks=chunks, blackout=BLACKOUT, extra_css=EXTRA)
    g.write(HERE, doc)
    print("index.html  %d caption chunks, %d sfx cues, %d mattes, %d memes" % (len(chunks), len(g.cues), len(g.mattes), len(g.memes)))


main()
