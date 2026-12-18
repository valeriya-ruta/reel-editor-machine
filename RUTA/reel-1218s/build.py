# -*- coding: utf-8 -*-
"""Reel 1218 — the DM-answer showcase (raw 20261218_161952, Ruta 12-18).

Ira asked in DMs whether Claude can do any edit or only fixed styles; Ruta
answers on camera and every line she says is DONE on screen at that moment
(her brief: "match the words with what needs to be done … you're basically
showcasing YOUR abilities"). Cut to under a minute (work/r1218/cut.py).

Beats (cut seconds):
  0.1-3.2   Claude Code's pixel guy on her shoulder types "hi!", waves, jumps out
  7.1-9.9   «Ось зараз буде перший … формат субтитрів» -> ref style A: cream
            high-contrast serif (Playfair, her "I like the colour and the font")
  9.9-12.0  «Клод може робити будь-який формат субтитрів» -> ref style B:
            thin serif + huge italic (Cormorant), above her head
  12.0-14.3 «будь-який колір, будь-який дизайн» -> ref style C: rounded heavy
            sans + handwriting line (Nunito 900 + Caveat), colour cycling
  14.3-21.8 colour correction: the plate itself warms on «теплим», cools back
            on «холодного» (baked in work/r1218/grade.py)
  22.5-25.4 «субтитри тут ×3»: each one lands where her hand points
  25.5-29.8 «будь-який шрифт, будь-який колір»: every letter flickers through
            fonts and colours ("trrrr", her note)
  29.8-37.3 «по слова» word by word / «повністю всі» whole line at once /
            «друкуватися» typewriter
  37.4-43.3 «відео спускається, зверху схемки» -> half screen with a scheme
  43.3-50.3 «за спиною багато елементів, каруселі, пости» -> a wall of her real
            reels behind her (matte), captions in style A
  50.3-54.7 «можливості … нелімітовані» -> behind-me word
  54.7-end  CTA pill «Напиши в директ» -> «Записуйся на консультацію»

usage: python3 build.py; MATTE_REMBG=1 mattes; python3 tools/sfx.py mix 1218
"""
import io
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "tools"))
from gstyle import G, Words, load_caps, esc  # noqa: E402

NN = "1218s"
DUR = 58.850           # (1766 plate frames - 0.5) / 30
g = G(dur=DUR, reel=NN)
g.PANEL_TOP = 720      # her pushed head sits at ≈ y 940 on the half screen

FIX = {u"взірик": u"в директ", u"кольору": u"кольорокорекцію.", u"корекцію.": None,
       u"хемки": u"схемки", u"колірі.": u"кольорі.", u"опиши": u"Напиши", u"тепер": None,
       u"пояснення,": u"пояснення.", u"нелімітовані,": u"нелімітовані."}
caps = load_caps(NN, FIX)
# whisper splits «будь -який», «з 'являтися», «багато -багато»: glue them back
CAPS = []
for c in caps:
    if CAPS and (c["w"].startswith(u"-") or c["w"].startswith(u"'")):
        CAPS[-1] = dict(CAPS[-1], w=CAPS[-1]["w"] + c["w"], e=c["e"])
    elif CAPS and CAPS[-1]["w"] == u"з" and c["w"].startswith(u"'"):
        CAPS[-1] = dict(CAPS[-1], w=u"з" + c["w"], e=c["e"])
    else:
        CAPS.append(c)
CAPS = [dict(c, w=u"з'являтися") if c["w"] == u"з" else c for c in CAPS]
CAPS = [c for c in CAPS if c["w"] != u"'являтися"]
# «субтитритут» ×3 -> «субтитри тут»
out = []
for c in CAPS:
    if c["w"].startswith(u"субтитритут"):
        m = round(c["s"] + (c["e"] - c["s"]) * 0.62, 3)
        out += [dict(c, w=u"субтитри", e=m - 0.02), dict(c, w=u"тут" + c["w"][11:], s=m)]
    else:
        out.append(c)
CAPS = out
# «Коротше, можливості» (the restart's first words fall outside whisper's word times)
i = next(i for i, c in enumerate(CAPS) if c["w"] == u"монтажу" and c["s"] > 50)
CAPS[i:i] = [{"w": u"Коротше,", "s": 51.07, "e": 51.53}, {"w": u"можливості", "s": 51.59, "e": 52.09}]
# «Напиши мені в директ знову»: «тепер» is a slip, the DM is the point
W = Words(CAPS)
S, E = W.s, W.e

