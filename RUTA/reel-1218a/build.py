# -*- coding: utf-8 -*-
"""Reel 1218a — Claude Console's free $100/month (answer to a comment). Raw 20261218_161705.
Cut: work/r1218a/cut.py (118 s raw -> under a minute, her ask 12-18).

Ruta's notes (12-18): it answers a comment, so the spot she points at (upper left, 0.5-2 s)
stays CLEAR for IG's comment sticker -> cover text sits higher (top band, above her head), and
nothing else ever enters x < 560, y 420-820. The link she references is platform.claude.com.
"Less animations, but still some" -> five beats only:
  cover title (hook) -> two-products shuffle on her chest -> «+$100 / щомісяця» card ->
  platform.claude.com link card. Two smooth zooms (accents:
  «геніальне рішення», «20-30 доларів»), no other camera moves. Usual word captions.

usage: python3 build.py   (then: python3 tools/sfx.py mix 1218a)
"""
import io
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "tools"))
from gstyle import G, Words, mark  # noqa: E402

NN = "1218a"
CUT = json.load(io.open(os.path.join(ROOT, "work", "r1218a", "cut.json")))
DUR = CUT["duration"]
g = G(dur=DUR, reel=NN)

# whisper's mangling -> what she said (one token -> several words: split its time evenly)
FIX = {
    u"геніальна": u"геніальне", u"Руту": u"RUTA", u"-функції,": u"функції,", u"-функції.": u"функції.",
    u"тексті,": u"текст,", u"антропі,": u"Anthropic,", u"Anthropic": u"Anthropic", u"аккаунтом,": u"акаунтом,",
    u"Клодчат,": [u"Клод", u"чат,"], u"Клодкоди,": [u"Клод", u"код,"],
    u"Клодконсоль.": [u"Клод", u"Консоль."], u"Клодконсоль,": [u"Клод", u"Консоль,"],
    u"-30": None, u"20": u"20-30",
    u"руту": u"RUTA", u"антропіку,": u"Anthropic.", u"витрачають": u"Витрачаю", u"Клод.": u"Клод,",
    u"витрачаєш,": u"витрачаєш.", u"корисно.": u"корисно,", u"Так,": u"то", (u"це", 58.4): None,
    u"підпишемо.": u"підпишись.",
}


def load():
    raw = json.load(io.open(os.path.join(ROOT, "work", "r1218a", "plate.words.json"), encoding="utf-8"))["words"]
    out = []
    for c in raw:
        w = FIX.get((c["w"], round(c["s"], 1)), FIX.get(c["w"], c["w"]))
        if w is None:
            continue
        if isinstance(w, list):
            d = (c["e"] - c["s"]) / len(w)
            out += [dict(c, w=x, s=round(c["s"] + i * d, 3), e=round(c["s"] + (i + 1) * d, 3)) for i, x in enumerate(w)]
        else:
            out.append(dict(c, w=w))
    for i, c in enumerate(out):            # «20» swallows the «-30» token's time
        if c["w"] == u"20-30" and i + 1 < len(out):
            c["e"] = round(out[i + 1]["s"] - 0.02, 3)
    for a, b in zip(out, out[1:]):
        a["e"] = round(max(a["s"] + 0.10, min(a["e"], b["s"] - 0.02)), 3)
    return out


CAPS = load()
W = Words(CAPS)
S, E = W.s, W.e

F, J, BLACKOUT = [], [], []


def js(s):
    J.append(s)


t_cta = S(u"Якщо", 57.4)
g.cta_start = t_cta
CLAUDE = mark("claude", 60).replace(u'class="mark"', u'class="mark cl"')

EXTRA = u'''
    /* cover title: top band, above her head; the upper-left mid (comment sticker) stays clear */
    #ttl { position: absolute; left: 0; width: 1080px; top: 118px; text-align: center; color: #fff;
           text-shadow: 0 4px 22px rgba(0,0,0,.30), 0 1px 3px rgba(0,0,0,.22); }
    #ttl .t1 { font-family: "Google Sans"; font-weight: 700; font-size: 66px; line-height: 64px; }
    #ttl .t2 { font-family: "ProductSans"; font-weight: 900; font-size: 136px; line-height: 118px;
               letter-spacing: -0.01em; }
    .mark.cl { color: #D97757; }
    /* chest cards: centred on her chest, clear of the caption band (1413+) */
    .chest { position: absolute; left: 0; right: 0; margin: auto; width: max-content; top: 1125px; }
    .pc { display: flex; align-items: center; gap: 22px; padding: 26px 38px 26px 30px; border-radius: 36px;
          background: #fff; box-shadow: 0 1px 3px rgba(36,25,25,.10), 0 10px 30px rgba(36,25,25,.16); }
    .pc .nm { font-size: 52px; font-weight: 700; color: #241919; letter-spacing: -0.02em; }
    .pc .sb { font-size: 34px; font-weight: 500; color: #7A1424; margin-left: 6px; }
    .usd { text-align: center; padding: 26px 56px 30px; }
    .usd .n { font-size: 124px; font-weight: 700; color: #7A1424; letter-spacing: -0.04em; line-height: 1; }
    .usd .m { font-size: 40px; font-weight: 500; color: #574142; margin-top: 6px; }
    .url { display: flex; align-items: center; gap: 20px; padding: 24px 40px 24px 28px; border-radius: 999px; }
    .url .lk { width: 30px; height: 30px; flex: none; }
    .url .tx { font-size: 50px; font-weight: 500; color: #241919; letter-spacing: -0.01em; }
'''

