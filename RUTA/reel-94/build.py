# -*- coding: utf-8 -*-
"""Reel 94 — «Додаток LocalSend для передачі файлів». Posts Tue 15 Dec 2026.
Batch 2026-12-02 (raw 20261202_125530), level: normal (the locked look,
reel-61 density). STYLE.md §00 + her review of reel 61; cover geometry per
reel-85 (two lines, readable from frame 0).

Chain: behind «Скріни з телефона / на ноут?» from frame 0 (cover) -> glass
screenshot toasts stack on «постійно роблю скріншоти» -> meme «боже поможи» on
«як їх зручно передати на компʼютер?» -> the old route through one slot
(shuffle): Скріншот -> Telegram -> Зберегти на компʼютер -> тільки потім у
роботу -> meme «НІХУЯ СОБІ» on «мільярд!» -> behind «LocalSend» -> HALF, the
scheme: телефон and компʼютер, LocalSend on both, «= AirDrop», Android under
the phone, Windows under the laptop -> FULL: a clean LocalSend transfer as a
platform-ad sequence (phone: Відео / Фото / Файл picked on her words, the
nearby laptop tapped, camera pans to the laptop: the three files land) ->
«Безкоштовно» pill -> CTA: «для вайбкодингу» / «для роботи» shuffle, pill
«Обовʼязково підпишись».

usage: python3 build.py   (then: sh work/b1021/mattes.sh 94; python3 tools/sfx.py mix 94)
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "tools"))
from gstyle import G, Words, load_caps, mark  # noqa: E402

NN = "94"
DUR = 53.083           # (1593 plate frames - 0.5) / 30, floored
g = G(dur=DUR, reel=NN)
g.PANEL_TOP = 730      # panel captions, as reel 85

FIX = {
    u"з крейншотів": u"скріншотів", u"ОБСКО,": u"обовʼязково", u"так пішись!": u"підпишись!",
}
CAPS = load_caps(NN, FIX)
W = Words(CAPS)
S, E = W.s, W.e
g.cta_start = S(u"Тому", 47.47)

B, P, F, C, J = [], [], [], [], []
BLACKOUT, PLACE, HALF = [], [], []


def js(s):
    J.append(s)


P.append(u'<svg class="sk" id="skP" data-layout-allow-occlusion width="1080" height="1240" viewBox="0 0 1080 1240"></svg>')
EXTRA = u""

# 1 · BEHIND — the cover, on screen from frame 0 ------------------------------------------
# Her hair top at t=0 (the «in» framing) is ≈ y 520 in the render: two lines of 88 px from y 330 end at
# ≈ 500, so her hair takes only the bottom edge of «на ноут?»; 88 px keeps the long
# first line inside x 90-900.
t_dali = S(u"І", 3.89)
B.append(u'        <div id="bw1" class="big" data-layout-allow-occlusion style="top:330px; font-size:88px">Скріни з телефона<br>на ноут?</div>')
g.matte("b1", 0.0, round(t_dali + 0.2, 3))
js(u'  sink("#bw1", %.3f);' % (t_dali - 0.3))

# 2 · ABOVE — screenshot toasts stack up: «я постійно роблю скріншоти» --------------------
t_skr, t_pomich, t_probl = S(u"скріншоти,", 4.93), S(u"помічаю", 5.95), S(u"проблему.", 6.63)
F.append(u'''
        <div id="toasts" data-layout-allow-overlap>
          <div id="ts0" class="glass toast hid" data-layout-allow-overlap><span class="thumb"></span><b>Скріншот збережено</b></div>
          <div id="ts1" class="glass toast hid" data-layout-allow-overlap><span class="thumb"></span><b>Скріншот збережено</b></div>
          <div id="ts2" class="glass toast hid" data-layout-allow-overlap><span class="thumb"></span><b>Скріншот збережено</b></div>
        </div>''')
EXTRA += u"""
    .toast { left: 0; right: 0; margin: auto; width: 640px; height: 104px; top: 330px; border-radius: 30px;
             display: flex; align-items: center; gap: 22px; padding: 0 26px; font-size: 34px; color: #241919; }
    .toast b { font-weight: 500; }
    .thumb { width: 44px; height: 70px; border-radius: 9px; background: linear-gradient(#fff, #EADADA);
             box-shadow: inset 0 0 0 2px #DEBFBF; flex: none; }
"""
for i, t in enumerate([t_skr, t_pomich, t_probl]):
    # each new toast lands on top; the earlier ones step down behind it
    js(u'  tl.fromTo("#ts%d", {autoAlpha: 0, y: -40, scale: .9}, X({autoAlpha: 1, y: 0, scale: 1, duration: .45, ease: POP}), %.3f);' % (i, t))
    for j in range(i):
        js(u'  tl.to("#ts%d", {y: %d, scale: %.2f, duration: .35, ease: "power2.out"}, %.3f);' % (j, 26 * (i - j), 1 - 0.05 * (i - j), t))
        if j == i - 1:   # a stacked notification shows only the newest text
            js(u'  tl.to("#ts%d b, #ts%d .thumb", {autoAlpha: 0, duration: .2}, %.3f);' % (j, j, t))
    g.sfx("click-soft", t)
js(u'  sink("#toasts", %.3f);' % (E(u"проблему.", 6.63) + 0.15))

# 3 · MEME — «боже поможи» on «як їх зручно передати на компʼютер?» -----------------------
g.meme(F, J, "46", E(u"компʼютер?", 11.8) + 0.05, dur=1.05)

# 4 · ABOVE — the old route through one slot (shuffle) -----------------------------------
t_s1 = S(u"скріншоти,", 13.49)
t_s2 = S(u"телеграм,", 14.77)
t_s3 = S(u"зберігала", 15.96)
t_s4 = S(u"тільки", 17.25)
t_s_end = E(u"зробити.", 18.53) + 0.1
SH = [(u"a", u"<i></i>Скріншот", t_s1), (u"b", mark("telegram", 40) + u"Telegram", t_s2 - 0.05),
      (u"c", u"<i></i>Зберегти на компʼютер", t_s3), (u"d", u"<i></i>І тільки потім — у роботу", t_s4)]
for sid, html, _ in SH:
    F.append(u'        <div id="sh%s" class="shuf hid"><span class="chip">%s</span></div>' % (sid, html))
EXTRA += u"""
    .shuf { top: 350px; }
    .shuf .chip .mark { color: #241919; }
"""
js(u'  shuffle([%s], [%s], %.3f);' % (", ".join('"#sh%s"' % s for s, _, _ in SH),
                                    ", ".join("%.3f" % t for _, _, t in SH), t_s_end))
for _, _, t in SH:
    g.sfx("pop", t)

# 5 · MEME — «НІХУЯ СОБІ» on «просто мільярд!» -------------------------------------------
g.meme(F, J, "30", E(u"мільярд!", 22.46) + 0.05, dur=1.1)

# 6 · BEHIND — «LocalSend» ---------------------------------------------------------------
t_ls, e_ls = S(u"LocalSend.", 29.72), E(u"LocalSend.", 29.72)
B.append(u'        <div id="bw2" class="big hid" data-layout-allow-occlusion style="top:400px; font-size:170px">LocalSend</div>')
g.matte("b2", round(t_ls - 0.5, 3), round(e_ls - t_ls + 0.9, 3))
js(u'  rise("#bw2", %.3f); sink("#bw2", %.3f);' % (t_ls - 0.3, e_ls))
g.sfx("whoosh-short", t_ls - 0.3)
BLACKOUT.append((t_ls - 0.03, e_ls))

# 7 · HALF — the scheme: телефон and компʼютер, LocalSend on both, = AirDrop ------------
h1a = S(u"встановила", 31.03) - 0.05
h1b = E(u"Windows.", 36.33) + 0.1
HALF.append((h1a, h1b))
t_tel, t_komp = S(u"телефон,", 32.29), S(u"компʼютер.", 32.89)
t_air, t_andr, t_win = S(u"AirDrop,", 34.63), S(u"Android", 35.83), S(u"Windows.", 36.33)
# phone: a tall rough box left; laptop: a screen + base right; LocalSend label in each
js(u'''
  sketch("p1", "skP"); box("p1", 160, 330, 190, 310, {seed: 3, fill: true});
  label("p1", 255, 500, "LocalSend", {size: 38});
  draw("p1", %.3f);
  sketch("l1", "skP"); box("l1", 600, 350, 340, 210, {seed: 7, fill: true});
  ln("l1", 560, 590, 980, 590, {seed: 9, strokeWidth: 6});
  label("l1", 770, 470, "LocalSend", {size: 40});
  draw("l1", %.3f);
  sketch("a1", "skP"); arrow("a1", 380, 430, 570, 430, {seed: 11, bend: -.12});
  arrow("a1", 570, 530, 380, 530, {seed: 13, bend: -.12});
  draw("a1", %.3f, .3);
  sketch("q1", "skP"); label("q1", 475, 300, "= AirDrop", {size: 60, color: "#7A1424"});
  draw("q1", %.3f);
  sketch("w1", "skP"); label("w1", 255, 705, "Android", {size: 50});
  draw("w1", %.3f);
  sketch("w2", "skP"); label("w2", 770, 650, "Windows", {size: 50});
  draw("w2", %.3f);
  erase("p1", %.3f); erase("l1", %.3f); erase("a1", %.3f); erase("q1", %.3f); erase("w1", %.3f); erase("w2", %.3f);
''' % (t_tel - 0.3, t_komp - 0.2, t_komp + 0.4, t_air - 0.2, t_andr - 0.2, t_win - 0.2,
       h1b, h1b, h1b, h1b, h1b, h1b))
g.sfx("whoosh-short", h1a); g.sfx("click-soft", t_tel); g.sfx("click-soft", t_komp)
g.sfx("click", t_air); g.sfx("click-soft", t_andr); g.sfx("click-soft", t_win)

# 8 · FULL — a clean LocalSend transfer, phone -> laptop, as a platform-ad sequence ------
# No screenshot of hers: a plausible LocalSend-like UI with only what the beat needs
# (Send tab, the three kinds she names, a nearby Windows device; on the laptop the files
# arriving). No numbers. Coordinates are the scene's own pixels (1400 x 820).
f0 = S(u"І", 36.97) - 0.1      # bridges the half's exit, so the plaque stays down
f1 = E(u"Напряму!", 43.07) + 0.1
t_vid, t_foto, t_fail = S(u"відео,", 38.80), S(u"фотки,", 39.44), S(u"файли,", 40.42)
t_bez, t_bez2, t_prosto, t_napr = S(u"без", 40.90), S(u"зберігань,", 41.88), S(u"просто", 42.58), S(u"Напряму!", 43.07)
C.append(u"""
        <div id="stage">
          <div id="win">
            <div id="ph">
              <div class="ph-top">LocalSend</div>
              <div class="ph-h">Вибір</div>
              <div class="ph-grid">
                <div class="ph-k" id="kv"><span class="ic">▶</span>Відео</div>
                <div class="ph-k" id="kf"><span class="ic">▣</span>Фото</div>
                <div class="ph-k" id="kd"><span class="ic">▤</span>Файл</div>
              </div>
              <div class="ph-h">Пристрої поруч</div>
              <div class="ph-dev" id="dev"><span class="dv-ic">▭</span><div><b>Ноутбук</b><span>Windows</span></div></div>
              <div class="ph-nav"><span>Отримати</span><span class="on">Надіслати</span><span>Налаштування</span></div>
            </div>
            <div id="lp">
              <div class="lp-bar"><i></i><i></i><i></i><span>LocalSend</span></div>
              <div class="lp-h">Отримано з телефона</div>
              <div class="lp-row" id="r0"><span class="ic">▶</span><b>video.mp4</b><em><u></u></em><s>✓</s></div>
              <div class="lp-row" id="r1"><span class="ic">▣</span><b>photo.jpg</b><em><u></u></em><s>✓</s></div>
              <div class="lp-row" id="r2"><span class="ic">▤</span><b>file.pdf</b><em><u></u></em><s>✓</s></div>
            </div>
            <div id="fly"><span class="ic">▣</span></div>
          </div>
        </div>""")
EXTRA += u"""
    #cover { background: radial-gradient(120% 80% at 50% 35%, #FFFFFF 0%, #F6EFEF 70%, #F1E7E7 100%); }
    #stage { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; perspective: 2200px; }
    #win { position: absolute; left: 0; top: 0; width: 1400px; height: 820px;
           font-family: "Google Sans", sans-serif; color: #1B1B1F; transform-origin: 0 0; will-change: transform; }
    #ph { position: absolute; left: 40px; top: 20px; width: 380px; height: 780px; border-radius: 48px;
          background: #F7FAF9; border: 10px solid #1B1B1F; padding: 26px 22px; overflow: hidden;
          box-shadow: 0 30px 80px rgba(36,25,25,.22); }
    .ph-top { font-size: 26px; font-weight: 700; margin: 6px 0 22px 4px; }
    .ph-h { font-size: 17px; font-weight: 700; color: #3F4946; margin: 10px 4px 12px; }
    .ph-grid { display: flex; gap: 10px; margin-bottom: 18px; }
    .ph-k { flex: 1; height: 92px; border-radius: 18px; background: #E3EEEB; display: flex; flex-direction: column;
            align-items: center; justify-content: center; gap: 6px; font-size: 17px; font-weight: 500; color: #1B1B1F; }
    .ph-k .ic, .lp-row .ic, #fly .ic { font-size: 24px; color: #00796B; }
    .ph-dev { display: flex; align-items: center; gap: 16px; height: 96px; border-radius: 20px; background: #fff;
              padding: 0 18px; box-shadow: 0 1px 3px rgba(0,0,0,.10); }
    .ph-dev b { display: block; font-size: 20px; font-weight: 500; } .ph-dev span { font-size: 15px; color: #3F4946; }
    .dv-ic { width: 52px; height: 52px; border-radius: 50%; background: #E3EEEB; display: flex; align-items: center;
             justify-content: center; font-size: 26px; color: #00796B; flex: none; }
    .ph-nav { position: absolute; left: 0; right: 0; bottom: 0; height: 78px; background: #EEF3F1; display: flex;
              justify-content: space-around; align-items: center; font-size: 15px; color: #3F4946; }
    .ph-nav .on { background: #B2DFDB; color: #00201C; padding: 8px 16px; border-radius: 16px; font-weight: 500; }
    #lp { position: absolute; left: 500px; top: 140px; width: 860px; height: 540px; border-radius: 18px; background: #fff;
          overflow: hidden; box-shadow: 0 2px 6px rgba(36,25,25,.10), 0 30px 80px rgba(36,25,25,.22); }
    .lp-bar { height: 46px; background: #F1F3F2; display: flex; align-items: center; gap: 8px; padding: 0 16px;
              font-size: 15px; color: #3F4946; }
    .lp-bar i { width: 12px; height: 12px; border-radius: 50%; background: #D5D9D7; }
    .lp-bar span { margin-left: 10px; font-weight: 500; }
    .lp-h { font-size: 28px; font-weight: 700; margin: 30px 36px 20px; }
    .lp-row { position: relative; display: flex; align-items: center; gap: 18px; height: 88px; margin: 0 36px 14px;
              padding: 0 24px; border-radius: 16px; background: #F7FAF9; font-size: 22px; opacity: 0; }
    .lp-row b { font-weight: 500; width: 200px; }
    .lp-row em { flex: 1; height: 10px; border-radius: 5px; background: #E0E6E4; overflow: hidden; }
    .lp-row em u { display: block; height: 100%; width: 0; background: #00796B; border-radius: 5px; }
    .lp-row s { text-decoration: none; width: 36px; height: 36px; border-radius: 50%; background: #00796B; color: #fff;
                display: flex; align-items: center; justify-content: center; font-size: 20px; opacity: 0; }
    #fly { position: absolute; left: 200px; top: 420px; width: 70px; height: 70px; border-radius: 18px; background: #fff;
           display: flex; align-items: center; justify-content: center; box-shadow: 0 8px 24px rgba(0,0,0,.18); opacity: 0; }
"""


def cam(px, py, sc, cx=540, cy=760):
    # the scene turns and scales about its own centre (700, 410): a point p of it
    # lands at O + s*(p - O) + (x, y); this puts p at (cx, cy)
    return (round(cx - 700 - sc * (px - 700), 1), round(cy - 410 - sc * (py - 410), 1))


WIDE = (0.78,) + cam(700, 410, 0.78, cy=720)
PHONE = (1.3,) + cam(230, 330, 1.3, cy=640)     # the three kinds
DEV = (1.3,) + cam(230, 470, 1.3, cy=640)       # the nearby laptop
LAP = (1.15,) + cam(930, 410, 1.15)       # the laptop window
js(u"""
  gsap.set("#win", {transformOrigin: "700px 410px"});
  gsap.set("#win", {x: %(wx)s, y: %(wy)s + 220, scale: %(ws)s * .86, rotationX: 24, rotationY: -20, rotationZ: 5});
  tl.to("#win", {x: %(wx)s, y: %(wy)s, scale: %(ws)s, rotationX: 9, rotationY: -12, rotationZ: 2, duration: 1.0, ease: "power3.out"}, %(f0)s + .1);
  tl.to("#win", {x: %(px)s, y: %(py)s, scale: %(ps)s, rotationX: 3, rotationY: 7, rotationZ: 0, duration: .9, ease: "power3.inOut"}, %(vid)s - .75);
  tl.to("#kv", {backgroundColor: "#00796B", color: "#fff", duration: .2}, %(vid)s);
  tl.to("#kv .ic", {color: "#fff", duration: .2}, %(vid)s);
  tl.to("#kf", {backgroundColor: "#00796B", color: "#fff", duration: .2}, %(foto)s);
  tl.to("#kf .ic", {color: "#fff", duration: .2}, %(foto)s);
  tl.to("#kd", {backgroundColor: "#00796B", color: "#fff", duration: .2}, %(fail)s);
  tl.to("#kd .ic", {color: "#fff", duration: .2}, %(fail)s);
  tl.to("#win", {x: %(dx)s, y: %(dy)s, scale: %(ds)s, rotationX: -2, rotationY: -6, duration: .6, ease: "power3.inOut"}, %(fail)s + .2);
  tl.to("#dev", {scale: .96, backgroundColor: "#E3EEEB", duration: .12, yoyo: true, repeat: 1}, %(bez)s + .1);
  tl.to("#win", {x: %(wx)s, y: %(wy)s, scale: %(ws)s, rotationX: 6, rotationY: -8, rotationZ: 1, duration: .9, ease: "power3.inOut"}, %(bez)s + .3);
  tl.fromTo("#fly", {opacity: 0, x: 0, y: 0, scale: .8}, X({keyframes: [{opacity: 1, scale: 1, duration: .15},
            {x: 620, y: -140, duration: .75, ease: "power2.inOut"}, {opacity: 0, scale: .6, duration: .15}]}), %(bez)s + .45);
  tl.to("#r0", {opacity: 1, duration: .25}, %(bez)s + 1.0);
  tl.to("#r0 em u", {width: "100%%", duration: .6, ease: "power1.inOut"}, %(bez)s + 1.05);
  tl.to("#win", {x: %(lx)s, y: %(ly)s, scale: %(ls)s, rotationX: 3, rotationY: 6, rotationZ: 0, duration: .9, ease: "power3.inOut"}, %(bez2)s - .3);
  tl.to("#r0 s", {opacity: 1, duration: .2}, %(bez)s + 1.7);
  tl.to("#r1", {opacity: 1, duration: .25}, %(bez2)s);
  tl.to("#r1 em u", {width: "100%%", duration: .5, ease: "power1.inOut"}, %(bez2)s + .05);
  tl.to("#r1 s", {opacity: 1, duration: .2}, %(bez2)s + .6);
  tl.to("#r2", {opacity: 1, duration: .25}, %(prosto)s);
  tl.to("#r2 em u", {width: "100%%", duration: .4, ease: "power1.inOut"}, %(prosto)s + .05);
  tl.to("#r2 s", {opacity: 1, duration: .2}, %(napr)s);
  full(%(f0)s, %(f1)s);
""" % {"wx": WIDE[1], "wy": WIDE[2], "ws": WIDE[0], "px": PHONE[1], "py": PHONE[2], "ps": PHONE[0],
       "dx": DEV[1], "dy": DEV[2], "ds": DEV[0], "lx": LAP[1], "ly": LAP[2], "ls": LAP[0],
       "f0": "%.3f" % f0, "f1": "%.3f" % f1, "vid": "%.3f" % t_vid, "foto": "%.3f" % t_foto,
       "fail": "%.3f" % t_fail, "bez": "%.3f" % t_bez, "bez2": "%.3f" % t_bez2,
       "prosto": "%.3f" % t_prosto, "napr": "%.3f" % t_napr})
g.sfx("whoosh-short", f0); g.sfx("click-soft", t_vid); g.sfx("click-soft", t_foto); g.sfx("click-soft", t_fail)
g.sfx("click", t_bez + 0.1); g.sfx("whoosh-short", t_bez + 0.45); g.sfx("ping", t_napr); g.sfx("whoosh-short", f1)

# 9 · ABOVE — «Безкоштовно» pill on «звичайно, безкоштовно» --------------------------------
t_free, e_free = S(u"безкоштовно.", 46.74), E(u"безкоштовно.", 46.74)
F.append(u'''        <div id="free" class="pill light hid" style="left:0; right:0; margin:auto; width:max-content; top:360px;
             font-size:48px; padding:26px 52px">Безкоштовно</div>''')
js(u'  pop("#free", %.3f); out("#free", %.3f);' % (t_free - 0.1, e_free + 0.3))
g.sfx("kaching", t_free)
BLACKOUT.append((t_free - 0.03, e_free))

# 10 · CTA — who it is for, one slot; «Обовʼязково підпишись» pill --------------------------
t_vk, t_rob, t_obov = S(u"вайбкодингу", 49.70), S(u"роботи,", 51.06), S(u"обовʼязково", 52.18)
CH = [(u"v", u"<i></i>для вайбкодингу", t_vk - 0.05), (u"r", u"<i></i>для роботи", S(u"для", 50.84) - 0.05)]
for sid, html, _ in CH:
    F.append(u'        <div id="sc%s" class="shuf hid"><span class="chip">%s</span></div>' % (sid, html))
js(u'  shuffle([%s], [%s], %.3f);' % (", ".join('"#sc%s"' % s for s, _, _ in CH),
                                    ", ".join("%.3f" % t for _, _, t in CH), DUR - 0.05))
for _, _, t in CH:
    g.sfx("pop", t)
F.append(u'''        <div id="ctp" class="pill hid" style="left:0; right:0; margin:auto; width:max-content; top:1404px;
             font-size:46px; padding:28px 56px">Обовʼязково підпишись</div>''')
js(u'  pop("#ctp", %.3f);' % (t_obov - 0.1))
g.sfx("pop", t_obov - 0.1)
BLACKOUT.append((t_obov - 0.05, DUR))

# ---------------------------------------------------------------- half screens + their mattes
for i, (a, b) in enumerate(HALF):
    g.matte("half%d" % (i + 1), round(a - 0.1, 3), round(b - a + 1.2, 3))
    js("  half(%.3f, %.3f);" % (a, b))
    PLACE.append((a + 0.4, b + 0.2, "bottom", 850))


def main():
    chunks = g.chunks(CAPS, place=PLACE)
    doc = g.document(title=u"Reel 94 — LocalSend", plate="assets/base.mp4",
                     behind="\n".join(B), panel="\n".join(P), front="\n".join(F), cover="\n".join(C),
                     js="\n".join(J), chunks=chunks, blackout=BLACKOUT, extra_css=EXTRA)
    g.write(HERE, doc)
    print("index.html  %d caption chunks, %d sfx cues, %d mattes, %d memes" % (len(chunks), len(g.cues), len(g.mattes), len(g.memes)))


main()
