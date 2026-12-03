# -*- coding: utf-8 -*-
"""Reel 79 — «Що треба знати, щоб навайбкодити собі LMS чи застосунок?».
Posts Fri 11 Dec 2026. Batch 2026-12-02 (raw 20261202_121606), level: normal
(the locked look, reel-61 density). STYLE.md §00 + her review of reel 61.

Chain: behind «Як навайбкодити свій застосунок?» (cover frame) -> her cuts carry
the intro -> PROOF: her own RUTA stats screenshot («38 з 106») on «зі ста з
чимось користувачами» -> the four tools through one slot, number by number
(1 штучний інтелект -> Claude / ChatGPT, meme «smug» on «я його завжди дуже
рекомендую», 2 база даних -> Supabase, meme «deal with it» on «щедрі безкоштовні
ліміти», 3 хостинг -> Vercel, 4 Mobbin / Refero) -> FULL: a screens library,
platform-ad camera (grid of apps -> one screen splits into its elements ->
кнопки / текст / анімації light up on their words) -> her cuts carry «а не
вигадуєш велосипед» -> HALF: the scheme, the four tools -> «твій застосунок» ->
CTA pill «Пиши питання в коментарі».

usage: python3 build.py   (then: sh work/b1021/mattes.sh 79; python3 tools/sfx.py mix 79)
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "tools"))
from gstyle import G, Words, load_caps, mark  # noqa: E402

NN = "79"
DUR = 104.350          # (3131 plate frames - 0.5) / 30, floored (first «якщо в тебе є» attempt cut 2026-12-03)
g = G(dur=DUR, reel=NN)
g.PANEL_TOP = 640      # panel captions: glyphs end ≈ 732, her pushed hair at ≈ 780 (in) / 835 (base)

FIX = {
    (u"веб", 13.5): u"навайбкодила", (u"кодила", 13.8): None,
    u"це власне.": u"це власний", u"Завжди": u"завжди",
    u"супа": u"Supabase,", u"бейс,": None, u"щадрі": u"щедрі",
    u"хостень,": u"хостинг,", u"Versal,": u"Vercel,",
    (u"І", 70.0): None, u"Завдяки": u"І завдяки",
    u"кло́д": u"Claude", u"обача": u"чи", u"GPT": u"ChatGPT",
    u"набагато": u"набагато.", u"просто": u"Просто", u"найпопулярніших": u"найпопулярніших,",
    u"подорожним": u"потужним", u"досяду,": u"досвіду,",
}
CAPS = load_caps(NN, FIX)
# «Просто тому» — only the one after «набагато»
for c in CAPS:
    if c["w"] == u"Просто" and abs(c["s"] - 81.3) > 1:
        c["w"] = u"просто"
# her restart «Якщо в тебе є питання» (2026-12-03 fix): the first attempt is cut, and the
# restart's first words sit in a word-free hold clip (whisper merged both attempts), so
# they go back in by hand
for i, c in enumerate(CAPS):
    if c["w"].startswith(u"питання") and c["s"] > 99:
        CAPS[i:i] = [{"w": w, "s": a, "e": b, "src": "hand"} for w, a, b in
                     [(u"Якщо", 99.36, 99.56), (u"в", 99.56, 99.62), (u"тебе", 99.62, 99.80), (u"є", 99.80, 100.05)]]
        break
W = Words(CAPS)
S, E = W.s, W.e
g.cta_start = S(u"Якщо", 99.3)

B, P, F, C, J = [], [], [], [], []
BLACKOUT, PLACE, HALF = [], [], []


def js(s):
    J.append(s)


P.append(u'<svg class="sk" id="skP" data-layout-allow-occlusion width="1080" height="1240" viewBox="0 0 1080 1240"></svg>')
EXTRA = u""

# 1 · BEHIND — the cover frame -------------------------------------------------------
B.append(u'        <div id="bw1" class="big hid" data-layout-allow-occlusion style="top:320px; font-size:105px">Як навайбкодити<br>свій застосунок?</div>')
g.matte("b1", 0.0, 3.0)
js(u'  rise("#bw1", %.3f); sink("#bw1", %.3f);' % (0.15, S(u"люди", 1.2) + 1.2))
g.sfx("whoosh-short", 0.15)

# 2 · PROOF — her RUTA stats screenshot on «зі ста з чимось користувачами» --------------
os.makedirs(os.path.join(HERE, "assets", "shots"), exist_ok=True)
shutil.copy(os.path.join(ROOT, "app-screenshots", "b1202", "claude-135359.jpg"),
            os.path.join(HERE, "assets", "shots", "stats.jpg"))
t_sta, t_plus = S(u"ста", 15.4), E(u"в плюс,", 18.6)
F.append(u'''        <div id="proof" class="glass hid" style="left:92px; top:304px; width:300px; height:292px; padding:10px; border-radius:30px">
          <div style="width:280px; height:272px; overflow:hidden; border-radius:22px; background:#fff">
            <img id="proofi" src="assets/shots/stats.jpg" style="display:block; width:600px; height:auto; margin:-30px 0 0 -18px; transform-origin:150px 140px">
          </div>
        </div>''')
js(u'  pop("#proof", %.3f); tl.fromTo("#proofi", {scale: 1}, X({scale: 1.12, duration: %.3f, ease: "none"}), %.3f); out("#proof", %.3f);'
   % (t_sta - 0.15, t_plus - t_sta + 0.4, t_sta - 0.15, t_plus + 0.3))
g.sfx("pop", t_sta - 0.15)

# 3 · ABOVE — the four tools through one slot, number by number ---------------------
EXTRA += u"""
    .shuf { top: 300px; }
    .shuf .chip { gap: 16px; }
    .shuf .chip b { display: inline-flex; align-items: center; justify-content: center; width: 50px; height: 50px;
                    border-radius: 50%; background: #7A1424; color: #fff; font-size: 30px; font-weight: 700; }
    .shuf .chip .mark { color: #241919; }
"""


def chip(cid, html):
    F.append(u'        <div id="%s" class="shuf hid"><span class="chip">%s</span></div>' % (cid, html))


ITEMS = [
    [(u"t1a", u"<b>1</b>Штучний інтелект", S(u"штучний", 29.9) - 0.05),
     (u"t1b", mark("claude", 40) + u"Claude / ChatGPT" + mark("openai", 40), S(u"Claude", 31.1) - 0.05),
     E(u"рекомендую.", 36.2) - 0.6],
    [(u"t2a", u"<b>2</b>База даних", S(u"база", 37.8) - 0.05),
     (u"t2b", u"Supabase", S(u"Supabase,", 44.5) - 0.05),
     E(u"ліміти.", 47.0) - 0.1],
    [(u"t3a", u"<b>3</b>Хостинг", S(u"хостинг,", 48.4) - 0.05),
     (u"t3b", u"Vercel", S(u"Vercel,", 51.5) - 0.05),
     E(u"користуватись.", 55.0) + 0.2],
    [(u"t4a", u"<b>4</b>Mobbin / Refero", S(u"Mobbin", 58.8) - 0.1),
     S(u"Це", 61.5) - 0.1],
]
for it in ITEMS:
    parts, end = it[:-1], it[-1]
    for cid, html, _ in parts:
        chip(cid, html)
    js(u'  shuffle([%s], [%s], %.3f);' % (", ".join('"#%s"' % c for c, _, _ in parts),
                                        ", ".join("%.3f" % t for _, _, t in parts), end))
    for _, _, t in parts:
        g.sfx("pop", t)

# 4 · MEMES — «smug» on «я його завжди дуже рекомендую», «deal with it» on free limits ----
g.meme(F, J, "50", E(u"рекомендую.", 36.2) + 0.05, dur=1.05)
g.meme(F, J, "35", E(u"ліміти.", 47.0) + 0.05, dur=1.0)

# 5 · FULL — a screens library as a platform-ad sequence -----------------------------------
# No screenshot of hers: a clean, plausible gallery of app screens (no brand UI copied,
# no numbers). Tabs «Screens / UI Elements» = «на елементи і на екрани». Window px 760 x 620.
f0 = S(u"Це", 61.5) - 0.15
f1 = E(u"анімації,", 77.5) + 0.35
t_zbir, t_rozib, t_elem = S(u"збірники", 63.0), S(u"розібрані", 67.5), S(u"елементи", 68.6)
t_ekr, t_bach = S(u"екрани.", 69.5), S(u"бачить,", 72.3)
t_knop, t_text, t_anim = S(u"кнопки,", 74.9), S(u"текст,", 76.5), S(u"анімації,", 77.5)


def phone(i, hero=False):
    # one app screen thumbnail: a header, an image block, text lines, a button
    rid = u' id="hero"' if hero else u""
    return (u'<div class="ph"%s><div class="ph-top"></div><div class="ph-img ph-c%d"%s></div>'
            u'<div class="ph-tx"%s><i></i><i></i><i class="s"></i></div>'
            u'<div class="ph-card"%s></div><div class="ph-btn"%s>Continue</div></div>'
            % (rid, i % 4, u' id="h-img"' if hero else u"", u' id="h-tx"' if hero else u"",
               u' id="h-card"' if hero else u"", u' id="h-btn"' if hero else u""))


GRID = u"".join(phone(i, hero=(i == 4)) for i in range(8))
C.append(u"""
        <div id="stage">
          <div id="win">
            <div class="lb-top"><span class="lb-tab">Apps</span><span class="lb-tab on" id="tabS">Screens</span>
              <span class="lb-tab" id="tabE">UI Elements</span><span class="lb-search"></span></div>
            <div class="lb-grid">%s</div>
          </div>
        </div>""" % GRID)
EXTRA += u"""
    #cover { overflow: hidden; background: radial-gradient(120% 80% at 50% 35%, #FFFFFF 0%, #F6EFEF 70%, #F1E7E7 100%); }
    #stage { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; perspective: 2200px; }
    #win { position: absolute; left: 0; top: 0; width: 760px; height: 620px; background: #FFFFFF;
           border-radius: 18px; font-family: "Google Sans", sans-serif; color: #1F1E1D; overflow: hidden;
           box-shadow: 0 2px 6px rgba(36,25,25,.10), 0 30px 80px rgba(36,25,25,.22);
           transform-origin: 0 0; will-change: transform; transform-style: preserve-3d; }
    .lb-top { display: flex; align-items: center; gap: 8px; height: 58px; padding: 0 22px; border-bottom: 1px solid #EEE9E9; }
    .lb-tab { font-size: 15px; color: #6B5E5F; padding: 7px 14px; border-radius: 999px; }
    .lb-tab.on { background: #241919; color: #fff; }
    .lb-search { margin-left: auto; width: 190px; height: 32px; border-radius: 999px; background: #F3EEEE; }
    .lb-grid { display: grid; grid-template-columns: repeat(4, 160px); gap: 22px 20px; padding: 22px 24px; }
    .ph { position: relative; width: 160px; height: 250px; border-radius: 18px; background: #FBF8F8;
          border: 1px solid #EDE6E6; overflow: visible; }
    .ph-top { position: absolute; left: 14px; top: 14px; width: 70px; height: 10px; border-radius: 5px; background: #D9CFCF; }
    .ph-img { position: absolute; left: 14px; top: 34px; width: 132px; height: 84px; border-radius: 12px; }
    .ph-c0 { background: #F2C7CA; } .ph-c1 { background: #E9DEDE; } .ph-c2 { background: #D9B4B8; } .ph-c3 { background: #EFE3E3; }
    .ph-tx { position: absolute; left: 14px; top: 130px; width: 132px; }
    .ph-tx i { display: block; height: 9px; border-radius: 5px; background: #CFC4C4; margin-bottom: 7px; }
    .ph-tx i.s { width: 70%; }
    .ph-card { position: absolute; left: 14px; top: 170px; width: 132px; height: 28px; border-radius: 9px; background: #F3EEEE; }
    .ph-btn { position: absolute; left: 14px; top: 208px; width: 132px; height: 28px; border-radius: 999px; background: #241919;
              color: #fff; font-size: 11px; line-height: 28px; text-align: center; }
    #hero { z-index: 2; }
    #hero > div { will-change: transform; }
    .hl { outline: 3px solid #7A1424; outline-offset: 4px; }
"""


def cam(px, py, sc, cx=540, cy=800):
    # the window turns and scales about its own centre (380, 310): put point p at (cx, cy)
    return (round(cx - 380 - sc * (px - 380), 1), round(cy - 310 - sc * (py - 310), 1))


WIDE = (1.3,) + cam(380, 310, 1.3)
HERO = (2.6,) + cam(104, 477, 2.6)        # the hero screen (row 2, col 1), its middle
HEROC = (2.9,) + cam(104, 470, 2.9)
js(u"""
  gsap.set("#win", {transformOrigin: "380px 310px"});
  gsap.set("#win", {x: %(wx)s, y: %(wy)s + 220, scale: %(ws)s * .86, rotationX: 24, rotationY: -20, rotationZ: 5});
  tl.to("#win", {x: %(wx)s, y: %(wy)s, scale: %(ws)s, rotationX: 9, rotationY: -12, rotationZ: 2, duration: 1.3, ease: "power3.out"}, %(f0)s + .1);
  tl.to("#win", {rotationX: 6, rotationY: 10, rotationZ: -1, duration: 3.0, ease: "power1.inOut"}, %(zbir)s);
  tl.to("#tabS", {backgroundColor: "#F3EEEE", color: "#6B5E5F", duration: .2}, %(elem)s - .1);
  tl.to("#tabE", {backgroundColor: "#7A1424", color: "#fff", duration: .2}, %(elem)s - .1);
  tl.to("#win", {x: %(hx)s, y: %(hy)s, scale: %(hs)s, rotationX: 4, rotationY: 14, rotationZ: 0, duration: 1.2, ease: "power3.inOut"}, %(rozib)s - .3);
  tl.to(".ph:not(#hero)", {opacity: .25, duration: .5}, %(rozib)s);
  // the screen splits into its elements, layer by layer
  tl.to("#h-img", {x: -26, y: -16, z: 60, duration: .7, ease: "back.out(1.6)"}, %(elem)s);
  tl.to("#h-tx", {x: 22, y: -4, z: 90, duration: .7, ease: "back.out(1.6)"}, %(elem)s + .12);
  tl.to("#h-card", {x: -18, y: 8, z: 120, duration: .7, ease: "back.out(1.6)"}, %(elem)s + .24);
  tl.to("#h-btn", {x: 16, y: 18, z: 150, duration: .7, ease: "back.out(1.6)"}, %(elem)s + .36);
  tl.to("#win", {x: %(cx)s, y: %(cy)s, scale: %(cs)s, rotationX: -3, rotationY: -12, duration: 1.4, ease: "power3.inOut"}, %(bach)s - .4);
  tl.fromTo("#h-btn", {boxShadow: "0 0 0 0 rgba(122,20,36,0)"}, X({boxShadow: "0 0 0 6px rgba(122,20,36,.45)", backgroundColor: "#7A1424", duration: .3}), %(knop)s - .05);
  tl.to("#h-btn", {scale: .9, duration: .12, yoyo: true, repeat: 1}, %(knop)s + .15);
  tl.fromTo("#h-tx i", {backgroundColor: "#CFC4C4"}, X({backgroundColor: "#7A1424", duration: .25, stagger: .08}), %(text)s - .05);
  tl.fromTo("#h-card", {x: -18, y: 8}, X({x: 150, y: 8, duration: .01}), %(anim)s - .1);
  tl.fromTo("#h-card", {x: 150, opacity: 0}, X({x: -18, opacity: 1, duration: .6, ease: "back.out(1.8)"}), %(anim)s - .05);
  tl.to("#h-card", {backgroundColor: "#F2C7CA", duration: .3}, %(anim)s + .3);
  full(%(f0)s, %(f1)s);
  tl.set("#stage", {autoAlpha: 0}, %(f1)s + .9);
""" % {"wx": WIDE[1], "wy": WIDE[2], "ws": WIDE[0], "hx": HERO[1], "hy": HERO[2], "hs": HERO[0],
       "cx": HEROC[1], "cy": HEROC[2], "cs": HEROC[0],
       "f0": "%.3f" % f0, "f1": "%.3f" % f1, "zbir": "%.3f" % t_zbir, "rozib": "%.3f" % t_rozib,
       "elem": "%.3f" % t_elem, "bach": "%.3f" % t_bach, "knop": "%.3f" % t_knop,
       "text": "%.3f" % t_text, "anim": "%.3f" % t_anim})
g.sfx("whoosh-short", f0); g.sfx("whoosh-short", t_rozib - 0.3); g.sfx("pop", t_elem)
g.sfx("click", t_knop); g.sfx("click-soft", t_text); g.sfx("whoosh-short", t_anim - 0.05)
g.sfx("whoosh-short", f1)

# 6 · HALF — the scheme: the four tools -> «твій застосунок» ------------------------------
h1a = S(u"з", 86.6) - 0.2
h1b = E(u"люди.", 95.6) + 0.1
HALF.append((h1a, h1b))
t_nab, t_zast, t_lyudy = S(u"набором", 89.0), S(u"застосунок,", 93.2), S(u"люди.", 95.6)
js(u'''
  sketch("a1", "skP"); box("a1", 95, 300, 205, 86, {seed: 3});  label("a1", 197, 357, "Claude", {size: 40});
  sketch("a2", "skP"); box("a2", 315, 300, 205, 86, {seed: 5});  label("a2", 417, 357, "Supabase", {size: 40});
  sketch("a3", "skP"); box("a3", 560, 300, 205, 86, {seed: 7});  label("a3", 662, 357, "Vercel", {size: 40});
  sketch("a4", "skP"); box("a4", 780, 300, 205, 86, {seed: 9});  label("a4", 882, 357, "Mobbin", {size: 40});
  draw("a1", %.3f, .4); draw("a2", %.3f, .4); draw("a3", %.3f, .4); draw("a4", %.3f, .4);
  sketch("r1", "skP");
  arrow("r1", 197, 400, 380, 505, {seed: 11, bend: .08}); arrow("r1", 417, 400, 480, 500, {seed: 12, bend: .05});
  arrow("r1", 662, 400, 600, 500, {seed: 13, bend: -.05}); arrow("r1", 882, 400, 700, 505, {seed: 14, bend: -.08});
  draw("r1", %.3f, .4);
  sketch("z1", "skP"); box("z1", 300, 515, 480, 100, {seed: 21, fill: true});
  label("z1", 540, 582, "твій застосунок", {size: 52});
  draw("z1", %.3f, .5);
  erase("a1", %.3f); erase("a2", %.3f); erase("a3", %.3f); erase("a4", %.3f); erase("r1", %.3f); erase("z1", %.3f);
''' % (t_nab - 0.3, t_nab - 0.1, t_nab + 0.1, t_nab + 0.3, S(u"розробити", 92.1) - 0.3, t_zast - 0.35,
       h1b, h1b, h1b, h1b, h1b, h1b))
g.sfx("whoosh-short", h1a); g.sfx("click-soft", t_nab); g.sfx("pop", t_zast - 0.1)

# 7 · CTA — «Пиши питання в коментарі» pill in the subtitle band -----------------------------
t_pyshy = S(u"пиши", 101.94)
F.append(u'''        <div id="ctp" class="pill hid" style="left:0; right:0; margin:auto; width:max-content; top:1404px;
             font-size:46px; padding:28px 56px">Пиши питання в коментарі</div>''')
js(u'  pop("#ctp", %.3f);' % (t_pyshy - 0.1))
g.sfx("pop", t_pyshy - 0.1)
BLACKOUT.append((t_pyshy - 0.05, DUR))

# ---------------------------------------------------------------- half screens + their mattes
for i, (a, b) in enumerate(HALF):
    g.matte("half%d" % (i + 1), round(a - 0.1, 3), round(b - a + 1.2, 3))
    js("  half(%.3f, %.3f);" % (a, b))
    PLACE.append((a + 0.4, b + 0.2, "bottom", 760))


def main():
    chunks = g.chunks(CAPS, place=PLACE)
    doc = g.document(title=u"Reel 79 — як навайбкодити застосунок", plate="assets/base.mp4",
                     behind="\n".join(B), panel="\n".join(P), front="\n".join(F), cover="\n".join(C),
                     js="\n".join(J), chunks=chunks, blackout=BLACKOUT, extra_css=EXTRA)
    g.write(HERE, doc)
    print("index.html  %d caption chunks, %d sfx cues, %d mattes, %d memes" % (len(chunks), len(g.cues), len(g.mattes), len(g.memes)))


main()