B, P, F, C, J = [], [], [], [], []
BLACKOUT, PLACE = [], []


def js(s):
    J.append(s)


def ws(t0, t1):
    """caption words starting in [t0, t1)"""
    return [c for c in CAPS if t0 <= c["s"] < t1]


FONTS = [  # family, file, weight, style
    ("Playfair", "PlayfairDisplayVF.ttf", "400 900", "normal"),
    ("Playfair", "PlayfairDisplay-ItalicVF.ttf", "400 900", "italic"),
    ("Cormorant", "CormorantGaramondVF.ttf", "300 700", "normal"),
    ("Cormorant", "CormorantGaramond-ItalicVF.ttf", "300 700", "italic"),
    ("Nunito", "NunitoVF.ttf", "200 1000", "normal"),
    ("Caveat", "CaveatVF.ttf", "400 700", "normal"),
    ("JBMono", "JetBrainsMonoVF.ttf", "100 800", "normal"),
    ("PressStart", "PressStart2P-Regular.ttf", "400", "normal"),
]
FLICK = [  # the "any font" carousel: every file here has full Ukrainian
    ("Amatic", "AmaticSC-Bold.ttf"), ("BadScript", "BadScript-Regular.ttf"),
    ("Comfortaa", "ComfortaaVF.ttf"), ("KellySlab", "KellySlab-Regular.ttf"),
    ("Lobster", "Lobster-Regular.ttf"), ("Marck", "MarckScript-Regular.ttf"),
    ("MontAlt", "MontserratAlternates-Black.ttf"), ("Neucha", "Neucha.ttf"),
    ("Oswald", "OswaldVF.ttf"), ("PTMono", "PTM55FT.ttf"), ("Pacifico", "Pacifico-Regular.ttf"),
    ("Beastly", "RubikBeastly-Regular.ttf"), ("Glitch", "RubikGlitch-Regular.ttf"),
    ("RubikMono", "RubikMonoOne-Regular.ttf"), ("Ruslan", "RuslanDisplay-Regular.ttf"),
    ("Russo", "RussoOne-Regular.ttf"), ("Tinos", "Tinos-Bold.ttf"), ("Unbounded", "UnboundedVF.ttf"),
    ("Yeseva", "YesevaOne-Regular.ttf"),
]
FF = u"".join(u'\n    @font-face { font-family: "%s"; font-weight: %s; font-style: %s; font-display: block;'
              u' src: url("assets/fonts/%s") format("truetype"); }' % (f, w, s, p) for f, p, w, s in FONTS)
FF += u"".join(u'\n    @font-face { font-family: "%s"; font-display: block; src: url("assets/fonts/%s") format("truetype"); }'
               % (f, p) for f, p in FLICK)

