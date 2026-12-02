# -*- coding: utf-8 -*-
"""Reel 90 — «Що за повідомлення від «AI-асистентки Рути» і чому воно не повністю
автоматичне?». Posts Thu 10 Dec 2026. Batch 2026-12-02 (raw 20261202_124649), level:
normal, with her screenshots. STYLE.md §00 + her review of reel 61.

Chain: behind «Хто така AI-асистентка Рути?» (cover) -> FULL 1: her real DM (insta-135314)
in a card, the camera moves date -> payment -> the signature «— AI-асистентка Рути» ->
meme «хто я?» on «знімаю з себе звання автоматизаторки» -> HALF 1, the scheme: SendPulse +
Google Календар + скіл зі скриптом, «новий лід» -> into the skill -> glass chat pill
«Марина записалась /call» -> FULL 2: Claude's real report (claude-135153): the DM thumbnail
(«пошта») -> 2. Календар -> 3. Instagram -> the DM again, zoom to the signature on
«підписується» -> meme «батя, я стараюсь» -> HALF 2: her real DM crop «І напиши пошту
свою, я поставлю в календар» on «запитати пошту» -> behind «24/7» -> meme side-eye on
«це зовсім інше» -> the three parts again as one row on «напівавтоматичне рішення» ->
CTA pill «Підпишись».

usage: python3 build.py   (then: sh work/b1021/mattes.sh 90; python3 tools/sfx.py mix 90)
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "tools"))
from gstyle import G, Words, load_caps, mark  # noqa: E402

NN = "90"
DUR = 111.150          # (3335 plate frames - 0.5) / 30
g = G(dur=DUR, reel=NN)
g.PANEL_TOP = 730

FIX = {
    # «а в кінці стоїть підпис: AI-асистентка Рути» (re-heard on the raw take)
    (u"афганцистої", 11.0): u"А в кінці", (u"твітпідбаски.", 11.9): u"стоїть підпис:",
    (u"А", 12.6): u"AI-асистентка", (u"в кінці", 12.9): None, (u"стоїть", 13.2): None,
    (u"підпис:", 13.5): None, (u"AI-асистентка", 13.8): None,
    (u"Точі,", 24.5): u"Точніше,", (u"що він", 25.0): u"він",
    # «І він сам іде в SendPulse»
    (u"і", 47.7): u"іде", (u"до", 47.8): u"в", (u"всім", 47.9): u"SendPulse,", (u"позь.", 48.1): None,
    u"людейною,": u"людини,", (u"син", 54.2): u"SendPulse", (u"пульс", 54.3): None,
    u"скремтом.": u"скриптом:", u"Тепо": u"типу:", u"спекую": u"спілкуюсь", u"поштов": u"пошту",
}
CAPS = load_caps(NN, FIX)
W = Words(CAPS)
S, E = W.s, W.e
g.cta_start = S(u"Якщо", 108.90)

B, P, F, C, J = [], [], [], [], []
BLACKOUT, PLACE, HALF = [], [], []


def js(s):
    J.append(s)


P.append(u'<svg class="sk" id="skP" data-layout-allow-occlusion width="1080" height="1240" viewBox="0 0 1080 1240"></svg>')
EXTRA = u""

# 1 · BEHIND — the cover: «Хто така AI-асистентка Рути?» --------------------------------
B.append(u'''        <div id="bw1" class="big hid" data-layout-allow-occlusion style="top:290px; font-size:130px">Хто така<br>
          <span style="font-size:80px; letter-spacing:-0.03em">AI-асистентка Рути?</span></div>''')
g.matte("b1", 0.0, 3.0)
js(u'  rise("#bw1", %.3f); sink("#bw1", %.3f);' % (0.12, S(u"а", 3.10) - 0.1))
g.sfx("whoosh-short", 0.12)

# 2 · FULL 1 — her real DM, the camera walks date -> payment -> signature -------------------
# insta-135314.jpg, 941 x 902, links blurred by her. Coordinates are the image's own pixels.
f0 = S(u"повідомлення,", 6.50) - 0.3
f1 = E(u"Рути.", 14.36) + 0.15
t_datu, t_opl, t_ai = S(u"дату,", 8.77), S(u"посилання", 9.81), S(u"AI-асистентка", 12.60)
C.append(u"""
        <div id="stage">
          <div id="dm" class="vp" style="top:330px; height:900px"><div id="dmi" class="inner"><img src="assets/shots/insta-135314.jpg"><i id="sig"></i></div></div>
          <div id="rep" class="vp" style="background:#F9F9F7"><div id="rpi" class="inner"><img src="assets/shots/claude-135153.jpg"></div></div>
        </div>""")
EXTRA += u"""
    #cover { overflow: hidden;
             background: radial-gradient(120% 80% at 50% 35%, #FFFFFF 0%, #F6EFEF 70%, #F1E7E7 100%); }
    #stage { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; perspective: 2200px; }
    /* her screenshot in a clean card: a fixed window (y 290-1330, clear of the caption band);
       the camera moves the image inside it */
    .vp { position: absolute; left: 70px; top: 290px; width: 940px; height: 1040px; background: #fff;
          overflow: hidden; border-radius: 44px; transform-origin: 50% 50%;
          box-shadow: 0 2px 6px rgba(36,25,25,.10), 0 30px 80px rgba(36,25,25,.22);
          opacity: 0; visibility: hidden; will-change: transform; }
    .inner { position: absolute; left: 0; top: 0; transform-origin: 0 0; will-change: transform; }
    .inner img { display: block; }
    #sig { position: absolute; left: 172px; top: 762px; width: 480px; height: 64px; border-radius: 16px;
           box-shadow: 0 0 0 5px rgba(255,255,255,.95); opacity: 0; }
