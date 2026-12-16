# -*- coding: utf-8 -*-
"""Reel 74 — «Які 40 слів треба знати, щоб вайбкодити?». Batch 1215 (raw 20261215_132114).

List format (work/b1215/LIST-FORMAT.md — her 12-15 rules win over BUILD-BRIEF):
the title and all 40 empty numbers are on screen from frame 0; each word types in
next to its number on the frame she says it and stays, so people save the reel.
A few easy words get a small, quick illustration in one slot left of her head.
See PLAN.md for the beat table.

usage: python3 build.py   (then: python3 tools/sfx.py mix 74)
"""
import io
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "tools"))
from gstyle import G, esc  # noqa: E402

NN = "74"
DUR = 37.25            # (1118 plate frames - 0.5) / 30
g = G(dur=DUR, reel=NN)
CTA = 35.93            # «Обов'язково підпишись!»
g.cta_start = CTA

# the 40 words, her script's spelling, each on the plate time she says it
# (work/r74/words.json; DNS / RLS / MCP from work/r74/addwords.py)
ITEMS = [
    (u"Термінал", 0.00), (u"GitHub", 1.03), (u"Репозиторій", 1.85), (u"Коміт", 2.80),
    (u"Гілка", 3.47), (u"Пул-реквест", 4.27), (u"Деплой", 5.20), (u"Прев'ю-деплой", 6.00),
    (u"Відкат", 7.00), (u"Хостинг", 7.87), (u"Домен", 8.67), (u"DNS", 9.49),
    (u"Localhost", 10.27), (u"Фронтенд", 11.43), (u"Бекенд", 12.27), (u"Серверна функція", 13.00),
    (u"API-ключ", 14.37), (u".env", 15.33), (u".gitignore", 16.28), (u"База даних", 17.46),
    (u"Міграція", 18.53), (u"Авторизація", 19.52), (u"RLS", 20.69), (u"Вебхук", 21.43),
    (u"Cron", 22.30), (u"MCP", 22.89), (u"Скіли", 23.57), (u"Промпт", 24.40),
    (u"Контекстне вікно", 24.93), (u"Токени", 26.03), (u"Plan mode", 26.73), (u"Консоль браузера", 27.63),
    (u"Логи", 28.87), (u"Playwright", 29.63), (u"Баг", 30.30), (u"Дизайн-система", 31.03),
    (u"Адаптивність", 32.13), (u"Платіжний шлюз", 33.00), (u"Бекапи", 34.13), (u"Тестові дані", 34.93),
]
assert len(ITEMS) == 40
T = {w: t for w, t in ITEMS}

# captions: what she said, spelled right. Over the list they are blacked out —
# every typed word is the word she is saying (STYLE §2b.1).
CAPS = []
for i, (w, t) in enumerate(ITEMS):
    nxt = ITEMS[i + 1][1] if i + 1 < len(ITEMS) else CTA
    CAPS.append({"w": w + ".", "s": t, "e": round(min(t + 0.9, nxt - 0.02), 3)})
CAPS += [{"w": u"Обов'язково", "s": 35.93, "e": 36.50}, {"w": u"підпишись!", "s": 36.60, "e": 37.04}]
BLACKOUT = [(0.0, CTA - 0.03), (36.55, DUR)]

F, J = [], []


def js(s):
    J.append(s)


