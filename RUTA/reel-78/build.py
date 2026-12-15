# -*- coding: utf-8 -*-
"""Reel 78 — «На чому працює бекенд мого застосунку?». Posts 2026-12-18.
Raw 20261215_132438. STYLE.md §00 + her review of reel 61 (natural editing).

Chain: behind «бекенд» (cover frame) -> meme 51 on «не лише гарно виглядає» ->
HALF the scheme: three boxes живе / памʼятає / думає land on her words, then
живе -> Vercel, памʼятає -> Supabase -> FULL her real RUTA home screen
(app-screenshots/app-ruta.jpg rebuilt 1:1), the camera dives into «Дай мені
ідеї» on «АІ функції», the button presses on «RUTA», chips Claude / Whisper
land on their names, zoom out -> behind «Claude Code» -> meme 35 on her
improvised flex -> CTA: a RUTA card, kaching on «гроші», pill «Підпишись».

usage: python3 build.py   (then: sh work/b1021/mattes.sh 78; python3 tools/sfx.py mix 78)
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "tools"))
from gstyle import G, Words, load_caps, mark  # noqa: E402

NN = "78"
DUR = 38.216           # (1147 plate frames - 0.5) / 30
g = G(dur=DUR, reel=NN)
g.PANEL_TOP = 740      # panel captions: bottom 858; her pushed hair ≈ 900-930

FIX = {
    u'«"А на': u"А на", u'застосунку?"': u"застосунку?",
    u"Дивімо": u"де він", u"це версал.": u"це Vercel.",
    u"(а ще": u"а ще", u"логін": u"логіни", u"декілька": u"кілька", u"плюшок)": u"плюшок,",
    u"це супа": u"це", u"бейс.": u"Supabase.", u"думаю,": u"думає,",
    u"віз,": u"Whisper,", u"переглядячи": u"що переводить",
    (u"і", 28.7): u"І", (u"в", 29.1): u"все", u"сеться": u"це", u"новой": u"навайбкодила",
    u"кодила": None, u"Клод": u"Claude", u"Код.": u"Code.",
    # her improvised one-liner after «Claude Code» (0.8 s) — not intelligible even on
    # a solo re-hear; no caption, the meme carries it
    (u"Я", 31.5): None, u"круто": None, u"вам": None, u"опецити!": None,
}
CAPS = load_caps(NN, FIX)
W = Words(CAPS)
S, E = W.s, W.e

B, P, F, C, J = [], [], [], [], []
BLACKOUT, HALF = [], []

g.cta_start = S(u"Тому", 32.50)


def js(s):
    J.append(s)


P.append(u'<svg class="sk" id="skP" data-layout-allow-occlusion width="1080" height="1240" viewBox="0 0 1080 1240"></svg>')

EXTRA = u'''
    .glass { position: absolute; border-radius: 36px; background: rgba(255,255,255,.62);
             -webkit-backdrop-filter: blur(22px) saturate(1.5); backdrop-filter: blur(22px) saturate(1.5);
             box-shadow: inset 0 1px 0 rgba(255,255,255,.85), inset 0 0 0 1px rgba(255,255,255,.45),
                         0 12px 36px rgba(36,25,25,.16); }
'''

# 1 · BEHIND — «бекенд» (the hook word, the cover frame) -------------------------
t_bk, e_bk = S(u"бекенд", 0.94), E(u"бекенд", 0.94)
B.append(u'        <div id="bw1" class="big hid" data-layout-allow-occlusion style="top:420px; font-size:230px">бекенд</div>')
g.matte("b1", 0.3, 3.9)
js(u'  rise("#bw1", %.3f); sink("#bw1", %.3f);' % (t_bk - 0.35, 3.75))
g.sfx("whoosh-short", t_bk - 0.35)
BLACKOUT.append((t_bk - 0.03, e_bk))

# 2 · MEME — «а не лише гарно виглядає»: the knowing smirk ------------------------
g.meme(F, J, "51", E(u"виглядає", 8.69) + 0.1, dur=1.2)

# 3 · HALF — the scheme: three parts, then who does each --------------------------
h0 = S(u"де він", 11.47) - 0.2
h1 = S(u"а", 21.97) + 0.85          # the cover is fully up by then; the panel leaves under it
HALF.append((h0, h1))
t_zh, t_pam, t_dum = S(u"живе,", 12.07), S(u"памʼятає,", 13.00), S(u"думає", 14.46)
t_host, t_ver = S(u"хостинг", 15.95), S(u"це Vercel.", 16.93)
t_baza, t_supa = S(u"база", 18.50), S(u"Supabase.", 21.54)
ROWS = [300, 450, 600]
js(u'''
  sketch("r1", "skP"); box("r1", 110, %(y0)d, 320, 110, {seed: 3, fill: true}); label("r1", 270, %(l0)d, "живе", {size: 54});
  draw("r1", %(zh)s);
  sketch("r2", "skP"); box("r2", 110, %(y1)d, 320, 110, {seed: 5, fill: true}); label("r2", 270, %(l1)d, "памʼятає", {size: 54});
  draw("r2", %(pam)s);
  sketch("r3", "skP"); box("r3", 110, %(y2)d, 320, 110, {seed: 7, fill: true}); label("r3", 270, %(l2)d, "думає", {size: 54});
  draw("r3", %(dum)s);
  sketch("v1", "skP"); arrow("v1", 450, %(m0)d, 610, %(m0)d, {seed: 9, bend: .12});
  box("v1", 630, %(y0)d, 330, 110, {seed: 11}); label("v1", 795, %(l0)d, "Vercel", {size: 56});
  draw("v1", %(host)s);
  sketch("v2", "skP"); arrow("v2", 450, %(m1)d, 610, %(m1)d, {seed: 13, bend: .12});
  box("v2", 630, %(y1)d, 330, 110, {seed: 15}); label("v2", 795, %(l1)d, "Supabase", {size: 56});
  draw("v2", %(supa)s);
''' % {"y0": ROWS[0], "y1": ROWS[1], "y2": ROWS[2], "l0": ROWS[0] + 72, "l1": ROWS[1] + 72, "l2": ROWS[2] + 72,
       "m0": ROWS[0] + 55, "m1": ROWS[1] + 55,
       "zh": "%.3f" % (t_zh - 0.3), "pam": "%.3f" % (t_pam - 0.3), "dum": "%.3f" % (t_dum - 0.3),
       "host": "%.3f" % (t_ver - 1.3), "supa": "%.3f" % (t_supa - 1.35)})
g.sfx("whoosh-short", h0)
g.sfx("pencil", t_zh - 0.3); g.sfx("pencil", t_pam - 0.3); g.sfx("pencil", t_dum - 0.3)
g.sfx("click-soft", t_ver - 0.1); g.sfx("click-soft", t_supa - 0.1)
g.matte("half1", round(h0 - 0.1, 3), round(h1 - h0 + 1.2, 3))
# the panel leaves under the rising cover (h1); for the captions the half ends
# where the cover starts, so words from there on sit in the ink band over the cover
F_START = S(u"а", 21.97) - 0.05
js(u"  /* half(%.3f, %.3f) */" % (h0, F_START + 0.06))
js(u'  tl.fromTo("#panel", {yPercent: -101}, X({yPercent: 0, duration: .85, ease: SLIDE}), %.3f);' % h0)
js(u'  tl.fromTo(PUSH, {y: 0}, X({y: 330, duration: .85, ease: SLIDE}), %.3f);' % h0)
js(u'  tl.to("#panel", {yPercent: -101, duration: .85, ease: SLIDE}, %.3f);' % h1)
js(u'  tl.to(PUSH, {y: 0, duration: .85, ease: SLIDE}, %.3f);' % h1)

# 4 · FULL — her RUTA home screen (app-screenshots/app-ruta.jpg), rebuilt 1:1 -------
# coordinates are the screenshot's own (as read at 1028 x 2000); the two reel
# thumbnails are cropped from the screenshot itself. Her real numbers, untouched.
f0 = S(u"а", 21.97) - 0.05
f1 = S(u"І", 28.70) - 0.15
t_ai, t_ruta, t_mod, t_cl, t_wh = S(u"АІ", 23.54), S(u"в RUTA", 24.21), S(u"моделі", 25.57), S(u"Claude,", 25.97), S(u"Whisper,", 26.75)
t_tekst = S(u"текст", 28.27)
CAL = (u'<svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="#6b6b6b" stroke-width="2">'
       u'<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>'
       u'<path d="M7 14h2M11 14h2M15 14h2M7 17h2M11 17h2" stroke-width="1.6"/></svg>')
C.append(u"""
        <div id="stage">
          <div id="win" data-layout-allow-occlusion data-layout-allow-overlap>
            <div data-layout-allow-overlap class="ru-h1" style="left:44px;top:56px">Добрий день, Рута</div>
            <div data-layout-allow-overlap class="ru-sub" style="left:44px;top:150px">Готова створювати?</div>
            <div data-layout-allow-overlap class="ru-ring" style="left:836px;top:56px">15</div>
            <div data-layout-allow-overlap class="ru-sec" style="left:48px;top:300px">СЬОГОДНІ</div>
            <div data-layout-allow-overlap class="ru-plus" style="left:905px;top:280px">+</div>

            <div data-layout-allow-overlap class="ru-card" style="left:44px;top:383px;width:940px;height:207px">
              <i class="ru-pie" style="left:46px;top:50px;background:conic-gradient(#D27C36 0 72%%, #F6E7DA 72%% 100%%)"></i>
              <div data-layout-allow-overlap class="ru-t" style="left:162px;top:40px">Ти шукаєш ідею для свого</div>
              <div data-layout-allow-overlap class="ru-m" style="left:162px;top:118px"><b style="color:#C8772E">Змонтувати</b> · Рілс</div>
              <div data-layout-allow-overlap class="ru-date" style="left:741px;top:112px">%(cal)s8 ВЕР</div>
            </div>
            <div data-layout-allow-overlap class="ru-card" style="left:44px;top:620px;width:940px;height:307px">
              <i class="ru-pie" style="left:46px;top:50px;background:conic-gradient(#7BC35A 0 70%%, #E3F2DA 70%% 100%%)"></i>
              <div data-layout-allow-overlap class="ru-t" style="left:162px;top:42px">Система, яка сама розбирає дз...</div>
              <div data-layout-allow-overlap class="ru-badge" style="left:828px;top:48px">1/2</div>
              <div data-layout-allow-overlap class="ru-p" style="left:162px;top:100px;width:640px">Знаєте, що займає в мене мінімум 30%% робочого часу?</div>
              <div data-layout-allow-overlap class="ru-m" style="left:162px;top:220px"><b style="color:#6DB44A">Готово</b> · Сторіс</div>
              <div data-layout-allow-overlap class="ru-date" style="left:741px;top:212px">%(cal)s8 ВЕР</div>
            </div>

            <div id="ideas" class="ru-btn" style="left:43px;top:1004px;width:724px;height:138px">
              <svg width="48" height="48" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="1.8" stroke-linecap="round">
                <path d="M4 20 15 9M13 7l4 4"/><path d="M18 2v3M16.5 3.5h3M21 7v2M20 8h2M9 3v2M8 4h2"/></svg>
              Дай мені ідеї</div>
            <div data-layout-allow-overlap class="ru-ghost" style="left:790px;top:1005px;width:194px;height:136px">Глянути</div>

            <div data-layout-allow-overlap class="ru-sec" style="left:48px;top:1228px">СТАТИСТИКА</div>
            <div data-layout-allow-overlap class="ru-more" style="left:822px;top:1224px">більше&nbsp;›</div>
            <div data-layout-allow-overlap class="ru-card" style="left:44px;top:1302px;width:940px;height:455px">
              <img data-layout-allow-occlusion src="assets/ui/thumb1.jpg" class="ru-th" style="left:44px;top:47px">
              <div data-layout-allow-overlap class="ru-t2" style="left:194px;top:38px">А на годиннику перша ночі і ...</div>
              <div data-layout-allow-overlap class="ru-hit" style="left:786px;top:34px">↗ ХІТ</div>
              <div data-layout-allow-overlap class="ru-st" style="left:194px;top:92px"><b data-layout-allow-overlap>14 752</b> переглядів&nbsp;&nbsp; 58 вподобань</div>
              <div data-layout-allow-overlap class="ru-st" style="left:194px;top:166px">9 коментарів</div>
              <div style="position:absolute;left:44px;top:241px;width:852px;height:2px;background:#ECECEC"></div>
              <img data-layout-allow-occlusion src="assets/ui/thumb2.jpg" class="ru-th" style="left:44px;top:276px">
              <div data-layout-allow-overlap class="ru-t2" style="left:194px;top:292px">Підписуйся, щоб не пропуст...</div>
              <div data-layout-allow-overlap class="ru-hit" style="left:786px;top:288px">↗ ХІТ</div>
              <div data-layout-allow-overlap class="ru-st" style="left:194px;top:346px"><b data-layout-allow-overlap>3 178</b> переглядів&nbsp;&nbsp; 53 вподобань&nbsp;&nbsp; 3 коментарів</div>
            </div>

            <div data-layout-allow-overlap class="ru-nav" style="left:34px;top:1818px">
              <div data-layout-allow-overlap class="ru-ni on" style="left:60px">
                <svg width="50" height="50" viewBox="0 0 24 24" fill="none" stroke="#1E4AA0" stroke-width="2.2" stroke-linejoin="round"><path d="M4 10 12 4l8 6v10H4z"/><path d="M10 20v-6h4v6"/></svg>Головна</div>
              <div data-layout-allow-overlap class="ru-ni" style="left:254px">
                <svg width="50" height="50" viewBox="0 0 24 24" fill="none" stroke="#6b6b6b" stroke-width="1.8"><rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/></svg>План</div>
              <div data-layout-allow-overlap class="ru-ni" style="left:604px">
                <svg width="50" height="50" viewBox="0 0 24 24" fill="none" stroke="#6b6b6b" stroke-width="1.8" stroke-linecap="round"><path d="M4 4v16h16M8 16V10M12 16V7M16 16v-4"/></svg>Інсайти</div>
              <div data-layout-allow-overlap class="ru-ni" style="left:796px">
                <svg width="50" height="50" viewBox="0 0 24 24" fill="none" stroke="#6b6b6b" stroke-width="1.8"><circle cx="12" cy="8" r="4"/><path d="M4 21c1-4 4-6 8-6s7 2 8 6"/></svg>Профіль</div>
            </div>
            <div data-layout-allow-overlap class="ru-fab" style="left:449px;top:1821px">+</div>
          </div>
        </div>
        <div id="veil" class="hid"></div>
        <div id="chCl" class="ai hid" data-layout-allow-occlusion data-layout-allow-overlap style="top:820px">%(cl)s<span>Claude</span></div>
        <div id="chWh" class="ai hid" data-layout-allow-occlusion data-layout-allow-overlap style="top:990px">%(oa)s<span>Whisper</span><em>голос → текст</em></div>""" % {
    "cal": CAL, "cl": mark("claude", 68), "oa": mark("openai", 68)})
EXTRA += u"""
    #cover { background: radial-gradient(120% 80% at 50% 35%, #FFFFFF 0%, #F6EFEF 70%, #F1E7E7 100%); }
    #stage { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; perspective: 2600px;
             -webkit-mask-image: linear-gradient(#000 0, #000 1290px, transparent 1385px);
             mask-image: linear-gradient(#000 0, #000 1290px, transparent 1385px); }
    #veil { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px;
            background: radial-gradient(70% 40% at 50% 52%, rgba(255,255,255,.88), rgba(255,255,255,.55)); }
    #win { position: absolute; left: 0; top: 0; width: 1028px; height: 2000px; background: #F5F5F3;
           border-radius: 64px; overflow: hidden; font-family: "Google Sans", sans-serif; color: #1a1a1a;
           box-shadow: 0 2px 6px rgba(36,25,25,.10), 0 40px 100px rgba(36,25,25,.25);
           transform-origin: 0 0; will-change: transform; }
    #win div, #win img, #win i { position: absolute; }
    .ru-h1 { font-size: 66px; font-weight: 700; letter-spacing: -0.01em; white-space: nowrap; }
    .ru-sub { font-size: 33px; color: #6b6b6b; }
    .ru-ring { width: 150px; height: 150px; border-radius: 50%; border: 7px solid #1E4AA0; display: flex;
               align-items: center; justify-content: center; font-size: 54px; font-weight: 700; }
    .ru-sec { font-size: 28px; font-weight: 500; letter-spacing: .12em; color: #6b6b6b; }
    .ru-plus { width: 74px; height: 74px; border-radius: 50%; background: #1E4AA0; color: #fff; font-size: 56px;
               line-height: 70px; text-align: center; font-weight: 400; }
    .ru-card { background: #fff; border-radius: 36px; border: 1.5px solid #E6E3E1;
               box-shadow: 0 2px 6px rgba(0,0,0,.04); }
    .ru-pie { width: 78px; height: 78px; border-radius: 50%; display: block; }
    .ru-t { font-size: 38px; font-weight: 500; white-space: nowrap; color: #111; }
    .ru-t2 { font-size: 35px; font-weight: 500; white-space: nowrap; color: #111; }
    .ru-m { font-size: 32px; color: #8a8a8a; white-space: nowrap; } .ru-m b { font-weight: 500; }
    .ru-p { font-size: 33px; line-height: 1.45; color: #555; }
    .ru-date { height: 56px; padding: 0 22px; border-radius: 28px; background: #EFEFEF; display: flex; gap: 12px;
               align-items: center; font-size: 28px; color: #555; white-space: nowrap; }
    #win .ru-date svg { position: static; }
    .ru-badge { padding: 4px 16px; border-radius: 10px; background: #EFEFEF; font-size: 25px; color: #555; }
    .ru-btn { border-radius: 24px; background: #1E4AA0; color: #fff; display: flex; align-items: center;
              justify-content: center; gap: 22px; font-size: 40px; font-weight: 500; }
    .ru-ghost { border-radius: 68px; background: #fff; border: 1.5px solid #E3E3E3; display: flex; align-items: center;
                justify-content: center; font-size: 34px; color: #444; }
    .ru-more { font-size: 33px; font-weight: 500; color: #1E4AA0; white-space: nowrap; }
    .ru-th { width: 118px; height: 148px; border-radius: 14px; object-fit: cover; }
    .ru-hit { padding: 6px 18px; border-radius: 26px; background: #E6F4EA; color: #2E9C5A; font-size: 27px; font-weight: 500; }
    .ru-st { font-size: 29px; color: #8a8a8a; white-space: nowrap; }
    .ru-st b { font-size: 50px; font-weight: 700; color: #111; letter-spacing: -0.01em; margin-right: 6px; }
    .ru-nav { width: 958px; height: 150px; border-radius: 46px; background: #fff;
              box-shadow: 0 4px 24px rgba(0,0,0,.10); }
    .ru-ni { top: 22px; width: 170px; display: flex; flex-direction: column; align-items: center; gap: 8px;
             font-size: 28px; color: #6b6b6b; }
    #win .ru-ni svg { position: static; } .ru-ni.on { color: #1E4AA0; }
    .ru-fab { width: 128px; height: 128px; border-radius: 50%; background: #2F5BB0; color: #fff; font-size: 80px;
              line-height: 122px; text-align: center; box-shadow: 0 10px 30px rgba(47,91,176,.35); }
    #ideas { transform-origin: 50% 50%; }
    .ai { position: absolute; left: 0; right: 0; margin: auto; width: max-content; display: flex; align-items: center;
          gap: 20px; padding: 26px 46px; border-radius: 999px; background: #fff; font-size: 60px; font-weight: 700;
          color: #241919; box-shadow: 0 1px 3px rgba(36,25,25,.10), 0 14px 36px rgba(36,25,25,.18); }
    .ai .mark { color: #7A1424; }
    .ai em { font-style: normal; font-weight: 500; font-size: 44px; color: #574142; margin-left: 6px; }
"""


def cam(px, py, sc, cx=540, cy=820):
    # the window turns and scales about its own centre (514, 1000)
    return (round(cx - 514 - sc * (px - 514), 1), round(cy - 1000 - sc * (py - 1000), 1))


WIDE = (0.56,) + cam(514, 1000, 0.56, cy=770)
BTN = (1.3,) + cam(405, 1073, 1.3, cy=640)
js(u"""
  gsap.set("#win", {transformOrigin: "514px 1000px"});
  gsap.set("#win", {x: %(wx)s, y: %(wy)s + 260, scale: %(ws)s * .86, rotationX: 26, rotationY: -18, rotationZ: 5});
  tl.to("#win", {x: %(wx)s, y: %(wy)s, scale: %(ws)s, rotationX: 10, rotationY: -12, rotationZ: 2, duration: 1.2, ease: "power3.out"}, %(f0)s + .35);
  tl.to("#win", {x: %(bx)s, y: %(by)s, scale: %(bs)s, rotationX: 4, rotationY: 6, rotationZ: 0, duration: 1.1, ease: "power3.inOut"}, %(ai)s - .55);
  tl.to("#ideas", {scale: .94, duration: .12, ease: "power2.out"}, %(ruta)s);
  tl.to("#ideas", {scale: 1, duration: .3, ease: "back.out(3)"}, %(ruta)s + .12);
  tl.fromTo("#ideas", {boxShadow: "0 0 0 0 rgba(30,74,160,0)"}, X({boxShadow: "0 0 0 18px rgba(30,74,160,.22)", duration: .4, yoyo: true, repeat: 1}), %(ruta)s + .1);
  tl.to("#win", {rotationX: 6, rotationY: -4, duration: 2.6, ease: "sine.inOut"}, %(ruta)s + .5);
  fadein("#veil", %(cl)s - .1, .3);
  rise("#chCl", %(cl)s);
  rise("#chWh", %(wh)s);
  tl.to("#win", {x: %(wx)s, y: %(wy)s - 80, scale: %(ws)s, rotationX: 10, rotationY: 12, rotationZ: -2, duration: 1.1, ease: "power3.inOut"}, %(tekst)s - .3);
  sink("#chCl", %(tekst)s - .3); sink("#chWh", %(tekst)s - .3); tl.to("#veil", {autoAlpha: 0, duration: .35}, %(tekst)s - .3);
  full(%(f0)s, %(f1)s);
""" % {"wx": WIDE[1], "wy": WIDE[2], "ws": WIDE[0], "bx": BTN[1], "by": BTN[2], "bs": BTN[0],
       "f0": "%.3f" % f0, "f1": "%.3f" % f1, "ai": "%.3f" % t_ai, "ruta": "%.3f" % t_ruta,
       "cl": "%.3f" % (t_cl - 0.15), "wh": "%.3f" % (t_wh - 0.1), "tekst": "%.3f" % (S(u"голос", 27.79) + 0.25)})
g.sfx("whoosh-short", f0); g.sfx("whoosh-short", t_ai - 0.55); g.sfx("click", t_ruta)
g.sfx("pop", t_cl - 0.15); g.sfx("pop", t_wh - 0.1); g.sfx("whoosh-short", f1)

# 5 · BEHIND — «Claude Code» --------------------------------------------------------
t_cc, e_cc = S(u"Claude", 31.03), E(u"Code.", 31.21)
B.append(u'        <div id="bw2" class="big hid" data-layout-allow-occlusion style="top:340px; font-size:175px">Claude Code</div>')
g.matte("b2", 29.6, 2.0)
js(u'  rise("#bw2", %.3f); sink("#bw2", %.3f);' % (S(u"навайбкодила", 29.93) + 0.05, 31.3))
g.sfx("whoosh-short", S(u"навайбкодила", 29.93) + 0.05)
BLACKOUT.append((t_cc - 0.03, e_cc + 0.05))

# 6 · MEME — her improvised flex right after «Claude Code»: deal with it ------------
g.meme(F, J, "35", 31.5, dur=0.85)

# 7 · CTA — the app she means, money, «Підпишись» ------------------------------------
t_rut2, t_gr, t_pid = S(u"RUTA,", 35.03), S(u"гроші", 36.77), S(u"то", 37.30)
F.append(u'''        <div id="rc" class="card hid" style="left:0; right:0; margin:auto; width:max-content; top:330px;
             padding:22px 40px; display:flex; align-items:center; gap:20px">
          <span style="width:64px;height:64px;border-radius:18px;background:#7A1424;color:#fff;font-weight:700;
                font-size:40px;display:flex;align-items:center;justify-content:center">R</span>
          <span style="font-size:56px;font-weight:700;letter-spacing:.02em;color:#241919">RUTA</span></div>''')
F.append(u'''        <div id="ctp" class="pill hid" style="left:0; right:0; margin:auto; width:max-content; top:1404px;
             font-size:50px; padding:28px 60px">Підпишись</div>''')
js(u'  pop("#rc", %.3f); sink("#rc", %.3f);' % (t_rut2 - 0.1, t_pid - 0.1))
js(u'  pop("#ctp", %.3f);' % (t_pid - 0.05))
g.sfx("pop", t_rut2 - 0.1); g.sfx("kaching", t_gr); g.sfx("pop", t_pid - 0.05)
BLACKOUT.append((t_pid - 0.05, DUR))


def main():
    chunks = g.chunks(CAPS)
    doc = g.document(title=u"Reel 78 — бекенд мого застосунку", plate="assets/base.mp4",
                     behind="\n".join(B), panel="\n".join(P), front="\n".join(F), cover="\n".join(C),
                     js="\n".join(J), chunks=chunks, blackout=BLACKOUT, extra_css=EXTRA)
    g.write(HERE, doc)
    print("index.html  %d caption chunks, %d sfx cues, %d mattes" % (len(chunks), len(g.cues), len(g.mattes)))
    print(" ".join(u"%s/%.2f" % (c["w"], c["s"]) for c in CAPS))


main()
