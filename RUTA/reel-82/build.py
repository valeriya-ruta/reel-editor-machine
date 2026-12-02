# -*- coding: utf-8 -*-
"""Reel 82 — «Що таке 24-годинне вікно в SendPulse». Posts Mon 14 Dec 2026.
Batch 2026-12-02 (raw 20261202_122122), level: normal (the locked look, reel-61
density). STYLE.md §00 + her review of reel 61.

Chain: behind «Чому бот не пише клієнту?» (cover frame) -> HALF 1, the scheme:
Instagram — SendPulse — Claude, connected on her words -> meme «deal with it» on
«майже безкоштовно» -> the 24-hour window: a ring card pops on «24 години», runs
out over «за останню добу… нічого», a lock on «не зможе» -> FULL: a SendPulse-like
chat, she types a reply by hand on «руками», Send, and the 24 h error on «не
вийде» -> HALF 2, the same scheme: SendPulse struck, an arc Claude -> Instagram
«браузер» on «внутрішнім браузером Клода» -> meme smug side-look on «А це і є
бот» -> a two-row card: жива переписка -> SendPulse, велика розсилка -> браузер
Claude -> meme «десь пройоб, але де» on «я його вже не знайду» -> CTA pill.

usage: python3 build.py   (then: sh work/b1021/mattes.sh 82; python3 tools/sfx.py mix 82)
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "tools"))
from gstyle import G, Words, load_caps, mark  # noqa: E402

NN = "82"
DUR = 74.650           # (2240 plate frames - 0.5) / 30, floored
g = G(dur=DUR, reel=NN)
g.PANEL_TOP = 730      # panel captions: glyphs end ≈ 822, her pushed hair at ≈ 870

FIX = {
    u"Chatbot": u"чатбота", (u"заблухує,", 24.5): u"заблокує,", (u"свій", 30.4): u"цій",
    (u"Ту", 31.3): u"то", (u"цару", 31.6): u"цього", (u"невіда.", 32.0): u"не вийде.",
    (u"на", 47.2): u"не", (u"вирішивши", 47.3): u"вирішив,", (u"це", 47.9): u"що це",
    (u"Але на", 49.5): u"Але", (u"другої", 49.7): u"треба", (u"вся спрацює", 58.9): u"все спрацює",
    (u"син", 59.7): u"SendPulse.", (u"пуст.", 59.9): None, (u"І", 36.3): u"І", (u"От", 36.5): u"от",
}
CAPS = load_caps(NN, FIX)
W = Words(CAPS)
S, E = W.s, W.e
g.cta_start = S(u"І", 72.3)

B, P, F, C, J = [], [], [], [], []
BLACKOUT, PLACE, HALF = [], [], []


def js(s):
    J.append(s)


P.append(u'<svg class="sk" id="skP" data-layout-allow-occlusion width="1080" height="1240" viewBox="0 0 1080 1240"></svg>')
EXTRA = u""

# 1 · BEHIND — the cover: «Чому бот не пише клієнту?» ------------------------------------
B.append(u'        <div id="bw1" class="big hid" data-layout-allow-occlusion style="top:318px; font-size:112px">Чому бот не<br>пише клієнту?</div>')
g.matte("b1", 0.0, 3.2)
js(u'  rise("#bw1", %.3f); sink("#bw1", %.3f);' % (0.12, S(u"я просто", 3.2) - 0.35))
g.sfx("whoosh-short", 0.12)

# 2 · HALF 1 — the scheme: Instagram — SendPulse — Claude ---------------------------------
h1a = S(u"я просто", 3.2) - 0.1
h1b = E(u"людьми.", 8.9) + 0.25
HALF.append((h1a, h1b))
t_ig, t_do, t_sp2, t_cl = S(u"Інстаграм", 4.0), S(u"до", 4.4), S(u"SendPulse", 5.6), S(u"до Claude,", 6.1)
# boxes 200 wide at y 380-520, the brand mark inside (HTML, on the panel), the name under it
SCHEME = u'''
  sketch("%(p)sbi", "skP"); box("%(p)sbi", 50, 380, 200, 140, {seed: 3});
  label("%(p)sbi", 150, 590, "Instagram", {size: 44});
  sketch("%(p)sbs", "skP"); box("%(p)sbs", 440, 380, 200, 140, {seed: 5, fill: true});
  label("%(p)sbs", 540, 590, "SendPulse", {size: 44});
  sketch("%(p)sbc", "skP"); box("%(p)sbc", 830, 380, 200, 140, {seed: 7});
  label("%(p)sbc", 930, 590, "Claude", {size: 44});
  sketch("%(p)sl1", "skP"); ln("%(p)sl1", 262, 450, 428, 450, {seed: 11, strokeWidth: 5});
  sketch("%(p)sl2", "skP"); ln("%(p)sl2", 652, 450, 818, 450, {seed: 13, strokeWidth: 5});
'''
for pre in ("a", "b"):
    js(SCHEME % {"p": pre})
    for slug, x in (("instagram", 150), ("sendpulse", 540), ("claude", 930)):
        P.append(u'        <div id="%sm%s" class="pm hid" style="left:%dpx">%s</div>' % (pre, slug[:2], x - 40, mark(slug, 80)))
EXTRA += u"""
    .pm { position: absolute; top: 410px; width: 80px; height: 80px; color: #241919; }
    .pm .mark { color: #241919; }
"""
js(u'''
  draw("abi", %(ig)s); fadein("#amin", %(ig)s + .3);
  draw("al1", %(do)s, .5);
  draw("abs", %(do)s + .35); fadein("#amse", %(do)s + .65);
  draw("al2", %(cl)s - .1, .5);
  draw("abc", %(cl)s + .2); fadein("#amcl", %(cl)s + .5);
''' % {"ig": "%.3f" % (t_ig - 0.15), "do": "%.3f" % t_do, "cl": "%.3f" % t_cl})
for n in ("abi", "abs", "abc", "al1", "al2"):
    js(u'  erase("%s", %.3f);' % (n, h1b))
js(u'  tl.to("#amin, #amse, #amcl", {autoAlpha: 0, duration: .3}, %.3f);' % h1b)
g.sfx("whoosh-short", h1a); g.sfx("click-soft", t_ig); g.sfx("click-soft", t_sp2); g.sfx("click-soft", t_cl + 0.2)

# 3 · MEME — «майже безкоштовно»: deal with it ------------------------------------------------
g.meme(F, J, "35", E(u"безкоштовно.", 10.7) + 0.05, dur=1.0)

# 4 · ABOVE — the 24-hour window: a ring that runs out, then a lock ---------------------------
t_24, t_dobu, t_nich, t_nezm, t_zabl = S(u"24", 14.0), S(u"останню", 16.6), E(u"нічого,", 19.7), S(u"зможе,", 21.6), E(u"заблокує.", 23.4)
F.append(u'''        <div id="ring" class="card hid" style="left:0; right:0; margin:auto; width:300px; top:300px; padding:30px;">
          <svg width="240" height="240" viewBox="0 0 240 240">
            <circle cx="120" cy="120" r="100" fill="none" stroke="#F2E6E6" stroke-width="22"/>
            <circle id="arc" cx="120" cy="120" r="100" fill="none" stroke="#7A1424" stroke-width="22"
                    stroke-linecap="round" stroke-dasharray="628.3" stroke-dashoffset="0" transform="rotate(-90 120 120)"/>
          </svg>
          <div id="rnum"><b id="hrs">24</b><span>год</span></div>
          <div id="lock" class="hid"><i></i><u></u></div>
        </div>''')
EXTRA += u"""
    #rnum { position: absolute; left: 30px; top: 30px; width: 240px; height: 240px; display: flex; flex-direction: column;
            align-items: center; justify-content: center; line-height: 1; }
    #rnum b { font-weight: 700; font-size: 96px; letter-spacing: -0.04em; color: #241919; }
    #rnum span { font-weight: 500; font-size: 34px; color: #574142; margin-top: 4px; }
    #lock { position: absolute; left: 110px; top: 100px; width: 80px; height: 100px; }
    #lock i { position: absolute; left: 14px; top: 0; width: 52px; height: 56px; border: 11px solid #7A1424;
              border-bottom: none; border-radius: 28px 28px 0 0; }
    #lock u { position: absolute; left: 0; top: 44px; width: 80px; height: 56px; border-radius: 14px; background: #7A1424; }
