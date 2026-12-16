# -*- coding: utf-8 -*-
"""Reel 76 — «Чому Claude Finance не запрацює в Україні?». Raw 20261215_132249.
STYLE.md §00 + her review of reel 61 (natural editing, few graphics); reel-61's
skeleton and idioms.

Chain: behind «Claude Finance» (the hook, the cover frame) -> meme 34 on «не
запрацює» -> glass beta badge «лише США» -> FULL the bank-connection window as a
platform-ad sequence: Plaid lands on «Plaid», the secure line lights on
«секюрним», the bank list ticks США / Канада / Європа / Великобританія on her
words, «Україна» typed into the search -> «Нічого не знайдено» on «нема» ->
meme 35 on «власні трекери» -> HALF the recipe as a scheme: база даних (Neon /
Supabase), хостинг (Vercel), API монобанку (api.monobank.ua) -> behind
«Claude Finance» again («власний Claude Finance») -> CTA pill «Підпишись».

No real screenshot of this UI exists in app-screenshots/, so the window is a
clean plausible product UI with only the labels she says.

usage: python3 build.py   (then: sfx mix, mattes, check, render — see BUILD-BRIEF)
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "tools"))
from gstyle import G, Words, load_caps  # noqa: E402

NN = "76"
DUR = 46.583           # (1398 plate frames - 0.5) / 30
g = G(dur=DUR, reel=NN)
g.PANEL_TOP = 730      # panel captions: bottom 848; her pushed hair at ≈ 890 (her head sits high here)

FIX = {
    u"фінанси": u"Claude", u"в Claude,": u"Finance,",
    (u"на", 9.0): u"не",
    u"Плей!": u"Plaid,", u"плейд": u"Plaid",
    u"Канаді": u"Канаді,", u"та": None,
    u"NION": u"Neon", u"в РСУ.": u"Vercel,",
    u"цим.": u"цим", u"посиланням:": u"посиланням.",
    u"я хочу": u"як хочеш", u"те.": u"ти.", u"круше.": u"корисно.",
    (u"і", 44.9): u"І",
}
CAPS = load_caps(NN, FIX)
W = Words(CAPS)
S, E = W.s, W.e

B, P, F, C, J = [], [], [], [], []
BLACKOUT, PLACE, HALF = [], [], []


def js(s):
    J.append(s)


t_cta = S(u"І", 44.93)
g.cta_start = t_cta

P.append(u'<svg class="sk" id="skP" data-layout-allow-occlusion width="1080" height="1240" viewBox="0 0 1080 1240"></svg>')

EXTRA = u'''
    .badge { left: 0; right: 0; margin: auto; width: max-content; top: 330px; padding: 20px 34px;
             display: flex; align-items: center; gap: 18px; font-size: 40px; font-weight: 500; color: #241919;
             border-radius: 999px; }
    .badge b { background: #7A1424; color: #fff; font-size: 28px; letter-spacing: .06em; border-radius: 12px;
               padding: 6px 14px; font-weight: 700; }

    /* the bank-connection window of the full screen */
    #cover { background: radial-gradient(120% 80% at 50% 35%, #FFFFFF 0%, #F6EFEF 70%, #F1E7E7 100%); }
    #stage { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; perspective: 2200px; }
    #win { position: absolute; left: 0; top: 0; width: 600px; height: 700px; background: #fff;
           border-radius: 34px; font-family: "Google Sans", sans-serif; color: #1f1f1f; overflow: hidden;
           box-shadow: 0 2px 6px rgba(36,25,25,.10), 0 30px 80px rgba(36,25,25,.22);
           transform-origin: 300px 350px; will-change: transform; }
    #win > div { position: absolute; }
    .wm { left: 30px; top: 26px; font-size: 34px; font-weight: 700; letter-spacing: -.01em; color: #111; }
    .wx { left: 548px; top: 22px; font-size: 34px; color: #8a7f7f; }
    .wh { left: 0; top: 88px; width: 600px; height: 1px; background: #EEE6E6; }
    .wt { left: 30px; top: 116px; font-size: 34px; font-weight: 700; }
    #lk { left: 24px; top: 176px; padding: 8px 14px 8px 12px; border-radius: 14px; display: flex; align-items: center;
          gap: 12px; font-size: 22px; color: #574142; }
    .lock { width: 22px; height: 18px; border-radius: 4px; background: #8a7f7f; position: relative; margin-top: 8px; }
    .lock::before { content: ""; position: absolute; left: 4px; top: -11px; width: 10px; height: 12px;
                    border: 3px solid #8a7f7f; border-bottom: 0; border-radius: 8px 8px 0 0; }
    #sr { left: 28px; top: 236px; width: 544px; height: 66px; border-radius: 18px; border: 2px solid #E2D6D6;
          display: flex; align-items: center; gap: 14px; padding: 0 20px; font-size: 25px; color: #9a8d8d; }
    .mg { width: 20px; height: 20px; border: 3px solid #9a8d8d; border-radius: 50%; position: relative; flex: none; }
    .mg::after { content: ""; position: absolute; left: 15px; top: 16px; width: 9px; height: 3px; background: #9a8d8d;
                 transform: rotate(45deg); }
    #qt { color: #1f1f1f; }
    #cur { display: inline-block; width: 2px; height: 30px; background: #7A1424; margin-left: 2px; vertical-align: middle; }
    .rw { left: 28px; width: 544px; height: 74px; border-bottom: 1px solid #F0E8E8; display: flex; align-items: center;
          gap: 18px; padding: 0 8px; font-size: 27px; font-weight: 500; }
    .rw .bk { width: 44px; height: 44px; border-radius: 12px; background: #FFF0F0; flex: none; }
    .rw .nm { flex: 1; }
    .rw .ck { width: 36px; height: 36px; border-radius: 50%; border: 3px solid #DEBFBF; position: relative; }
    .rw .ck u { position: absolute; left: 10px; top: 4px; width: 8px; height: 16px;
                border: solid #fff; border-width: 0 4px 4px 0; transform: rotate(45deg); }
    #emp { left: 0; top: 400px; width: 600px; text-align: center; font-size: 28px; color: #574142; }
    #emp .ei { width: 64px; height: 64px; border-radius: 50%; background: #FFF0F0; margin: 0 auto 18px;
               color: #7A1424; font-size: 40px; font-weight: 700; line-height: 64px; }
'''

# 1 · BEHIND — «Claude Finance», the hook and the cover frame -----------------------
e_fin = E(u"Finance,", 2.20)
B.append(u'        <div id="bw1" class="big hid" data-layout-allow-occlusion style="top:292px; font-size:180px">Claude<br>Finance</div>')
g.matte("b1", 0.0, round(e_fin + 0.8, 3))
js(u'  rise("#bw1", 0.05); sink("#bw1", %.3f);' % (e_fin + 0.35))
g.sfx("whoosh-short", 0.1)
BLACKOUT.append((S(u"Claude", 1.59) - 0.03, e_fin))

# 2 · MEME — «просто не запрацює» -------------------------------------------------
t_m1 = E(u"запрацює.", 7.66) + 0.1
g.meme(F, J, "34", t_m1, dur=1.1)

# 3 · ABOVE — glass beta badge: only the US ----------------------------------------
t_beta, t_a = S(u"бета", 9.65), S(u"а", 10.77)
F.append(u'        <div id="bt" class="glass badge hid"><b>BETA</b>лише США</div>')
js(u'  pop("#bt", %.3f); out("#bt", %.3f);' % (t_beta - 0.05, t_a + 0.35))
g.sfx("pop", t_beta)

# 4 · FULL — the bank connection, a platform-ad sequence ---------------------------
f0 = S(u"підключаються", 12.10) - 0.1
t_plaid = S(u"Plaid,", 14.02)
t_shcho, t_sek = S(u"щоб", 14.70), S(u"секюрним.", 16.49)
t_A, t_spys = S(u"А", 17.17), S(u"списком", 18.94)
t_us, t_ca, t_eu, t_uk = S(u"в США,", 19.74), S(u"Канаді,", 20.40), S(u"Європі,", 20.78), S(u"Великобританії", 21.50)
t_ua, t_nema = S(u"України", 22.58), S(u"нема.", 23.54)
f1 = E(u"нема.", 23.54) + 0.3
ROWS = [(u"США", "r1", t_us), (u"Канада", "r2", t_ca), (u"Європа", "r3", t_eu), (u"Великобританія", "r4", t_uk)]
rows = u"\n".join(
    u'            <div class="rw" id="%s" style="top:%dpx"><i class="bk"></i><span class="nm">%s</span><i class="ck"><u class="hid"></u></i></div>'
    % (rid, 322 + 76 * i, nm) for i, (nm, rid, _) in enumerate(ROWS))
C.append(u"""
        <div id="stage">
          <div id="win">
            <div class="wm hid" id="pl">Plaid</div>
            <div class="wx">×</div>
            <div class="wh"></div>
            <div class="wt">Підключи свій банк</div>
            <div id="lk"><i class="lock"></i>Захищене підключення</div>
            <div id="sr"><i class="mg"></i><span id="ph">Пошук країни</span><span id="qt"></span><i id="cur" class="hid"></i></div>
