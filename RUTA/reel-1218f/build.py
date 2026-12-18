# -*- coding: utf-8 -*-
"""Reel 1218f — your own finance tracker (vibe-coding setup). Mixed from two takes
(20261218_220431 = A, 20261218_220816 = B), cut by work/r1218f/cut.py.

Ruta's notes (12-18): hook starts on «що робити, якщо ти реально хочеш зробити собі трекер
фінансів» (vibe-coder intro cut). 2-3 word subtitles (batch-1217 / reel-1218 look: Google
Sans 700, 64 px, white, soft shadow, top 1410). Use LOGOS, minimal animation: logo pills on her
chest on their words, the GitHub -> Vercel auto-update is the one "real" animation, Supabase
logo + API key card, api.monobank.ua link (her link, 12-18). Two accent zooms only.

usage: python3 build.py   (then: python3 tools/sfx.py mix 1218f)
"""
import io
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "tools"))
from gstyle import G, Words, esc  # noqa: E402

NN = "1218f"
CUT = json.load(io.open(os.path.join(ROOT, "work", "r1218f", "cut.json")))
DUR = CUT["duration"]
g = G(dur=DUR, reel=NN)

# whisper's spelling -> what she said / brand spelling (her words kept, surzhyk kept)
FIX = {
    u"гітхаб.": u"GitHub.", u"Versal,": u"Vercel,", u"Versal": u"Vercel", u"Versal.": u"Vercel.",
    u"Subabase,": u"Supabase,", u"дани": u"даних", u"абсурдно": u"абсолютно", u"обинва": u"обидва",
    u"Hosting,": u"хостинг,", u"тоді": u"тобто", u"трегер": u"трекер", u"фінацій.": u"фінансів.",
    u"фінацій": u"фінансів", u"аккаунт": u"акаунт", u"четверто,": u"четверте,", u"знімного": [u"з", u"нього"],
    u"сікрет,": u"секрет,", u"кулот": u"Claude", u"код": u"Code", u"клод": u"Claude", u"-код.": u"Code.",
    u"автоматичного": u"автоматично", u"новиця": u"оновиться", u"офіційно": u"офіційна",
    u"коли": None, (u"коли", 65.7): u"коли", u"Environmental": u"Environment", u"бачити,": u"бачити.",
    u"моя": u"–\u00a0моя", u"Ура,": u"Ура!", u"на": u"на", u"Тоді": u"тобто", u"обираєш": u"Обираєш", u"декож": u"також", u"Hosting.": u"хостинг,", u"хостинг.": u"хостинг,",
}


def load():
    raw = json.load(io.open(os.path.join(ROOT, "work", "r1218f", "plate.words.json"), encoding="utf-8"))["words"]
    m = []
    for c in raw:                       # join «API» + «-ключ», «обов» + «'язково», «вайп» + «-кодерка»
        w = c["w"].strip()
        if m and w[:1] in u"-'’" and w not in (u"-код.",):
            m[-1] = dict(m[-1], w=m[-1]["w"] + w, e=c["e"])
        elif w:
            m.append(dict(c, w=w))
    out = []
    for c in m:
        k = (c["w"], round(c["s"], 1))
        w = FIX[k] if k in FIX else FIX.get(c["w"], c["w"])
        if w is None:
            continue
        if isinstance(w, list):
            d = (c["e"] - c["s"]) / len(w)
            out += [dict(c, w=x, s=round(c["s"] + i * d, 3), e=round(c["s"] + (i + 1) * d, 3)) for i, x in enumerate(w)]
        else:
            out.append(dict(c, w=w))
    for c in out:
        c["w"] = c["w"].replace(u"вайп-", u"вайб-")
    for a, b in zip(out, out[1:]):
        a["e"] = round(max(a["s"] + 0.10, min(a["e"], b["s"] - 0.02)), 3)
    return out


CAPS = load()
W = Words(CAPS)


def _shift(n):
    """12-18 fix round: «near» times below were read off the first cut; the filler cut at
    ~50 s took 0.47 s out and the look-away cut at ~82 s another 0.53 s."""
    return n - (0.47 if n > 50.2 else 0) - (0.53 if n > 82.0 else 0)