EXTRA = FF + u'''
    /* ---- 0 · Claude Code's pixel guy (her refs: the orange crab with two tall eyes) */
    #spr { position: absolute; left: 0; top: 0; width: 1px; height: 1px; }
    #crab { position: absolute; left: -130px; top: -176px; width: 260px; height: 176px;
            transform-origin: 50% 100%; filter: drop-shadow(0 8px 14px rgba(20,12,12,.28)); }
    #crab rect { shape-rendering: crispEdges; }
    #hi { position: absolute; left: -10px; top: -300px; padding: 22px 26px 18px; background: #fff;
          border-radius: 6px; font-family: "PressStart"; font-size: 34px; color: #1E1E1E;
          white-space: nowrap; transform-origin: 20% 100%;
          box-shadow: 0 0 0 5px #1E1E1E, 0 10px 24px rgba(20,12,12,.22); }
    #hi::after { content: ""; position: absolute; left: 26px; bottom: -22px; width: 22px; height: 22px;
                 background: #fff; box-shadow: 5px 5px 0 0 #1E1E1E; transform: rotate(45deg) translate(-6px,-6px); }
    #hi b { font-weight: 400; display: inline-block; }
    #hi b.cur { width: 18px; height: 34px; background: #D97757; vertical-align: -4px; margin-left: 6px; }

    /* ---- custom caption layers (normal captions are blacked out under them) */
    .cc { position: absolute; left: 0; width: 1080px; text-align: center; color: #fff;
          opacity: 0; visibility: hidden; }
    .cc .w { display: inline-block; }
    /* style A — her ref 1: tall cream serif, soft glow (photos dropped, her note) */
    .sa { font-family: "Playfair"; color: #F4E7B8; line-height: .92; letter-spacing: -.02em;
          text-shadow: 0 4px 30px rgba(30,20,10,.45), 0 1px 3px rgba(30,20,10,.35); }
    .sa .sm { font-size: 92px; font-weight: 500; }
    .sa .bg { font-size: 150px; font-weight: 600; font-style: italic; }
    /* style B — her ref 2: thin serif lines + one huge italic */
    .sb { font-family: "Cormorant"; color: #fff; line-height: .95;
          text-shadow: 0 2px 18px rgba(20,12,12,.40); }
    .sb .sm { font-size: 76px; font-weight: 500; }
    .sb .bg { font-size: 138px; font-weight: 500; font-style: italic; letter-spacing: -.02em; }
    /* style C — her ref 3: handwriting line + heavy rounded sans */
    .sc { color: #fff; text-shadow: 0 3px 16px rgba(20,12,12,.38); }
    .sc .hw { font-family: "Caveat"; font-size: 96px; font-weight: 600; display: block; line-height: 1; }
    .sc .hv { font-family: "Nunito"; font-size: 128px; font-weight: 1000; letter-spacing: -.02em;
              display: block; line-height: 1.05; }
    /* «субтитри тут» where she points */
    .tut { position: absolute; font-family: "ProductSans"; font-weight: 900; font-size: 58px; color: #fff;
           white-space: nowrap; text-transform: uppercase; opacity: 0; visibility: hidden;
           text-shadow: 0 4px 22px rgba(20,12,12,.45); transform: translate(-50%, -50%); }
    /* the font flicker */
    .fl { font-size: 104px; line-height: 1.18; text-shadow: 0 4px 22px rgba(20,12,12,.40); }
    .fl .w { margin: 0 .16em; }
    .fl .l { display: inline-block; }
    /* word / all / typing */
    .wd { font-family: "ProductSans"; font-weight: 900; font-size: 84px; text-transform: uppercase;
          line-height: 1.12; text-shadow: 0 4px 22px rgba(20,12,12,.40); }
    .wd .w { margin: 0 .12em; }
    .ty { font-family: "JBMono"; font-weight: 700; font-size: 70px; text-align: left; left: 90px; width: 900px;
          line-height: 1.2; color: #fff; text-shadow: 0 3px 16px rgba(20,12,12,.45); }
    .ty .k { display: none; }
    .ty i { display: inline-block; width: .55em; height: 1em; background: #D97757; vertical-align: -.12em; }

    /* the wall of her reels, behind her */
    #wall { position: absolute; left: -140px; top: -260px; width: 1360px; height: 2300px;
            transform: rotate(-7deg); display: grid; grid-template-columns: repeat(5, 248px);
            gap: 22px; align-content: start; opacity: 0; visibility: hidden; }
    #wall .t { width: 248px; height: 440px; border-radius: 20px; overflow: hidden;
               box-shadow: 0 10px 30px rgba(20,12,12,.30); opacity: 0; }
    #wall .t img { width: 100%; height: 100%; object-fit: cover; display: block; }
    #wallsh { position: absolute; inset: 0; background: rgba(20,12,12,.32); opacity: 0; visibility: hidden; }
    /* her three ref reels, above and a bit behind her head (12-18 ask) */
    .rf { position: absolute; width: 300px; height: 375px; border-radius: 22px; overflow: hidden;
          box-shadow: 0 12px 34px rgba(20,12,12,.35); opacity: 0; visibility: hidden; }
    .rf img { width: 100%; height: 100%; object-fit: cover; display: block; }

    /* half-screen scheme labels */
    .pl { position: absolute; font-family: "Pangolin"; color: #1E1E1E; font-size: 50px; white-space: nowrap;
          transform: translate(-50%, -50%); }
'''

# ======================================================================
# 0 · the pixel guy says hi from her shoulder, then jumps out of frame
# ======================================================================
O = "#D97757"
crab = [  # 14 x 10 px grid; 1 px = 15.7 css px
    (2, 0, 10, 6, O),                                    # body
    (0, 2, 2, 2, O), (12, 2, 2, 2, O),                   # arms
    (3, 6, 1, 3, O), (5, 6, 1, 3, O), (8, 6, 1, 3, O), (10, 6, 1, 3, O),   # legs
    (4, 1, 1, 2, "#1E1E1E"), (9, 1, 1, 2, "#1E1E1E"),    # eyes
]
rects = u"".join(u'<rect x="%d" y="%d" width="%d" height="%d" fill="%s"/>' % r for r in crab
                 if r[:2] != (12, 2))