%s
            <div id="emp" class="hid"><div class="ei">!</div>Нічого не знайдено</div>
          </div>
        </div>""" % rows)


def at(sc, px=300, py=350, cx=540, cy=800):
    """the window scales about its centre (300, 350): window point p lands at (cx, cy)"""
    return "x: %s, y: %s, scale: %s" % (round(cx - 300 - sc * (px - 300), 1), round(cy - 350 - sc * (py - 350), 1), sc)


WIDE = at(1.3)
TYPE = u"Україна"
type_js = u"\n".join(u'  tl.set("#qt", {textContent: "%s"}, %.3f);' % (TYPE[:k + 1], t_ua - 0.05 + 0.08 * k) for k in range(len(TYPE)))
js(u"""
  gsap.set("#win", {%(wide)s, rotationX: 24, rotationY: -20, rotationZ: 5});
  gsap.set("#win", {y: "+=220", scale: 1.3 * .86});
  tl.to("#win", {%(wide)s, rotationX: 9, rotationY: -12, rotationZ: 2, duration: 1.3, ease: "power3.out"}, %(f0).3f + .15);
  pop("#pl", %(plaid).3f - .05);
  tl.to("#win", {%(lock)s, rotationX: 4, rotationY: -5, rotationZ: 0, duration: 1.2, ease: "power3.inOut"}, %(shcho).3f - .3);
  tl.to("#lk", {backgroundColor: "#FFF0F0", color: "#7A1424", duration: .3}, %(sek).3f);
  tl.to("#lk .lock", {backgroundColor: "#7A1424", duration: .3}, %(sek).3f);
  tl.to("#win", {%(list)s, rotationX: 3, rotationY: 7, rotationZ: -1, duration: 1.3, ease: "power3.inOut"}, %(A).3f);