EXTRA = u"""
    #root { background: #646562; }   /* the 220 px the push uncovers, under IG's top bar */
    #shade { position: absolute; left: 0; top: 0; width: 1080px; height: 1080px;
             background: linear-gradient(to bottom, rgba(12,10,10,.58) 0, rgba(12,10,10,.46) 440px,
                                         rgba(12,10,10,.20) 820px, rgba(12,10,10,0) 1080px); }
    .ls { color: #fff; text-shadow: 0 2px 4px rgba(0,0,0,.55), 0 0 18px rgba(0,0,0,.35); }
    #ttl { position: absolute; left: 0; width: 1080px; top: 284px; text-align: center;
           font-size: 78px; font-weight: 700; letter-spacing: -0.025em; line-height: 1; }
    #sub { position: absolute; left: 0; width: 1080px; top: 374px; text-align: center;
           font-size: 33px; font-weight: 400; }
    #sub b { font-weight: 700; }
    .col { position: absolute; top: 440px; }
    .it { position: relative; height: 34px; line-height: 34px; font-size: 27px; white-space: nowrap;
          display: flex; }
    .it .n { width: 44px; text-align: right; font-weight: 700; flex: none; }
    .it .tx { position: relative; margin-left: 9px; font-weight: 500; }
    .it .hl { position: absolute; left: -9px; right: -9px; top: 1px; bottom: 1px; border-radius: 999px;
              background: #7A1424; opacity: 0; box-shadow: 0 4px 14px rgba(122,20,36,.35); }
    .it .tx s { text-decoration: none; position: relative; }

    /* the one illustration slot: on her chest, centred under her face (Ruta 12-16) */
    .ill { position: absolute; left: 0; right: 0; margin: 0 auto; width: fit-content; top: 1450px; background: #fff; border-radius: 36px;
           box-shadow: 0 1px 3px rgba(36,25,25,.12), 0 12px 34px rgba(20,12,12,.30); }
    .term { width: 250px; height: 168px; background: #1E1E1E; padding: 18px 22px; color: #fff;
            font-family: "Google Sans", monospace; font-size: 34px; border-radius: 28px; }
    .term .dots { display: flex; gap: 9px; margin-bottom: 26px; }
    .term .dots i { width: 14px; height: 14px; border-radius: 50%; background: #5a5555; display: block; }
    .term .dots i:first-child { background: #7A1424; }
    .sq { width: 210px; height: 210px; display: flex; align-items: center; justify-content: center; }
    .addr { top: 1510px; height: 84px; padding: 0 30px 0 24px; border-radius: 42px; display: flex;
            align-items: center; gap: 16px; font-size: 32px; font-weight: 500; color: #241919; }
    .addr i { width: 26px; height: 26px; border-radius: 50%; border: 4px solid #574142; display: block; }
    .env { position: absolute; left: 30px; top: 28px; width: 190px; height: 160px; border-radius: 16px;
           border: 3px solid #DEBFBF; padding: 14px 16px; text-align: left; }
    .env b { display: block; font-size: 32px; font-weight: 700; color: #241919; margin-bottom: 18px; }
    .env span { display: block; font-size: 19px; color: #574142; letter-spacing: .02em; }
    .gx { position: absolute; right: -18px; top: -18px; width: 76px; height: 76px; border-radius: 50%;
          background: #fff; box-shadow: 0 2px 10px rgba(20,12,12,.25); display: flex;
          align-items: center; justify-content: center; }
    .gx::after { content: ""; position: absolute; left: 6px; right: 6px; top: 50%; height: 7px; margin-top: -3px;
                 background: #7A1424; border-radius: 4px; transform: rotate(-45deg); }
    .tbl { width: 230px; padding: 22px; }
    .tbl .r { display: flex; gap: 10px; margin-bottom: 12px; }
    .tbl .r:last-child { margin-bottom: 0; }
    .tbl .r i { display: block; height: 20px; border-radius: 10px; background: #EFE3E3; }
    .tbl .r.h i { background: #DEBFBF; }
    .lock { position: absolute; right: -22px; top: -30px; width: 86px; height: 90px; }
    .bank { width: 250px; height: 158px; border-radius: 22px; background: #7A1424; padding: 22px; }
    .bank .chip { width: 52px; height: 40px; border-radius: 9px; background: #fff; opacity: .9; }
    .bank .no { margin-top: 30px; color: #fff; font-size: 30px; letter-spacing: .12em; }

    /* memes sit in the same slot: below the list, left of her head */
    .meme.r { left: 96px; top: 930px; width: 300px; height: 400px; }
"""