F.append(u'''        <div id="spr">
          <svg id="crab" viewBox="0 0 14 9.5" preserveAspectRatio="xMidYMax meet">%s
            <rect id="arm" x="12" y="2" width="2" height="2" fill="%s"/></svg>
          <div id="hi"><b id="h1">h</b><b id="h2">i</b><b id="h3">!</b><b class="cur" id="hcur"></b></div>
        </div>''' % (rects, O))
# her right shoulder (viewer's right), measured on the plate: x ≈ 850, y ≈ 975 → 955 by 2 s
js(u'''
  gsap.set("#spr", {x: 880, y: 1018});
  gsap.set(["#h1", "#h2", "#h3"], {autoAlpha: 0});
  tl.to("#spr", {y: 1000, duration: 2.0, ease: "sine.inOut"}, 0);
  tl.fromTo("#crab", {scaleY: 0, scaleX: 1.3}, X({scaleY: 1, scaleX: 1, duration: .45, ease: "back.out(2.6)"}), .10);
  tl.fromTo("#hi", {autoAlpha: 0, scale: .4}, X({autoAlpha: 1, scale: 1, duration: .3, ease: "back.out(2)"}), .42);
  tl.set("#h1", {autoAlpha: 1}, .66); tl.set("#h2", {autoAlpha: 1}, .80); tl.set("#h3", {autoAlpha: 1}, .94);
  tl.fromTo("#hcur", {opacity: 1}, X({opacity: 0, duration: .01, repeat: 7, yoyo: true, repeatDelay: .24}), .45);
  tl.fromTo("#arm", {attr: {y: 2}}, X({attr: {y: .4}, duration: .12, repeat: 7, yoyo: true, ease: "steps(1)", repeatDelay: .1}), .95);
  tl.to("#crab", {keyframes: {y: [0, -6, 0, -6, 0]}, duration: .9, ease: "none"}, 1.0);
  tl.to("#hi", {autoAlpha: 0, scale: .5, duration: .2, ease: "power2.in"}, 2.30);
  tl.to("#crab", {scaleY: .78, scaleX: 1.15, duration: .12, ease: "power2.out"}, 2.42);
  tl.to("#crab", {scaleY: 1.1, scaleX: .92, duration: .12, ease: "power2.out"}, 2.54);
  tl.to("#spr", {x: 920, y: 800, duration: .30, ease: "power2.out"}, 2.54);
  tl.to("#spr", {x: 1010, y: 2150, duration: .62, ease: "power2.in"}, 2.84);
  tl.to("#crab", {rotation: 24, duration: .9, ease: "none"}, 2.54);
  tl.set("#spr", {autoAlpha: 0}, 3.5);
''')
g.sfx("pop", 0.10)
for t in (0.66, 0.80, 0.94):
    g.sfx("key-mech", t)
g.sfx("whoosh-short", 2.54)

# ======================================================================
# helpers for the custom caption layers
# ======================================================================
cc_n = [0]


def layer(html, top, cls, t0, t1, rise_in=True):
    """one custom caption block; its .w words appear on their own word"""
    cc_n[0] += 1
    i = "cc%d" % cc_n[0]
    F.append(u'        <div id="%s" class="cc %s" style="top:%dpx">%s</div>' % (i, cls, top, html))
    js(u'  tl.set("#%s", {autoAlpha: 1}, %.3f); tl.set("#%s", {autoAlpha: 0}, %.3f);' % (i, t0, i, t1))
    BLACKOUT.append((t0 - 0.02, t1))
    return i


def wspan(c, cls=""):
    return u'<span class="w %s" data-t="%.3f">%s</span>' % (cls, c["s"], esc(c["w"]))


def words_in(sel, t0, t1, how="fade"):
    """reveal the .w children of sel on their own word times"""
    for c in ws(t0, t1):
        pass
    js(u'''  document.querySelectorAll("%s .w").forEach(function (el) {
    var t = parseFloat(el.dataset.t);
    tl.fromTo(el, %s, X(%s), t);
  });''' % (sel, *{
        "fade": (u'{opacity: 0, y: 26, filter: "blur(10px)"}', u'{opacity: 1, y: 0, filter: "blur(0px)", duration: .32, ease: "power2.out"}'),
        "pop": (u'{opacity: 0, scale: .5}', u'{opacity: 1, scale: 1, duration: .32, ease: POP}'),
        "bounce": (u'{opacity: 0, y: 60, scale: .8}', u'{opacity: 1, y: 0, scale: 1, duration: .4, ease: "back.out(2.4)"}'),
    }[how]))