def S(w, n):
    return W.s(w, _shift(n))


def E(w, n):
    return W.e(w, _shift(n))

# ---- 2-3 word subtitle phrases ----------------------------------------------------------
SHORT = set(u"в у з і й а та що на не я ти ми бо як до за це то або ось".split())


def phrases(ws):
    ch, cur = [], []
    for k, w in enumerate(ws):
        cur.append(w)
        txt = u" ".join(x["w"] for x in cur)
        nxt = ws[k + 1] if k + 1 < len(ws) else None
        end = (re.search(u"[.,?!…]$", w["w"]) and len(cur) >= 2) or len(cur) == 3 or len(txt) > 17 \
            or (nxt and nxt["s"] - w["e"] > 0.35)
        if re.search(u"[.?!]$", w["w"]):
            end = True
        if end and w["w"].lower() in SHORT and nxt and len(cur) < 3:
            end = False
        if end or not nxt:
            ch.append(cur)
            cur = []
    out = []
    for k, c in enumerate(ch):
        t0, t1 = c[0]["s"], c[-1]["e"] + 0.15
        if k + 1 < len(ch):
            t1 = min(t1 + 0.4, ch[k + 1][0]["s"] - 0.02)
        out.append((round(t0, 3), round(t1, 3), u" ".join(x["w"] for x in c)))
    return out


SUBS = phrases(CAPS)

F, J = [], []


def js(s):
    J.append(s)


def tile(name, size=64):
    return u'<img class="tile" src="assets/logos/%s" style="width:%dpx;height:%dpx">' % (name, size, size)


def svgmark(name, color, size=60):
    svg = io.open(os.path.join(HERE, "assets", "logos", name + ".svg"), encoding="utf-8").read()
    d = re.search(r'<path[^>]* d="([^"]+)"', svg).group(1)
    return u'<svg class="mk" width="%d" height="%d" viewBox="0 0 24 24"><path fill="%s" d="%s"/></svg>' % (size, size, color, d)


GH = svgmark("github", "#181717")
NEON = svgmark("neon", "#00C98D")
MONO = u'<img class="tile" src="assets/logos/monobank.svg" style="width:64px;height:64px">'
KEY = u'<span class="emo">🔑</span>'
LOCK = u'<span class="emo">🔒</span>'