"""
js(u'''
  pop("#ring", %(t24)s);
  tl.to("#arc", {strokeDashoffset: 628.3, duration: %(sweep)s, ease: "none"}, %(dobu)s);
  var HR = {v: 24};
  tl.to(HR, {v: 0, duration: %(sweep)s, ease: "none", onUpdate: function () {
    document.getElementById("hrs").textContent = Math.ceil(HR.v); }}, %(dobu)s);
  tl.to("#rnum", {autoAlpha: 0, scale: .8, duration: .2}, %(nezm)s - .1);
  pop("#lock", %(nezm)s);
  tl.to("#ring", {x: -14, duration: .06, yoyo: true, repeat: 5, ease: "none"}, %(nezm)s + .3);
  out("#ring", %(zabl)s + .05);
''' % {"t24": "%.3f" % (t_24 - 0.1), "dobu": "%.3f" % t_dobu, "sweep": "%.3f" % (t_nich - t_dobu),
       "nezm": "%.3f" % t_nezm, "zabl": "%.3f" % t_zabl})
g.sfx("pop", t_24 - 0.1); g.sfx("click", t_nezm)
BLACKOUT.append((t_24 - 0.03, E(u"години.", 14.8)))     # the ring says «24 год» as she does

# 5 · FULL — SendPulse chat: she writes by hand, Send, the 24 h error --------------------------
# No screenshot from her: a clean, plausible SendPulse-style inbox, only what the beat needs.
f0 = S(u"навіть", 26.9) - 0.2
f1 = E(u"не вийде.", 32.0) + 0.2
t_plat, t_nap, t_ruk, t_ne = S(u"платформу", 28.3), S(u"написати", 29.9), S(u"руками", 30.9), S(u"не вийде.", 32.0)
MSG = u"Добрий день! Ще актуально?"
C.append(u"""
        <div id="stage">
          <div id="win">
            <div class="sp-top">%(sp)s<b>SendPulse</b><span>Чат-боти · Instagram</span></div>
            <div class="sp-side">
              <div class="sp-h">Діалоги</div>
              <div class="sp-c on"><i></i><div><b>Олена</b><em>Дякую, подумаю</em></div></div>
              <div class="sp-c"><i></i><div><b>Марія</b><em>А скільки коштує?</em></div></div>
              <div class="sp-c"><i></i><div><b>Ірина</b><em>Супер, до зв'язку</em></div></div>
            </div>
            <div class="sp-chat">
              <div class="sp-ch"><i></i><b>Олена</b></div>
              <div class="sp-msgs">
                <div class="sp-b in">Дякую, подумаю</div>
                <div class="sp-day">2 дні тому</div>
              </div>
              <div id="err"><span>!</span>Минуло понад 24 години. Повідомлення не надіслано</div>
              <div class="sp-in"><div id="inp"><span id="typ" data-layout-allow-overflow>%(msg)s</span><i id="caret"></i></div><div id="send">Надіслати</div></div>
            </div>
          </div>
        </div>""" % {"sp": mark("sendpulse", 26), "msg": MSG})
EXTRA += u"""
    #cover { overflow: hidden; background: radial-gradient(120% 80% at 50% 35%, #FFFFFF 0%, #F6EFEF 70%, #F1E7E7 100%); }
    #stage { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; perspective: 2200px; }
    #win { position: absolute; left: 0; top: 0; width: 800px; height: 540px; background: #F7F8FA;
           border-radius: 16px; color: #1F2330; overflow: hidden;
           box-shadow: 0 2px 6px rgba(36,25,25,.10), 0 30px 80px rgba(36,25,25,.22);
           transform-origin: 0 0; will-change: transform; }
    .sp-top { position: absolute; left: 0; top: 0; width: 800px; height: 52px; background: #fff; border-bottom: 1px solid #E6E8EE;
              display: flex; align-items: center; gap: 10px; padding: 0 18px; font-size: 16px; }
    .sp-top .mark { color: #1F2330; }
    .sp-top span { color: #7A8090; font-size: 13.5px; margin-left: 8px; }
    .sp-side { position: absolute; left: 0; top: 52px; width: 230px; height: 488px; background: #fff;
               border-right: 1px solid #E6E8EE; padding: 16px 12px; }
    .sp-h { font-size: 15px; font-weight: 500; margin: 0 6px 12px; }
    .sp-c { display: flex; gap: 10px; align-items: center; padding: 10px 8px; border-radius: 10px; margin-bottom: 4px; }
    .sp-c.on { background: #EEF0F5; }
    .sp-c i { width: 34px; height: 34px; border-radius: 50%; background: #D9C9CB; flex: none; }
    .sp-c b { display: block; font-size: 14px; font-weight: 500; }
    .sp-c em { display: block; font-style: normal; font-size: 12px; color: #7A8090; }
    .sp-chat { position: absolute; left: 230px; top: 52px; width: 570px; height: 488px; }
    .sp-ch { height: 54px; display: flex; align-items: center; gap: 10px; padding: 0 20px; background: #fff;
             border-bottom: 1px solid #E6E8EE; font-size: 15px; }
    .sp-ch i { width: 30px; height: 30px; border-radius: 50%; background: #D9C9CB; }
    .sp-ch b { font-weight: 500; }
    .sp-msgs { padding: 22px 20px; }
    .sp-b { display: inline-block; padding: 10px 16px; border-radius: 16px; font-size: 14.5px; }
    .sp-b.in { background: #fff; border: 1px solid #E6E8EE; border-bottom-left-radius: 4px; }
    .sp-day { text-align: center; font-size: 12px; color: #7A8090; margin-top: 18px; }
    #err { position: absolute; left: 20px; right: 20px; bottom: 82px; padding: 12px 16px; border-radius: 12px;
           background: #FDECEC; color: #B3261E; font-size: 14px; font-weight: 500; display: flex; align-items: center; gap: 10px;
           opacity: 0; visibility: hidden; }
    #err span { width: 22px; height: 22px; border-radius: 50%; background: #B3261E; color: #fff; font-size: 14px; font-weight: 700;
                display: flex; align-items: center; justify-content: center; flex: none; }
    .sp-in { position: absolute; left: 0; bottom: 0; width: 570px; height: 70px; background: #fff; border-top: 1px solid #E6E8EE;
             display: flex; align-items: center; gap: 12px; padding: 0 16px; }
    #inp { flex: 1; height: 42px; border: 1px solid #D5D9E2; border-radius: 10px; padding: 0 12px; font-size: 14.5px;
           line-height: 40px; white-space: nowrap; overflow: hidden; }
    #typ { display: inline-block; overflow: hidden; vertical-align: top; max-width: 0; }
    #caret { display: inline-block; width: 1.5px; height: 18px; background: #1F2330; vertical-align: -3px; margin-left: 1px; }
    #send { font-size: 14px; font-weight: 500; padding: 11px 18px; border-radius: 10px; background: #2F5BEA; color: #fff; }
"""


def cam(px, py, sc, cx=540, cy=760):
    # the window turns and scales about its own centre (400, 270): this puts its point p at (cx, cy)
    return (round(cx - 400 - sc * (px - 400), 1), round(cy - 270 - sc * (py - 270), 1))


WIDE = (1.25,) + cam(400, 270, 1.25)
CHAT = (1.75,) + cam(515, 330, 1.75)      # the conversation, the input at the bottom
INP = (1.85,) + cam(500, 440, 1.85, cy=880)       # the input field, the Send button and the error above
js(u"""
  gsap.set("#win", {transformOrigin: "400px 270px"});
  gsap.set("#win", {x: %(wx)s, y: %(wy)s + 220, scale: %(ws)s * .86, rotationX: 24, rotationY: -20, rotationZ: 5});
  tl.to("#win", {x: %(wx)s, y: %(wy)s, scale: %(ws)s, rotationX: 9, rotationY: -12, rotationZ: 2, duration: 1.2, ease: "power3.out"}, %(f0)s + .1);
  tl.to("#win", {x: %(cx)s, y: %(cy)s, scale: %(cs)s, rotationX: 4, rotationY: 6, rotationZ: 0, duration: 1.1, ease: "power3.inOut"}, %(plat)s + .2);
  tl.to("#win", {x: %(ix)s, y: %(iy)s, scale: %(is)s, rotationX: 2, rotationY: -4, duration: 1.0, ease: "power3.inOut"}, %(nap)s - .4);
  tl.fromTo("#caret", {opacity: 1}, X({opacity: 0, duration: .01, repeat: 5, yoyo: true, repeatDelay: .4}), %(plat)s + .4);
  tl.to("#typ", {maxWidth: 230, duration: 1.0, ease: "steps(26)"}, %(nap)s + .1);
  tl.to("#send", {scale: .92, duration: .1, yoyo: true, repeat: 1}, %(ruk)s + .45);
  tl.fromTo("#err", {autoAlpha: 0, y: 14}, X({autoAlpha: 1, y: 0, duration: .3, ease: "back.out(2)"}), %(ne)s - .15);
  tl.to("#win", {x: %(ix)s - 10, duration: .06, yoyo: true, repeat: 5, ease: "none"}, %(ne)s + .1);
  full(%(f0)s, %(f1)s);
""" % {"wx": WIDE[1], "wy": WIDE[2], "ws": WIDE[0], "cx": CHAT[1], "cy": CHAT[2], "cs": CHAT[0],
       "ix": INP[1], "iy": INP[2], "is": INP[0], "f0": "%.3f" % f0, "f1": "%.3f" % f1,
       "plat": "%.3f" % t_plat, "nap": "%.3f" % t_nap, "ruk": "%.3f" % t_ruk, "ne": "%.3f" % t_ne})
g.sfx("whoosh-short", f0); g.sfx("typing", t_nap + 0.1); g.sfx("click", t_ruk + 0.45)
g.sfx("notification", t_ne - 0.15); g.sfx("whoosh-short", f1)

# 6 · HALF 2 — the same scheme: SendPulse struck, Claude -> Instagram through its browser -----
h2a = S(u"І", 36.3) - 0.15
h2b = E(u"і обережно,", 43.3) + 0.2
HALF.append((h2a, h2b))
t_vyp, t_brau = S(u"випадок", 37.1), S(u"внутрішнім", 38.4)
js(u'''
  draw("bbi", %(a)s, .25); fadein("#bmin", %(a)s + .2);
  draw("bl1", %(a)s + .1, .25); draw("bbs", %(a)s + .15, .25); fadein("#bmse", %(a)s + .35);
  draw("bl2", %(a)s + .25, .25); draw("bbc", %(a)s + .3, .25); fadein("#bmcl", %(a)s + .5);
  sketch("bx", "skP");
  ln("bx", 470, 360, 610, 540, {stroke: "#7A1424", strokeWidth: 8, seed: 31});
  ln("bx", 470, 540, 610, 360, {stroke: "#7A1424", strokeWidth: 8, seed: 33});
  draw("bx", %(vyp)s, .3);
  sketch("bar", "skP"); arrow("bar", 905, 365, 175, 365, {seed: 35, bend: -.2, stroke: "#7A1424", strokeWidth: 6});
  label("bar", 540, 300, "браузер Claude", {size: 50, color: "#7A1424"});
  draw("bar", %(brau)s, .8);
''' % {"a": "%.3f" % (h2a + 0.5), "vyp": "%.3f" % (t_vyp - 0.1), "brau": "%.3f" % (t_brau - 0.2)})
for n in ("bbi", "bbs", "bbc", "bl1", "bl2", "bx", "bar"):
    js(u'  erase("%s", %.3f);' % (n, h2b))
js(u'  tl.to("#bmin, #bmse, #bmcl", {autoAlpha: 0, duration: .3}, %.3f);' % h2b)
g.sfx("whoosh-short", h2a); g.sfx("click", t_vyp); g.sfx("pencil", t_brau - 0.2)

# 7 · MEME — «А це і є бот»: the guilty smirk --------------------------------------------------
g.meme(F, J, "50", E(u"бот.", 49.1) + 0.08, dur=1.15)

# 8 · ABOVE — which way when: жива переписка -> SendPulse, велика розсилка -> браузер ----------
t_zhyva, t_cherez, t_velyku, t_vnut = S(u"жива", 53.9), S(u"через", 59.4), S(u"велику", 61.7), S(u"внутрішнім", 64.8)
t_ya = S(u"Я", 66.0)
F.append(u'''        <div id="wy" class="card" style="left:0; right:0; margin:auto; width:820px; top:300px; padding:26px 30px; opacity:0; visibility:hidden">
          <div class="wr" id="wr1"><span class="chip">Жива переписка</span><em>→</em><span class="chip on" id="wr1b">%s SendPulse</span></div>
          <div class="wr" id="wr2"><span class="chip">Велика розсилка</span><em>→</em><span class="chip on" id="wr2b">%s Браузер Claude</span></div>
        </div>''' % (mark("sendpulse", 34), mark("claude", 34)))
EXTRA += u"""
    #wy .wr { display: flex; align-items: center; gap: 18px; height: 92px; }
    #wy .wr + .wr { margin-top: 14px; }
    #wy .wr em { font-style: normal; font-size: 44px; color: #574142; }
    #wy .chip { font-size: 36px; white-space: nowrap; }
    #wy .chip.on .mark { color: #fff; }
"""
js(u'''
  rise("#wy", %(a)s, 40); gsap.set("#wr2", {autoAlpha: 0}); gsap.set("#wr1b, #wr2b", {autoAlpha: 0});
  pop("#wr1b", %(b)s);
  rise("#wr2", %(c)s, 30);
  pop("#wr2b", %(d)s);
  sink("#wy", %(e)s);
''' % {"a": "%.3f" % (t_zhyva - 0.15), "b": "%.3f" % (t_cherez - 0.05), "c": "%.3f" % (t_velyku - 0.1),
       "d": "%.3f" % (t_vnut - 0.05), "e": "%.3f" % (t_ya - 0.3)})
g.sfx("pop", t_zhyva - 0.15); g.sfx("click-soft", t_cherez); g.sfx("pop", t_velyku - 0.1); g.sfx("click-soft", t_vnut)

# 9 · MEME — «я його вже не знайду»: десь пройоб, але де -----------------------------------------
g.meme(F, J, "33", E(u"знайду,", 69.6) + 0.08, dur=1.15)

# 10 · CTA — «Підпишись» pill in the subtitle band -------------------------------------------------
t_kor, t_pidp = S(u"корисно,", 72.8), S(u"підпишись.", 73.9)
F.append(u'''        <div id="ctp" class="pill hid" data-layout-allow-overlap style="left:0; right:0; margin:auto; width:max-content; top:1404px;
             font-size:46px; padding:28px 56px">Підпишись</div>''')
js(u'  pop("#ctp", %.3f);' % (t_kor - 0.1))
g.sfx("pop", t_kor - 0.1)
BLACKOUT.append((t_pidp - 0.05, DUR))

# ---------------------------------------------------------------- half screens + their mattes
for i, (a, b) in enumerate(HALF):
    g.matte("half%d" % (i + 1), round(a - 0.1, 3), round(b - a + 1.2, 3))
    js("  half(%.3f, %.3f);" % (a, b))
    PLACE.append((a + 0.4, b + 0.2, "bottom", 850))


def main():
    chunks = g.chunks(CAPS, place=PLACE)
    doc = g.document(title=u"Reel 82 — 24-годинне вікно в SendPulse", plate="assets/base.mp4",
                     behind="\n".join(B), panel="\n".join(P), front="\n".join(F), cover="\n".join(C),
                     js="\n".join(J), chunks=chunks, blackout=BLACKOUT, extra_css=EXTRA)
    g.write(HERE, doc)
    print("index.html  %d caption chunks, %d sfx cues, %d mattes, %d memes" % (len(chunks), len(g.cues), len(g.mattes), len(g.memes)))


main()