# ======================================================================
# 0b · «Ти мені скинула три референси»: one frame from each of her refs,
#      above and slightly behind her head, one after another
# ======================================================================
t_ty = S(u"Ти", 5.63)
t_ref = S(u"референси,", 6.35)
t_out = S(u"Ось", 7.17) - .12
RF = [(70, 205, -7, t_ty), (390, 150, 2, S(u"скинула", 5.93)), (710, 205, 8, S(u"три", 6.19))]
for k, (x, y, rot, t) in enumerate(RF):
    B.append(u'        <div id="rf%d" class="rf" style="left:%dpx; top:%dpx"><img src="assets/refs/ref%d.jpg"></div>'
             % (k, x, y, k + 1))
    js(u'  tl.fromTo("#rf%d", {autoAlpha: 0, scale: .6, y: 90, rotation: %d}, X({autoAlpha: 1, scale: 1, y: 0, rotation: %d, duration: .42, ease: "back.out(1.8)"}), %.3f);'
       % (k, rot - 10, rot, t))
    g.sfx("pop", t)
js(u'  tl.to(".rf", {autoAlpha: 0, scale: .8, y: -60, duration: .25, stagger: .04, ease: "power2.in"}, %.3f);' % t_out)
g.matte("refs", round(t_ty - .1, 3), round(t_out + .45 - t_ty + .1, 3))

# ======================================================================
# 1-3 · her three refs as subtitle styles
# ======================================================================
t_os = S(u"Ось", 7.17)
t_klod = S(u"Загалом", 10.21)   # «Загалом» kept since 12-18 (it was cut mid-voice)
t_kol = S(u"будь-який", 13.45)
t_vin = S(u"Він", 15.00)

# style A — «Ось зараз буде перший. / Це один формат субтитрів.» on her chest
a1 = ws(t_os - .05, S(u"Це", 8.65) - .05)       # Ось зараз буде перший.
a2 = ws(S(u"Це", 8.65) - .05, t_klod - .05)     # Це один формат субтитрів.
i1 = layer(u'<div class="sm">%s</div><div class="bg">%s</div>' % (
    u" ".join(wspan(c) for c in a1[:2]), u" ".join(wspan(c) for c in a1[2:])), 1180, "sa", t_os, a2[0]["s"] - .02)
i2 = layer(u'<div class="sm">%s</div><div class="bg">%s</div>' % (
    u" ".join(wspan(c) for c in a2[:2]), u" ".join(wspan(c) for c in a2[2:])), 1180, "sa", a2[0]["s"], t_klod - .02)
words_in("#" + i1, 0, 99); words_in("#" + i2, 0, 99)
g.sfx("sparkle", t_os)

# style B — «Клод може робити / будь-який формат / субтитрів,» above her head
b = ws(t_klod - .05, t_kol - .05)
i3 = layer(u'<div class="sm">%s</div><div class="bg">%s</div><div class="sm">%s</div>' % (
    u" ".join(wspan(c) for c in b[:4]), u" ".join(wspan(c) for c in b[4:6]), u" ".join(wspan(c) for c in b[6:])),
    70, "sb", t_klod, t_kol - .02)
words_in("#" + i3, 0, 99)
g.sfx("whoosh-short", t_klod - .05)

# style C — «будь-який / КОЛІР, / будь-який / ДИЗАЙН.» lower, colour cycling
cw = ws(t_kol - .05, t_vin - .05)          # будь-який колір, будь-який дизайн.
i4 = layer(u'<span class="hw">%s</span><span class="hv" id="kolir">%s</span>' % (wspan(cw[0]), wspan(cw[1])),
           1230, "sc", cw[0]["s"], cw[2]["s"] - .02)
i5 = layer(u'<span class="hw">%s</span><span class="hv" id="dyz">%s</span>' % (wspan(cw[2]), wspan(cw[3])),
           1230, "sc", cw[2]["s"], t_vin - .05)
words_in("#" + i4, 0, 99, "bounce"); words_in("#" + i5, 0, 99, "bounce")
js(u'  tl.to("#kolir .w", {keyframes: {color: ["#fff", "#FF7AB6", "#FFE14D", "#5CE1E6", "#B8FF5C", "#FF8A3D"]}, duration: .9, ease: "none"}, %.3f);'
   % (cw[1]["s"] + .15))