EXTRA = u'''
    /* cover title: top band, above her head */
    /* her default cover look (12-18, grid screenshot): big bold white Google Sans, lines
       almost touching, centred because the two lines are about equal */
    #ttl { position: absolute; left: 0; width: 1080px; top: 175px; text-align: center; color: #fff;
           font-family: "Google Sans"; font-weight: 700; font-size: 176px; line-height: 150px;
           letter-spacing: -0.045em; white-space: nowrap;
           text-shadow: 0 6px 40px rgba(20,12,12,.30), 0 2px 8px rgba(20,12,12,.22); }
    #ttl .tl { display: block; }
    /* 2-3 word subtitles (batch-1217 look) */
    .sub { position: absolute; left: 30px; width: 1020px; top: 1410px; text-align: center; color: #fff;
           font-family: "Google Sans"; font-weight: 700; font-size: 64px; line-height: 80px; white-space: nowrap;
           text-shadow: 0 2px 12px rgba(0,0,0,.55); opacity: 0; visibility: hidden; }
    /* logo pills: centred on her chest, clear of the subtitle band */
    .chest { position: absolute; left: 0; right: 0; margin: auto; width: max-content; top: 1150px; }
    .pc { display: flex; align-items: center; gap: 20px; padding: 22px 36px 22px 24px; border-radius: 34px;
          background: #fff; box-shadow: 0 1px 3px rgba(36,25,25,.10), 0 10px 30px rgba(36,25,25,.16); }
    .pc .nm { font-size: 50px; font-weight: 700; color: #241919; letter-spacing: -0.02em; white-space: nowrap; }
    .pc .sb { font-size: 34px; font-weight: 500; color: #7A1424; white-space: nowrap; }
    .pc .ar { font-size: 44px; font-weight: 500; color: #9A8586; }
    .tile { border-radius: 16px; display: block; flex: none; object-fit: cover; }
    .mk { display: block; flex: none; }
    .emo { font-size: 50px; line-height: 1; }
    .row { display: flex; gap: 26px; align-items: center; }
    /* GitHub -> Vercel auto-deploy */
    .sync { display: flex; align-items: center; gap: 18px; padding: 24px 34px; border-radius: 34px; background: #fff;
            box-shadow: 0 1px 3px rgba(36,25,25,.10), 0 10px 30px rgba(36,25,25,.16); }
    .sync .side { display: flex; flex-direction: column; align-items: center; gap: 8px; }
    .sync .lb { font-size: 30px; font-weight: 700; color: #241919; }
    .sync .track { position: relative; width: 230px; height: 10px; border-radius: 5px; background: #F1E6E6; }
    .sync .fill { position: absolute; left: 0; top: 0; height: 10px; width: 230px; border-radius: 5px;
                  background: #7A1424; transform-origin: 0 50%; transform: scaleX(0); }
    .sync .dot { position: absolute; top: -9px; left: 0; width: 28px; height: 28px; border-radius: 50%;
                 background: #7A1424; box-shadow: 0 0 0 6px rgba(122,20,36,.15); }
    /* follow card: her profile screenshot + fake IG button */
    .fcard { width: 680px; padding: 20px; border-radius: 34px; background: #fff;
             box-shadow: 0 1px 3px rgba(36,25,25,.10), 0 10px 30px rgba(36,25,25,.16); }
    .fbtn { position: relative; height: 64px; margin-top: 10px; }
    .fb { position: absolute; inset: 0; border-radius: 18px; display: flex; align-items: center; justify-content: center;
          font-size: 32px; font-weight: 700; }
    .fb.on { background: #0095F6; color: #fff; }
    .fb.off { background: #EFEFEF; color: #000; }
    .tap { position: absolute; left: 50%; top: 50%; width: 120px; height: 120px; margin: -60px 0 0 -60px;
           border-radius: 50%; background: rgba(0,0,0,.35); }
    /* Vercel env vars */
    .env { width: 820px; padding: 26px 32px 30px; border-radius: 34px; background: #fff;
           box-shadow: 0 1px 3px rgba(36,25,25,.10), 0 10px 30px rgba(36,25,25,.16); }
    .env .hd { display: flex; align-items: center; gap: 18px; font-size: 40px; font-weight: 700; color: #241919; }
    .env .kv { display: flex; align-items: center; justify-content: space-between; margin-top: 18px; padding: 14px 20px;
               border-radius: 18px; background: #FFF4F3; font-size: 32px; font-weight: 500; color: #574142; }
    .env .kv b { font-family: monospace; font-size: 30px; color: #241919; letter-spacing: .02em; }
    .env .sec { display: inline-flex; align-items: center; gap: 8px; padding: 6px 16px; border-radius: 999px;
                background: #7A1424; color: #fff; font-size: 26px; font-weight: 700; }
'''

# 1 · COVER TITLE ------------------------------------------------------------------------
F.append(u'''        <div id="ttl" data-layout-allow-overlap>
          <div class="tl" data-layout-allow-overlap>трекер</div>
          <div class="tl" data-layout-allow-overlap>фінансів</div>
        </div>''')
js(u'  tl.fromTo("#ttl .tl", {autoAlpha: 0, y: 40, scale: 1.06}, {autoAlpha: 1, y: 0, scale: 1, duration: 0.34, '
   u'ease: "power3.out", stagger: 0.08}, 0.08);')
js(u'  tl.to("#ttl", {autoAlpha: 0, y: -24, duration: 0.2, ease: "power2.in"}, %.3f);' % (S(u"Розповідаю.", 5.76) - 0.05))

