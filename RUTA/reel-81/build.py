# -*- coding: utf-8 -*-
"""Reel 81 — «Claude + Windsor для аналізу Instagram-статистики». Raw 20261215_132721.
Look: BUILD-BRIEF (reel-61 idioms). Chain:
behind «Claude» (hook, cover) -> glass connect card Windsor -> Claude -> meme 20 ->
shuffle 1 (followers / growth / subs-unsubs) -> FULL: a Windsor-style Instagram
report, camera pans the audience cards (country, city, age, sex) then reach / views,
bars split followers vs non-followers -> shuffle 2 (watch time, skip %, stories,
comments, DMs) -> meme 30 -> behind «Windsor» -> HALF 1 Buffer: 3 accounts, $0, at once
-> glass card: both connected -> HALF 2 her setup: Buffer -> IG + TikTok, Windsor -> IG
-> CTA pill «Підпишись».

usage: python3 build.py
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "tools"))
from gstyle import G, Words, load_caps, mark  # noqa: E402

NN = "81"
DUR = 51.750           # (1553 plate frames - 0.5) / 30
g = G(dur=DUR, reel=NN)
g.PANEL_TOP = 720      # her head is high on this plate: pushed hair top ≈ y 890

FIX = {
    u"нас": u"не", u"матрикул": u"Metricool", u"Привій": u"приріст", (u"з", 13.9): None,
    u"(за": u"за", u"третя": u"30", u"днів),": u"днів,",
    u"імфіцоток": u"і відсоток", u"пропаски.": u"пропусків,",
    u"stories,": u"сторіз,", u"commentary,": u"коментарі,", u"gear": u"директ.", u"up.": None,
    u"Цехівцевь,": u"Це все", u"мій Вінсор,": u"вміє Windsor", u"новий,": u"не", (u"мій", 32.1): u"вміє",
    u"Бухар.": u"Buffer.", u"аккаунти": u"акаунти", u"в Інстаграм": u"в Instagram",
    u"та Тікток": u"і TikTok", u"Вінцер": u"Windsor", u"Інстаграм,": u"Instagram,",
    u"мою": u"мою", u"Найактнінішого": u"найактивнішу", (u"в", 49.4): None, u"диторію!": u"аудиторію.",
}
CAPS = load_caps(NN, FIX)
W = Words(CAPS)
S, E = W.s, W.e
print(" ".join("%s/%.1f" % (c["w"], c["s"]) for c in CAPS))

B, P, F, C, J = [], [], [], [], []
BLACKOUT, PLACE, HALF = [], [], []
g.cta_start = S(u"Якщо", 50.03)


def js(s):
    J.append(s)


P.append(u'<svg class="sk" id="skP" data-layout-allow-occlusion width="1080" height="1240" viewBox="0 0 1080 1240"></svg>')

EXTRA = u'''
    .wm { font-weight: 700; letter-spacing: -0.02em; color: #241919; }
    .cn { left: 140px; top: 320px; width: 800px; padding: 26px 34px; display: flex; align-items: center;
          justify-content: space-between; }
    .cn .side { display: flex; align-items: center; gap: 16px; font-size: 44px; }
    .cn .mk { color: #7A1424; }
    .cn .wire { flex: 1; height: 8px; margin: 0 26px; border-radius: 4px; background: rgba(36,25,25,.14);
                position: relative; overflow: hidden; }
    .cn .wire i { position: absolute; left: 0; top: 0; bottom: 0; width: 100%; background: #7A1424;
                  transform-origin: 0 50%; transform: scaleX(0); }
    .two { left: 190px; top: 310px; width: 700px; padding: 22px 30px; }
    .two .r { display: flex; align-items: center; gap: 18px; font-size: 40px; padding: 12px 0; }
    .two .r b { flex: 1; font-weight: 700; color: #241919; }
    .sw { width: 84px; height: 46px; border-radius: 23px; background: #C9C3C3; position: relative; flex: none; }
    .sw u { position: absolute; left: 5px; top: 5px; width: 36px; height: 36px; border-radius: 50%;
            background: #fff; box-shadow: 0 1px 3px rgba(0,0,0,.25); }
'''

# 1 · BEHIND — «Claude» (the hook; the cover frame) -----------------------------
t_cl, e_cl = S(u"Claude", 1.01), E(u"Claude", 1.01)
B.append(u'        <div id="bw1" class="big hid" data-layout-allow-occlusion style="top:370px; font-size:250px">Claude</div>')
g.matte("b1", 0.0, 3.6)
js(u'  rise("#bw1", 0.05); sink("#bw1", %.3f);' % (S(u"Більшість", 3.70) - 0.4))
g.sfx("whoosh-short", 0.05)
BLACKOUT.append((t_cl - 0.03, e_cl))

# 2 · ABOVE — glass: Windsor wires into Claude ------------------------------------
t_pk, t_cl2, t_dani = S(u"підключити", 5.47), S(u"Claude", 6.53), S(u"повні", 7.76)
F.append(u'''
        <div id="cn" class="glass cn hid">
          <div class="side"><span class="wm">Windsor.ai</span></div>
          <div class="wire"><i></i></div>
          <div class="side mk">%s<span class="wm">Claude</span></div>
        </div>''' % mark("claude", 58))
js(u'''
  rise("#cn", %.3f);
  tl.to("#cn .wire i", {scaleX: 1, duration: .5, ease: "power2.inOut"}, %.3f);
  tl.fromTo("#cn", {boxShadow: "0 12px 36px rgba(36,25,25,.16)"}, X({boxShadow: "0 0 0 8px rgba(122,20,36,.18), 0 12px 36px rgba(36,25,25,.16)", duration: .3, yoyo: true, repeat: 1}), %.3f);
  sink("#cn", %.3f);
''' % (t_pk - 0.1, t_cl2 - 0.35, t_cl2 + 0.15, E(u"акаунту", 8.84) - 0.25))
g.sfx("pop", t_pk - 0.1); g.sfx("click-soft", t_cl2 + 0.15)

# meme 20 «ти бач, треба ж таке» — full data no one knew about
g.meme(F, J, "20", E(u"акаунту", 8.84) + 0.05, dur=1.0)

# 3 · SHUFFLE 1 — followers ------------------------------------------------------
L1 = [(u"Кількість підписників", S(u"Кількість", 12.20)),
      (u"Приріст за день · 30 днів", S(u"приріст", 13.33)),
      (u"Підписки і відписки", S(u"підписки", 16.27))]
f0 = S(u"аудиторію", 17.87) - 0.15
for i, (txt, _) in enumerate(L1):
    F.append(u'        <div id="sa%d" class="shuf hid"><span class="chip"><i></i>%s</span></div>' % (i, txt))
js(u'  shuffle(%s, [%s], %.3f);' % (str(["#sa%d" % i for i in range(len(L1))]),
                                     ", ".join("%.3f" % t for _, t in L1), f0 + 0.3))
for _, t in L1:
    g.sfx("pop", t)

# 4 · FULL — a Windsor-style Instagram report, platform-ad camera ----------------
# No screenshot of Windsor exists in app-screenshots/: a clean product UI with only
# the labels she says; bars are shapes, no numbers.
def bars(ws):
    return u"".join(u'<p><s style="width:%d%%"></s></p>' % w for w in ws)

CARDS = [(u"Країна", [88, 54, 30, 18]), (u"Місто", [72, 46, 34, 20]),
         (u"Вік", [40, 86, 52, 22]), (u"Стать", [90, 26])]
cards = u"".join(u'<div id="ac%d" class="dc" style="left:%dpx;top:92px"><h4>%s</h4>%s</div>'
                 % (i, 24 + i * 190, n, bars(b)) for i, (n, b) in enumerate(CARDS))
split = u'''<div class="sb"><s class="a"></s><s class="b"></s></div>
              <div class="lg"><span><i class="a"></i>підписники</span><span class="nf"><i class="b"></i>не підписники</span></div>'''
C.append(u"""
        <div id="stage">
          <div id="win">
            <div class="w-hd"><b>Windsor.ai</b><span>%s Instagram</span></div>
            <div class="w-sec" style="left:24px;top:64px">Аудиторія</div>
            %s
            <div class="w-sec" style="left:24px;top:290px">Охоплення і перегляди</div>
            <div id="rc0" class="dc wide" style="left:24px;top:318px"><h4>Охоплення</h4>%s</div>
            <div id="rc1" class="dc wide" style="left:404px;top:318px"><h4>Перегляди</h4>%s</div>
          </div>
        </div>""" % (mark("instagram", 18), cards, split, split))
EXTRA += u"""
    #cover { background: radial-gradient(120% 80% at 50% 35%, #FFFFFF 0%, #F6EFEF 70%, #F1E7E7 100%); }
    #stage { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; perspective: 2200px; }
    #win { position: absolute; left: 0; top: 0; width: 800px; height: 540px; background: #fff;
           border-radius: 16px; font-family: "Google Sans", sans-serif; color: #1f1f1f;
           box-shadow: 0 2px 6px rgba(36,25,25,.10), 0 30px 80px rgba(36,25,25,.22);
           transform-origin: 0 0; will-change: transform; }
    #win > div { position: absolute; }
    .w-hd { left: 0; top: 0; width: 800px; height: 48px; border-bottom: 1px solid #EEE6E6;
            display: flex; align-items: center; gap: 14px; padding: 0 24px; }
    .w-hd b { font-size: 17px; } .w-hd span { display: flex; align-items: center; gap: 6px; font-size: 13px; color: #574142; }
    .w-hd .mark { color: #7A1424; }
    .w-sec { font-size: 13px; font-weight: 700; color: #574142; letter-spacing: .02em; }
    .dc { width: 180px; height: 180px; border: 1.5px solid #ECE3E3; border-radius: 12px; padding: 14px 14px; background: #fff; }
    .dc.wide { width: 372px; height: 200px; padding: 18px 20px; }
    .dc h4 { font-size: 15px; font-weight: 700; margin-bottom: 14px; color: #241919; }
    .dc p { height: 14px; margin-bottom: 14px; border-radius: 7px; background: #F5EEEE; }
    .dc p s { display: block; height: 14px; border-radius: 7px; background: #D9C4C6; }
    .sb { position: relative; height: 34px; border-radius: 17px; background: #D9C4C6; overflow: hidden; margin-top: 30px; }
    .sb s { position: absolute; top: 0; bottom: 0; }
    .sb .a { left: 0; width: 0; background: #7A1424; } .sb .b { right: 0; width: 0; background: #F2C7CA; }
    .lg { display: flex; gap: 22px; margin-top: 22px; font-size: 14px; color: #574142; }
    .lg span { display: flex; align-items: center; gap: 8px; padding: 4px 10px; border-radius: 10px; }
    .lg i { width: 12px; height: 12px; border-radius: 50%; display: inline-block; }
    .lg i.a { background: #7A1424; } .lg i.b { background: #F2C7CA; }
"""
f1 = E(u"не підписників,", 24.06) + 0.05
t_kr, t_mi, t_vik, t_st = S(u"країною,", 18.94), S(u"містом,", 19.70), S(u"віком", 20.22), S(u"статтю,", 20.96)
t_oh, t_per, t_ok, t_np = S(u"охоплення", 21.58), S(u"перегляди", 22.20), S(u"окремо", 22.74), S(u"не підписників,", 24.06)


def cam(px, py, sc, cx=540, cy=600):
    return (round(cx - 400 - sc * (px - 400), 1), round(cy - 270 - sc * (py - 270), 1))


def view(px, py, sc):
    x, y = cam(px, py, sc)
    return u"{x: %s, y: %s, scale: %s" % (x, y, sc)


WIDE = view(400, 270, 1.22)
js(u'  gsap.set("#win", {transformOrigin: "400px 270px"});')
js(u'  gsap.set("#win", %s, rotationX: 24, rotationY: -20, rotationZ: 5});' % WIDE.replace("scale: 1.22", "scale: 1.05"))
js(u'  tl.to("#win", %s, rotationX: 9, rotationY: -12, rotationZ: 2, duration: 1.0, ease: "power3.out"}, %.3f);' % (WIDE, f0 + 0.1))
for i, t in enumerate([t_kr, t_mi, t_vik, t_st]):
    js(u'  tl.to("#win", %s, rotationX: 4, rotationY: %d, rotationZ: 0, duration: .55, ease: "power3.inOut"}, %.3f);'
       % (view(24 + i * 190 + 90, 182, 2.6), 6 - 4 * i, t - 0.3))
    js(u'  tl.to("#ac%d", {borderColor: "#7A1424", boxShadow: "0 0 0 3px rgba(122,20,36,.16)", duration: .25}, %.3f);' % (i, t))
    js(u'  tl.to("#ac%d s", {backgroundColor: "#7A1424", duration: .25}, %.3f);' % (i, t))
    g.sfx("click-soft", t)
for i, t in enumerate([t_oh, t_per]):
    js(u'  tl.to("#win", %s, rotationX: -3, rotationY: %d, rotationZ: 0, duration: .6, ease: "power3.inOut"}, %.3f);'
       % (view(24 + i * 380 + 186, 418, 2.2), -6 + 12 * i, t - 0.35))
    js(u'  tl.to("#rc%d", {borderColor: "#7A1424", duration: .25}, %.3f);' % (i, t))
js(u'  tl.to("#win", %s, rotationX: 6, rotationY: -8, rotationZ: 1, duration: .8, ease: "power3.inOut"}, %.3f);'
   % (view(400, 330, 1.28), t_ok - 0.45))
js(u'  tl.to(".sb .a", {width: "58%%", duration: .5, ease: "power2.out"}, %.3f);' % t_ok)
js(u'  tl.to(".sb .b", {width: "42%%", duration: .5, ease: "power2.out"}, %.3f);' % t_ok)
js(u'  tl.to(".lg .nf", {backgroundColor: "#FFE3E6", color: "#7A1424", duration: .25}, %.3f);' % t_np)
js(u'  full(%.3f, %.3f);' % (f0, f1))
g.sfx("whoosh-short", f0); g.sfx("whoosh-short", t_oh - 0.35); g.sfx("click", t_ok); g.sfx("whoosh-short", f1)

# 5 · SHUFFLE 2 — reels, stories, comments, DMs -----------------------------------
t_meme2 = E(u"директ.", 29.26) + 0.05
L2 = [(u"Час перегляду рілсів", S(u"рілсів", 25.86) - 0.3),
      (u"% пропусків", S(u"і відсоток", 26.34)),
      (u"Сторіз", S(u"сторіз,", 27.67)),
      (u"Коментарі", S(u"коментарі,", 28.78)),
      (u"Директ", S(u"директ.", 29.26))]
for i, (txt, _) in enumerate(L2):
    F.append(u'        <div id="sb%d" class="shuf hid"><span class="chip"><i></i>%s</span></div>' % (i, txt))
js(u'  shuffle(%s, [%s], %.3f);' % (str(["#sb%d" % i for i in range(len(L2))]),
                                     ", ".join("%.3f" % t for _, t in L2), t_meme2 + 0.05))
for _, t in L2:
    g.sfx("pop", t)

# meme 30 «НІХУЯ СОБІ» — the whole list, from one hookup
g.meme(F, J, "30", t_meme2, dur=0.9)

# 6 · BEHIND — «Windsor» («це все вміє Windsor») ----------------------------------
t_w, e_w = S(u"вміє Windsor", 30.72), E(u"вміє Windsor", 30.72)
k0 = S(u"А", 32.73) - 0.1
B.append(u'        <div id="bw2" class="big hid" data-layout-allow-occlusion style="top:390px; font-size:220px">Windsor</div>')
g.matte("b2", round(t_meme2 + 0.8, 3), round(k0 - t_meme2 - 0.6, 3))
js(u'  rise("#bw2", %.3f); sink("#bw2", %.3f);' % (t_meme2 + 0.85, k0 - 0.35))
g.sfx("whoosh-short", t_meme2 + 0.85)
BLACKOUT.append((t_w - 0.03, e_w))

# 7 · HALF 1 — Buffer: 3 accounts, free, at once -----------------------------------
k1 = E(u"одночасно.", 38.13) + 0.15
HALF.append((k0, k1))
t_try, t_bez, t_odn = S(u"три", 35.16), S(u"безкоштовно,", 35.84), S(u"одночасно.", 38.13)
js(u'''
  sketch("h1", "skP"); box("h1", 390, 300, 300, 120, {seed: 3, fill: true});
  label("h1", 540, 380, "Buffer", {size: 60});
  draw("h1", %.3f);
  sketch("h2", "skP");
  arrow("h2", 440, 430, 220, 550, {seed: 5, bend: -.15}); arrow("h2", 540, 430, 540, 550, {seed: 7});
  arrow("h2", 640, 430, 860, 550, {seed: 9, bend: .15});
  box("h2", 130, 560, 180, 110, {seed: 11}); label("h2", 220, 632, "1", {size: 60});
  box("h2", 450, 560, 180, 110, {seed: 13}); label("h2", 540, 632, "2", {size: 60});
  box("h2", 770, 560, 180, 110, {seed: 15}); label("h2", 860, 632, "3", {size: 60});
  draw("h2", %.3f, .2);
  sketch("h3", "skP"); label("h3", 840, 350, "$0", {size: 72, color: "#7A1424"});
  ell("h3", 840, 345, 190, 120, {seed: 17, stroke: "#7A1424", strokeWidth: 6, fill: false});
  draw("h3", %.3f, .4);
  sketch("h4", "skP"); under("h4", 120, 700, 960, {seed: 19, stroke: "#7A1424", strokeWidth: 7});
  draw("h4", %.3f, .5);
  erase("h1", %.3f); erase("h2", %.3f); erase("h3", %.3f); erase("h4", %.3f);
''' % (k0 + 0.6, t_try - 0.45, t_bez, t_odn - 0.1, k1, k1, k1, k1))
g.sfx("whoosh-short", k0); g.sfx("click-soft", t_try); g.sfx("kaching", t_bez)

# 8 · ABOVE — glass: both connected ---------------------------------------------
t_dva, t_pidk = S(u"два", 40.44), S(u"підключені:", 40.82)
h2a = S(u"Buffer", 41.67) - 0.15
F.append(u'''
        <div id="two" class="glass two hid">
          <div class="r"><b>Buffer</b><span id="sw0" class="sw"><u></u></span></div>
          <div class="r"><b>Windsor.ai</b><span id="sw1" class="sw"><u></u></span></div>
        </div>''')
js(u'''
  rise("#two", %.3f);
  tl.to("#sw0", {backgroundColor: "#7A1424", duration: .2}, %.3f); tl.to("#sw0 u", {x: 38, duration: .3, ease: "back.out(2)"}, %.3f);
  tl.to("#sw1", {backgroundColor: "#7A1424", duration: .2}, %.3f); tl.to("#sw1 u", {x: 38, duration: .3, ease: "back.out(2)"}, %.3f);
  sink("#two", %.3f);
''' % (S(u"особисто", 39.54) - 0.2, t_dva, t_dva, t_pidk, t_pidk, h2a - 0.35))
g.sfx("pop", S(u"особисто", 39.54) - 0.2); g.sfx("click", t_dva); g.sfx("click", t_pidk)

# 9 · HALF 2 — her setup: Buffer -> IG + TikTok, Windsor -> IG only --------------
h2b = E(u"аудиторію.", 49.52) + 0.1
HALF.append((h2a, h2b))
t_ig, t_tt, t_par = S(u"в Instagram", 43.04), S(u"і TikTok", 43.53), S(u"паралельно,", 43.90)
t_win, t_lyshe, t_akt = S(u"Windsor", 45.00), S(u"лише", 45.68), S(u"найактивнішу", 48.98)
js(u'''
  sketch("p1", "skP"); box("p1", 90, 300, 300, 120, {seed: 21, fill: true}); label("p1", 240, 380, "Buffer", {size: 56});
  draw("p1", %.3f);
  sketch("p2", "skP"); arrow("p2", 390, 340, 640, 330, {seed: 23, bend: -.08}); box("p2", 660, 280, 330, 110, {seed: 25});
  label("p2", 825, 355, "Instagram", {size: 52});
  draw("p2", %.3f, .4);
  sketch("p3", "skP"); arrow("p3", 390, 390, 640, 470, {seed: 27, bend: .1}); box("p3", 660, 430, 330, 110, {seed: 29});
  label("p3", 825, 505, "TikTok", {size: 52});
  draw("p3", %.3f, .4);
  sketch("p4", "skP"); box("p4", 90, 600, 300, 120, {seed: 31, fill: true}); label("p4", 240, 680, "Windsor", {size: 56});
  arrow("p4", 390, 640, 660, 380, {seed: 33, bend: .12});
  draw("p4", %.3f, .3);
  sketch("p5", "skP"); ell("p5", 825, 335, 400, 170, {seed: 35, stroke: "#7A1424", strokeWidth: 6, fill: false});
  draw("p5", %.3f, .6);
  erase("p1", %.3f); erase("p2", %.3f); erase("p3", %.3f); erase("p4", %.3f); erase("p5", %.3f);
''' % (h2a + 0.6, t_ig - 0.35, t_tt - 0.3, t_win - 0.5, t_akt - 0.1, h2b, h2b, h2b, h2b, h2b))
g.sfx("whoosh-short", h2a); g.sfx("click-soft", t_ig); g.sfx("click-soft", t_tt); g.sfx("click-soft", t_win)

# 10 · CTA — «Підпишись» pill in the subtitle band --------------------------------
t_cta = g.cta_start
F.append(u'''        <div id="ctp" class="pill hid" style="left:0; right:0; margin:auto; width:max-content; top:1404px;
             font-size:46px; padding:28px 56px">Підпишись</div>''')
js(u'  pop("#ctp", %.3f);' % (S(u"то підпишись.", 51.02) - 0.15))
g.sfx("pop", S(u"то підпишись.", 51.02) - 0.15)
BLACKOUT.append((S(u"то підпишись.", 51.02) - 0.2, DUR))

# ---------------------------------------------------------------- half screens + their mattes
for i, (a, b) in enumerate(HALF):
    g.matte("half%d" % (i + 1), round(a - 0.1, 3), round(b - a + 1.2, 3))
    js("  half(%.3f, %.3f);" % (a, b))
    PLACE.append((a + 0.4, b + 0.2, "bottom", 838))


def main():
    chunks = g.chunks(CAPS, place=PLACE)
    doc = g.document(title=u"Reel 81 — Claude + Windsor", plate="assets/base.mp4",
                     behind="\n".join(B), panel="\n".join(P), front="\n".join(F), cover="\n".join(C),
                     js="\n".join(J), chunks=chunks, blackout=BLACKOUT, extra_css=EXTRA)
    g.write(HERE, doc)
    print("index.html  %d caption chunks, %d sfx cues, %d mattes" % (len(chunks), len(g.cues), len(g.mattes)))


main()