js(u'  tl.fromTo("#dyz .w", {rotation: -8}, X({rotation: 0, duration: .5, ease: "elastic.out(1.2,.4)"}), %.3f);' % cw[3]["s"])
g.sfx("pop", cw[1]["s"]); g.sfx("pop", cw[3]["s"])

# ======================================================================
# 4 · «субтитри тут, тут і тут» — each lands where her hand points
# ======================================================================
tut = [c for c in CAPS if c["w"].startswith(u"тут") and 22.5 < c["s"] < 26.8]
sub = [c for c in CAPS if c["w"] == u"субтитри" and 22.5 < c["s"] < 26.8]
SPOTS = [(330, 1650), (820, 440), (255, 440)]   # measured: down-left, up-right, up-left
t_mozhna2 = S(u"Можна", 26.15)
for k, ((x, y), s0) in enumerate(zip(SPOTS, sub)):
    F.append(u'        <div id="tut%d" class="tut" style="left:%dpx; top:%dpx">субтитри тут</div>' % (k, x, y))
    js(u'  tl.fromTo("#tut%d", {autoAlpha: 0, scale: .3}, X({autoAlpha: 1, scale: 1, duration: .38, ease: POP}), %.3f);'
       % (k, s0["s"]))
    js(u'  tl.to("#tut%d", {autoAlpha: 0, scale: .85, duration: .22, ease: "power2.in"}, %.3f);' % (k, t_mozhna2 - .25))
    g.sfx("pop", s0["s"])
BLACKOUT.append((sub[0]["s"] - .02, t_mozhna2 - .02))

# ======================================================================
# 5 · «будь-якому шрифті, будь-якому кольорі»: every letter flickers
# ======================================================================
t_vony = S(u"Вони", 30.51)
fw = ws(t_mozhna2 - .05, t_vony - .05)       # Можна їх робити в будь-якому шрифті, в будь-якому кольорі.
lines = [fw[:3], fw[3:6], fw[6:]]
html = u"".join(u'<div>%s</div>' % u" ".join(
    u'<span class="w" data-t="%.3f">%s</span>' % (c["s"], u"".join(u'<span class="l">%s</span>' % esc(ch) for ch in c["w"]))
    for c in ln) for ln in lines)
i6 = layer(html, 600, "fl", fw[0]["s"], t_vony - .03)
js(u'  document.querySelectorAll("#%s .w").forEach(function (el) { tl.fromTo(el, {opacity: 0}, X({opacity: 1, duration: .01}), parseFloat(el.dataset.t)); });' % i6)
fam = json.dumps([f for f, _ in FLICK] + ["Playfair", "Cormorant", "Nunito", "Caveat", "PressStart"])
js(u'''
  (function () {
    var fams = %s;
    var cols = ["#FFFFFF", "#F4E7B8", "#FF7AB6", "#FFE14D", "#5CE1E6", "#B8FF5C", "#FF8A3D", "#C8A2FF", "#FF5A5A", "#7AB8FF"];
    var L = document.querySelectorAll("#%s .l"), t0 = %.3f;
    function paint(t) {
      var f = Math.floor((t - t0) * 15);            // a new look every 2 frames
      for (var i = 0; i < L.length; i++) {
        var h = (i * 7 + f * 13 + ((i * f) %% 5)) %% fams.length;
        L[i].style.fontFamily = '"' + fams[h] + '"';
        L[i].style.color = cols[(i * 3 + f * 7) %% cols.length];
      }
    }
    var o = {p: 0};
    tl.fromTo(o, {p: 0}, X({p: 1, duration: %.3f, ease: "none", onUpdate: function () { paint(t0 + this.time()); }}), t0);
  })();
''' % (fam, i6, fw[0]["s"], t_vony - fw[0]["s"]))
g.sfx("glitch-1", fw[3]["s"], db=-4)

# ======================================================================
# 6 · word by word / the whole line at once / typing
# ======================================================================
t_mozh2 = S(u"можуть", 32.91)
t_mozh3 = S(u"можуть", 35.01)
t_napr = S(u"Наприклад,", 38.11)
w1 = ws(t_vony - .05, t_mozh2 - .05)
w2 = ws(t_mozh2 - .05, t_mozh3 - .05)
w3 = ws(t_mozh3 - .05, t_napr - .05)
i7 = layer(u" ".join(wspan(c) for c in w1), 1300, "wd", w1[0]["s"], t_mozh2 - .03)
words_in("#" + i7, 0, 99, "pop")
for c in w1:
    g.sfx("click-soft", c["s"])