# CAMERA: two accents, straight in on her eyes (CHECKLIST #21) ------------------------------
js(u'  gsap.set(PUSH, {transformOrigin: "530px 790px"});')
z1, z1e = S(u"то", 22.46) - 0.04, S(u"Друге,", 23.46) - 0.02
js(u'  tl.to(PUSH, {scale: 1.14, duration: 0.5, ease: "back.out(1.2)"}, %.3f);' % z1)
js(u'  tl.set(PUSH, {scale: 1}, %.3f);' % z1e)      # lands on a jump cut
z2, z2e = S(u"Ура!", 112.32) - 0.03, S(u"На", 112.72) - 0.02
js(u'  tl.set(PUSH, {scale: 1.12}, %.3f);' % z2)     # reaction: hard punch-in
js(u'  tl.set(PUSH, {scale: 1}, %.3f);' % z2e)

# 2 · AI: ChatGPT -> Codex, Claude -> Claude Code ------------------------------------------
t_a1 = S(u"чатом", 12.04) - 0.1
t_a2 = S(u"клодом,", 15.04) - 0.1
F.append(u'''        <div id="ai1" class="chest hid"><div class="pc">%s<span class="nm">ChatGPT</span><span class="ar">→</span>%s<span class="nm">Codex</span></div></div>
        <div id="ai2" class="chest hid"><div class="pc">%s<span class="nm">Claude</span><span class="ar">→</span><span class="nm">Claude Code</span></div></div>'''
         % (tile("chatgpt.png"), tile("codex.png"), tile("claude.webp")))
js(u'  shuffle(["#ai1", "#ai2"], [%.3f, %.3f], %.3f);' % (t_a1, t_a2, E(u"любов.", 23.04) + 0.05))
g.sfx("pop", t_a1)
g.sfx("swish-whoosh", t_a2 - 0.05, db=-6)

# 3 · GitHub: repo -> New repository -> Private --------------------------------------------
t_g1 = S(u"GitHub.", 24.70) - 0.1
t_g2 = S(u"New", 30.66) - 0.1
t_g3 = S(u"Private", 34.14) - 0.1
F.append(u'''        <div id="gh1" class="chest hid"><div class="pc">%s<span class="nm">GitHub</span></div></div>
        <div id="gh2" class="chest hid"><div class="pc">%s<span class="nm">+ New repository</span></div></div>
        <div id="gh3" class="chest hid"><div class="pc">%s<span class="nm">Private</span></div></div>'''
         % (GH, GH, LOCK))
js(u'  shuffle(["#gh1", "#gh2", "#gh3"], [%.3f, %.3f, %.3f], %.3f);' % (t_g1, t_g2, t_g3, E(u"репозиторій.", 35.24) + 0.15))
g.sfx("pop", t_g1)
g.sfx("click", t_g2 + 0.05)
g.sfx("click", t_g3 + 0.05)

# 4 · DATABASE: Supabase or Neon, then Supabase + API key -----------------------------------
t_sb = S(u"Supabase,", 41.76) - 0.1
t_ne = S(u"Neon.", 42.46) - 0.1
F.append(u'''        <div id="db" class="chest row" style="top:1160px">
          <div id="db1" class="pc hid">%s<span class="nm">Supabase</span></div>
          <div id="db2" class="pc hid">%s<span class="nm">Neon</span></div>
        </div>''' % (tile("supabase.jpg"), NEON))
js(u'  pop("#db1", %.3f); pop("#db2", %.3f);' % (t_sb, t_ne))
js(u'  sink("#db", %.3f);' % (E(u"тарифи.", 46.24) + 0.1))
g.sfx("pop", t_sb)
g.sfx("pop", t_ne, db=-2)
t_key = S(u"зберігаєш", 50.74) - 0.1
F.append(u'''        <div id="key" class="chest hid"><div class="pc">%s%s<span class="nm">API ключ</span>%s</div></div>'''
         % (tile("supabase.jpg"), NEON, KEY))
js(u'  pop("#key", %.3f);' % t_key)
js(u'  sink("#key", %.3f);' % (E(u"API-ключ.", 52.2) + 0.35))
g.sfx("pop", t_key)

# 5 · HOSTING: Vercel, then GitHub -> Vercel updates by itself -------------------------------
t_vc = S(u"Vercel,", 59.84) - 0.1
F.append(u'''        <div id="vc" class="chest hid"><div class="pc">%s<span class="nm">Vercel</span></div></div>''' % tile("vercel.png"))
js(u'  pop("#vc", %.3f);' % t_vc)
js(u'  sink("#vc", %.3f);' % (E(u"проєкт.", 65.32) - 0.05))
g.sfx("pop", t_vc)