# ---------------------------------------------------------------- the list (frame 0)
F.append(u'        <div id="shade"></div>')
F.append(u'        <div id="ttl" class="ls">40 СЛІВ ВАЙБКОДЕРА</div>')
F.append(u'        <div id="sub" class="ls">які треба <b>знати</b>, щоб створити <b>свій застосунок</b></div>')
COLS = [(0, 14, 96), (14, 27, 384), (27, 40, 690)]
for a, b, x in COLS:
    rows = []
    for i in range(a, b):
        w = ITEMS[i][0]
        chars = u"".join(u'<s class="hid">%s</s>' % esc(ch) for ch in w)
        rows.append(u'<div class="it"><span class="n">%d.</span><span class="tx"><i class="hl" id="hl%d"></i>%s</span></div>'
                    % (i + 1, i, chars))
        rows[-1] = rows[-1].replace(u'<span class="tx">', u'<span class="tx" id="tx%d">' % i)
    F.append(u'        <div class="col ls" style="left:%dpx">\n          %s\n        </div>' % (x, u"\n          ".join(rows)))

for i, (w, t) in enumerate(ITEMS):
    t0 = max(0.0, t + 0.05) if i else 0.0
    js(u'  (function () { var c = document.querySelectorAll("#tx%d s");'
       u' for (var k = 0; k < c.length; k++) tl.set(c[k], {autoAlpha: 1}, %.3f + k * .022); })();' % (i, t0))
    js(u'  tl.fromTo("#hl%d", {opacity: 0, scale: .7}, X({opacity: 1, scale: 1, duration: .22, ease: POP}), %.3f);'
       u' tl.to("#hl%d", {opacity: 0, duration: .3}, %.3f);' % (i, t0, i, t0 + 0.75))
    if i:
        g.sfx("key-mech", t0, db=-3)

# her plate sits lower for the whole reel (the reference's layout): the list
# above her head, her face clear
js(u'  tl.set(PUSH, {y: 220}, 0);')

# ---------------------------------------------------------------- small illustrations
GH = re.search(r' d="([^"]+)"', io.open(os.path.join(HERE, "assets", "github.svg"), encoding="utf-8").read()).group(1)


def card(id_, cls, inner, style=""):
    F.append(u'        <div id="%s" class="ill %s hid"%s>%s</div>' % (id_, cls, (' style="%s"' % style) if style else "", inner))


# Термінал — a terminal window, frame 0 (no pop: it is there from the first frame)
card("i_term", "term", u'<div class="dots"><i></i><i></i><i></i></div>~ $ <span id="cur">▍</span>')
js(u'  tl.set("#i_term", {autoAlpha: 1}, 0); out("#i_term", %.3f);' % (T[u"GitHub"] - 0.12))
# GitHub — the mark
card("i_gh", "sq", u'<svg width="140" height="140" viewBox="0 0 24 24"><path fill="#1E1E1E" d="%s"/></svg>' % GH)
js(u'  pop("#i_gh", %.3f, .4); out("#i_gh", %.3f);' % (T[u"GitHub"], T[u"Репозиторій"] + 0.55))
g.sfx("pop", T[u"GitHub"])
# Коміт -> Гілка -> Пул-реквест: one git graph
card("i_git", "", u'''<svg width="250" height="170" viewBox="0 0 250 170">
            <line x1="22" y1="120" x2="228" y2="120" stroke="#1E1E1E" stroke-width="7" stroke-linecap="round"/>
            <path id="br" d="M86 120 C 100 60, 120 52, 150 52 L 170 52" fill="none" stroke="#7A1424" stroke-width="7" stroke-linecap="round"/>
            <path id="mg" d="M170 52 C 196 52, 204 80, 206 120" fill="none" stroke="#7A1424" stroke-width="7" stroke-linecap="round"/>
            <circle cx="40" cy="120" r="14" fill="#1E1E1E"/>
            <circle id="c1" cx="86" cy="120" r="16" fill="#1E1E1E"/>
            <circle id="c2" cx="150" cy="52" r="15" fill="#7A1424"/>
            <circle id="c3" cx="206" cy="120" r="18" fill="#7A1424" stroke="#fff" stroke-width="5"/>
          </svg>''', "padding:14px 18px")