i8 = layer(u" ".join(u'<span class="w">%s</span>' % esc(c["w"]) for c in w2), 1300, "wd", t_mozh2, t_mozh3 - .03)
js(u'  tl.fromTo("#%s", {scale: .8}, X({scale: 1, duration: .35, ease: POP}), %.3f);' % (i8, t_mozh2))
g.sfx("pop", t_mozh2)
txt = u" ".join(c["w"] for c in w3)
i9 = layer(u" ".join(u'<span style="white-space:nowrap">%s</span>' % u"".join(u'<span class="k">%s</span>' % esc(ch) for ch in w)
                     for w in txt.split(u" ")) + u'<i id="tcur"></i>',
           1300, "ty", t_mozh3, t_napr - .1)
# type at her pace: the line spans her three words, last letter on «друкуватися»'s end
ta, tb = t_mozh3, E(u"друкуватися.", 36.95) - .05
n = len(txt)
js(u'''  document.querySelectorAll("#%s .k").forEach(function (el, i) {
    tl.set(el, {display: "inline"}, %.3f + i * %.4f);   // spaces are not .k: the pace counts letters only
  });
  tl.fromTo("#tcur", {opacity: 1}, X({opacity: 0, duration: .01, repeat: 9, yoyo: true, repeatDelay: .26}), %.3f);''' % (
    i9, ta, (tb - ta) / len(txt.replace(u' ', u'')), tb))
for k in range(0, n, 2):
    if txt[k] != u" ":
        g.sfx("key-mech", ta + k * (tb - ta) / n, db=-3)

# ======================================================================
# 7 · HALF — «моє відео спускається, і тут зверху … схемки»
# ======================================================================
h0 = S(u"спускається,", 40.59) - .3
h1 = E(u"пояснення.", 43.15) + .35
P.append(u'<svg class="sk" id="skP" data-layout-allow-occlusion width="1080" height="1240" viewBox="0 0 1080 1240"></svg>')
js(u'''
  sketch("h1", "skP"); box("h1", 36, 380, 300, 170, {seed: 3}); label("h1", 186, 484, "питання", {size: 60});
  draw("h1", %.3f, .35);
  sketch("h2", "skP"); arrow("h2", 346, 465, 424, 465, {seed: 5});
  box("h2", 432, 380, 280, 170, {seed: 7, fill: true}); label("h2", 572, 486, "Claude", {size: 64});
  draw("h2", %.3f, .35);
  sketch("h3", "skP"); arrow("h3", 722, 465, 800, 465, {seed: 9});
  box("h3", 808, 380, 236, 170, {seed: 11}); label("h3", 926, 484, "рілс", {size: 60});
  draw("h3", %.3f, .35);
  erase("h1", %.3f); erase("h2", %.3f); erase("h3", %.3f);
''' % (h0 + .5, h0 + 1.2, S(u"схемки", 42.57) - .1, h1, h1, h1))
js(u"  half(%.3f, %.3f);" % (h0, h1))
g.matte("half", round(h0 - .1, 3), round(h1 - h0 + 1.0, 3))
PLACE.append((h0 + .4, h1 + .2, "bottom", 938))
g.sfx("whoosh-short", h0); g.sfx("pencil", S(u"схемки", 42.57) - .1); g.sfx("whoosh-short", h1)

# ======================================================================
# 8 · the wall of her reels behind her; captions in style A
# ======================================================================
t_za = S(u"за", 45.40)
t_kor = S(u"Коротше,", 51.07)
tiles = sorted(f for f in os.listdir(os.path.join(HERE, "assets", "wall")) if f.endswith(".jpg"))
order = (tiles * 2)[:25]
B.append(u'        <div id="wallsh"></div>')
B.append(u'        <div id="wall">%s</div>' % u"".join(
    u'<div class="t"><img src="assets/wall/%s"></div>' % f for f in order))
