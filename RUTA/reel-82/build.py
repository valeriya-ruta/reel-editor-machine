# -*- coding: utf-8 -*-
"""Reel 82 — «Де брати гарні сайти для Claude». Raw 20261215_130607.
STYLE.md §00 + her review of reel 61 (2026-11-23): natural editing, few
graphics, reel-61's skeleton and idioms.

This plate is framed tight: her hair top sits at y ≈ 310-390 (not 640-700),
so there is no room above her head. Cards go under her chin (y 1000-1340),
the two behind-me words get a punch-in on the plate (scaled about the top
edge) so her hair just reaches the word's lower edge.

Chain: behind «Claude» (the cover) -> FULL 1 the purple-gradient site, two
identical clones slide out on «той самий» -> meme 07 (side-eye) -> behind
«референс» -> FULL 2 a reference gallery: one card, then many on «не один»,
a Claude cursor wanders («погуляти») and picks one («найкращий») -> glass card
Mobbin / Refero under her chin -> meme 35 after «професіонали» -> FULL 3 the
platform-ad sequence: Landingfolio + Maxi Best Of side by side, zoom into Maxi
Best Of (Fonts tab on «шрифтів», Animations on «анімацій»), pan to
Landingfolio (SaaS filter on «SaaS») -> glass Connectors card: both MCP
toggles switch on -> HALF the scheme: сайти -> Claude -> твій сайт, «шаблон»
cloud struck -> CTA pill in the subtitle band «Підпишись, якщо було корисно».

usage: python3 build.py   (then: sfx mix, mattes, check, render — see BUILD-BRIEF)
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "tools"))
from gstyle import G, Words, load_caps, mark  # noqa: E402

NN = "82"
DUR = 46.649           # (1400 plate frames - 0.5) / 30, floored
g = G(dur=DUR, reel=NN)
g.PANEL_TOP = 505      # panel captions: bottom 623, her pushed hair at ≈ 670

FIX = {}
exec(open(os.path.join(HERE, "fix.py"), encoding="utf-8").read())
CAPS = load_caps(NN, FIX)
W = Words(CAPS)
S, E = W.s, W.e

B, P, F, C, J = [], [], [], [], []
BLACKOUT, PLACE, HALF = [], [], []

g.cta_start = S(u"Якщо", 44.5)


def js(s):
    J.append(s)


def cam(O, p, sc, cx=540, cy=820):
    """a world element with transform-origin O: point p of it lands at (cx, cy)"""
    return (sc, round(cx - O[0] - sc * (p[0] - O[0]), 1), round(cy - O[1] - sc * (p[1] - O[1]), 1))


P.append(u'<svg class="sk" id="skP" data-layout-allow-occlusion width="1080" height="1240" viewBox="0 0 1080 1240"></svg>')

EXTRA = u'''
    #cover { background: radial-gradient(120% 80% at 50% 35%, #FFFFFF 0%, #F6EFEF 70%, #F1E7E7 100%); }
    .stage { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; perspective: 2200px; }
    .world { position: absolute; left: 0; top: 0; will-change: transform; }
    .bw { position: absolute; width: 680px; height: 1000px; background: #fff; border-radius: 26px; overflow: hidden;
          font-family: "Google Sans", sans-serif; color: #1f1f1f;
          box-shadow: 0 2px 6px rgba(36,25,25,.10), 0 30px 80px rgba(36,25,25,.22); }
    .bw > div { position: absolute; }
    .bar { left: 0; top: 0; width: 100%; height: 60px; background: #F3F0EF; border-bottom: 1px solid #E7E1E0; }
    .bar i { position: absolute; top: 23px; width: 14px; height: 14px; border-radius: 50%; background: #D6CFCE; }
    .bar u { position: absolute; left: 110px; right: 40px; top: 13px; height: 34px; border-radius: 17px; background: #fff;
             font-size: 19px; line-height: 34px; color: #6f6363; text-decoration: none; padding-left: 20px; }
    .nm { left: 30px; top: 88px; font-size: 40px; font-weight: 700; letter-spacing: -0.02em; }
    .tabs { left: 30px; top: 168px; display: flex; gap: 12px; }
    .tab { font-size: 22px; font-weight: 500; padding: 10px 20px; border-radius: 999px; border: 2px solid #E7E1E0;
           color: #3a2f2f; background: #fff; }
    .grid { left: 30px; top: 245px; width: 620px; height: 730px; }
    .th { position: absolute; width: 300px; height: 225px; border-radius: 16px; overflow: hidden;
          box-shadow: inset 0 0 0 1px rgba(0,0,0,.06); }
    .th > * { position: absolute; display: block; }
    .th .n1 { left: 16px; top: 16px; width: 18px; height: 18px; border-radius: 5px; }
    .th .n2 { right: 16px; top: 22px; width: 70px; height: 6px; border-radius: 3px; opacity: .45; }
    .th .h1 { height: 14px; border-radius: 7px; }
    .th .h2 { height: 14px; border-radius: 7px; }
    .th .bt { height: 22px; width: 64px; border-radius: 11px; }
    .th .im { border-radius: 10px; }
    .fp { display: flex; align-items: center; justify-content: center; gap: 22px; }
    .fp span { position: static; font-size: 82px; line-height: 1; }
    .pb { right: 14px; bottom: 14px; width: 46px; height: 46px; border-radius: 50%; background: rgba(255,255,255,.92);
          box-shadow: 0 2px 8px rgba(0,0,0,.18); }
    .pb::after { content: ""; position: absolute; left: 18px; top: 14px; border-left: 15px solid #7A1424;
                 border-top: 9px solid transparent; border-bottom: 9px solid transparent; }

    /* FULL 1 — the purple gradient site everyone gets */
    .slop { position: absolute; width: 720px; height: 1000px; background: #fff; border-radius: 26px; overflow: hidden;
            font-family: "Inter", "Google Sans", sans-serif;
            box-shadow: 0 2px 6px rgba(36,25,25,.10), 0 30px 80px rgba(36,25,25,.24); }
    .slop > div { position: absolute; }
    .slop .hero { left: 0; top: 60px; width: 720px; height: 600px; overflow: hidden;
                  background: linear-gradient(135deg, #6D28D9 0%, #A21CAF 48%, #4F46E5 100%); }
    .slop .orb { position: absolute; border-radius: 50%; filter: blur(40px); opacity: .55; }
    .slop .lg { position: absolute; left: 36px; top: 30px; font-size: 30px; font-weight: 700; color: #fff; }
    .slop .lk { position: absolute; top: 44px; height: 8px; width: 56px; border-radius: 4px; background: rgba(255,255,255,.55); }
    .slop .bd { position: absolute; left: 0; right: 0; margin: auto; width: max-content; top: 140px; font-size: 20px;
                color: #fff; padding: 8px 18px; border-radius: 999px; background: rgba(255,255,255,.18);
                border: 1px solid rgba(255,255,255,.35); }
    .slop .hl { position: absolute; left: 40px; right: 40px; top: 200px; text-align: center; color: #fff;
                font-size: 64px; font-weight: 800; line-height: 1.05; letter-spacing: -0.03em; }
    .slop .sb { position: absolute; left: 0; right: 0; margin: auto; height: 12px; border-radius: 6px; background: rgba(255,255,255,.5); }
    .slop .b1, .slop .b2 { position: absolute; top: 470px; height: 64px; border-radius: 32px; font-size: 22px; font-weight: 600;
                           line-height: 64px; padding: 0 30px; }
    .slop .b1 { left: 120px; background: #fff; color: #5B21B6; }
    .slop .b2 { left: 390px; color: #fff; border: 2px solid rgba(255,255,255,.7); line-height: 60px; }
    .slop .ft { top: 700px; width: 200px; height: 250px; border-radius: 20px; background: #F7F5FF; }
    .slop .ft i { position: absolute; left: 24px; top: 26px; width: 56px; height: 56px; border-radius: 16px;
                  background: linear-gradient(135deg, #7C3AED, #DB2777); }
    .slop .ft b { position: absolute; left: 24px; height: 12px; border-radius: 6px; background: #DDD6FE; }

    /* the Claude cursor (FULL 2) */
    .cur { position: absolute; left: 0; top: 0; }
    .cur .tag { position: absolute; left: 34px; top: 40px; display: flex; align-items: center; gap: 10px;
                background: #7A1424; color: #fff; font-size: 30px; font-weight: 500; padding: 10px 20px 10px 14px;
                border-radius: 999px; white-space: nowrap; }
    .cur .tag svg path { fill: #fff; }
    .pick { position: absolute; border-radius: 22px; box-shadow: 0 0 0 7px #7A1424; opacity: 0; }
    .ok { position: absolute; width: 66px; height: 66px; border-radius: 50%; background: #7A1424; opacity: 0; }
    .ok::after { content: ""; position: absolute; left: 23px; top: 12px; width: 15px; height: 30px;
                 border: solid #fff; border-width: 0 7px 7px 0; transform: rotate(45deg); }

    /* glass cards under her chin (the frame has no room above her head) */
    .gc { left: 140px; width: 800px; padding: 26px 28px; }
    .gc .hd { display: flex; align-items: center; gap: 12px; font-size: 26px; font-weight: 500; color: #574142;
              margin-bottom: 18px; }
    .gc .hd svg path { fill: #7A1424; }
    .tiles { display: flex; gap: 20px; }
    .tile { flex: 1; height: 120px; border-radius: 26px; background: #fff; display: flex; align-items: center;
            justify-content: center; font-size: 56px; font-weight: 700; letter-spacing: -0.02em; color: #241919;
            box-shadow: 0 1px 3px rgba(36,25,25,.10), 0 8px 24px rgba(36,25,25,.10); }
    .cn { display: flex; align-items: center; gap: 16px; background: rgba(255,255,255,.92); border-radius: 22px;
          padding: 18px 22px; margin-top: 12px; font-size: 36px; font-weight: 500; color: #241919; }
    .cn .tg { font-size: 22px; font-weight: 700; letter-spacing: .06em; color: #7A1424; background: #FFF0F0;
              border-radius: 10px; padding: 6px 12px; }
    .cn .sw { margin-left: auto; width: 84px; height: 46px; border-radius: 23px; background: #C9C2C2; position: relative; flex: none; }
    .cn .sw u { position: absolute; left: 5px; top: 5px; width: 36px; height: 36px; border-radius: 50%; background: #fff;
                box-shadow: 0 1px 3px rgba(0,0,0,.25); }
'''

# ---------------------------------------------------------------- thumbnails
# shape-only website thumbnails: a nav, a headline, a button, an image block.
# Neutrals and her dark red — "real, good sites", no invented text.
PAL = [("#F4EFE9", "#1E1E1E", "#7A1424", "#D9CFC4"), ("#161616", "#FFFFFF", "#F2C7CA", "#3A3434"),
       ("#FFFFFF", "#241919", "#7A1424", "#F2C7CA"), ("#7A1424", "#FFFFFF", "#FFFFFF", "#9C3445"),
       ("#EDE8E3", "#2B2B2B", "#2B2B2B", "#BFB4AA"), ("#FFF8F7", "#7A1424", "#241919", "#E9D8D6"),
       ("#202020", "#EDE8E3", "#EDE8E3", "#5A5250"), ("#FFFFFF", "#1E1E1E", "#1E1E1E", "#E4E0DC")]


def thumb(i, x, y, extra="", cls=""):
    bg, ink, acc, img = PAL[i % len(PAL)]
    lay = i % 3
    if lay == 0:      # text left, image right
        inner = (u'<i class="h1" style="left:16px;top:70px;width:120px;background:%s"></i>'
                 u'<i class="h2" style="left:16px;top:94px;width:96px;background:%s"></i>'
                 u'<i class="bt" style="left:16px;top:130px;background:%s"></i>'
                 u'<i class="im" style="left:156px;top:56px;width:128px;height:150px;background:%s"></i>') % (ink, ink, acc, img)
    elif lay == 1:    # centred headline, wide image below
        inner = (u'<i class="h1" style="left:60px;top:62px;width:180px;background:%s"></i>'
                 u'<i class="h2" style="left:90px;top:86px;width:120px;background:%s;opacity:.5"></i>'
                 u'<i class="im" style="left:16px;top:120px;width:268px;height:90px;background:%s"></i>') % (ink, ink, img)
    else:             # big type hero
        inner = (u'<i class="h1" style="left:16px;top:84px;width:230px;height:26px;border-radius:9px;background:%s"></i>'
                 u'<i class="h2" style="left:16px;top:120px;width:170px;height:26px;border-radius:9px;background:%s"></i>'
                 u'<i class="bt" style="left:16px;top:170px;background:%s"></i>'
                 u'<i class="im" style="left:224px;top:160px;width:60px;height:46px;border-radius:23px;background:%s"></i>') % (ink, ink, acc, img)
    return (u'<div class="th %s" style="left:%dpx;top:%dpx;background:%s"><i class="n1" style="background:%s"></i>'
            u'<i class="n2" style="background:%s"></i>%s%s</div>') % (cls, x, y, bg, ink, ink, inner, extra)


FONTS = [("'Bitstream Charter', serif", "'Google Sans', sans-serif", "#F4EFE9", "#1E1E1E"),
         ("'Google Sans', sans-serif;font-weight:700", "'Pangolin', cursive", "#161616", "#EDE8E3"),
         ("'Caladea', serif;font-style:italic", "'Inter', sans-serif", "#FFF8F7", "#7A1424"),
         ("'JetBrains Mono', monospace", "'FreeSerif', serif", "#EDE8E3", "#2B2B2B"),
         ("'Inter', sans-serif;font-weight:800", "'Bitstream Charter', serif;font-style:italic", "#7A1424", "#FFFFFF"),
         ("'FreeSerif', serif", "'Inter Display', sans-serif;font-weight:300", "#FFFFFF", "#241919")]


def fontpair(i, x, y):
    a, b, bg, ink = FONTS[i % len(FONTS)]
    return (u'<div class="th fp" style="left:%dpx;top:%dpx;background:%s;color:%s">'
            u'<span style="font-family:%s">Aa</span><span style="font-family:%s">Aa</span></div>') % (x, y, bg, ink, a, b)


def saas(i, x, y):
    bg, ink = [("#FFFFFF", "#241919"), ("#F7F4F2", "#1E1E1E"), ("#161616", "#EDE8E3")][i % 3]
    bars = u"".join(u'<i style="left:%dpx;bottom:28px;width:18px;height:%dpx;border-radius:4px;background:%s;opacity:%s"></i>'
                    % (120 + k * 30, hgt, "#7A1424" if k == 3 else ink, "1" if k == 3 else ".25")
                    for k, hgt in enumerate([50, 80, 64, 120, 92, 70]))
    return (u'<div class="th" style="left:%dpx;top:%dpx;background:%s">'
            u'<i style="left:0;top:0;width:92px;height:225px;background:%s;opacity:.07"></i>'
            u'<i style="left:16px;top:18px;width:18px;height:18px;border-radius:5px;background:#7A1424"></i>'
            u'<i style="left:16px;top:56px;width:56px;height:8px;border-radius:4px;background:%s;opacity:.35"></i>'
            u'<i style="left:16px;top:76px;width:46px;height:8px;border-radius:4px;background:%s;opacity:.35"></i>'
            u'<i style="left:16px;top:96px;width:52px;height:8px;border-radius:4px;background:%s;opacity:.35"></i>'
            u'<i style="left:112px;top:20px;width:110px;height:12px;border-radius:6px;background:%s"></i>'
            u'<i style="left:112px;top:46px;width:80px;height:28px;border-radius:8px;background:%s;opacity:.08"></i>'
            u'<i style="left:200px;top:46px;width:80px;height:28px;border-radius:8px;background:%s;opacity:.08"></i>'
            u'%s</div>') % (x, y, bg, ink, ink, ink, ink, ink, ink, ink, bars)


GRID6 = [(0, 0), (320, 0), (0, 250), (320, 250), (0, 500), (320, 500)]


def browser(wid, left, url, name, tabs, layers):
    tabs_html = u"".join(u'<span class="tab" id="%s">%s</span>' % (tid, t) for tid, t in tabs)
    return (u'<div class="bw" id="%s" style="left:%dpx;top:0">'
            u'<div class="bar"><i style="left:24px"></i><i style="left:46px"></i><i style="left:68px"></i><u>%s</u></div>'
            u'<div class="nm">%s</div><div class="tabs">%s</div>%s</div>') % (wid, left, url, name, tabs_html, layers)


# 1 · BEHIND — «Claude» (the cover frame) --------------------------------------------
# a punch-in on the plate (scaled about the top edge) so her hair reaches the
# word's lower edge; set from the first frame, reset under FULL 1's cover
f1a = S(u"видав", 2.09) - 0.1
B.append(u'        <div id="bw1" class="big" data-layout-allow-occlusion style="top:285px; font-size:220px">Claude</div>')
g.matte("b1", 0.0, round(f1a + 0.5, 3))
js(u'  sink("#bw1", %.3f);' % (f1a - 0.3))
BLACKOUT.append((S(u"Claude", 0.69) - 0.03, E(u"Claude", 0.69)))

# 2 · FULL 1 — the purple gradient site, and everyone has the same one -------------
def slop(sid, left, top, name):
    orbs = (u'<i class="orb" style="left:-80px;top:-60px;width:360px;height:360px;background:#F0ABFC"></i>'
            u'<i class="orb" style="left:440px;top:300px;width:380px;height:380px;background:#818CF8"></i>')
    lks = u"".join(u'<i class="lk" style="left:%dpx"></i>' % x for x in (380, 456, 532))
    feats = u"".join(u'<div class="ft" style="left:%dpx"><i></i><b style="top:110px;width:140px"></b>'
                     u'<b style="top:136px;width:110px;opacity:.6"></b><b style="top:162px;width:124px;opacity:.6"></b></div>'
                     % x for x in (30, 260, 490))
    return (u'<div class="slop" id="%s" style="left:%dpx;top:%dpx">'
            u'<div class="bar" style="position:absolute"><i style="left:24px"></i><i style="left:46px"></i><i style="left:68px"></i><u>%s.ai</u></div>'
            u'<div class="hero">%s<span class="lg">✦ %s</span>%s'
            u'<span class="bd">✨ Powered by AI</span>'
            u'<div class="hl">Ваш бізнес<br>на новому рівні</div>'
            u'<i class="sb" style="top:360px;width:440px"></i><i class="sb" style="top:384px;width:320px"></i>'
            u'<span class="b1">Почати безкоштовно</span><span class="b2">Дізнатись більше</span></div>'
            u'%s</div>') % (sid, left, top, name.lower(), orbs, name, lks, feats)


C.append(u'        <div class="stage" id="st1"><div class="world" id="wd1" style="width:1640px;height:1000px">'
         + slop("cl1", 0, 70, u"Lumio") + slop("cl2", 920, 70, u"Flowly") + slop("sl0", 460, 0, u"Nova")
         + u'</div></div>')
O1 = (820, 500)
W1_IN = cam(O1, (820, 500), 1.0, cy=860)
W1_WIDE = cam(O1, (820, 520), 0.62, cy=840)
W1_HERO = cam(O1, (820, 330), 0.82, cy=760)
t_toi, t_fiol = S(u"той", 2.59), S(u"фіолетовий", 3.17)
f1b = 3.95
js(u"""
  gsap.set("#wd1", {transformOrigin: "820px 500px"});
  gsap.set("#cl1", {x: 460, y: -70, autoAlpha: 0}); gsap.set("#cl2", {x: -460, y: -70, autoAlpha: 0});
  gsap.set("#wd1", {x: %(ix)s, y: %(iy)s + 260, scale: %(is)s * .86, rotationX: 22, rotationY: -16, rotationZ: 4});
  tl.to("#wd1", {x: %(ix)s, y: %(iy)s, scale: %(is)s, rotationX: 8, rotationY: -8, rotationZ: 1, duration: .75, ease: "power3.out"}, %(a)s + .1);
  tl.to("#wd1", {x: %(wx)s, y: %(wy)s, scale: %(ws)s, rotationX: 6, rotationY: 6, rotationZ: 0, duration: .7, ease: "power3.inOut"}, %(toi)s - .15);
  tl.to("#cl1", {x: 0, y: 0, autoAlpha: 1, duration: .6, ease: "power3.out"}, %(toi)s - .05);
  tl.to("#cl2", {x: 0, y: 0, autoAlpha: 1, duration: .6, ease: "power3.out"}, %(toi)s + .05);
  tl.to("#wd1", {x: %(hx)s, y: %(hy)s, scale: %(hs)s, rotationX: 3, rotationY: -4, duration: .7, ease: "power3.inOut"}, %(fiol)s - .2);
  full(%(a)s, %(b)s);
  tl.set(PUSH, {scale: 1}, %(a)s + .9);