%(ticks)s
  tl.to("#win", {%(srch)s, rotationX: -2, rotationY: -6, rotationZ: 0, duration: 1.0, ease: "power3.inOut"}, %(ua).3f - .6);
  tl.set("#ph", {display: "none"}, %(ua).3f - .05); tl.set("#cur", {autoAlpha: 1}, %(ua).3f - .05);
  tl.to("#sr", {borderColor: "#7A1424", duration: .2}, %(ua).3f - .1);
%(type)s
  tl.to(".rw", {autoAlpha: 0, y: -10, duration: .25, stagger: .04}, %(ua).3f + .45);
  fadein("#emp", %(nema).3f - .05, .3); tl.fromTo("#emp", {y: 20}, X({y: 0, duration: .4, ease: RISE}), %(nema).3f - .05);
  tl.to("#win", {%(empz)s, rotationX: 6, rotationY: 10, rotationZ: -1, duration: .9, ease: "power3.inOut"}, %(nema).3f - .2);
  full(%(f0).3f, %(f1).3f);
""" % {"wide": WIDE, "lock": at(1.75, 260, 230, cy=680), "list": at(1.55, 300, 440, cy=950), "srch": at(1.7, 300, 330, cy=840),
       "empz": at(1.6, 300, 360, cy=860),
       "f0": f0, "f1": f1, "plaid": t_plaid, "shcho": t_shcho, "sek": t_sek, "A": t_A, "ua": t_ua, "nema": t_nema,
       "type": type_js,
       "ticks": u"\n".join(u'  tl.to("#%s .ck", {backgroundColor: "#7A1424", borderColor: "#7A1424", duration: .15}, %.3f); tl.set("#%s .ck u", {autoAlpha: 1}, %.3f); tl.fromTo("#%s .ck", {scale: .6}, X({scale: 1, duration: .35, ease: POP}), %.3f);'
                           % (rid, t, rid, t, rid, t) for _, rid, t in ROWS)})
g.sfx("whoosh-short", f0); g.sfx("pop", t_plaid); g.sfx("whoosh-short", t_shcho - 0.3); g.sfx("click", t_sek)
g.sfx("whoosh-short", t_A)
for _, _, t in ROWS:
    g.sfx("click-soft", t)
g.sfx("typing", t_ua - 0.05); g.sfx("click", t_nema); g.sfx("whoosh-short", f1)

# 5 · MEME — «можна спокійно продовжувати розробляти свої власні трекери» -----------
t_m2 = E(u"трекери.", 27.45) + 0.1
g.meme(F, J, "35", t_m2, dur=1.2)

# 6 · HALF — the recipe as a scheme ----------------------------------------------
k0 = S(u"тобі", 31.47) - 0.15
t_baza, t_neon = S(u"база", 32.44), S(u"Neon", 33.70)
t_host, t_verc = S(u"хостинг,", 34.80), S(u"Vercel,", 36.05)
t_api, t_pos = S(u"апі", 36.87), S(u"посиланням.", 39.95)
k1 = E(u"посиланням.", 39.95) + 0.05
HALF.append((k0, k1))
js(u'''
  sketch("s1", "skP"); box("s1", 90, 330, 270, 140, {seed: 3, fill: true});
  label("s1", 225, 415, "база даних", {size: 46});
  draw("s1", %(baza).3f - .3);
  sketch("s2", "skP"); label("s2", 225, 545, "Neon / Supabase", {size: 40, color: "#7A1424"});
  draw("s2", %(neon).3f - .1);
  sketch("s3", "skP"); box("s3", 405, 330, 270, 140, {seed: 7});
  label("s3", 540, 415, "хостинг", {size: 50});
  draw("s3", %(host).3f - .3);
  sketch("s4", "skP"); label("s4", 540, 545, "Vercel", {size: 44, color: "#7A1424"});
  draw("s4", %(verc).3f - .1);
  sketch("s5", "skP"); box("s5", 720, 330, 270, 140, {seed: 11, fill: true});
  label("s5", 855, 413, "API монобанку", {size: 34});
  draw("s5", %(api).3f - .3);
  sketch("s6", "skP"); label("s6", 855, 545, "api.monobank.ua", {size: 36, color: "#7A1424"});
  under("s6", 730, 568, 980, {seed: 13, stroke: "#7A1424"});
  draw("s6", %(pos).3f - .1);
  erase("s1", %(k1).3f); erase("s2", %(k1).3f); erase("s3", %(k1).3f); erase("s4", %(k1).3f); erase("s5", %(k1).3f); erase("s6", %(k1).3f);
''' % {"baza": t_baza, "neon": t_neon, "host": t_host, "verc": t_verc, "api": t_api, "pos": t_pos, "k1": k1})
g.sfx("whoosh-short", k0); g.sfx("click-soft", t_baza); g.sfx("click-soft", t_host)
g.sfx("click-soft", t_api); g.sfx("click-soft", t_pos)

# 7 · BEHIND — «Claude Finance» again: your own ---------------------------------------
t_cl2, e_fin2 = S(u"Claude", 42.03), E(u"Finance,", 42.34)
B.append(u'        <div id="bw2" class="big hid" data-layout-allow-occlusion style="top:292px; font-size:180px">Claude<br>Finance</div>')
g.matte("b2", round(t_cl2 - 0.6, 3), round(e_fin2 - t_cl2 + 1.5, 3))
js(u'  rise("#bw2", %.3f); sink("#bw2", %.3f);' % (t_cl2 - 0.3, e_fin2 + 0.5))
g.sfx("whoosh-short", t_cl2 - 0.3)
BLACKOUT.append((t_cl2 - 0.03, e_fin2))

# 8 · CTA — the pill in the subtitle band --------------------------------------------
t_pid = S(u"Підпишись,", 45.18)
F.append(u'''        <div id="ctp" class="pill hid" style="left:0; right:0; margin:auto; width:max-content; top:1404px;
             font-size:46px; padding:28px 56px">Підпишись, якщо було корисно</div>''')
js(u'  pop("#ctp", %.3f);' % (t_pid - 0.1))
g.sfx("pop", t_pid)
BLACKOUT.append((t_pid - 0.05, DUR))

# ---------------------------------------------------------------- half screens + their mattes
for i, (a, b) in enumerate(HALF):
    g.matte("half%d" % (i + 1), round(a - 0.1, 3), round(b - a + 1.2, 3))
    js("  half(%.3f, %.3f);" % (a, b))
    PLACE.append((a + 0.4, b + 0.2, "bottom", 848))


def main():
    chunks = g.chunks(CAPS, place=PLACE)
    doc = g.document(title=u"Reel 76 — Claude Finance в Україні", plate="assets/base.mp4",
                     behind="\n".join(B), panel="\n".join(P), front="\n".join(F), cover="\n".join(C),
                     js="\n".join(J), chunks=chunks, blackout=BLACKOUT, extra_css=EXTRA)
    g.write(HERE, doc)
    print("index.html  %d caption chunks, %d sfx cues, %d mattes" % (len(chunks), len(g.cues), len(g.mattes)))
    if "-v" in sys.argv:
        print(" ".join(u"%s/%.2f" % (c["w"], c["s"]) for c in CAPS))


main()