g.matte("wall", 45.068, round(55.334 - 45.068, 3))
t_bb = S(u"багато-багато", 46.44)
t_kar = S(u"каруселі", 48.96)
js(u'''
  tl.set("#wall", {autoAlpha: 1}, %(a).3f);
  tl.fromTo("#wallsh", {autoAlpha: 0}, X({autoAlpha: 1, duration: .4}), %(a).3f);
  var T = document.querySelectorAll("#wall .t");
  T.forEach(function (el, i) {
    var t = (i < 8 ? %(a).3f : %(bb).3f) + (i %% 8) * .07;
    tl.fromTo(el, {opacity: 0, scale: .6, y: 80}, X({opacity: 1, scale: 1, y: 0, duration: .45, ease: "back.out(1.6)"}), t);
  });
  tl.fromTo("#wall", {y: 0}, X({y: -260, duration: %(d).3f, ease: "none"}), %(a).3f);
  tl.to("#wall .t", {opacity: 0, scale: .7, y: 120, duration: .4, stagger: .012, ease: "power2.in"}, %(z).3f);
  tl.to("#wallsh", {autoAlpha: 0, duration: .4}, %(z).3f + .3);
''' % {"a": t_za - .15, "bb": t_bb, "d": t_kor + .8 - t_za, "z": t_kor - .1})
g.sfx("whoosh-short", t_za - .15); g.sfx("pop", t_bb); g.sfx("whoosh-short", t_kor - .1)
# captions over the wall: style A, two-line phrases
wa = ws(S(u"А", 44.00) - .05, t_kor - .05)
groups = [wa[:4], wa[4:9], wa[9:11], wa[11:14], wa[14:17], wa[17:]]   # А ще я люблю, / коли у мене за спиною / багато-багато елементів, / які показують … щось.
for k, gr in enumerate(groups):
    if not gr:
        continue
    t1 = groups[k + 1][0]["s"] - .02 if k + 1 < len(groups) and groups[k + 1] else t_kor - .05
    half_ = (len(gr) + 1) // 2
    ik = layer(u'<div class="sm">%s</div><div class="bg">%s</div>' % (
        u" ".join(wspan(c) for c in gr[:half_]), u" ".join(wspan(c) for c in gr[half_:])),
        1180, "sa", gr[0]["s"], t1)
    words_in("#" + ik, 0, 99)

# ======================================================================
# 9 · behind her: «нелімітовані»
# ======================================================================
t_abs = S(u"абсолютно", 53.17)
t_ne = S(u"нелімітовані.", 54.30)
B.append(u'        <div id="bw1" class="big hid" data-layout-allow-occlusion style="top:420px; font-size:150px">нелімітовані</div>')
js(u'  rise("#bw1", %.3f); sink("#bw1", %.3f);' % (t_abs - .1, 55.22))
g.sfx("whoosh-short", t_abs - .1)
BLACKOUT.append((t_ne - .03, E(u"нелімітовані.", 54.30)))

# ======================================================================
# 10 · CTA
# ======================================================================
t_nap = S(u"Напиши", 55.42)
t_zap = S(u"записуйся", 57.32)
F.append(u'''        <div id="ct1" class="pill hid" style="left:0; right:0; margin:auto; width:max-content; top:1404px;
             font-size:52px; padding:30px 60px">Напиши мені в директ</div>''')
F.append(u'''        <div id="ct2" class="pill hid" style="left:0; right:0; margin:auto; width:max-content; top:1404px;
             font-size:52px; padding:30px 60px">Записуйся на консультацію</div>''')
js(u'  pop("#ct1", %.3f); out("#ct1", %.3f); pop("#ct2", %.3f);' % (t_nap - .05, t_zap - .2, t_zap - .05))
g.sfx("pop", t_nap - .05); g.sfx("pop", t_zap - .05)
BLACKOUT.append((t_nap - .05, DUR))


def main():
    chunks = g.chunks(CAPS, place=PLACE)
    doc = g.document(title=u"Reel 1218 — showcase", plate="assets/base.mp4",
                     behind="\n".join(B), panel="\n".join(P), front="\n".join(F), cover="\n".join(C),
                     js="\n".join(J), chunks=chunks, blackout=BLACKOUT, extra_css=EXTRA)
    doc = doc.replace("https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/gsap.min.js", "assets/js/gsap.min.js")
    g.write(HERE, doc)
    io.open(os.path.join(HERE, "..", "work", "r1218s", "caps-final.json"), "w", encoding="utf-8").write(
        json.dumps(CAPS, ensure_ascii=False, indent=0))
    print("index.html  %d caption chunks, %d sfx cues, %d mattes" % (len(chunks), len(g.cues), len(g.mattes)))


main()