""" % {"ix": W1_IN[1], "iy": W1_IN[2], "is": W1_IN[0], "wx": W1_WIDE[1], "wy": W1_WIDE[2], "ws": W1_WIDE[0],
       "hx": W1_HERO[1], "hy": W1_HERO[2], "hs": W1_HERO[0], "a": "%.3f" % f1a, "b": "%.3f" % f1b,
       "toi": "%.3f" % t_toi, "fiol": "%.3f" % t_fiol})
g.sfx("whoosh-short", f1a); g.sfx("whoosh-short", t_toi - 0.1); g.sfx("whoosh-short", f1b)

# 3 · MEME — side-eye at "the same purple gradient as everyone's" --------------------
g.meme(F, J, "07", E(u"у всіх?", 4.37) + 0.1, dur=1.1)

# 4 · BEHIND — «референс», a harder punch-in on «гарний» ----------------------------
t_garn, e_ref = S(u"гарний", 8.36), E(u"референс.", 8.94)
f2a = S(u"Бажано", 9.67) - 0.12
B.append(u'        <div id="bw2" class="big hid" data-layout-allow-occlusion style="top:275px; font-size:210px">референс</div>')
g.matte("b2", round(t_garn - 0.3, 3), round(f2a + 0.6 - (t_garn - 0.3), 3))
js(u'  tl.set(PUSH, {scale: 1.36}, %.3f); rise("#bw2", %.3f); sink("#bw2", %.3f);' % (t_garn - 0.1, t_garn - 0.1, f2a - 0.25))
g.sfx("whoosh-short", t_garn - 0.1)
BLACKOUT.append((S(u"референс.", 8.94) - 0.03, e_ref))

# 5 · FULL 2 — a reference gallery: one, then many; Claude walks it and picks one ---
G2 = []
for r in range(4):
    for c in range(4):
        G2.append((c * 324, r * 254))
CENTER = 5          # (1,1) shows first, alone
PICK = 10           # (2,2) the one Claude picks
cards2 = u"".join(thumb(i + 3, x, y, cls="g2c").replace(u'class="th g2c"', u'class="th g2c" id="g2c%d"' % i)
                  for i, (x, y) in enumerate(G2))
px, py = G2[PICK]
C.append(u'        <div class="stage" id="st2"><div class="world" id="wd2" style="width:1272px;height:992px">' + cards2
         + u'<div class="pick" id="pk" style="left:%dpx;top:%dpx;width:300px;height:225px"></div>' % (px, py)
         + u'<div class="ok" id="okb" style="left:%dpx;top:%dpx"></div>' % (px + 250, py - 30)
         + u'<div class="cur" id="cur"><svg width="54" height="64" viewBox="0 0 54 64"><path d="M4 4 L4 54 L17 42 L27 62 L36 58 L26 38 L44 38 Z" '
           u'fill="#241919" stroke="#fff" stroke-width="4" stroke-linejoin="round"/></svg>'
           u'<span class="tag">' + mark("claude", 30) + u'Claude</span></div>'
         + u'</div></div>')
O2 = (636, 496)
W2_A = cam(O2, (G2[CENTER][0] + 150, G2[CENTER][1] + 112), 1.5, cy=820)
W2_B = cam(O2, (636, 496), 0.74, cy=840)
W2_C = cam(O2, (px + 150, py + 112), 1.05, cy=820)
t_ne, t_pog, t_najk = S(u"не", 10.24), S(u"погуляти", 11.96), S(u"найкращий.", 12.98)
f2b = E(u"найкращий.", 12.98) - 0.15
order = sorted(range(16), key=lambda i: abs(G2[i][0] - G2[CENTER][0]) + abs(G2[i][1] - G2[CENTER][1]))
js(u"""
  gsap.set("#wd2", {transformOrigin: "636px 496px"});
  gsap.set("#wd2", {x: %(ax)s, y: %(ay)s + 200, scale: %(as)s * .9, rotationX: 20, rotationY: -14, rotationZ: 3});
  gsap.set(".g2c", {autoAlpha: 0, scale: .7}); gsap.set("#g2c%(c)d", {autoAlpha: 1, scale: 1});
  gsap.set("#cur", {x: -120, y: 1100, autoAlpha: 0});
  tl.to("#wd2", {x: %(ax)s, y: %(ay)s, scale: %(as)s, rotationX: 8, rotationY: -8, rotationZ: 1, duration: .8, ease: "power3.out"}, %(a)s + .1);
  tl.to("#wd2", {x: %(bx)s, y: %(by)s, scale: %(bs)s, rotationX: 14, rotationY: 10, rotationZ: -2, duration: 1.0, ease: "power3.inOut"}, %(ne)s - .3);