"""
VW, VH = 940, 1040
VHS = {"#dmi": 900, "#rpi": 1040}
SIZES = {"#dmi": (941, 902), "#rpi": (1080, 1718)}


def look(inner, px, py, s):
    # the image point (px, py) to the window's centre at scale s, never past the image's edge
    w, h = SIZES[inner]
    VH = VHS[inner]
    def clamp(v, size):
        lo = min(0, (VW if size is w else VH) - s * size)
        return v
    x = VW / 2.0 - s * px
    y = VH / 2.0 - s * py
    if s * w > VW:
        x = max(VW - s * w, min(0, x))
    else:
        x = (VW - s * w) / 2.0
    if s * h > VH:
        y = max(VH - s * h, min(0, y))
    else:
        y = (VH - s * h) / 2.0
    return s, round(x, 1), round(y, 1)


def zoom(inner, px, py, s, t, d=1.0, vp=None, rx=0, ry=0, rz=0):
    c = look(inner, px, py, s)
    js(u'  tl.to("%s", {scale: %s, x: %s, y: %s, duration: %s, ease: "power3.inOut"}, %.3f);' % (inner, c[0], c[1], c[2], d, t))
    if vp:
        js(u'  tl.to("%s", {rotationX: %s, rotationY: %s, rotationZ: %s, duration: %s, ease: "power3.inOut"}, %.3f);' % (vp, rx, ry, rz, d, t))


def place(inner, px, py, s, t):
    c = look(inner, px, py, s)
    js(u'  tl.set("%s", {scale: %s, x: %s, y: %s}, %.3f);' % (inner, c[0], c[1], c[2], t))


def arrive(vp, t):
    js(u'  tl.fromTo("%s", {autoAlpha: 0, y: 220, scale: .86, rotationX: 24, rotationY: -20, rotationZ: 5},'
       u' X({autoAlpha: 1, y: 0, scale: 1, rotationX: 9, rotationY: -12, rotationZ: 2, duration: 1.2, ease: "power3.out"}), %.3f);' % (vp, t))


js(u'  gsap.set(".inner", {transformOrigin: "0 0"});')
place("#dmi", 470, 451, 0.99, 0)
arrive("#dm", f0 + 0.1)
zoom("#dmi", 470, 230, 1.45, t_datu - 0.45, 1.0, "#dm", 3, 6, 0)          # «До зустрічі у вівторок, 24.11…»
zoom("#dmi", 470, 560, 1.4, t_opl - 0.2, 1.0, "#dm", -2, -6, 0)           # «Ось посилання на оплату»
zoom("#dmi", 410, 794, 1.6, t_ai - 0.55, 1.0, "#dm", 2, 4, 0)             # «— AI-асистентка Рути»
js(u'  tl.to("#sig", {opacity: 1, duration: .3}, %.3f);' % (t_ai + 0.15))
js(u'  full(%.3f, %.3f);' % (f0, f1))
js(u'  tl.set("#dm", {autoAlpha: 0}, %.3f); tl.set("#sig", {opacity: 0}, %.3f);' % (f1 + 0.9, f1 + 0.9))
g.sfx("whoosh-short", f0); g.sfx("notification", f0 + 0.6); g.sfx("whoosh-short", t_datu - 0.45)
g.sfx("whoosh-short", t_opl - 0.2); g.sfx("click-soft", t_ai + 0.15); g.sfx("whoosh-short", f1)

# 3 · MEME — «хто я?» on «знімаю з себе звання автоматизаторки» ------------------------------
g.meme(F, J, "54", E(u"автоматизаторки.", 29.02) + 0.05, dur=1.05)

# 4 · HALF 1 — the scheme: SendPulse + Google Календар + скіл зі скриптом; a new lead -> skill
h1a = S(u"це насправді?", 30.52) - 0.2
h1b = E(u"лід.", 41.92) + 0.15
HALF.append((h1a, h1b))
t_sp, t_gk, t_sk, t_lid = S(u"SendPulse,", 32.08), S(u"Google", 35.24), S(u"скіл", 38.12), S(u"новий", 41.68)
js(u'''
  sketch("a1", "skP"); box("a1", 60, 330, 400, 130, {seed: 3, fill: true});
  label("a1", 260, 415, "SendPulse", {size: 58});
  draw("a1", %.3f);
  sketch("p1", "skP"); label("p1", 515, 418, "+", {size: 90, color: "#7A1424"}); draw("p1", %.3f);
  sketch("a2", "skP"); box("a2", 570, 330, 450, 130, {seed: 7, fill: true});
  label("a2", 795, 415, "Google Календар", {size: 52});
  draw("a2", %.3f);
  sketch("p2", "skP"); label("p2", 540, 530, "+", {size: 90, color: "#7A1424"}); draw("p2", %.3f);
  sketch("a3", "skP"); box("a3", 330, 560, 420, 130, {seed: 11});
  label("a3", 540, 643, "скіл + скрипт", {size: 54});
  draw("a3", %.3f);
  sketch("a4", "skP"); arrow("a4", 70, 700, 315, 640, {seed: 13, bend: -.18, stroke: "#7A1424"});
  label("a4", 150, 600, "новий лід", {size: 44, color: "#7A1424"});
  draw("a4", %.3f, .5);
  erase("a1", %.3f); erase("p1", %.3f); erase("a2", %.3f); erase("p2", %.3f); erase("a3", %.3f); erase("a4", %.3f);
''' % (t_sp - 0.2, t_gk - 0.6, t_gk - 0.3, t_sk - 0.5, t_sk - 0.25, t_lid - 0.45,
       h1b, h1b, h1b, h1b, h1b, h1b))
g.sfx("whoosh-short", h1a); g.sfx("pop", t_sp - 0.2); g.sfx("pop", t_gk - 0.3); g.sfx("pop", t_sk - 0.25)
g.sfx("click-soft", t_lid - 0.45)

# 5 · ABOVE — the command she types to the skill: glass chat pill «Марина записалась /call» -----
t_kaju, t_mar, t_kol = S(u"кажу", 44.33), S(u"Марина", 45.35), S(u"кол.", 46.84)
F.append(u'''        <div id="chat" class="glass hid" style="left:0; right:0; margin:auto; width:max-content; top:340px;
             padding:24px 34px; border-radius:999px; display:flex; align-items:center; gap:20px; font-size:42px; font-weight:500">
          <span style="color:#D97757">%s</span><span id="ctx" style="display:inline-block; overflow:hidden; white-space:nowrap; max-width:0; vertical-align:bottom">Марина записалась
          <b style="color:#7A1424; font-weight:700">/call</b></span></div>''' % mark("claude", 44))
js(u'  rise("#chat", %.3f);' % (t_kaju - 0.1))
js(u'  tl.to("#ctx", {maxWidth: 560, duration: 1.2, ease: "steps(24)"}, %.3f);' % (t_mar - 0.05))
js(u'  sink("#chat", %.3f);' % (E(u"кол.", 46.84) + 0.05))
g.sfx("pop", t_kaju - 0.1); g.sfx("typing", t_mar - 0.05)

# 6 · FULL 2 — Claude's real report: DM thumbnail (пошта) -> Календар -> Instagram -> the DM ----
# claude-135153.jpg, 1080 x 1718. Points: the DM thumbnail's «напиши пошту свою» / «Пошта» (870, 520),
# «2. Календар…» (560, 1100), «3. Instagram…» (560, 1330).
f2a = S(u"іде", 47.68) - 0.35
f2b = E(u"Рути.", 61.83) + 0.15
t_shuk, t_kal, t_povert = S(u"шукає", 48.43), S(u"календар,", 50.66), S(u"повертається", 53.33)
t_dyak, t_pos1, t_pos2, t_pidp = S(u"дякую,", 56.67), S(u"посилання,", 58.74), S(u"посилання", 59.52), S(u"підписується:", 60.98)
place("#rpi", 540, 859, 0.6, 0)
arrive("#rep", f2a + 0.1)
zoom("#rpi", 870, 520, 1.75, t_shuk - 0.35, 1.1, "#rep", 3, 6, 0)          # the DM: «напиши пошту свою» / «Пошта»
zoom("#rpi", 548, 1100, 1.05, t_kal - 0.45, 1.0, "#rep", -2, -5, 0)        # «2. Календар: подія … Google Meet»
zoom("#rpi", 548, 1330, 1.05, t_povert - 0.2, 1.0, "#rep", 2, 5, 0)        # «3. Instagram: надіслала їй підтвердження»
js(u'  tl.to("#rep", {autoAlpha: 0, y: -260, rotationX: -18, duration: .6, ease: "power2.in"}, %.3f);' % (t_dyak - 0.45))
place("#dmi", 470, 451, 0.99, t_dyak - 0.35)
js(u'  tl.set("#sig", {opacity: 0}, %.3f);' % (t_dyak - 0.35))
arrive("#dm", t_dyak - 0.3)
zoom("#dmi", 470, 330, 1.4, t_pos1 - 0.3, 0.8, "#dm", 3, 6, 0)
zoom("#dmi", 470, 600, 1.4, t_pos2 - 0.1, 0.8, "#dm", -2, -5, 0)
zoom("#dmi", 410, 794, 1.6, t_pidp - 0.2, 0.9, "#dm", 2, 4, 0)
js(u'  tl.to("#sig", {opacity: 1, duration: .3}, %.3f);' % (S(u"AI-асистентка", 61.41)))
js(u'  full(%.3f, %.3f);' % (f2a, f2b))
g.sfx("whoosh-short", f2a); g.sfx("whoosh-short", t_shuk - 0.35); g.sfx("whoosh-short", t_kal - 0.45)
g.sfx("whoosh-short", t_povert - 0.2); g.sfx("notification", t_dyak - 0.3); g.sfx("click-soft", S(u"AI-асистентка", 61.41))
g.sfx("whoosh-short", f2b)

# 7 · MEME — «батя, я стараюсь» on «я все одно всіх обробляю власноруч … сама» ------------------
g.meme(F, J, "39", E(u"сама.", 73.43) - 0.15, dur=1.05)

# 8 · HALF 2 — proof: her real DM «І напиши пошту свою, я поставлю в календар» -----------------
h2a = S(u"запитати", 76.56) - 0.55
h2b = E(u"відповість.", 80.00) + 0.1
HALF.append((h2a, h2b))
P.append(u'''        <div id="crop" class="hid" style="position:absolute; left:0; right:0; margin:auto; top:300px; width:592px; height:370px;
             border-radius:30px; overflow:hidden; background:#fff; box-shadow: 0 1px 3px rgba(36,25,25,.10), 0 12px 34px rgba(36,25,25,.16)">
          <img src="assets/shots/claude-pochta-crop.jpg" style="display:block; width:592px; height:370px"></div>''')
js(u'  rise("#crop", %.3f);' % (h2a + 0.45))
js(u'  tl.fromTo("#crop img", {scale: 1}, X({scale: 1.12, transformOrigin: "75%% 40%%", duration: %.3f, ease: "none"}), %.3f);' % (h2b - h2a - 0.4, h2a + 0.6))
js(u'  tl.to("#crop", {autoAlpha: 0, duration: .3}, %.3f);' % h2b)
g.sfx("whoosh-short", h2a); g.sfx("notification", S(u"пошту", 77.37))

# 9 · BEHIND — «24/7» on «агент 24 на 7» --------------------------------------------------------
t_ag, e_7 = S(u"агент", 92.41), E(u"7.", 93.55)
B.append(u'        <div id="bw2" class="big hid" data-layout-allow-occlusion style="top:350px; font-size:240px">24/7</div>')
g.matte("b2", round(t_ag - 0.4, 3), round(e_7 - t_ag + 1.1, 3))
js(u'  rise("#bw2", %.3f); sink("#bw2", %.3f);' % (t_ag - 0.2, e_7 + 0.3))
g.sfx("whoosh-short", t_ag - 0.2)
BLACKOUT.append((S(u"24", 92.97) - 0.03, e_7))

# 10 · MEME — side-eye on «а реально користуватися цим у житті — це зовсім інше» ---------------
g.meme(F, J, "07", E(u"інше.", 99.08) + 0.05, dur=1.05)

# 11 · ABOVE — the three parts again, one row, on «напівавтоматичне рішення» ----------------------
t_napiv = S(u"напівавтоматичне", 105.80)
F.append(u'''        <div id="row3" class="card hid" style="left:0; right:0; margin:auto; width:max-content; top:330px; padding:22px 26px;
             display:flex; align-items:center; gap:14px">
          <span class="chip">%s SendPulse</span><b style="font-size:44px; color:#7A1424">+</b>
          <span class="chip">%s Календар</span><b style="font-size:44px; color:#7A1424">+</b>
          <span class="chip">скіл</span></div>''' % (mark("sendpulse", 34), mark("googlecalendar", 34)))
EXTRA += u"""
    #row3 .chip { font-size: 34px; padding: 12px 20px; }
    #row3 .chip .mark { color: #7A1424; }