def sync(i, t0, t1):
    """GitHub tile, a dot runs along the track, Vercel tile pulses: the push deploys itself."""
    F.append(u'''        <div id="sy%d" class="chest hid"><div class="sync">
          <div class="side">%s<span class="lb">GitHub</span></div>
          <div class="track"><div class="fill"></div><div class="dot"></div></div>
          <div class="side vside">%s<span class="lb">Vercel</span></div>
        </div></div>''' % (i, svgmark("github", "#181717", 72), tile("vercel.png", 72)))
    js(u'  pop("#sy%d", %.3f);' % (i, t0))
    for k in range(2):
        a = t0 + 0.45 + k * 1.5
        js(u'  tl.fromTo("#sy%d .fill", {scaleX: 0}, X({scaleX: 1, duration: .7, ease: "power1.inOut"}), %.3f);' % (i, a))
        js(u'  tl.fromTo("#sy%d .dot", {x: 0}, X({x: 202, duration: .7, ease: "power1.inOut"}), %.3f);' % (i, a))
        js(u'  tl.fromTo("#sy%d .vside", {scale: 1}, X({scale: 1.14, duration: .16, yoyo: true, repeat: 1, ease: "power2.out"}), %.3f);'
           % (i, a + 0.7))
        g.sfx("click", a + 0.7, db=-4)
    js(u'  sink("#sy%d", %.3f);' % (i, t1))


sync(1, S(u"GitHub,", 66.88) - 0.15, E(u"власноруч.", 70.82) + 0.15)

# 6 · BANK: monobank -> api.monobank.ua (her link) ------------------------------------------
t_mb = S(u"Monobank-ом", 74.28) - 0.1
t_url = S(u"ось", 76.70) - 0.1
F.append(u'''        <div id="mb1" class="chest hid"><div class="pc">%s<span class="nm">monobank</span></div></div>
        <div id="mb2" class="chest hid"><div class="pc">%s<span class="nm">api.monobank.ua</span>%s</div></div>'''
         % (MONO, MONO, KEY))
js(u'  shuffle(["#mb1", "#mb2"], [%.3f, %.3f], %.3f);' % (t_mb, t_url, E(u"дані.", 81.74) + 0.15))
g.sfx("pop", t_mb)
g.sfx("click", t_url + 0.05)

# 7 · VERCEL ENV VARS: keys saved as secrets ----------------------------------------------
t_env = S(u"Vercel,", 85.22) - 0.1
t_ev = S(u"Environment", 87.16) - 0.1
t_kv = S(u"API-ключі,", 89.86) - 0.1
t_sec = S(u"секрет,", 92.92) - 0.1
F.append(u'''        <div id="env" class="chest env hid" style="top:1060px">
          <div class="hd">%s<span>Environment Variables</span></div>
          <div class="kv kv1"><b>SUPABASE_KEY</b><span class="sec s1">%s secret</span></div>
          <div class="kv kv2"><b>MONOBANK_TOKEN</b><span class="sec s2">%s secret</span></div>
        </div>''' % (tile("vercel.png", 56), LOCK.replace(u'class="emo"', u'style="font-size:24px"'),
                     LOCK.replace(u'class="emo"', u'style="font-size:24px"')))
js(u'  gsap.set("#env .kv, #env .sec", {autoAlpha: 0});')
js(u'  pop("#env", %.3f);' % t_ev)
js(u'  tl.fromTo("#env .kv1", {autoAlpha: 0, y: 20}, X({autoAlpha: 1, y: 0, duration: .35, ease: "power2.out"}), %.3f);' % t_kv)
js(u'  tl.fromTo("#env .kv2", {autoAlpha: 0, y: 20}, X({autoAlpha: 1, y: 0, duration: .35, ease: "power2.out"}), %.3f);' % (t_kv + 0.35))
js(u'  tl.fromTo("#env .sec", {autoAlpha: 0, scale: .6}, X({autoAlpha: 1, scale: 1, duration: .4, ease: POP, stagger: .12}), %.3f);' % t_sec)
js(u'  sink("#env", %.3f);' % (E(u"побачив.", 94.22) + 0.1))
g.sfx("pop", t_ev)
g.sfx("key-mech", t_kv + 0.05, db=-4)
g.sfx("key-mech", t_kv + 0.40, db=-4)
g.sfx("click", t_sec + 0.05)
_ = t_env