js(u'''  tl.set("#br", {strokeDasharray: 170, strokeDashoffset: 170}, 0);
  tl.set("#mg", {strokeDasharray: 110, strokeDashoffset: 110}, 0);
  tl.set(["#c2", "#c3"], {autoAlpha: 0, transformOrigin: "50%% 50%%"}, 0);
  pop("#i_git", %(km)s, .45);
  tl.fromTo("#c1", {scale: 0, transformOrigin: "50%% 50%%"}, X({scale: 1, duration: .4, ease: POP}), %(km)s + .12);
  tl.to("#br", {strokeDashoffset: 0, duration: .4, ease: "power2.out"}, %(gl)s);
  tl.fromTo("#c2", {autoAlpha: 0, scale: 0}, X({autoAlpha: 1, scale: 1, duration: .35, ease: POP}), %(gl)s + .3);
  tl.to("#mg", {strokeDashoffset: 0, duration: .4, ease: "power2.out"}, %(pr)s);
  tl.fromTo("#c3", {autoAlpha: 0, scale: 0}, X({autoAlpha: 1, scale: 1, duration: .35, ease: POP}), %(pr)s + .32);
  out("#i_git", %(end)s);''' % {"km": "%.3f" % T[u"Коміт"], "gl": "%.3f" % T[u"Гілка"],
                                 "pr": "%.3f" % T[u"Пул-реквест"], "end": "%.3f" % (T[u"Деплой"] - 0.05)})
g.sfx("pop", T[u"Коміт"]); g.sfx("key-mech", T[u"Гілка"] + 0.3); g.sfx("key-mech", T[u"Пул-реквест"] + 0.32)
# Localhost — an address bar
card("i_lh", "addr", u'<i></i>localhost:3000')
js(u'  pop("#i_lh", %.3f, .45); out("#i_lh", %.3f);' % (T[u"Localhost"], T[u"Фронтенд"] - 0.05))
g.sfx("pop", T[u"Localhost"])
# API-ключ -> .env -> .gitignore: the key goes into the .env file, git is kept out of it
card("i_key", "sq", u'''<svg id="key" width="170" height="110" viewBox="0 0 170 110">
            <circle cx="40" cy="55" r="28" fill="none" stroke="#7A1424" stroke-width="12"/>
            <path d="M68 55 H 156 M 132 55 V 84 M 152 55 V 78" fill="none" stroke="#7A1424" stroke-width="12" stroke-linecap="round"/>
          </svg>
          <div class="env hid" id="env"><b>.env</b><span>API_KEY=••••••</span><span>DB_URL=••••••</span></div>
          <div class="gx hid" id="gx"><svg width="44" height="44" viewBox="0 0 24 24"><path fill="#1E1E1E" d="%s"/></svg></div>''' % GH,
     "width:250px;height:216px")
js(u'''  pop("#i_key", %(k)s, .45);
  tl.to("#key", {scale: .35, y: 30, autoAlpha: 0, duration: .35, ease: "power2.in"}, %(e)s);
  tl.fromTo("#env", {autoAlpha: 0, y: 24}, X({autoAlpha: 1, y: 0, duration: .4, ease: RISE}), %(e)s + .12);
  pop("#gx", %(gi)s, .45);
  out("#i_key", %(end)s);''' % {"k": "%.3f" % T[u"API-ключ"], "e": "%.3f" % T[u".env"],
                                "gi": "%.3f" % T[u".gitignore"], "end": "%.3f" % (T[u"База даних"] - 0.08)})
g.sfx("pop", T[u"API-ключ"]); g.sfx("key-mech", T[u".env"] + 0.12); g.sfx("key-mech", T[u".gitignore"])
# База даних — a tiny table; RLS — the same table, a padlock snaps on
ROWS = u"".join(u'<div class="r%s"><i style="width:56px"></i><i style="width:86px"></i><i style="width:38px"></i></div>'
                % (" h" if k == 0 else "") for k in range(4))
