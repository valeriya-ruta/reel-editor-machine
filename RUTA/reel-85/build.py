# -*- coding: utf-8 -*-
"""Reel 85 — «Що таке MCP простими словами і навіщо він малому бізнесу?».
Posts Wed 2 Dec 2026. Batch 2026-12-02 (raw 20261202_123342), level: normal
(the locked look, reel-61 density). STYLE.md §00 + her review of reel 61.

Chain: behind «MCP» (cover frame) -> her cuts carry «Клод розумний, але
безрукий…» -> meme «пу пу пу» on «нічого не зробить» -> shuffle of the
platforms (Google Drive, Notion, купа всього) -> HALF 1, the scheme: Клод and
Notion, no line between them (struck), «?» over Notion -> FULL: Claude's
Connectors screen as a platform-ad sequence (Google Drive toggle on «вмикай»,
«Add custom connector», a URL ending in /mcp typed on «посилання», «/mcp» lit on
«слеш MCP», Add on «додати») -> meme «deal with it» on «І все, по суті» ->
HALF 2, the same scheme: a phone line between them (MCP), «запит» ->, <- «дані»
-> CTA pill «Підпишись».

usage: python3 build.py   (then: sh work/b1021/mattes.sh 85; python3 tools/sfx.py mix 85)
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "tools"))
from gstyle import G, Words, load_caps, mark  # noqa: E402

NN = "85"
DUR = 49.516           # (1486 plate frames - 0.5) / 30, floored
g = G(dur=DUR, reel=NN)
g.PANEL_TOP = 730      # panel captions: glyphs end ≈ 822, her pushed hair at ≈ 875

FIX = {
    u"я Google": u"Google", u"МСП": u"MCP,", u"а де MCP": u"а для MCP", u"самі": u"самій",
    u"slash": u"слеш", u"mcp,": u"MCP,", (u"платформи", 11.2): u"платформи,",
}
CAPS = load_caps(NN, FIX)
W = Words(CAPS)
S, E = W.s, W.e
g.cta_start = S(u"Якщо", 46.73)

B, P, F, C, J = [], [], [], [], []
BLACKOUT, PLACE, HALF = [], [], []


def js(s):
    J.append(s)


P.append(u'<svg class="sk" id="skP" data-layout-allow-occlusion width="1080" height="1240" viewBox="0 0 1080 1240"></svg>')
EXTRA = u""

# 1 · BEHIND — «MCP», the cover frame ----------------------------------------------
t_mcp, e_mcp = S(u"MCP.", 1.87), E(u"MCP.", 1.87)
B.append(u'        <div id="bw1" class="big hid" data-layout-allow-occlusion style="top:290px; font-size:125px">Що таке<br>MCP?</div>')
g.matte("b1", 0.0, 2.9)
js(u'  rise("#bw1", %.3f); sink("#bw1", %.3f);' % (0.15, S(u"Клод", 2.43) + 0.05))
g.sfx("whoosh-short", 0.15)
BLACKOUT.append((t_mcp - 0.03, e_mcp))

# 2 · MEME — «пу пу пу»: Claude, asked to actually do it ----------------------------
t_zrob = E(u"зробить.", 10.22)
g.meme(F, J, "10", t_zrob + 0.05, dur=1.05)

# 3 · ABOVE — the platforms, one slot (shuffle): Google Drive, Notion, купа всього --
t_gd, t_no, t_kupa, t_dii = S(u"Google", 11.76), S(u"Notion,", 12.48), S(u"купа", 12.76), E(u"дії.", 15.68)
SH = [(u"gd", mark("googledrive", 40) + u"Google Drive", t_gd - 0.05),
      (u"no", mark("notion", 40) + u"Notion", t_no - 0.02),
      (u"ku", u"<i></i>купа всього іншого", t_kupa + 0.25)]
for sid, html, _ in SH:
    F.append(u'        <div id="sh%s" class="shuf hid"><span class="chip">%s</span></div>' % (sid, html))
EXTRA += u"""
    .shuf { top: 360px; }
    .shuf .chip .mark { color: #241919; }
"""
js(u'  shuffle([%s], [%s], %.3f);' % (", ".join('"#sh%s"' % s for s, _, _ in SH),
                                    ", ".join("%.3f" % t for _, _, t in SH), t_dii - 0.35))
for _, _, t in SH:
    g.sfx("pop", t)

# 4 · HALF 1 — the scheme: Клод and Notion don't talk -------------------------------
h1a = S(u"Але", 16.17) - 0.15
h1b = E(u"сказати.", 23.25) + 0.15
HALF.append((h1a, h1b))
t_klod, t_notion, t_ne, t_znaye = S(u"Клод", 16.56), S(u"Notion", 18.10), S(u"не", 18.88), S(u"знає,", 20.66)
t_skaz = S(u"сказати.", 23.25)
# boxes: Клод left, Notion right, the gap between them is where the line goes
BOXES = u'''
  sketch("%(a)s", "skP"); box("%(a)s", 70, 420, 300, 140, {seed: 3, fill: true});
  label("%(a)s", 220, 508, "Клод", {size: 62});
  sketch("%(b)s", "skP"); box("%(b)s", 710, 420, 300, 140, {seed: 7});
  label("%(b)s", 860, 508, "Notion", {size: 58});
'''
js(BOXES % {"a": "k1", "b": "n1"})
js(u'''
  draw("k1", %.3f); draw("n1", %.3f);
  sketch("x1", "skP"); ln("x1", 400, 490, 680, 490, {seed: 11, strokeWidth: 4});
  ln("x1", 495, 440, 585, 540, {stroke: "#7A1424", strokeWidth: 7, seed: 13});
  ln("x1", 495, 540, 585, 440, {stroke: "#7A1424", strokeWidth: 7, seed: 17});
  draw("x1", %.3f, .3);
  sketch("q1", "skP"); label("q1", 860, 385, "?", {size: 120, color: "#7A1424"});
  draw("q1", %.3f);
  sketch("q2", "skP"); label("q2", 220, 385, "?", {size: 120, color: "#7A1424"});
  draw("q2", %.3f);
  erase("k1", %.3f); erase("n1", %.3f); erase("x1", %.3f); erase("q1", %.3f); erase("q2", %.3f);
''' % (t_klod - 0.2, t_notion - 0.2, t_ne - 0.1, t_znaye - 0.25, t_skaz - 0.6,
       h1b, h1b, h1b, h1b, h1b))
g.sfx("whoosh-short", h1a); g.sfx("click", t_ne); g.sfx("click-soft", t_znaye - 0.25)

# 5 · FULL — Claude's Connectors screen as a platform-ad sequence ----------------------
# No screenshot from her for this one: a clean, plausible Claude settings screen with
# only the labels the beat needs (a built-in connector with a toggle vs «Add custom
# connector» and a URL that ends in /mcp). Notion's own MCP address is used for the URL
# so it matches the scheme. Coordinates are the window's own pixels (800 x 540).
f0 = S(u"Різниця", 26.90) - 0.15
f1 = E(u"його.", 36.85) + 0.3
t_konek, t_vmyk, t_dlya = S(u"конектор", 28.42), S(u"вмикай,", 31.37), S(u"а для MCP", 31.89)
t_posyl, t_slesh, t_dodaty = S(u"посилання,", 33.61), S(u"слеш", 35.45), S(u"додати", 36.37)
URL = u"https://mcp.notion.com/mcp"
C.append(u"""
        <div id="stage">
          <div id="win">
            <div class="cl-nav">
              <div class="cl-brand">%(claude)s<span>Settings</span></div>
              <div class="cl-it">General</div><div class="cl-it">Account</div>
              <div class="cl-it">Privacy</div><div class="cl-it">Capabilities</div>
              <div class="cl-it on">Connectors</div>
            </div>
            <div class="cl-main">
              <div class="cl-h">Connectors</div>
              <div class="cl-row" id="rowgd"><span class="cl-ic">%(gd)s</span><b>Google Drive</b>
                <em id="tg"><u></u></em></div>
              <div class="cl-row" id="addc"><span class="cl-ic cl-plus">+</span><b>Add custom connector</b></div>
            </div>
            <div id="dim"></div>
            <div id="dlg">
              <div class="cl-dh">Add custom connector</div>
              <div class="cl-l">Name</div>
              <div class="cl-f">Notion</div>
              <div class="cl-l">Remote MCP server URL</div>
              <div class="cl-f" id="url"><span id="urlA">%(urla)s</span><span id="urlB">/mcp</span><i id="caret"></i></div>
              <div class="cl-btns"><span class="cl-b">Cancel</span><span class="cl-b pri" id="addb">Add</span></div>
            </div>
          </div>
        </div>""" % {"claude": mark("claude", 22), "gd": mark("googledrive", 22), "urla": URL[:-4]})
EXTRA += u"""
    #cover { background: radial-gradient(120% 80% at 50% 35%, #FFFFFF 0%, #F6EFEF 70%, #F1E7E7 100%); }
    #stage { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; perspective: 2200px; }
    #win { position: absolute; left: 0; top: 0; width: 800px; height: 540px; background: #FAF9F5;
           border-radius: 16px; font-family: "Google Sans", sans-serif; color: #1F1E1D; overflow: hidden;
           box-shadow: 0 2px 6px rgba(36,25,25,.10), 0 30px 80px rgba(36,25,25,.22);
           transform-origin: 0 0; will-change: transform; }
    .cl-nav { position: absolute; left: 0; top: 0; width: 200px; height: 540px; padding: 22px 14px;
              border-right: 1px solid #ECEAE3; }
    .cl-brand { display: flex; align-items: center; gap: 9px; font-size: 17px; font-weight: 700; margin-bottom: 22px; padding-left: 8px; }
    .cl-brand .mark { color: #D97757; }
    .cl-it { font-size: 14px; color: #5E5D59; padding: 9px 12px; border-radius: 9px; margin-bottom: 3px; }
    .cl-it.on { background: #EFEDE6; color: #1F1E1D; font-weight: 500; }
    .cl-main { position: absolute; left: 230px; top: 26px; width: 540px; }
    .cl-h { font-size: 24px; font-weight: 500; margin-bottom: 24px; }
    .cl-row { position: relative; display: flex; align-items: center; gap: 14px; height: 64px; padding: 0 18px;
              background: #fff; border: 1px solid #E6E3DA; border-radius: 12px; margin-bottom: 12px; font-size: 16px; }
    .cl-row b { font-weight: 500; }
    .cl-ic { width: 36px; height: 36px; border-radius: 9px; background: #F2F0EA; display: flex;
             align-items: center; justify-content: center; color: #1F1E1D; }
    .cl-plus { font-size: 24px; font-weight: 400; line-height: 1; }
    #addc { border-style: dashed; background: transparent; }
    #tg { position: absolute; right: 18px; top: 21px; width: 40px; height: 22px; border-radius: 11px; background: #CFCCC4; }
    #tg u { position: absolute; left: 2px; top: 2px; width: 18px; height: 18px; border-radius: 50%; background: #fff;
            box-shadow: 0 1px 2px rgba(0,0,0,.25); }
    #dim { position: absolute; left: 0; top: 0; width: 800px; height: 540px; background: rgba(31,30,29,.32); opacity: 0; }
    #dlg { position: absolute; left: 170px; top: 110px; width: 460px; padding: 24px 26px 20px; background: #fff;
           border-radius: 16px; box-shadow: 0 20px 50px rgba(31,30,29,.25); opacity: 0; visibility: hidden; }
    .cl-dh { font-size: 19px; font-weight: 500; margin-bottom: 16px; }
    .cl-l { font-size: 12.5px; color: #5E5D59; margin: 10px 0 6px; }
    .cl-f { position: relative; height: 38px; border: 1px solid #DAD7CE; border-radius: 9px; padding: 0 12px;
            font-size: 14.5px; line-height: 36px; white-space: nowrap; overflow: hidden; }
    #url { border-color: #1F1E1D; }
    #urlA, #urlB { display: inline-block; overflow: hidden; vertical-align: top; max-width: 0; }
    #urlB { border-radius: 4px; }
    #caret { display: inline-block; width: 1.5px; height: 18px; background: #1F1E1D; vertical-align: -3px; margin-left: 1px; }
    .cl-btns { display: flex; justify-content: flex-end; gap: 10px; margin-top: 20px; }
    .cl-b { font-size: 14px; font-weight: 500; padding: 9px 18px; border-radius: 9px; background: #F2F0EA; color: #1F1E1D; }
    .cl-b.pri { background: #1F1E1D; color: #fff; }
"""


def cam(px, py, sc, cx=540, cy=760):
    # the window turns and scales about its own centre (400, 270): a point p of
    # it lands at O + s*(p - O) + (x, y); this puts p at (cx, cy)
    return (round(cx - 400 - sc * (px - 400), 1), round(cy - 270 - sc * (py - 270), 1))


WIDE = (1.25,) + cam(400, 270, 1.25)
ROW = (1.85,) + cam(500, 120, 1.85)       # the Google Drive row, its toggle at right
ADD = (2.0,) + cam(420, 196, 2.0)         # «Add custom connector»
DLG = (1.95,) + cam(400, 250, 1.95)       # the dialog, the URL field near its middle
URLZ = (2.55,) + cam(410, 300, 2.55)      # the URL field and the Add button
# the URL types in two parts: the address, then «/mcp» lit on «слеш MCP»
js(u"""
  gsap.set("#win", {transformOrigin: "400px 270px"});
  gsap.set("#win", {x: %(wx)s, y: %(wy)s + 220, scale: %(ws)s * .86, rotationX: 24, rotationY: -20, rotationZ: 5});
  tl.to("#win", {x: %(wx)s, y: %(wy)s, scale: %(ws)s, rotationX: 9, rotationY: -12, rotationZ: 2, duration: 1.2, ease: "power3.out"}, %(f0)s + .1);
  tl.to("#win", {x: %(rx)s, y: %(ry)s, scale: %(rs)s, rotationX: 3, rotationY: 6, rotationZ: 0, duration: 1.2, ease: "power3.inOut"}, %(konek)s - .3);
  tl.to("#tg", {backgroundColor: "#2C6BED", duration: .2}, %(vmyk)s);
  tl.to("#tg u", {x: 18, duration: .3, ease: "back.out(2)"}, %(vmyk)s);
  tl.fromTo("#rowgd", {boxShadow: "0 0 0 0 rgba(44,107,237,0)"}, X({boxShadow: "0 0 0 5px rgba(44,107,237,.22)", duration: .3, yoyo: true, repeat: 1}), %(vmyk)s + .05);
  tl.to("#win", {x: %(ax)s, y: %(ay)s, scale: %(as)s, rotationX: -2, rotationY: -7, duration: .9, ease: "power3.inOut"}, %(dlya)s - .35);
  tl.to("#addc", {backgroundColor: "#EFEDE6", scale: .97, duration: .12, yoyo: true, repeat: 1}, %(dlya)s + .55);
  tl.to("#dim", {opacity: 1, duration: .25}, %(dlya)s + .75);
  tl.fromTo("#dlg", {autoAlpha: 0, scale: .94, y: 12}, X({autoAlpha: 1, scale: 1, y: 0, duration: .35, ease: "power2.out"}), %(dlya)s + .75);
  tl.to("#win", {x: %(dx)s, y: %(dy)s, scale: %(ds)s, rotationX: 4, rotationY: 5, duration: 1.0, ease: "power3.inOut"}, %(dlya)s + .8);
  tl.fromTo("#caret", {opacity: 1}, X({opacity: 0, duration: .01, repeat: 9, yoyo: true, repeatDelay: .45}), %(dlya)s + 1.0);
  tl.to("#urlA", {maxWidth: 200, duration: 1.3, ease: "steps(22)"}, %(posyl)s - .2);
  tl.to("#win", {x: %(ux)s, y: %(uy)s, scale: %(us)s, rotationX: 2, rotationY: -4, duration: .9, ease: "power3.inOut"}, %(slesh)s - .8);
  tl.to("#urlB", {maxWidth: 60, duration: .25, ease: "steps(4)"}, %(slesh)s - .3);
  tl.to("#urlB", {backgroundColor: "rgba(122,20,36,.14)", color: "#7A1424", duration: .2}, %(slesh)s);
  tl.to("#addb", {scale: .93, duration: .1, yoyo: true, repeat: 1}, %(dodaty)s);
  tl.to("#win", {x: %(wx)s, y: %(wy)s, scale: %(ws)s, rotationX: 10, rotationY: 14, rotationZ: -2, duration: 1.0, ease: "power3.inOut"}, %(dodaty)s + .1);
  full(%(f0)s, %(f1)s);
""" % {"wx": WIDE[1], "wy": WIDE[2], "ws": WIDE[0], "rx": ROW[1], "ry": ROW[2], "rs": ROW[0],
       "ax": ADD[1], "ay": ADD[2], "as": ADD[0], "dx": DLG[1], "dy": DLG[2], "ds": DLG[0], "ux": URLZ[1], "uy": URLZ[2], "us": URLZ[0],
       "f0": "%.3f" % f0, "f1": "%.3f" % f1, "konek": "%.3f" % t_konek, "vmyk": "%.3f" % t_vmyk,
       "dlya": "%.3f" % t_dlya, "posyl": "%.3f" % t_posyl, "slesh": "%.3f" % t_slesh,
       "dodaty": "%.3f" % t_dodaty})
g.sfx("whoosh-short", f0); g.sfx("whoosh-short", t_konek - 0.3); g.sfx("click", t_vmyk)
g.sfx("click-soft", t_dlya + 0.55); g.sfx("typing", t_posyl - 0.2); g.sfx("click", t_dodaty)
g.sfx("whoosh-short", f1)
BLACKOUT.append((t_slesh - 0.03, E(u"MCP,", 35.69)))     # the field says «/mcp» as she does

# 6 · MEME — «deal with it» on «І все, по суті» ------------------------------------------
t_suti = E(u"по суті.", 38.08)
g.meme(F, J, "35", t_suti + 0.05, dur=1.05)

# 7 · HALF 2 — the same scheme: now a phone line between them (MCP) -----------------------
h2a = S(u"платформи", 40.10) - 0.35
h2b = E(u"дані.", 46.30) + 0.05
HALF.append((h2a, h2b))
t_tel, t_zapyt, t_dani = S(u"телефончик,", 41.62), S(u"запит", 44.84), S(u"дані.", 46.30)
js(BOXES % {"a": "k2", "b": "n2"})
# a coiled phone cord from box to box, «MCP» under it; then the two directions
CORD_L = "M 372 490 C 386 490 388 464 400 464 C 414 464 410 516 424 516 C 438 516 434 464 448 464 C 460 464 460 490 470 490"
CORD_R = "M 610 490 C 620 490 620 464 632 464 C 646 464 642 516 656 516 C 670 516 666 464 680 464 C 692 464 694 490 708 490"
js(u'''
  draw("k2", %.3f, .25); draw("n2", %.3f, .25);
  sketch("c2", "skP"); blob("c2", "%s", [372, 464, 98, 52], {seed: 21, fill: false, stroke: "#7A1424", strokeWidth: 5});
  blob("c2", "%s", [610, 464, 98, 52], {seed: 22, fill: false, stroke: "#7A1424", strokeWidth: 5});
  label("c2", 540, 506, "MCP", {size: 44, color: "#7A1424"});
  draw("c2", %.3f, .5);
  sketch("z2", "skP"); arrow("z2", 300, 400, 780, 400, {seed: 23, bend: -.06});
  label("z2", 540, 395, "запит", {size: 48});
  draw("z2", %.3f, .5);
  sketch("d2", "skP"); arrow("d2", 780, 600, 300, 600, {seed: 25, bend: -.03});
  label("d2", 540, 660, "дані", {size: 48});
  draw("d2", %.3f, .5);
  erase("k2", %.3f); erase("n2", %.3f); erase("c2", %.3f); erase("z2", %.3f); erase("d2", %.3f);
''' % (h2a + 0.55, h2a + 0.7, CORD_L, CORD_R, t_tel - 0.45, t_zapyt - 0.4, t_dani - 0.45,
       h2b, h2b, h2b, h2b, h2b))
g.sfx("whoosh-short", h2a); g.sfx("ping", t_tel); g.sfx("click-soft", t_zapyt); g.sfx("click-soft", t_dani)

# 8 · CTA — «Підпишись» pill in the subtitle band ----------------------------------------
t_pidp = S(u"підпишись,", 48.00)
F.append(u'''        <div id="ctp" class="pill hid" style="left:0; right:0; margin:auto; width:max-content; top:1404px;
             font-size:46px; padding:28px 56px">Підпишись, щоб не загубити</div>''')
js(u'  pop("#ctp", %.3f);' % (t_pidp - 0.1))
g.sfx("pop", t_pidp - 0.1)
BLACKOUT.append((t_pidp - 0.05, DUR))

# ---------------------------------------------------------------- half screens + their mattes
for i, (a, b) in enumerate(HALF):
    g.matte("half%d" % (i + 1), round(a - 0.1, 3), round(b - a + 1.2, 3))
    js("  half(%.3f, %.3f);" % (a, b))
    PLACE.append((a + 0.4, b + 0.2, "bottom", 850))


def main():
    chunks = g.chunks(CAPS, place=PLACE)
    doc = g.document(title=u"Reel 85 — що таке MCP", plate="assets/base.mp4",
                     behind="\n".join(B), panel="\n".join(P), front="\n".join(F), cover="\n".join(C),
                     js="\n".join(J), chunks=chunks, blackout=BLACKOUT, extra_css=EXTRA)
    g.write(HERE, doc)
    print("index.html  %d caption chunks, %d sfx cues, %d mattes, %d memes" % (len(chunks), len(g.cues), len(g.mattes), len(g.memes)))


main()