# 8 · CLAUDE CODE does it, GitHub -> Vercel again --------------------------------------------
t_cc = S(u"Claude", 96.18) - 0.1
F.append(u'''        <div id="cc" class="chest hid"><div class="pc">%s<span class="nm">Claude Code</span></div></div>''' % tile("claude.webp"))
js(u'  pop("#cc", %.3f);' % t_cc)
js(u'  sink("#cc", %.3f);' % (E(u"бачити.", 103.92) + 0.1))
g.sfx("pop", t_cc)
sync(2, S(u"GitHub,", 106.58) - 0.2, E(u"фінансів.", 111.46) + 0.1)
g.sfx("sparkle", S(u"Ура!", 112.32) - 0.02, db=-3)

# 9 · TIME: an hour, maybe two ------------------------------------------------------------
t_h = S(u"година,", 113.80) - 0.1
F.append(u'''        <div id="hr" class="chest hid"><div class="pc"><span class="emo">⏱</span><span class="nm">1–2 години</span></div></div>''')
js(u'  pop("#hr", %.3f);' % t_h)
js(u'  sink("#hr", %.3f);' % (E(u"розбираєшся.", 116.42) + 0.15))
g.sfx("pop", t_h)

# 10 · FOLLOW: her profile screenshot at mic level, a fake Follow button clicked -> Following
t_f = S(u"А", 123.46) - 0.1
t_click = W.s(u"підпишись.", 124.2)
F.append(u'''        <div id="fol" class="chest hid" style="top:1050px"><div class="fcard">
          <img src="assets/profile.jpg" style="width:640px;display:block;border-radius:18px">
          <div class="fbtn"><div class="fb on">Follow</div><div class="fb off">Following ⌄</div><div class="tap"></div></div>
        </div></div>''')
js(u'  gsap.set("#fol .off, #fol .tap", {autoAlpha: 0});')
js(u'  pop("#fol", %.3f);' % t_f)
js(u'  tl.fromTo("#fol .tap", {autoAlpha: .55, scale: .2}, X({autoAlpha: 0, scale: 1.6, duration: .45, ease: "power2.out"}), %.3f);' % t_click)
js(u'  tl.fromTo("#fol .fbtn", {scale: 1}, X({scale: .94, duration: .08, yoyo: true, repeat: 1, ease: "power2.out"}), %.3f);' % t_click)
js(u'  tl.set("#fol .on", {autoAlpha: 0}, %.3f); tl.set("#fol .off", {autoAlpha: 1}, %.3f);' % (t_click + 0.08, t_click + 0.08))
g.sfx("pop", t_f)
g.sfx("click", t_click)

# ---- subtitles --------------------------------------------------------------------------
for i, (a, b, t) in enumerate(SUBS):
    F.append(u'        <div class="sub" id="s%d">%s</div>' % (i, esc(t)))
    js(u'  tl.set("#s%d", {autoAlpha: 1}, %.3f); tl.set("#s%d", {autoAlpha: 0}, %.3f);' % (i, a, i, b))


def main():
    io.open(os.path.join(ROOT, "work", "r1218f", "captions.json"), "w", encoding="utf-8").write(
        json.dumps({"words": CAPS, "subs": SUBS}, ensure_ascii=False, indent=0))
    for a, b, t in SUBS:
        print(u"%6.2f %6.2f  %s" % (a, b, t))
    doc = g.document(title=u"Reel 1218f — свій трекер фінансів", plate="assets/base.mp4",
                     front="\n".join(F), js="\n".join(J), chunks=(), extra_css=EXTRA, push=False)
    doc = doc.replace("https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/gsap.min.js", "assets/js/gsap.min.js")
    g.write(HERE, doc)
    print("DUR %.3f  %d subs, %d sfx cues" % (DUR, len(SUBS), len(g.cues)))


main()