card("i_db", "tbl", ROWS + u'''<svg id="lock" class="lock hid" viewBox="0 0 86 90">
            <path d="M24 40 V 28 a19 19 0 0 1 38 0 V 40" fill="none" stroke="#1E1E1E" stroke-width="9"/>
            <rect x="10" y="38" width="66" height="48" rx="12" fill="#7A1424" stroke="#fff" stroke-width="4"/>
            <circle cx="43" cy="60" r="7" fill="#fff"/></svg>''')
js(u'''  pop("#i_db", %(db)s, .45); out("#i_db", %(dbo)s);
  pop("#i_db", %(rls)s, .4); pop("#lock", %(rls)s + .2, .45); out("#i_db", %(rlso)s);''' % {
    "db": "%.3f" % T[u"База даних"], "dbo": "%.3f" % (T[u"Міграція"] + 0.1),
    "rls": "%.3f" % T[u"RLS"], "rlso": "%.3f" % (T[u"Вебхук"] + 0.15)})
g.sfx("pop", T[u"База даних"]); g.sfx("pop", T[u"RLS"]); g.sfx("key-mech", T[u"RLS"] + 0.2)
# Адаптивність — a laptop screen squeezes into a phone
card("i_ad", "sq", u'''<svg width="220" height="190" viewBox="0 0 220 190">
            <rect id="scr" x="14" y="38" width="192" height="122" rx="12" fill="#fff" stroke="#1E1E1E" stroke-width="7"/>
            <rect id="bar" x="34" y="58" width="96" height="16" rx="8" fill="#7A1424"/>
          </svg>''', "width:240px;height:212px")
js(u'''  pop("#i_ad", %(a)s, .4);
  tl.to("#scr", {attr: {x: 70, y: 12, width: 80, height: 166, rx: 16}, duration: .45, ease: "power3.inOut"}, %(a)s + .35);
  tl.to("#bar", {attr: {x: 84, y: 34, width: 44}, duration: .45, ease: "power3.inOut"}, %(a)s + .35);
  out("#i_ad", %(o)s);''' % {"a": "%.3f" % T[u"Адаптивність"], "o": "%.3f" % (T[u"Платіжний шлюз"] - 0.12)})
g.sfx("pop", T[u"Адаптивність"]); g.sfx("whoosh-short", T[u"Адаптивність"] + 0.35, db=-6)
# Платіжний шлюз — a bank card
card("i_pay", "bank", u'<div class="chip"></div><div class="no">•••• ••••</div>')
js(u'  pop("#i_pay", %.3f, .45); out("#i_pay", %.3f);' % (T[u"Платіжний шлюз"], T[u"Бекапи"] + 0.1))
g.sfx("pop", T[u"Платіжний шлюз"])

# ---------------------------------------------------------------- memes (comic relief)
g.meme(F, J, "60", 26.66, dur=1.1, slot="r")      # after «Токени»: 30 words in, the spiral
g.meme(F, J, "33", 30.91, dur=1.1, slot="r")      # after «Баг»: «десь пройоб але де»

# ---------------------------------------------------------------- CTA: follow
# right of centre: on the CTA close-up her chin sits at x ≈ 300-500 in the subtitle band
F.append(u'''        <div id="ctp" class="pill hid" style="left:560px; top:1404px;
             font-size:46px; padding:28px 56px">Підпишись</div>''')
js(u'  pop("#ctp", 36.55);')
g.sfx("pop", 36.55)


def main():
    chunks = g.chunks(CAPS)
    doc = g.document(title=u"Reel 74 — 40 слів вайбкодера", plate="assets/base.mp4",
                     front="\n".join(F), js="\n".join(J), chunks=chunks, blackout=BLACKOUT,
                     extra_css=EXTRA)
    g.write(HERE, doc)
    print("index.html  %d caption chunks, %d sfx cues, %d mattes, %d memes"
          % (len(chunks), len(g.cues), len(g.mattes), len(g.memes)))


main()