# 1 · COVER TITLE (hook) ---------------------------------------------------------------
F.append(u'''        <div id="ttl" data-layout-allow-overlap>
          <div class="t1 tl" data-layout-allow-overlap>безкоштовні</div>
          <div class="t2 tl" data-layout-allow-overlap>100$ щомісяця</div>
        </div>''')
js(u'  tl.fromTo("#ttl .tl", {autoAlpha: 0, y: 40, scale: 1.06}, {autoAlpha: 1, y: 0, scale: 1, duration: 0.34, '
   u'ease: "power3.out", stagger: 0.08}, 0.12);')
t_ttl_off = S(u"тому", 3.16) - 0.1
js(u'  tl.to("#ttl", {autoAlpha: 0, y: -24, duration: 0.2, ease: "power2.in"}, %.3f);' % t_ttl_off)

# 2 · CAMERA — two smooth accent zooms, origin on her eyes (straight in, CHECKLIST #21) ----
js(u'  gsap.set(PUSH, {transformOrigin: "530px 640px"});')
z1, z1e = S(u"геніальне", 4.08) - 0.06, S(u"Це", 6.98) - 0.02     # «це не якийсь кешбек» starts on a cut
js(u'  tl.to(PUSH, {scale: 1.14, duration: 0.6, ease: "back.out(1.2)"}, %.3f);' % z1)
js(u'  tl.set(PUSH, {scale: 1}, %.3f);' % z1e)            # lands on the jump cut: reads as her own cut
z2 = S(u"20-30", 43.9) - 0.06
z2e = S(u"Щоб", 47.6) - 0.02
js(u'  tl.to(PUSH, {scale: 1.14, duration: 0.6, ease: "back.out(1.2)"}, %.3f);' % z2)
js(u'  tl.to(PUSH, {scale: 1, duration: 0.45, ease: "power2.inOut"}, %.3f);' % (z2e - 0.45))

# 3 · TWO PRODUCTS — shuffle on her chest ----------------------------------------------
t_p1 = S(u"Клод,", 17.1) - 0.1
t_p2 = S(u"платформа,", 21.5) - 0.1
t_p_end = E(u"агента.", 30.4) + 0.15
F.append(u'''        <div id="pr1" class="chest hid" data-layout-allow-overlap><div class="pc">%s<span class="nm">Claude</span><span class="sb">чат · код</span></div></div>
        <div id="pr2" class="chest hid" data-layout-allow-overlap><div class="pc">%s<span class="nm">Claude Console</span><span class="sb">для розробників</span></div></div>'''
         % (CLAUDE, CLAUDE))
js(u'  shuffle(["#pr1", "#pr2"], [%.3f, %.3f], %.3f);' % (t_p1, t_p2, t_p_end))
g.sfx("pop", t_p1)
g.sfx("swish-whoosh", t_p2 - 0.05, db=-4)

# 4 · +$100 every month ---------------------------------------------------------------
t_k = S(u"кожного", 32.0) - 0.05
t_100 = S(u"100", 35.2)
F.append(u'''        <div id="usd" class="chest card usd hid" style="top:1070px"><div class="n" data-layout-allow-overlap>+100$</div><div class="m" data-layout-allow-overlap>щомісяця, безкоштовно</div></div>''')
js(u'  pop("#usd", %.3f);' % (t_k))
js(u'  tl.fromTo("#usd .n", {scale: 1}, X({scale: 1.12, duration: .18, yoyo: true, repeat: 1, ease: "power2.out"}), %.3f);' % (t_100 - 0.04))
js(u'  sink("#usd", %.3f);' % (E(u"доларів.", 35.6) + 0.35))
g.sfx("money-coin-cash-register", t_100 - 0.05, db=-3)

# 5 · no meme: «less animations» (Ruta 12-18), and every meme slot would cover her face or the
#     comment-sticker zone on this framing.

# 6 · LINK — platform.claude.com ------------------------------------------------------
t_link = S(u"посилання.", 49.5) - 0.12
t_link_end = E(u"витрачаєш.", 57.2) + 0.05
F.append(u'''        <div id="url" class="chest glass url hid">%s<span class="tx">platform.claude.com</span></div>''' % CLAUDE)
js(u'  pop("#url", %.3f);' % t_link)
js(u'  sink("#url", %.3f);' % t_link_end)
g.sfx("click", t_link + 0.05)


def main():
    caps_dump = os.path.join(ROOT, "work", "r1218a", "captions.json")
    io.open(caps_dump, "w", encoding="utf-8").write(json.dumps({"words": CAPS}, ensure_ascii=False, indent=0))
    print(" ".join(u"%s/%.1f" % (c["w"], c["s"]) for c in CAPS))
    chunks = g.chunks(CAPS)
    doc = g.document(title=u"Reel 1218a — 100$ щомісяця від Claude Console", plate="assets/base.mp4",
                     front="\n".join(F), js="\n".join(J), chunks=chunks, blackout=BLACKOUT,
                     extra_css=EXTRA, push=False)
    g.write(HERE, doc)
    print("DUR %.3f  %d caption chunks, %d sfx cues, %d memes" % (DUR, len(chunks), len(g.cues), len(g.memes)))


main()