""" % {"ax": W2_A[1], "ay": W2_A[2], "as": W2_A[0], "bx": W2_B[1], "by": W2_B[2], "bs": W2_B[0],
       "a": "%.3f" % f2a, "ne": "%.3f" % t_ne, "c": CENTER})
for k, i in enumerate(order[1:]):
    js(u'  tl.to("#g2c%d", {autoAlpha: 1, scale: 1, duration: .4, ease: "back.out(1.6)"}, %.3f);' % (i, t_ne - 0.05 + k * 0.035))
# the cursor wanders over three cards, then settles on the pick
path = [G2[6], G2[9], G2[3], G2[PICK]]
js(u'  tl.to("#cur", {autoAlpha: 1, duration: .2}, %.3f);' % (t_pog - 0.6))
js(u'  tl.fromTo("#cur", {x: -120, y: 1100}, X({x: %d, y: %d, duration: .6, ease: "power2.out"}), %.3f);' % (path[0][0] + 170, path[0][1] + 120, t_pog - 0.6))
tt = t_pog
for (x, y) in path[1:]:
    js(u'  tl.to("#cur", {x: %d, y: %d, duration: .4, ease: "power2.inOut"}, %.3f);' % (x + 170, y + 120, tt))
    tt += 0.42
js(u'  tl.to("#wd2", {x: %s, y: %s, scale: %s, rotationX: 6, rotationY: -6, rotationZ: 0, duration: .9, ease: "power3.inOut"}, %.3f);'
   % (W2_C[1], W2_C[2], W2_C[0], t_pog + 0.2))
js(u'  tl.to("#g2c%d", {scale: 1.08, duration: .35, ease: "back.out(2)"}, %.3f);' % (PICK, t_najk))
js(u'  tl.to("#pk", {opacity: 1, scale: 1.08, duration: .35, ease: "back.out(2)"}, %.3f);' % t_najk)
js(u'  tl.fromTo("#okb", {opacity: 0, scale: .4}, X({opacity: 1, scale: 1, duration: .45, ease: POP}), %.3f);' % (t_najk + 0.1))
js(u'  full(%.3f, %.3f); tl.set(PUSH, {scale: 1}, %.3f);' % (f2a, f2b, f2a + 0.9))
g.sfx("whoosh-short", f2a); g.sfx("click-soft", t_ne); g.sfx("click", t_najk); g.sfx("whoosh-short", f2b)

# 6 · ABOVE (under her chin) — Mobbin / Refero ------------------------------------------
t_mob, t_ref = S(u"Mobbin", 15.90), S(u"і Refero.", 16.38)
t_dod = S(u"додатків,", 19.13)
F.append(u'''
        <div id="apps" class="glass gc hid" style="top:1030px">
          <div class="tiles"><span class="tile hid" id="tm">Mobbin</span><span class="tile hid" id="tr">Refero</span></div>
        </div>''')
js(u'  rise("#apps", %.3f); pop("#tm", %.3f); pop("#tr", %.3f); sink("#apps", %.3f);'
   % (t_mob - 0.3, t_mob - 0.05, t_ref + 0.1, t_dod + 0.2))
g.sfx("pop", t_mob - 0.05); g.sfx("pop", t_ref + 0.1)

# 7 · MEME — "how the professionals do it" -> deal-with-it hamster ------------------------
g.meme(F, J, "35", E(u"професіонали.", 21.39) + 0.05, dur=1.1)

# 8 · FULL 3 — the platform ad: Landingfolio + Maxi Best Of -------------------------------
LF_BASE = u'<div class="grid" id="lfg">%s</div>' % u"".join(thumb(i, x, y) for i, (x, y) in enumerate(GRID6))
LF_SAAS = u'<div class="grid hid" id="lfs">%s</div>' % u"".join(saas(i, x, y) for i, (x, y) in enumerate(GRID6))
MB_BASE = u'<div class="grid" id="mbg">%s</div>' % u"".join(thumb(i + 4, x, y) for i, (x, y) in enumerate(GRID6))
MB_FONT = u'<div class="grid hid" id="mbf">%s</div>' % u"".join(fontpair(i, x, y) for i, (x, y) in enumerate(GRID6))
MB_ANIM = u'<div class="grid hid" id="mba">%s</div>' % u"".join(
    thumb(i + 1, x, y, extra=u'<i class="pb"></i>', cls="an") for i, (x, y) in enumerate(GRID6))
C.append(u'        <div class="stage" id="st3"><div class="world" id="wd3" style="width:1440px;height:1000px">'
         + browser("lf", 0, "landingfolio.com", "Landingfolio",
                   [("lf0", "All"), ("lf1", "SaaS")], LF_BASE + LF_SAAS)
         + browser("mb", 760, "maxibestof.one", "Maxi Best Of",
                   [("mb0", "Websites"), ("mb1", "Fonts"), ("mb2", "Animations")], MB_BASE + MB_FONT + MB_ANIM)
         + u'</div></div>')
EXTRA += u"""
    .tab.on { background: #7A1424; border-color: #7A1424; color: #fff; }
"""
O3 = (720, 500)
W3_LF = cam(O3, (340, 500), 1.05, cy=830)
W3_WIDE = cam(O3, (720, 500), 0.68, cy=840)
W3_MB = cam(O3, (1100, 520), 1.12, cy=840)
W3_MBG = cam(O3, (1100, 420), 1.42, cy=800)
W3_LFG = cam(O3, (340, 430), 1.35, cy=800)
f3a = S(u"Landingfolio", 24.50) - 0.15
t_maxi = S(u"Maxi", 26.09)
t_vony, t_ale, t_poed, t_shr, t_anim = S(u"Вони", 27.0), S(u"але", 28.99), S(u"ще й поєднання", 31.98), S(u"шрифтів", 32.6), S(u"анімацій.", 33.22)
t_a2, t_saas = S(u"а", 33.97), S(u"SaaS.", 36.0)
f3b = t_saas + 0.38
js(u"""
  gsap.set("#wd3", {transformOrigin: "720px 500px"});
  gsap.set("#mb", {autoAlpha: 0, y: 140, rotationZ: 3});
  gsap.set("#wd3", {x: %(lx)s, y: %(ly)s + 240, scale: %(ls)s * .86, rotationX: 22, rotationY: -16, rotationZ: 4});
  tl.to("#wd3", {x: %(lx)s, y: %(ly)s, scale: %(ls)s, rotationX: 8, rotationY: -10, rotationZ: 1, duration: 1.0, ease: "power3.out"}, %(a)s + .1);
  tl.to("#wd3", {x: %(wx)s, y: %(wy)s, scale: %(ws)s, rotationX: 10, rotationY: 10, rotationZ: -1, duration: 1.0, ease: "power3.inOut"}, %(maxi)s - .5);
  tl.to("#mb", {autoAlpha: 1, y: 0, rotationZ: 0, duration: .7, ease: "power3.out"}, %(maxi)s - .2);
  tl.to("#wd3", {rotationX: 6, rotationY: -8, rotationZ: 1, duration: 1.9, ease: "sine.inOut"}, %(vony)s);
  tl.to("#wd3", {x: %(mx)s, y: %(my)s, scale: %(ms)s, rotationX: 4, rotationY: -6, rotationZ: 0, duration: 1.1, ease: "power3.inOut"}, %(ale)s - .1);
  tl.to("#wd3", {x: %(gx)s, y: %(gy)s, scale: %(gs)s, rotationX: 2, rotationY: 5, duration: 1.0, ease: "power3.inOut"}, %(poed)s - .5);
  tl.to("#mb0", {backgroundColor: "#fff", borderColor: "#E7E1E0", color: "#3a2f2f", duration: .2}, %(shr)s);
  tl.to("#mb1", {backgroundColor: "#7A1424", borderColor: "#7A1424", color: "#fff", duration: .2}, %(shr)s);
  tl.to("#mbg", {autoAlpha: 0, duration: .25}, %(shr)s); tl.to("#mbf", {autoAlpha: 1, duration: .3}, %(shr)s);
  tl.to("#mb1", {backgroundColor: "#fff", borderColor: "#E7E1E0", color: "#3a2f2f", duration: .2}, %(anim)s);
  tl.to("#mb2", {backgroundColor: "#7A1424", borderColor: "#7A1424", color: "#fff", duration: .2}, %(anim)s);
  tl.to("#mbf", {autoAlpha: 0, duration: .25}, %(anim)s); tl.to("#mba", {autoAlpha: 1, duration: .3}, %(anim)s);
  tl.fromTo("#mba .pb", {scale: 0}, X({scale: 1, duration: .4, ease: "back.out(2)", stagger: .05}), %(anim)s + .1);
  tl.fromTo("#mba .im", {x: -10}, X({x: 10, duration: .6, ease: "sine.inOut", yoyo: true, repeat: 1}), %(anim)s + .2);
  tl.to("#wd3", {x: %(fx)s, y: %(fy)s, scale: %(fs)s, rotationX: 4, rotationY: -8, rotationZ: 1, duration: 1.2, ease: "power3.inOut"}, %(a2)s - .3);
  tl.to("#lf0", {backgroundColor: "#fff", borderColor: "#E7E1E0", color: "#3a2f2f", duration: .2}, %(saas)s);
  tl.to("#lf1", {backgroundColor: "#7A1424", borderColor: "#7A1424", color: "#fff", duration: .2}, %(saas)s);
  tl.to("#lfg", {autoAlpha: 0, duration: .25}, %(saas)s); tl.to("#lfs", {autoAlpha: 1, duration: .3}, %(saas)s);
  full(%(a)s, %(b)s);
""" % {"lx": W3_LF[1], "ly": W3_LF[2], "ls": W3_LF[0], "wx": W3_WIDE[1], "wy": W3_WIDE[2], "ws": W3_WIDE[0],
       "mx": W3_MB[1], "my": W3_MB[2], "ms": W3_MB[0], "gx": W3_MBG[1], "gy": W3_MBG[2], "gs": W3_MBG[0],
       "fx": W3_LFG[1], "fy": W3_LFG[2], "fs": W3_LFG[0], "a": "%.3f" % f3a, "b": "%.3f" % f3b,
       "maxi": "%.3f" % t_maxi, "vony": "%.3f" % t_vony, "ale": "%.3f" % t_ale, "poed": "%.3f" % t_poed,
       "shr": "%.3f" % t_shr, "anim": "%.3f" % t_anim, "a2": "%.3f" % t_a2, "saas": "%.3f" % t_saas})
js(u'  gsap.set("#lf0, #mb0", {backgroundColor: "#7A1424", borderColor: "#7A1424", color: "#fff"});')
g.sfx("whoosh-short", f3a); g.sfx("pop", t_maxi - 0.2); g.sfx("whoosh-short", t_ale - 0.1)
g.sfx("click", t_shr); g.sfx("click", t_anim); g.sfx("whoosh-short", t_a2 - 0.3); g.sfx("click", t_saas)
g.sfx("whoosh-short", f3b)

# the cover's own floor: the UI fades out above the caption band, so ink
# captions never sit on a dark thumbnail
C.append(u'        <div id="cfade" style="position:absolute;left:0;top:1260px;width:1080px;height:660px;'
         u'background:linear-gradient(180deg, rgba(243,235,235,0) 0px, #F3EBEB 130px)"></div>')
EXTRA += u"""
    .tab.on { background: #7A1424; }
"""

# 9 · ABOVE (under her chin) — both connect to Claude through MCP -----------------------
t_obyd, t_pidk, t_mcp = S(u"Обидва", 36.57), S(u"підключаються", 37.22), S(u"MCP.", 38.48)
k0 = S(u"І", 39.13) - 0.15
F.append(u'''
        <div id="mcp" class="glass gc hid" style="top:990px">
          <div class="hd">%s Claude · Connectors</div>
          <div class="cn">Landingfolio <span class="tg">MCP</span><span class="sw" id="sw1"><u></u></span></div>
          <div class="cn">Maxi Best Of <span class="tg">MCP</span><span class="sw" id="sw2"><u></u></span></div>
        </div>''' % mark("claude", 34))
js(u'''
  rise("#mcp", %(r)s);
  tl.to("#sw1", {backgroundColor: "#7A1424", duration: .2}, %(p)s); tl.to("#sw1 u", {x: 38, duration: .3, ease: "back.out(2)"}, %(p)s);
  tl.to("#sw2", {backgroundColor: "#7A1424", duration: .2}, %(p2)s); tl.to("#sw2 u", {x: 38, duration: .3, ease: "back.out(2)"}, %(p2)s);
  tl.fromTo("#mcp .tg", {scale: 1}, X({scale: 1.18, duration: .2, yoyo: true, repeat: 1}), %(m)s);
  sink("#mcp", %(s)s);
''' % {"r": "%.3f" % (f3b + 0.55), "p": "%.3f" % t_pidk, "p2": "%.3f" % (t_pidk + 0.3),
       "m": "%.3f" % t_mcp, "s": "%.3f" % (k0 - 0.1)})
g.sfx("pop", f3b + 0.55); g.sfx("click", t_pidk); g.sfx("click", t_pidk + 0.3)

# 10 · HALF — the scheme: real sites -> Claude -> your site, not a template in its head ----
k1 = E(u"голові.", 44.0) - 0.1
HALF.append((k0, k1))
t_bach, t_buduie, t_nyh = S(u"бачить", 39.96), S(u"будує", 41.90), S(u"них,", 42.38)
t_ne2, t_shab = S(u"не з", 42.9), S(u"шаблону", 43.32)
js(u'''
  sketch("s1", "skP");
  box("s1", 96, 300, 210, 150, {seed: 3}); ln("s1", 96, 340, 306, 340, {seed: 4});
  label("s1", 201, 412, "сайти", {size: 46});
  draw("s1", %(s1)s);
  sketch("s2", "skP"); arrow("s2", 318, 375, 428, 375, {seed: 5, bend: -.12});
  box("s2", 440, 305, 200, 140, {seed: 7, fill: true}); label("s2", 540, 392, "Claude", {size: 50});
  draw("s2", %(s2)s);
  sketch("s3", "skP"); arrow("s3", 652, 375, 762, 375, {seed: 9, bend: -.12});
  box("s3", 774, 300, 210, 150, {seed: 11}); ln("s3", 774, 340, 984, 340, {seed: 12});
  label("s3", 879, 412, "твій сайт", {size: 44});
  draw("s3", %(s3)s);
  sketch("s4", "skP");
  blob("s4", "M818 640 C 790 640 786 600 812 592 C 808 560 850 548 868 566 C 880 540 930 540 940 566 C 968 556 992 584 976 606 C 998 620 986 652 958 650 C 950 672 900 674 890 656 C 872 672 828 668 818 640 Z", [786, 545, 212, 128], {seed: 13});
  label("s4", 893, 622, "шаблон", {size: 40});
  draw("s4", %(s4)s, .5);
  sketch("s5", "skP"); ln("s5", 800, 560, 990, 670, {stroke: "#7A1424", strokeWidth: 7, seed: 15});
  ln("s5", 800, 670, 990, 560, {stroke: "#7A1424", strokeWidth: 7, seed: 17});
  draw("s5", %(s5)s, .3);
  erase("s1", %(k1)s); erase("s2", %(k1)s); erase("s3", %(k1)s); erase("s4", %(k1)s); erase("s5", %(k1)s);
''' % {"s1": "%.3f" % (t_bach + 0.1), "s2": "%.3f" % (S(u"Claude", 39.62) - 0.4), "s3": "%.3f" % (t_buduie - 0.1),
       "s4": "%.3f" % (t_ne2 - 0.1), "s5": "%.3f" % (t_shab + 0.15), "k1": "%.3f" % k1})
g.sfx("whoosh-short", k0); g.sfx("click-soft", t_buduie); g.sfx("click", t_shab + 0.15)

# 11 · CTA — pill in the subtitle band ------------------------------------------------------
t_yak = g.cta_start
F.append(u'''        <div id="ctp" class="pill hid" style="left:0; right:0; margin:auto; width:max-content; top:1404px;
             font-size:44px; padding:28px 52px">Підпишись, якщо було корисно</div>''')
js(u'  pop("#ctp", %.3f);' % (t_yak + 0.05))
g.sfx("pop", t_yak + 0.05)
BLACKOUT.append((t_yak - 0.05, DUR))

# each full screen's stage shows only in its own span
js(u'  gsap.set("#st2, #st3", {autoAlpha: 0}); tl.set("#st1", {autoAlpha: 0}, %.3f); tl.set("#st2", {autoAlpha: 1}, %.3f);'
   u' tl.set("#st2", {autoAlpha: 0}, %.3f); tl.set("#st3", {autoAlpha: 1}, %.3f);' % (f1b + 0.9, f2a - 0.05, f2b + 0.9, f3a - 0.05))

# ---------------------------------------------------------------- plate punches + half screens
# her framing is tight: the behind-me beats punch the plate in about its top edge
js(u'  gsap.set(PUSH, {transformOrigin: "540px 0px"}); tl.set(PUSH, {scale: 1.2}, 0);')
for i, (a, b) in enumerate(HALF):
    g.matte("half%d" % (i + 1), round(a - 0.1, 3), round(b - a + 1.2, 3))
    js("  half(%.3f, %.3f);" % (a, b))
    PLACE.append((a + 0.4, b + 0.2, "bottom", 1920 - 623))


def main():
    chunks = g.chunks(CAPS, place=PLACE)
    doc = g.document(title=u"Reel 82 — гарні сайти для Claude", plate="assets/base.mp4",
                     behind="\n".join(B), panel="\n".join(P), front="\n".join(F), cover="\n".join(C),
                     js="\n".join(J), chunks=chunks, blackout=BLACKOUT, extra_css=EXTRA, push=False)
    g.write(HERE, doc)
    print("index.html  %d caption chunks, %d sfx cues, %d mattes, memes %s" % (
        len(chunks), len(g.cues), len(g.mattes), [(m[0], round(m[1], 2)) for m in g.memes]))


main()
