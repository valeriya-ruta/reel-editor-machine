# -*- coding: utf-8 -*-
"""Reel 97 — vlog: her first cold call to US beauty salons (raw 20261208_224128 + the real Kelly call).
Plate = hard-cut EDL (work/r97/edl.py -> assets/voice.mp4); here: word captions, hook, card, memes, sfx.
usage: python3 build.py   (then: python3 tools/sfx.py mix 97)"""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "tools"))
import gstyle  # noqa: E402
from gstyle import G, Words, load_caps  # noqa: E402

gstyle.MEME_MAX = 5          # a 3-min vlog: 5 memes, not her 3-per-60-s rule

NN = "97"
TL = json.load(open(os.path.join(ROOT, "work", "r97", "timeline.json")))
DUR = float(open(os.path.join(HERE, "DUR.txt")).read())
CLIP = {c["id"]: c for c in TL["clips"]}
g = G(dur=DUR, reel=NN)

CAPS = load_caps(NN, {})
W = Words(CAPS)
S, E = W.s, W.e
KS = CLIP["kelly"]["t0"]
g.cta_start = None

B, P, F, C, J = [], [], [], [], []


def js(s):
    J.append(s)


# 1 · cover hook, her own words, first 1.6 s (readable on the 3:4 grid: y 240-1680) -----------------
F.append(u'''        <div id="hook" class="hid" style="position:absolute; left:0; right:0; top:300px; text-align:center;">
          <div style="display:inline-block; padding:26px 40px 32px; border-radius:40px; background:rgba(36,25,25,.82);
               font-family:'ProductSans',sans-serif; font-weight:900; font-size:92px; line-height:1.08; letter-spacing:-0.02em;
               color:#fff; box-shadow:0 18px 50px rgba(36,25,25,.35)">ДЗВОНЮ В ХОЛОДНУ<br>САЛОНАМ В США</div>
        </div>''')
js(u'  tl.fromTo("#hook", {autoAlpha: 0, scale: .86}, {autoAlpha: 1, scale: 1, duration: .22, ease: "back.out(1.7)"}, 0.0);')
js(u'  tl.to("#hook", {autoAlpha: 0, scale: .96, duration: .16, ease: "power2.in"}, 1.5);')

# 2 · «пізніше…» card ------------------------------------------------------------------------------
c0, c1 = CLIP["CARD"]["t0"], CLIP["CARD"]["t1"]
F.append(u'''        <div id="card" class="hid" style="position:absolute; left:0; top:0; width:1080px; height:1920px; background:#141010;
             display:flex; align-items:center; justify-content:center; font-family:'ProductSans',sans-serif; font-weight:900;
             font-size:150px; color:#fff; letter-spacing:-0.02em">ПІЗНІШЕ…</div>''')
js(u'  tl.set("#card", {autoAlpha: 1}, %.3f); tl.set("#card", {autoAlpha: 0}, %.3f);' % (c0, c1))
js(u'  tl.fromTo("#card div, #card", {scale: 1}, {scale: 1.0, duration: .01}, %.3f);' % c0)
js(u'  tl.set("#caps", {autoAlpha: 0}, %.3f); tl.set("#caps", {autoAlpha: 1}, %.3f);' % (c0 - 0.02, c1))
g.sfx("whoosh-short", c0 - 0.05)

# 3 · memes ----------------------------------------------------------------------------------------
g.meme(F, J, "31", E(u"дивитися", 68.0) + 0.1, dur=1.3)
g.meme(F, J, "46", E(u"звуку", 73.1) + 0.1, dur=1.2)
g.meme(F, J, "07", E(u"можу", 91.0) + 0.05, dur=1.2)
g.meme(F, J, "12", E(u"удачі", 123.7) + 0.1, dur=1.3)
g.meme(F, J, "06", E(u"жах", 154.3) + 0.05, dur=0.85)

# 4 · sound: comic beats ---------------------------------------------------------------------------
g.sfx("boom", S(u"страшне", 4.0) - 0.05)
g.sfx("scratch", S(u"британський", 97.8) - 0.05)
g.sfx("sad", E(u"смілива", 153.0) + 0.03, db=-3)
g.sfx("notification", S(u"Hi", 124.3) - 0.35)
g.sfx("ping", S(u"Okay", 167.2) - 0.02)
g.sfx("pop", S(u"CRM-система", 43.6))
g.sfx("pop", S(u"Quo", 57.2))
g.sfx("pop", S(u"Hi", 157.7) - 0.05)

# 5 · the last second: a slow push-in on her reaction ----------------------------------------------
js(u'  gsap.set("#vid", {transformOrigin: "560px 760px"});')
js(u'  tl.fromTo("#vid", {scale: 1}, {scale: 1.14, duration: 1.6, ease: "power1.in"}, %.3f);' % (DUR - 1.6))


def main():
    chunks = g.chunks(CAPS)
    doc = g.document(title=u"Reel 97 — Дзвоню в холодну", plate="assets/base.mp4",
                     behind="\n".join(B), panel="\n".join(P), front="\n".join(F), cover="\n".join(C),
                     js="\n".join(J), chunks=chunks, blackout=[(c0 - 0.05, c1)], push=False)
    g.write(HERE, doc)
    print("index.html  %d caption chunks, %d sfx cues, %d memes" % (len(chunks), len(g.cues), len(g.memes)))


main()
