# -*- coding: utf-8 -*-
"""Reel 73 — «Віджети в Claude: усе, що треба знати». Raw 20261215_125458.
BUILD-BRIEF (2026-11-23 look): behind «ВІДЖЕТИ» -> glass prompt «Зроби мені віджет
на головний екран» -> shuffle what it can show -> limits shuffle (bank / medical /
sensitive, a side-eye meme between) -> behind «30–60 хв» -> refresh button spins on
«оновити» -> requirements shuffle (subscription, fresh app, Чат not Код) -> FULL:
her home screen with her three real widgets rebuilt 1:1 (app-screenshots/widgets),
camera to each on «Перший / Друге / третє» -> CTA pill «Підпишись».

usage: python3 build.py   (then: mattes.sh 73; sfx.py mix 73)
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "tools"))
from gstyle import G, Words, load_caps  # noqa: E402

NN = "73"
DUR = 74.583           # (2238 plate frames - 0.5) / 30
g = G(dur=DUR, reel=NN)

FIX = {
    u"при": u"про", u"відчут": u"віджет", (u"І", 41.9): None, u"Досадні": u"Достатньо просто",
    u"в нас": u"внести", u"будь": u"будь-яку", u"якусь": None, u"сенсію,": u"sensitive",
    u"Список": u"список", u"конекторута.": u"коннектор RUTA.",
    u"Потиш": u"Поточна", (u"на", 64.0): None, (u"на", 64.1): None, u"сетистикам": u"статистика", u"історігами": u"в Інстаграмі",
    u"буфер": u"Buffer", u"вінсур": u"Windsor.",
    u"третє": u"третє:", (u"запуску", 69.6): u"запуску.", u"Підпишись,": u"підпишись,", u"інтелект)": u"інтелект.",
}
CAPS = load_caps(NN, FIX)
if os.environ.get("SHOWCAPS"):
    print(" ".join(u"%s/%.2f" % (c["w"], c["s"]) for c in CAPS))
W = Words(CAPS)
S, E = W.s, W.e

B, P, F, C, J = [], [], [], [], []
BLACKOUT, PLACE = [], []


def js(s):
    J.append(s)


t_cta = S(u"І", 70.30)
g.cta_start = t_cta

EXTRA = u'''
    .prompt { left: 110px; top: 330px; width: 860px; height: 116px; border-radius: 58px; padding: 0 20px 0 40px;
              display: flex; align-items: center; gap: 18px; font-size: 36px; font-weight: 500; color: #241919; }
    .prompt .tx { flex: 1; white-space: nowrap; overflow: hidden; }
    .prompt .tx span { display: inline-block; }
    .prompt .cur { display: inline-block; width: 3px; height: 40px; background: #7A1424; vertical-align: middle; margin-left: 2px; }
    .prompt .send { width: 76px; height: 76px; border-radius: 50%; background: #7A1424; flex: none; position: relative; }
    .prompt .send::after { content: ""; position: absolute; left: 50%; top: 50%; width: 22px; height: 22px; margin: -6px 0 0 -11px;
                           border-left: 6px solid #fff; border-top: 6px solid #fff; transform: rotate(45deg); }
    .chip .no { width: 40px; height: 40px; border-radius: 50%; border: 5px solid #B3261E; position: relative; flex: none; box-sizing: border-box; }
    .chip .no::after { content: ""; position: absolute; left: 2px; right: 2px; top: 50%; height: 5px; margin-top: -2.5px;
                       background: #B3261E; transform: rotate(-45deg); }
    .chip .ok { width: 40px; height: 40px; border-radius: 50%; background: #7A1424; position: relative; flex: none; }
    .chip .ok::after { content: ""; position: absolute; left: 13px; top: 8px; width: 10px; height: 18px;
                       border-right: 5px solid #fff; border-bottom: 5px solid #fff; transform: rotate(45deg); }
    .shuf .chip { display: inline-flex; align-items: center; gap: 16px; }
    .seg { display: inline-flex; border-radius: 40px; background: #fff; padding: 8px; gap: 8px;
           box-shadow: 0 1px 3px rgba(36,25,25,.10), 0 10px 30px rgba(36,25,25,.14); }
    .seg b { font-size: 40px; font-weight: 500; padding: 14px 40px; border-radius: 32px; position: relative; }
    .seg .on { background: #7A1424; color: #fff; }
    .seg .off { color: #574142; }
    .seg .off i { position: absolute; left: 24px; right: 24px; top: 50%; height: 5px; margin-top: -2px; background: #B3261E;
                  border-radius: 3px; transform-origin: 0 50%; transform: scaleX(0); }
    .rf { left: 0; right: 0; margin: auto; top: 330px; width: 170px; height: 170px; border-radius: 50%; }
    .rf svg { position: absolute; left: 35px; top: 35px; }
'''

# 1 · BEHIND — «ВІДЖЕТИ» (the hook word, the cover frame) ---------------------
t_vid, e_vid = S(u"віджети,", 0.97), E(u"віджети,", 0.97)
t_tobi = S(u"Тобі", 3.53)
B.append(u'        <div id="bw1" class="big hid" data-layout-allow-occlusion style="top:282px; font-size:175px">ВІДЖЕТИ</div>')
g.matte("b1", 0.0, round(t_tobi + 0.1, 3))
js(u'  rise("#bw1", %.3f); sink("#bw1", %.3f);' % (0.25, t_tobi - 0.3))
g.sfx("whoosh-short", 0.25)
BLACKOUT.append((t_vid - 0.03, e_vid))

# 2 · MEME — «не треба качати окремий застосунок…» -> алівідерчі ----------------
g.meme(F, J, "59", E(u"запуску,", 7.82) + 0.08, dur=1.1)

# 3 · ABOVE — glass prompt: what she types to Claude ---------------------------
t_zroby, t_ekran, t_ce = S(u"«Зроби", 9.63), E(u"екран»", 11.24), S(u"Це", 13.33)
F.append(u'''        <div id="pr" class="glass prompt hid"><div class="tx"><span id="prt">Зроби мені віджет на головний екран</span><i class="cur"></i></div><div class="send"></div></div>''')
js(u'''
  rise("#pr", %.3f);
  tl.fromTo("#prt", {clipPath: "inset(0 100%% 0 0)"}, X({clipPath: "inset(0 0%% 0 0)", duration: %.3f, ease: "none"}), %.3f);
  tl.to("#pr .send", {keyframes: {scale: [1, .82, 1]}, duration: .3}, %.3f);
  sink("#pr", %.3f);
''' % (t_zroby - 0.35, t_ekran - t_zroby, t_zroby, t_ekran + 0.15, t_ce - 0.25))
g.sfx("pop", t_zroby - 0.35); g.sfx("typing", t_zroby); g.sfx("click-soft", t_ekran + 0.15)
BLACKOUT.append((t_zroby - 0.03, t_ekran))


def shuf_items(items, end, ident):
    sels = []
    for i, (html, t) in enumerate(items):
        F.append(u'        <div id="%s%d" class="shuf hid">%s</div>' % (ident, i, html))
        sels.append("#%s%d" % (ident, i))
        g.sfx("pop", t)
    js(u'  shuffle(%s, [%s], %.3f);' % (str(sels).replace("'", '"'), ", ".join("%.3f" % t for _, t in items), end))


# 4 · SHUFFLE — what a widget can be -------------------------------------------
shuf_items([(u'<span class="chip">чекліст</span>', S(u"чекліст,", 14.22) - 0.05),
            (u'<span class="chip">погода</span>', S(u"погода,", 14.72) - 0.05),
            (u'<span class="chip">відлік до запуску</span>', S(u"відлік", 15.43) - 0.05),
            (u'<span class="chip">Google Таблиці</span>', S(u"з Google", 17.68))],
           E(u"Таблиць.", 18.0) + 0.35, "ls")

# 5 · LIMITS — bank data -> side-eye -> medical -> sensitive ------------------------
t_bank, e_znaie = S(u"банківські", 25.97), E(u"знає.", 27.41)
F.append(u'        <div id="lm0" class="shuf hid"><span class="chip"><i class="no"></i>банківські дані</span></div>')
js(u'  tl.fromTo("#lm0", {autoAlpha: 0, y: 90, scale: .92, rotationX: -35}, X({autoAlpha: 1, y: 0, scale: 1, rotationX: 0, duration: .55, ease: "back.out(1.4)"}), %.3f);'
   u'  tl.to("#lm0", {autoAlpha: 0, y: -80, scale: .92, rotationX: 35, duration: .4, ease: "power2.in"}, %.3f);' % (t_bank - 0.05, e_znaie - 0.1))
g.sfx("pop", t_bank - 0.05)
g.meme(F, J, "07", e_znaie + 0.08, dur=1.05)
shuf_items([(u'<span class="chip"><i class="no"></i>медичні дані</span>', S(u"медичні", 28.99) + 0.02),
            (u'<span class="chip"><i class="no"></i>sensitive інформація</span>', S(u"sensitive", 30.65) - 0.05)],
           E(u"вважає.", 32.17) + 0.3, "lq")

# 6 · BEHIND — «30–60 хв» ------------------------------------------------------------
t_n, e_n = S(u"30-60", 36.60), E(u"хвилин.", 37.01)
B.append(u'        <div id="bw2" class="big hid" data-layout-allow-occlusion style="top:290px; font-size:205px">30–60 хв</div>')
g.matte("b2", round(t_n - 0.6, 3), round(e_n - t_n + 1.3, 3))
js(u'  rise("#bw2", %.3f); sink("#bw2", %.3f);' % (t_n - 0.35, e_n + 0.35))
g.sfx("whoosh-short", t_n - 0.35)
BLACKOUT.append((t_n - 0.03, e_n))

# 7 · ABOVE — the refresh button, pressed on «оновити» ------------------------------
t_kn, t_on, t_zm = S(u"кнопку", 39.69), S(u"оновити,", 39.99), E(u"зміни.", 41.39)
F.append(u'''        <div id="rf" class="glass rf hid"><svg width="100" height="100" viewBox="0 0 24 24"><path fill="#7A1424"
          d="M17.65 6.35A7.96 7.96 0 0 0 12 4a8 8 0 1 0 7.73 10h-2.08A6 6 0 1 1 12 6c1.66 0 3.14.69 4.22 1.78L13 11h7V4l-2.35 2.35z"/></svg></div>''')
js(u'''
  pop("#rf", %.3f);
  tl.to("#rf", {keyframes: {scale: [1, .86, 1]}, duration: .3}, %.3f);
  tl.fromTo("#rf svg", {rotation: 0}, X({rotation: 360, duration: .9, ease: "power2.inOut"}), %.3f);
  out("#rf", %.3f);
''' % (t_kn - 0.25, t_on, t_on + 0.1, t_zm + 0.15))
g.sfx("pop", t_kn - 0.25); g.sfx("click", t_on)

# 8 · SHUFFLE — what you need: subscription, fresh app, a plain chat (not code) ------
t_ne, e_chat2 = S(u"не", 49.16), E(u"чат,", 50.64)
F.append(u'        <div id="rq2" class="shuf hid"><span class="seg"><b class="on">Чат</b><b class="off">Код<i></i></b></span></div>')
shuf_items([(u'<span class="chip"><i class="ok"></i>платна підписка Claude</span>', S(u"платна", 44.31) - 0.05),
            (u'<span class="chip"><i class="ok"></i>свіжа версія застосунку</span>', S(u"свіжа", 45.58) - 0.05)],
           S(u"звичайний", 48.46) - 0.1, "rq")
js(u'''
  tl.fromTo("#rq2", {autoAlpha: 0, y: 90, scale: .92, rotationX: -35}, X({autoAlpha: 1, y: 0, scale: 1, rotationX: 0, duration: .55, ease: "back.out(1.4)"}), %.3f);
  tl.fromTo("#rq2 .off i", {scaleX: 0}, X({scaleX: 1, duration: .3, ease: "power2.out"}), %.3f);
  tl.to("#rq2", {autoAlpha: 0, y: -80, scale: .92, rotationX: 35, duration: .4, ease: "power2.in"}, %.3f);
''' % (S(u"звичайний", 48.46) - 0.1, S(u"код,", 49.56), e_chat2 + 0.35))
g.sfx("pop", S(u"звичайний", 48.46) - 0.1); g.sfx("click", S(u"код,", 49.56))

# 9 · FULL — her home screen, her three real widgets, camera to each item -----------
# Rebuilt 1:1 from app-screenshots/widgets/*.jpg (her data, her numbers). Each
# widget is laid out in its screenshot's own pixels and scaled onto the phone.
REELS = u'''
<div class="wg" id="wr" style="left:20px;top:150px;width:966px;height:1186px;transform:scale(.5);background:#fff;border-radius:64px">
  <div style="left:0;top:0;width:966px;height:392px;background:#DF006B;border-radius:64px"></div>
  <div style="left:57px;top:72px;font-size:38px;font-weight:500;color:#fff">Вівторок, 15 грудня</div>
  <div id="wrf" style="left:812px;top:45px;width:100px;height:100px;border-radius:50%;background:#B70156">
    <svg style="position:absolute;left:24px;top:24px" width="52" height="52" viewBox="0 0 24 24"><path fill="#fff" d="M17.65 6.35A7.96 7.96 0 0 0 12 4a8 8 0 1 0 7.73 10h-2.08A6 6 0 1 1 12 6c1.66 0 3.14.69 4.22 1.78L13 11h7V4l-2.35 2.35z"/></svg></div>
  <div style="left:55px;top:150px;font-size:132px;font-weight:700;color:#fff;letter-spacing:-.01em;line-height:1">3 рілси</div>
  <div style="right:56px;top:232px;font-size:38px;font-weight:500;color:#fff">2 з 3 готово</div>
  <div style="left:57px;top:330px;width:276px;height:20px;border-radius:10px;background:#fff"></div>
  <div style="left:346px;top:330px;width:276px;height:20px;border-radius:10px;background:#fff"></div>
  <div style="left:635px;top:330px;width:276px;height:20px;border-radius:10px;background:#F36FA8"></div>
  <div class="row" style="top:425px;background:#FFDDED"><i style="background:#DF006B">
    <svg width="46" height="46" viewBox="0 0 24 24"><path fill="none" stroke="#fff" stroke-width="2" d="M4 7h10a2 2 0 0 1 2 2v6a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V9a2 2 0 0 1 2-2zm12 4l5-3v8l-5-3"/></svg></i>
    <b>Що треба знати про віджети в Claude?</b><span style="color:#DF006B;font-weight:600">Зняти</span></div>
  <div class="row" style="top:670px"><i class="ck"></i><b>Мій додаток нарешті в плюсі: що змінилося?</b><span>Готово</span></div>
  <div class="row" style="top:915px"><i class="ck"></i><b>Чи можуть Whiteboards у Claude замінити Miro для команди?</b><span>Готово</span></div>
</div>'''
LROWS = [(u"3 скіли, які пишуть за мене", u"Рілс · 16 грудня", 1), (u"Програма на 6 модулів", u"Лендінг · 17 грудня", 1),
         (u"Як Claude веде мій блог?", u"Сторіс · 19 грудня", 0), (u"Оплата і доступ до курсу", u"Чатбот · 21 грудня", 0),
         (u"Бонус для списку очікування", u"Розсилка · 24 грудня", 0)]
LAUNCH = u'''
<div class="wg" id="wl" style="left:517px;top:150px;width:966px;height:1177px;transform:scale(.5);background:#fff;border-radius:64px">
  <div style="left:57px;top:62px;font-size:38px;font-weight:500;color:#3E4660">До запуску «Claude для блогерок»</div>
  <div style="left:55px;top:160px;font-size:112px;font-weight:700;color:#121C45;line-height:1">13 днів</div>
  <div style="left:690px;top:136px;width:226px;height:166px;border-radius:52px;background:#1B2D79;text-align:center">
    <div style="position:static;margin-top:30px;font-size:48px;font-weight:700;color:#fff">$6 600</div>
    <div style="position:static;font-size:34px;font-weight:500;color:#C9D3F5">з $9 000</div></div>
  <div style="left:57px;top:345px;width:858px;height:42px;border-radius:21px;background:#DCE3F6;overflow:hidden">
    <div id="wlbar" style="left:0;top:0;width:73.3%%;height:42px;border-radius:21px;background:#1B2D79"></div></div>
  <div style="left:57px;top:412px;font-size:38px;font-weight:500;color:#121C45">22 з 30 місць · $300</div>
  <div style="right:51px;top:412px;font-size:38px;font-weight:500;color:#3E4660">Ще 8 місць</div>
  %s
  <div style="left:938px;top:520px;width:6px;height:500px;border-radius:3px;background:#C9CDD8"></div>
</div>''' % u"\n  ".join(
    u'<div class="lr" style="top:%dpx"><i class="%s"></i><b>%s</b><span>%s</span></div>' % (
        500 + 133 * k, "on" if done else "", t, s) for k, (t, s, done) in enumerate(LROWS))
IG = u'''
<div class="wg" id="wi" style="left:20px;top:790px;width:961px;height:570px;background:#101116;border-radius:70px;color:#fff">
  <div style="left:54px;top:76px;font-size:47px;font-weight:500;color:#C8CBD2">New followers this week</div>
  <div style="left:810px;top:55px;width:100px;height:100px;border-radius:50%;background:#23252B">
    <svg style="position:absolute;left:24px;top:24px" width="52" height="52" viewBox="0 0 24 24"><path fill="#fff" d="M17.65 6.35A7.96 7.96 0 0 0 12 4a8 8 0 1 0 7.73 10h-2.08A6 6 0 1 1 12 6c1.66 0 3.14.69 4.22 1.78L13 11h7V4l-2.35 2.35z"/></svg></div>
  <div style="left:46px;top:165px;font-size:168px;font-weight:700;line-height:.85;letter-spacing:-.01em">+169</div>
  <div style="left:54px;top:348px;font-size:50px;font-weight:700;color:#3DE57E">64% ↑</div>
  <div style="left:54px;top:420px;font-size:46px;font-weight:600">Views</div>
  <div style="left:325px;top:420px;font-size:46px;font-weight:700;color:#3DE57E">25% ↑</div>
  <div style="left:54px;top:486px;font-size:46px;font-weight:600">Reach</div>
  <div style="left:325px;top:486px;font-size:46px;font-weight:700;color:#3DE57E">37% ↑</div>
  <svg style="position:absolute;left:0;top:0" width="961" height="570" viewBox="0 0 961 570">
    <path id="wia" d="M514 457 C560 440 600 440 640 425 C680 412 700 410 720 370 C745 300 760 260 790 245 C815 233 825 200 845 160 L845 505 L514 505 Z" fill="#153A29"/>
    <path d="M520 440 C570 420 620 395 660 380 C700 360 760 335 840 312" fill="none" stroke="#6C7078" stroke-width="9" stroke-dasharray="1 22" stroke-linecap="round"/>
    <path id="wil" d="M514 457 C560 440 600 440 640 425 C680 412 700 410 720 370 C745 300 760 260 790 245 C815 233 825 200 845 160" fill="none" stroke="#3DE57E" stroke-width="16" stroke-linecap="round"/>
    <g id="wis"><circle cx="860" cy="135" r="36" fill="#3DE57E"/><circle cx="836" cy="142" r="7" fill="#F58BB0"/><circle cx="884" cy="142" r="7" fill="#F58BB0"/>
      <circle cx="850" cy="128" r="4" fill="#101116"/><circle cx="870" cy="128" r="4" fill="#101116"/>
      <path d="M848 143 Q860 154 872 143" fill="none" stroke="#101116" stroke-width="4" stroke-linecap="round"/></g>
  </svg>
</div>'''
APPS = [(u"Claude", "#D97757"), (u"Instagram", "#C13584"), (u"Камера", "#5F6368"), (u"Фото", "#F2B8C6"),
        (u"Нотатки", "#F4C430"), (u"Календар", "#4F7FD9"), (u"Пошта", "#6B8E9F"), (u"Карти", "#57A773")]
ICONS = u"\n".join(u'<div class="ap" style="left:%dpx;top:%dpx"><i style="background:%s"></i><span>%s</span></div>' % (
    52 + 240 * (k % 4), 1440 + 230 * (k // 4), c, n) for k, (n, c) in enumerate(APPS))
DOCK = u"\n".join(u'<div class="ap" style="left:%dpx;top:1930px"><i style="background:%s"></i></div>' % (52 + 240 * k, c)
                  for k, c in enumerate(["#3C8D5A", "#2F6FD6", "#E8EAED", "#7A1424"]))
C.append(u'''
        <div id="stage"><div id="win"><div id="scr">
          <div style="left:56px;top:36px;font-size:34px;font-weight:600;color:#241919">12:54</div>
          <div style="right:56px;top:36px;font-size:30px;font-weight:600;color:#241919">5G ▮</div>
          %s%s%s
          %s
          <div style="left:30px;top:1890px;width:940px;height:200px;border-radius:60px;background:rgba(255,255,255,.45)"></div>
          %s
        </div></div></div>
        <div id="capbar"></div>''' % (REELS, LAUNCH, IG, ICONS, DOCK))
EXTRA += u"""
    #cover { background: radial-gradient(120% 80% at 50% 35%, #FFFFFF 0%, #F6EFEF 70%, #F1E7E7 100%); }
    /* a frosted strip under the ink captions while the phone fills the frame */
    #capbar { position: absolute; left: 70px; right: 70px; top: 1398px; height: 148px; border-radius: 48px;
              background: rgba(255,255,255,.82); -webkit-backdrop-filter: blur(18px); backdrop-filter: blur(18px);
              box-shadow: 0 8px 30px rgba(36,25,25,.14); }
    #stage { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; perspective: 2600px; }
    #win { position: absolute; left: 0; top: 0; width: 1048px; height: 2208px; border-radius: 110px; background: #141214;
           padding: 24px; box-sizing: border-box; font-family: "Google Sans", sans-serif;
           box-shadow: 0 4px 10px rgba(36,25,25,.12), 0 40px 100px rgba(36,25,25,.28); will-change: transform; }
    #scr { position: absolute; left: 24px; top: 24px; width: 1000px; height: 2160px; border-radius: 88px; overflow: hidden;
           background: linear-gradient(170deg, #F7E9EA 0%, #EBD3D7 55%, #D9B9C0 100%); }
    #scr div { position: absolute; }
    .wg { transform-origin: 0 0; box-shadow: 0 6px 24px rgba(36,25,25,.12); overflow: hidden; }
    .wg div { position: absolute; }
    .wg .row { left: 33px; width: 900px; height: 226px; border-radius: 52px; background: #F4EDF1; }
    .wg .row i { position: absolute; left: 38px; top: 56px; width: 114px; height: 114px; border-radius: 50%; display: flex;
                 align-items: center; justify-content: center; }
    .wg .row i.ck { background: #E6DCE4; }
    .wg .row i.ck::after { content: ""; width: 18px; height: 34px; border-right: 5px solid #260B1A; border-bottom: 5px solid #260B1A;
                           transform: rotate(45deg) translate(-4px,-4px); }
    .wg .row b { position: absolute; left: 185px; top: 30px; width: 680px; font-size: 39px; font-weight: 500; color: #260B1A; line-height: 1.28; }
    .wg .row span { position: absolute; left: 185px; bottom: 26px; font-size: 34px; font-weight: 500; color: #6E5F68; }
    .wg .lr { left: 55px; width: 860px; height: 120px; }
    .wg .lr i { position: absolute; left: 0; top: 18px; width: 64px; height: 64px; border-radius: 50%; border: 5px solid #1B2D79; box-sizing: border-box; }
    .wg .lr i.on { background: #1B2D79; }
    .wg .lr i.on::after { content: ""; position: absolute; left: 20px; top: 9px; width: 12px; height: 26px;
                          border-right: 5px solid #fff; border-bottom: 5px solid #fff; transform: rotate(45deg); }
    .wg .lr b { position: absolute; left: 107px; top: 0; font-size: 40px; font-weight: 500; color: #121C45; white-space: nowrap; }
    .wg .lr span { position: absolute; left: 107px; top: 56px; font-size: 33px; color: #5A6075; white-space: nowrap; }
    .ap i { position: absolute; left: 0; top: 0; width: 150px; height: 150px; border-radius: 44px; display: block; }
    .ap span { position: absolute; left: -20px; top: 162px; width: 190px; text-align: center; font-size: 28px; font-weight: 500; color: #241919; }
"""
f0 = S(u"Тому", 57.23) - 0.1
t_1, t_sog = S(u"Перший", 59.0), S(u"сьогодні,", 61.35)
t_2, t_3 = S(u"Друге.", 63.03), S(u"третє:", 67.31)
t_zap = S(u"запуску.", 69.59)
f1 = round(E(u"запуску.", 69.59) - 0.15, 3)
O = (524, 1104)        # the window turns and scales about its own centre


def cam(px, py, sc, cx=540, cy=800):
    return (sc, round(cx - O[0] - sc * (px - O[0]), 1), round(cy - O[1] - sc * (py - O[1]), 1))


WIDE = cam(524, 1104, .74, cy=900)
WR = cam(24 + 20 + 241, 24 + 150 + 296, 1.85, cy=790)
WI = cam(24 + 20 + 480, 24 + 790 + 285, 1.06, cy=760)
WL = cam(24 + 517 + 241, 24 + 150 + 294, 1.85, cy=790)
v = {"f0": f0, "f1": f1, "t1": t_1, "sog": t_sog, "t2": t_2, "t3": t_3, "zap": t_zap}
for k, c in (("w", WIDE), ("r", WR), ("i", WI), ("l", WL)):
    v[k + "s"], v[k + "x"], v[k + "y"] = c
js(u"""
  gsap.set("#win", {transformOrigin: "524px 1104px"});
  gsap.set("#win", {x: %(wx)s, y: %(wy)s + 260, scale: %(ws)s * .86, rotationX: 26, rotationY: -18, rotationZ: 5});
  tl.to("#win", {x: %(wx)s, y: %(wy)s, scale: %(ws)s, rotationX: 10, rotationY: -12, rotationZ: 2, duration: 1.3, ease: "power3.out"}, %(f0).3f + .1);
  tl.to("#win", {x: %(rx)s, y: %(ry)s, scale: %(rs)s, rotationX: 4, rotationY: 8, rotationZ: 0, duration: 1.2, ease: "power3.inOut"}, %(t1).3f - .55);
  tl.to("#wrf", {keyframes: {scale: [1, .84, 1]}, duration: .3}, %(sog).3f);
  tl.fromTo("#wrf svg", {rotation: 0}, X({rotation: 360, duration: .9, ease: "power2.inOut"}), %(sog).3f + .1);
  tl.to("#win", {x: %(ix)s, y: %(iy)s, scale: %(is)s, rotationX: -3, rotationY: -8, rotationZ: 0, duration: 1.2, ease: "power3.inOut"}, %(t2).3f - .5);
  tl.fromTo("#wil", {strokeDasharray: 700, strokeDashoffset: 700}, X({strokeDashoffset: 0, duration: 1.1, ease: "power2.out"}), %(t2).3f + .5);
  tl.fromTo("#wia", {autoAlpha: 0}, X({autoAlpha: 1, duration: .6}), %(t2).3f + .9);
  tl.fromTo("#wis", {scale: 0, transformOrigin: "860px 135px"}, X({scale: 1, duration: .45, ease: "back.out(2)"}), %(t2).3f + 1.45);
  tl.to("#win", {x: %(lx)s, y: %(ly)s, scale: %(ls)s, rotationX: 3, rotationY: -7, rotationZ: 0, duration: 1.2, ease: "power3.inOut"}, %(t3).3f - .55);
  tl.fromTo("#wlbar", {width: "0%%"}, X({width: "73.3%%", duration: .9, ease: "power2.out"}), %(t3).3f + .45);
  tl.to("#win", {x: %(wx)s, y: %(wy)s, scale: %(ws)s, rotationX: 9, rotationY: 13, rotationZ: -2, duration: 1.0, ease: "power3.inOut"}, %(zap).3f - .5);
  full(%(f0).3f, %(f1).3f);
""" % v)
for t in (f0, t_1 - 0.55, t_2 - 0.5, t_3 - 0.55, f1):
    g.sfx("whoosh-short", t)
g.sfx("click", t_sog)

# 10 · CTA — «Підпишись» pill in the subtitle band -----------------------------------
t_pidp = S(u"підпишись,", 70.82)
F.append(u'''        <div id="ctp" class="pill hid" style="left:0; right:0; margin:auto; width:max-content; top:1404px;
             font-size:50px; padding:28px 60px">Підпишись</div>''')
js(u'  pop("#ctp", %.3f);' % (t_pidp - 0.1))
g.sfx("pop", t_pidp - 0.1)
BLACKOUT.append((t_pidp - 0.05, DUR))


def main():
    chunks = g.chunks(CAPS, place=PLACE)
    doc = g.document(title=u"Reel 73 — віджети в Claude", plate="assets/base.mp4",
                     behind="\n".join(B), panel="\n".join(P), front="\n".join(F), cover="\n".join(C),
                     js="\n".join(J), chunks=chunks, blackout=BLACKOUT, extra_css=EXTRA)
    g.write(HERE, doc)
    print("index.html  %d caption chunks, %d sfx cues, %d mattes" % (len(chunks), len(g.cues), len(g.mattes)))


main()