"""
js(u'  rise("#row3", %.3f); sink("#row3", %.3f);' % (t_napiv - 0.1, g.cta_start - 0.4))
g.sfx("pop", t_napiv - 0.1)

# 12 · CTA — «Підпишись» pill in the subtitle band ----------------------------------------------
F.append(u'''        <div id="ctp" class="pill hid" style="left:0; right:0; margin:auto; width:max-content; top:1404px;
             font-size:46px; padding:28px 56px">Корисно? Підпишись</div>''')
js(u'  pop("#ctp", %.3f);' % (g.cta_start + 0.05))
g.sfx("pop", g.cta_start + 0.05)
BLACKOUT.append((g.cta_start, DUR))

# ---------------------------------------------------------------- half screens + their mattes
for i, (a, b) in enumerate(HALF):
    g.matte("half%d" % (i + 1), round(a - 0.1, 3), round(b - a + 1.2, 3))
    js("  half(%.3f, %.3f);" % (a, b))
    PLACE.append((a + 0.4, b + 0.2, "bottom", 850))


def main():
    chunks = g.chunks(CAPS, place=PLACE)
    doc = g.document(title=u"Reel 90 — AI-асистентка Рути", plate="assets/base.mp4",
                     behind="\n".join(B), panel="\n".join(P), front="\n".join(F), cover="\n".join(C),
                     js="\n".join(J), chunks=chunks, blackout=BLACKOUT, extra_css=EXTRA)
    g.write(HERE, doc)
    print("index.html  %d caption chunks, %d sfx cues, %d mattes, %d memes" % (len(chunks), len(g.cues), len(g.mattes), len(g.memes)))


main()
