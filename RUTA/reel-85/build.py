# -*- coding: utf-8 -*-
"""Reel 85 — «30 ПРАВИЛ AI-МОНТАЖУ». Raw 20261215_130739.

List format (work/b1215/LIST-FORMAT.md, same build as reel 74 after Ruta's 12-16
notes): the white title and all 30 empty numbers are on screen from frame 0; each
rule types in next to its number on the frame she says it and stays (mechanical
key click per rule). Most rules get a small literal illustration in one slot,
centred on her chest; three are drawn on the video itself (safe zone, image past
the edge, face box). Memes 07 and 51 beside her head. CTA pill on her chest at
the end. Captions blacked out: the list says what she says (STYLE §2b.1).

usage: python3 build.py   (then: python3 tools/sfx.py mix 85)
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "tools"))
from gstyle import G, Words, load_caps, esc, mark  # noqa: E402

NN = "85"
DUR = 53.717           # (1612 plate frames - 0.5) / 30
g = G(dur=DUR, reel=NN)

FIX = {
    u"Обирати": u"Обрати",                       # she says «Обрати» (re-heard)
    u"такс": u"текст",
    u"два": u"2–3", u"три": None,
    u"Байстекс": u"Весь текст", u"теків": u"тільки",
    (u"з", 14.4): u"зверху", u"верпи": None,
    u"займається": u"з анімацією", u"ізнизу.": u"знизу.",
    u"й підборіддя": u"і підборіддя",
    u"про": u"Прев'ю", u"в'юснв": u"в", u"щопшочок.": u"щоб швидше.",
    u"Много": u"Монтувати", u"бачу,": u"тільки", u"цілкенові": u"нові",
    u"подобтему.": u"фото в тему.",
    u"Стересивих": u"Стиль з твоїх", u"рапронтів!": u"референсів.",
    u"РЄС.": u"рілс.", u"в репозиторі.": u"в репозиторій.",
}
CAPS = load_caps(NN, FIX)
W = Words(CAPS)
S, E = W.s, W.e

F, J = [], []


def js(s):
    J.append(s)


# the 30 rules: list text (her script, in the words she said) + first word / near time
RULES = [
    (u"Вирізати паузи", u"Вирізати", 0.0),
    (u"Вирізати підготовку перед зйомкою", u"Вирізати", 1.16),
    (u"Обрати кращий кадр", u"Обрати", 3.2),
    (u"Не скорочувати текст без дозволу", u"Не", 4.5),
    (u"Перевіряти, чи дивишся в камеру", u"Перевіряти,", 6.74),
    (u"Субтитри по 2–3 слова", u"Субтитри", 8.13),
    (u"Весь текст тільки в сейф-зоні", u"Весь текст", 9.93),
    (u"Картинки можуть виходити за край", u"Картинки", 11.73),
    (u"Анімація зверху над головою", u"Анімація", 13.63),
    (u"Плашка з анімацією знизу", u"Плашка", 15.6),
    (u"Повний екран для складних схем", u"Повний", 17.17),
    (u"Анімації ілюструють те, що ти кажеш", u"Анімації", 18.96),
    (u"Нічого не закриває обличчя", u"Нічого", 21.23),
    (u"Голова і підборіддя не обрізані", u"Голова", 23.03),
    (u"Перевірка кожної сцени в кінці", u"Перевірка", 25.13),
    (u"Спершу прев'ю на 15 секунд", u"Спершу", 27.09),
    (u"Прев'ю в 720p, щоб швидше", u"Прев'ю", 29.1),
    (u"Монтувати тільки нові відео", u"Монтувати", 31.83),
    (u"Меми з папки з описом емоцій", u"Меми", 33.63),
    (u"Гарні відео-вставки", u"Гарні", 35.6),
    (u"Скріншоти і фото в тему", u"Скріншоти", 37.12),
    (u"Монтувати відео будь-якою мовою", u"Монтувати", 38.8),
    (u"Самостійно шукати логотипи", u"Самостійно", 40.92),
    (u"Малювати графіки", u"Малювати", 42.67),
    (u"Кольори бренду", u"Кольори", 43.92),
    (u"Шрифти бренду", u"Шрифти", 44.86),
    (u"Стиль з твоїх референсів", u"Стиль з твоїх", 46.03),
    (u"Окрема папка під кожен бренд", u"Окрема", 47.6),
    (u"Новий стиль за посиланням на рілс", u"Новий", 49.47),
    (u"Глобальні правки зберігати в репозиторій", u"і", 51.47),
]
T = [S(w, t) for _, w, t in RULES]
CTA = T[29] + 0.45                         # no CTA spoken: the pill comes in on rule 30
g.cta_start = T[29]
BLACKOUT = [(0.0, DUR)]                    # every rule types in as she says it (STYLE §2b.1)
PUSHY = 200                                # her plate sits lower: the list above her head
R, K = "#7A1424", "#241919"

EXTRA = u"""
    #root { background: #646562; }   /* the px the push uncovers, under IG's top bar */
    #shade { position: absolute; left: 0; top: 0; width: 1080px; height: 1120px;
             background: linear-gradient(to bottom, rgba(12,10,10,.58) 0, rgba(12,10,10,.48) 480px,
                                         rgba(12,10,10,.22) 880px, rgba(12,10,10,0) 1120px); }
    .ls { color: #fff; text-shadow: 0 2px 4px rgba(0,0,0,.55), 0 0 18px rgba(0,0,0,.35); }
    #ttl { position: absolute; left: 0; width: 1080px; top: 284px; text-align: center;
           font-size: 70px; font-weight: 700; letter-spacing: -0.025em; line-height: 1; }
    #sub { position: absolute; left: 0; width: 1080px; top: 370px; text-align: center;
           font-size: 33px; font-weight: 400; }
    #sub b { font-weight: 700; }
    .col { position: absolute; top: 436px; width: 318px; }
    .it { position: relative; height: 50px; font-size: 20px; line-height: 23px; display: flex; }
    .it .n { width: 34px; text-align: right; font-weight: 700; flex: none; }
    .it .tx { position: relative; margin-left: 8px; font-weight: 500; flex: 1; min-width: 0; }
    .it .hl { position: absolute; left: -8px; right: -4px; top: -3px; bottom: -3px; border-radius: 14px;
              background: #7A1424; opacity: 0; box-shadow: 0 4px 14px rgba(122,20,36,.35); }
    .it .tx s { text-decoration: none; position: relative; }

    /* the one illustration slot: on her chest, centred under her face (Ruta 12-16, as reel 74) */
    .ill { position: absolute; left: 0; right: 0; margin: 0 auto; width: fit-content; top: 1428px;
           background: #fff; border-radius: 36px; color: #241919;
           box-shadow: 0 1px 3px rgba(36,25,25,.12), 0 12px 34px rgba(20,12,12,.30); }
    .sq { width: 200px; height: 180px; display: flex; align-items: center; justify-content: center; }
    .wide { height: 120px; padding: 0 40px; display: flex; align-items: center; justify-content: center; gap: 18px;
            font-size: 44px; font-weight: 700; }
    .chip { font-size: 40px; font-weight: 700; background: #7A1424; color: #fff; border-radius: 22px; padding: 10px 22px; }
    .sw { width: 64px; height: 64px; border-radius: 18px; display: block; }
    .lg svg { fill: #241919; }
    .cta { flex-direction: column; gap: 4px; padding: 22px 52px; white-space: nowrap; left: 0; right: 0;
           margin: 0 auto; width: max-content; top: 1428px; }
    .cta b { font-weight: 700; font-size: 46px; } .cta span { font-size: 30px; opacity: .92; }

    /* drawn on the video */
    #safe { position: absolute; left: 40px; top: 250px; width: 1000px; height: 1286px; border-radius: 34px;
            border: 6px dashed #fff; box-shadow: 0 0 0 2400px rgba(122,20,36,.42); }
    #safe i { position: absolute; left: 0; right: 0; margin: 0 auto; width: max-content; bottom: 34px; font-style: normal; }
    #edge { position: absolute; left: 850px; top: 1040px; width: 330px; height: 240px; border-radius: 28px;
            overflow: hidden; background: linear-gradient(160deg, #DEBFBF, #7A1424);
            box-shadow: 0 12px 34px rgba(20,12,12,.35); border: 8px solid #fff; }
    #face { position: absolute; left: 370px; top: 1030px; width: 340px; height: 420px; border-radius: 44px;
            border: 7px solid #fff; box-shadow: 0 0 0 3px rgba(122,20,36,.6), 0 8px 30px rgba(0,0,0,.25); }
    #face b { position: absolute; right: -30px; top: -30px; width: 70px; height: 70px; border-radius: 50%;
              background: #7A1424; border: 5px solid #fff; display: flex; align-items: center; justify-content: center; }

    /* memes beside her head, left of it */
    .meme.r { left: 40px; top: 960px; width: 270px; height: 360px; }
"""

# ---------------------------------------------------------------- the list (frame 0)
F.append(u'        <div id="shade"></div>')
F.append(u'        <div id="ttl" class="ls">30 ПРАВИЛ AI-МОНТАЖУ</div>')
F.append(u'        <div id="sub" class="ls">щоб <b>Claude</b> монтував <b>вдвічі швидше</b></div>')
for c, x in enumerate((52, 372, 692)):
    rows = []
    for i in range(c * 10, c * 10 + 10):
        chars = u"".join(u'<s class="hid">%s</s>' % esc(ch) for ch in RULES[i][0])
        rows.append(u'<div class="it"><span class="n">%d.</span><span class="tx" id="tx%d"><i class="hl" id="hl%d"></i>%s</span></div>'
                    % (i + 1, i, i, chars))
    F.append(u'        <div class="col ls" style="left:%dpx">\n          %s\n        </div>' % (x, u"\n          ".join(rows)))

for i, t in enumerate(T):
    t0 = max(0.0, t + 0.05) if i else 0.0
    nxt = T[i + 1] if i < 29 else DUR
    js(u'  (function () { var c = document.querySelectorAll("#tx%d s");'
       u' for (var k = 0; k < c.length; k++) tl.set(c[k], {autoAlpha: 1}, %.3f + k * .018); })();' % (i, t0))
    js(u'  tl.fromTo("#hl%d", {opacity: 0, scale: .8}, X({opacity: 1, scale: 1, duration: .22, ease: POP}), %.3f);'
       u' tl.to("#hl%d", {opacity: 0, duration: .3}, %.3f);' % (i, t0, i, min(t0 + 0.9, nxt - 0.35)))
    if i:
        g.sfx("key-mech", t0, db=-3)

js(u'  tl.set(PUSH, {y: %d}, 0);' % PUSHY)

# ---------------------------------------------------------------- illustrations
END = [T[i + 1] - 0.12 for i in range(29)] + [DUR]


def card(i, cls, inner, style="", sound="pop"):
    """Rule i's illustration in the chest slot: pops in on her word, out before the next."""
    F.append(u'        <div id="il%d" class="ill %s hid"%s>%s</div>' % (i, cls, (' style="%s"' % style) if style else "", inner))
    if i == 0:
        js(u'  tl.set("#il0", {autoAlpha: 1}, 0);')
    else:
        js(u'  pop("#il%d", %.3f, .45);' % (i, T[i] + 0.05))
        if sound:
            g.sfx(sound, T[i] + 0.05, db=-4)
    js(u'  out("#il%d", %.3f);' % (i, END[i] - 0.25))


def svg(w, h, body):
    return (u'<svg width="%d" height="%d" viewBox="0 0 %d %d" fill="none" stroke-linecap="round" '
            u'stroke-linejoin="round">%s</svg>' % (w, h, w, h, body))


V = {"K": K, "R": R}

# 1 Вирізати паузи — a waveform whose flat pause collapses
card(0, "sq", svg(220, 120, u'<g stroke="%(K)s" stroke-width="9"><path d="M14 56 V64 M30 40 V80 M46 26 V94 M62 46 V74"/></g>'
                  u'<path id="gap" d="M80 60 H140" stroke="#DEBFBF" stroke-width="9" stroke-dasharray="2 14"/>'
                  u'<g id="wr" stroke="%(K)s" stroke-width="9"><path d="M158 34 V86 M174 18 V102 M190 44 V76 M206 56 V64"/></g>' % V),
     "width:250px")
js(u'  tl.to("#gap", {opacity: 0, duration: .2}, .45); tl.to("#wr", {x: -64, duration: .35, ease: "power3.inOut"}, .5);')
# 2 Вирізати підготовку — a clapperboard, crossed out
card(1, "sq", svg(170, 160, u'<rect x="18" y="60" width="134" height="84" rx="12" fill="%(K)s"/>'
                  u'<path d="M18 46 L148 26 L152 46 L22 64 Z" fill="%(K)s"/>'
                  u'<path d="M46 42 L58 58 M84 36 L96 52 M120 31 L132 47" stroke="#fff" stroke-width="7"/>'
                  u'<path id="x1" d="M30 30 L140 140 M140 30 L30 140" stroke="%(R)s" stroke-width="14"/>' % V))
js(u'  tl.set("#x1", {strokeDasharray: 320, strokeDashoffset: 320}, 0);'
   u' tl.to("#x1", {strokeDashoffset: 0, duration: .4, ease: "power2.out"}, %.3f);' % (T[1] + 0.4))
# 3 Обрати кращий кадр — three frames, the middle one picked
card(2, "", u'<div style="display:flex;gap:14px;padding:26px 28px">%s</div>' % u"".join(
    u'<i id="fr%d" style="display:block;width:74px;height:110px;border-radius:14px;background:#EFE3E3;border:5px solid #EFE3E3"></i>' % k
    for k in range(3)))
js(u'  tl.to("#fr1", {borderColor: "%s", backgroundColor: "#DEBFBF", scale: 1.12, duration: .3, ease: POP}, %.3f);' % (R, T[2] + 0.45))
g.sfx("key-mech", T[2] + 0.45, db=-6)
# 4 Не скорочувати текст — text lines under a padlock
card(3, "sq", svg(210, 160, u'<path d="M20 40 H150 M20 76 H170 M20 112 H120" stroke="#DEBFBF" stroke-width="14"/>'
                  u'<g id="lk"><path d="M144 96 V82 a20 20 0 0 1 40 0 V96" stroke="%(K)s" stroke-width="9"/>'
                  u'<rect x="130" y="94" width="68" height="56" rx="12" fill="%(R)s"/></g>' % V))
js(u'  pop("#lk", %.3f, .4);' % (T[3] + 0.35))
# 5 Перевіряти, чи дивишся в камеру — an eye that turns to look at you
card(4, "sq", svg(200, 130, u'<path d="M10 65 C 50 10, 150 10, 190 65 C 150 120, 50 120, 10 65 Z" stroke="%(K)s" stroke-width="9" fill="#fff"/>'
                  u'<g id="pu"><circle cx="100" cy="65" r="28" fill="%(K)s"/><circle cx="110" cy="56" r="8" fill="#fff"/></g>' % V))
js(u'  tl.fromTo("#pu", {x: -40}, X({x: 0, duration: .45, ease: POP}), %.3f);' % (T[4] + 0.4))
# 6 Субтитри по 2–3 слова — a subtitle pill, swapping chunks of 2-3 words
card(5, "wide", u'<span id="s1">Субтитри по</span><span id="s2" style="position:absolute;opacity:0">2–3 слова</span>')
js(u'  tl.to("#s1", {opacity: 0, duration: .12}, %(t).3f); tl.to("#s2", {opacity: 1, duration: .12}, %(t).3f);' % {"t": T[5] + 0.75})
# 7 Весь текст тільки в сейф-зоні — the IG safe zone on her frame
F.append(u'        <div id="safe" class="hid"><i class="chip">сейф-зона</i></div>')
js(u'  fadein("#safe", %.3f, .25); tl.to("#safe", {autoAlpha: 0, duration: .25}, %.3f);' % (T[6] + 0.05, END[6] - 0.25))
g.sfx("whoosh-short", T[6] + 0.05, db=-6)
# 8 Картинки можуть виходити за край — a picture sliding past the right edge
F.append(u'        <div id="edge" class="hid">%s</div>' % svg(330, 240, u'<circle cx="250" cy="70" r="28" fill="#fff"/>'
                                                              u'<path d="M0 240 L110 110 L190 200 L240 150 L330 240 Z" fill="#fff" opacity=".85"/>'))
js(u'  tl.fromTo("#edge", {autoAlpha: 0, x: 260, rotation: 8}, X({autoAlpha: 1, x: 0, rotation: 4, duration: .5, ease: POP}), %.3f);'
   u' tl.to("#edge", {x: 300, autoAlpha: 0, duration: .3, ease: "power2.in"}, %.3f);' % (T[7] + 0.05, END[7] - 0.3))
g.sfx("whoosh-short", T[7] + 0.05, db=-6)
# 9 Анімація зверху над головою — a star bouncing over a head
card(8, "sq", svg(170, 170, u'<circle cx="85" cy="112" r="30" fill="%(K)s"/><path d="M36 170 C 36 140, 134 140, 134 170 Z" fill="%(K)s"/>'
                  u'<path id="st" d="M85 8 L95 32 L120 34 L101 50 L107 74 L85 61 L63 74 L69 50 L50 34 L75 32 Z" fill="%(R)s"/>' % V))
js(u'  tl.fromTo("#st", {y: 16}, X({y: 0, duration: .4, ease: "back.out(3)", repeat: 1, yoyo: true}), %.3f);' % (T[8] + 0.35))
# 10 Плашка з анімацією знизу — a lower-third bar rising into the frame
card(9, "", u'<div style="width:220px;height:170px;position:relative;overflow:hidden;border-radius:28px;background:#EFE3E3">'
     u'<i id="lt" style="position:absolute;left:20px;right:20px;bottom:20px;height:46px;border-radius:14px;background:%s;display:block"></i></div>' % R,
     "padding:12px")
js(u'  tl.fromTo("#lt", {y: 90}, X({y: 0, duration: .45, ease: POP}), %.3f);' % (T[9] + 0.3))
# 11 Повний екран для складних схем — a small scheme that fills the card
card(10, "sq", svg(220, 160, u'<rect x="10" y="14" width="64" height="44" rx="10" fill="%(K)s"/>'
                   u'<rect x="146" y="14" width="64" height="44" rx="10" fill="%(K)s"/>'
                   u'<rect x="78" y="104" width="64" height="44" rx="10" fill="%(R)s"/>'
                   u'<path id="ar" d="M74 36 H146 M42 58 L94 104 M178 58 L126 104" stroke="%(K)s" stroke-width="6"/>' % V),
     "width:250px")
js(u'  tl.set("#ar", {strokeDasharray: 240, strokeDashoffset: 240}, 0); tl.to("#ar", {strokeDashoffset: 0, duration: .5}, %.3f);'
   u' tl.to("#il10", {scale: 1.2, duration: .4, ease: POP}, %.3f);' % (T[10] + 0.3, T[10] + 0.9))
# 12 Анімації ілюструють те, що ти кажеш — a speech bubble that turns into a picture
card(11, "sq", svg(200, 160, u'<path d="M20 20 H180 a14 14 0 0 1 14 14 V100 a14 14 0 0 1 -14 14 H80 L44 146 V114 H20 '
                   u'a14 14 0 0 1 -14 -14 V34 a14 14 0 0 1 14 -14 Z" fill="%(K)s"/>'
                   u'<g id="bt"><path d="M40 52 H160 M40 82 H120" stroke="#fff" stroke-width="10"/></g>'
                   u'<g id="bp" opacity="0"><circle cx="146" cy="46" r="12" fill="#fff"/>'
                   u'<path d="M26 106 L80 50 L116 90 L134 72 L178 106 Z" fill="#DEBFBF"/></g>' % V))
js(u'  tl.to("#bt", {opacity: 0, duration: .15}, %(t).3f); tl.to("#bp", {opacity: 1, duration: .25}, %(t).3f);' % {"t": T[11] + 0.9})
# 13 Нічого не закриває обличчя — a clear box around her face
F.append(u'        <div id="face" class="hid"><b>%s</b></div>' % svg(40, 40, u'<path d="M8 21 L17 30 L33 11" stroke="#fff" stroke-width="7"/>'))
js(u'  pop("#face", %.3f, .45); out("#face", %.3f);' % (T[12] + 0.05, END[12] - 0.25))
g.sfx("pop", T[12] + 0.05, db=-4)
# 14 Голова і підборіддя не обрізані — a whole head inside the crop corners
card(13, "sq", svg(170, 180, u'<path d="M14 46 V14 H46 M124 14 H156 V46 M14 134 V166 H46 M156 134 V166 H124" stroke="%(R)s" stroke-width="9"/>'
                   u'<circle cx="85" cy="72" r="32" fill="%(K)s"/><path d="M40 150 C 42 116, 128 116, 130 150 Z" fill="%(K)s"/>' % V))
# 15 Перевірка кожної сцени в кінці — three scenes ticked off
card(14, "", u'<div style="padding:22px 30px">%s</div>' % u"".join(
    u'<div style="display:flex;align-items:center;gap:16px;height:46px"><i style="display:block;width:120px;height:16px;border-radius:8px;background:#EFE3E3"></i>'
    u'<svg id="tk%d" width="40" height="40" viewBox="0 0 40 40" fill="none"><path d="M6 21 L16 31 L34 9" stroke="%s" stroke-width="7" '
    u'stroke-linecap="round" stroke-linejoin="round"/></svg></div>' % (k, R) for k in range(3)))
for k in range(3):
    js(u'  tl.fromTo("#tk%d", {autoAlpha: 0, scale: 0}, X({autoAlpha: 1, scale: 1, duration: .3, ease: POP}), %.3f);' % (k, T[14] + 0.4 + k * 0.3))
    g.sfx("key-mech", T[14] + 0.4 + k * 0.3, db=-7)
# 16 Спершу прев'ю на 15 секунд — a play button with 0:15
card(15, "wide", svg(70, 70, u'<circle cx="35" cy="35" r="33" fill="%(R)s"/><path d="M28 22 L50 35 L28 48 Z" fill="#fff"/>' % V) + u'<span>0:15</span>')
# 17 Прев'ю в 720p, щоб швидше — the 720p badge with a bolt
card(16, "wide", u'<span class="chip">720p</span>' + svg(46, 70, u'<path d="M30 2 L4 40 H22 L16 68 L42 28 H24 Z" fill="%(K)s"/>' % V))
# 18 Монтувати тільки нові відео — a clip with a NEW badge
card(17, "wide", svg(90, 70, u'<rect x="2" y="6" width="62" height="58" rx="12" fill="%(K)s"/><path d="M66 24 L88 12 V58 L66 46 Z" fill="%(K)s"/>' % V)
     + u'<span class="chip" style="font-size:30px">NEW</span>')
# 19 Меми з папки з описом емоцій — a folder with a face on it
card(18, "sq", svg(180, 150, u'<path d="M10 30 a10 10 0 0 1 10 -10 H66 L82 36 H160 a10 10 0 0 1 10 10 V128 a10 10 0 0 1 -10 10 H20 '
                   u'a10 10 0 0 1 -10 -10 Z" fill="%(R)s"/><circle cx="72" cy="78" r="7" fill="#fff"/><circle cx="108" cy="78" r="7" fill="#fff"/>'
                   u'<path d="M66 100 C 80 116, 100 116, 114 100" stroke="#fff" stroke-width="7"/>' % V))
# 20 Гарні відео-вставки — a film strip rolling by
HOLES = u"".join(u'<rect x="%d" y="6" width="10" height="10" rx="2" fill="#fff"/><rect x="%d" y="104" width="10" height="10" rx="2" fill="#fff"/>'
                 % (x, x) for x in range(12, 300, 26))
card(19, "", svg(300, 120, u'<rect x="0" y="0" width="300" height="120" rx="16" fill="%(K)s"/>' % V + HOLES
                 + u'<rect x="18" y="26" width="64" height="68" rx="8" fill="#DEBFBF"/><rect x="93" y="26" width="64" height="68" rx="8" fill="%(R)s"/>'
                   u'<rect x="168" y="26" width="64" height="68" rx="8" fill="#DEBFBF"/><rect x="243" y="26" width="64" height="68" rx="8" fill="%(R)s"/>' % V),
     "padding:22px;width:250px;overflow:hidden")
js(u'  tl.fromTo("#il19 svg", {x: 0}, X({x: -50, duration: 1.3, ease: "none"}), %.3f);' % (T[19] + 0.05))
# 21 Скріншоти і фото в тему — a phone screenshot and a photo
card(20, "wide", svg(70, 120, u'<rect x="4" y="4" width="62" height="112" rx="14" stroke="%(K)s" stroke-width="7"/>'
                     u'<path d="M18 30 H52 M18 48 H44 M18 66 H52" stroke="#DEBFBF" stroke-width="8"/>' % V)
     + svg(120, 96, u'<rect x="2" y="2" width="116" height="92" rx="14" fill="#DEBFBF"/><circle cx="88" cy="28" r="11" fill="#fff"/>'
                    u'<path d="M2 94 L46 46 L78 80 L94 66 L118 90 V94 Z" fill="%(R)s"/>' % V),
     "height:160px")
# 22 Монтувати відео будь-якою мовою — language chips
card(21, "wide", u"".join(u'<span class="chip" style="font-size:34px%s">%s</span>' % ("" if k == 1 else ";background:#EFE3E3;color:#241919", l)
                          for k, l in enumerate([u"EN", u"UA", u"ES"])))
# 23 Самостійно шукати логотипи — logos under a sliding magnifier
card(22, "wide lg", u"".join(mark(s, 62) for s in ("claude", "canva", "figma", "notion"))
     + u'<span id="mg" style="position:absolute;left:30px;top:22px">%s</span>'
     % svg(96, 96, u'<circle cx="40" cy="40" r="30" stroke="%(R)s" stroke-width="9" fill="rgba(255,255,255,.25)"/>'
                   u'<path d="M62 62 L88 88" stroke="%(R)s" stroke-width="11"/>' % V),
     "height:140px")
js(u'  tl.fromTo("#mg", {x: 0}, X({x: 240, duration: 1.0, ease: "power2.inOut"}), %.3f);' % (T[22] + 0.2))
# 24 Малювати графіки — bars growing
card(23, "sq", svg(200, 150, u"".join(
    u'<rect x="%d" y="%d" width="34" height="%d" rx="8" fill="%s"/>' % (20 + k * 46, 140 - h, h, R if k == 3 else K)
    for k, h in enumerate([50, 80, 66, 126])) + u'<path d="M8 142 H192" stroke="#DEBFBF" stroke-width="6"/>'))
js(u'  tl.fromTo("#il23 rect", {scaleY: 0, transformOrigin: "50%% 100%%"}, X({scaleY: 1, duration: .45, stagger: .08, ease: POP}), %.3f);' % (T[23] + 0.15))
# 25 Кольори бренду — her swatches
card(24, "wide", u"".join(u'<i class="sw" style="background:%s;%s"></i>' % (c, "border:3px solid #DEBFBF" if c == "#FFFFFF" else "")
                          for c in ("#7A1424", "#241919", "#DEBFBF", "#FFFFFF")))
js(u'  tl.fromTo("#il24 .sw", {scale: 0}, X({scale: 1, duration: .3, stagger: .07, ease: POP}), %.3f);' % (T[24] + 0.12))
# 26 Шрифти бренду — Aa
card(25, "sq", u'<span style="font-size:110px;font-weight:700;letter-spacing:-0.03em">A<span style="color:%s;font-weight:400">a</span></span>' % R)
# 27 Стиль з твоїх референсів — a 2x2 moodboard
card(26, "", u'<div style="display:grid;grid-template-columns:repeat(2,80px);gap:12px;padding:22px">%s</div>' % u"".join(
    u'<i style="display:block;height:80px;border-radius:14px;background:%s"></i>' % c for c in ("#DEBFBF", R, K, "#EFE3E3")))
js(u'  tl.fromTo("#il26 i", {scale: 0}, X({scale: 1, duration: .3, stagger: .07, ease: POP}), %.3f);' % (T[26] + 0.12))
# 28 Окрема папка під кожен бренд — three folders
FOLD = u'<path d="M4 16 a8 8 0 0 1 8 -8 H34 L44 18 H84 a8 8 0 0 1 8 8 V70 a8 8 0 0 1 -8 8 H12 a8 8 0 0 1 -8 -8 Z" fill="%s"/>'
card(27, "wide", u"".join(svg(96, 82, FOLD % c) for c in (R, K, "#DEBFBF")), "height:140px")
js(u'  tl.fromTo("#il27 svg", {y: 30, autoAlpha: 0}, X({y: 0, autoAlpha: 1, duration: .3, stagger: .1, ease: POP}), %.3f);' % (T[27] + 0.1))
# 29 Новий стиль за посиланням на рілс — a link into a reel
card(28, "wide", svg(100, 60, u'<path d="M44 16 H30 a16 16 0 0 0 0 32 H44 M56 16 H70 a16 16 0 0 1 0 32 H56 M36 32 H64" stroke="%(R)s" stroke-width="9"/>' % V)
     + u'<span style="font-size:40px">→</span>'
     + svg(70, 120, u'<rect x="4" y="4" width="62" height="112" rx="14" fill="%(K)s"/><path d="M28 46 L48 60 L28 74 Z" fill="#fff"/>' % V),
     "height:160px")

# ---------------------------------------------------------------- memes
g.meme(F, J, "07", E(u"камеру", 7.70) + 0.1, dur=1.2, slot="r")    # not looking at the camera -> the side-eye
g.meme(F, J, "51", E(u"емоцій", 34.98) + 0.1, dur=1.2, slot="r")   # memes «with the emotions described» -> knowing smirk

# ---------------------------------------------------------------- CTA (rule 30 + the script's CTA)
F.append(u'        <div id="ctp" class="pill cta hid"><b>+ в коментарях</b><span>налаштую такий файл під тебе</span></div>')
js(u'  pop("#ctp", %.3f);' % CTA)
g.sfx("pop", CTA)


def main():
    chunks = g.chunks(CAPS)
    doc = g.document(title=u"Reel 85 — 30 правил AI-монтажу", plate="assets/base.mp4",
                     front="\n".join(F), js="\n".join(J), chunks=chunks, blackout=BLACKOUT, extra_css=EXTRA)
    g.write(HERE, doc)
    print("index.html  %d caption chunks, %d sfx cues, %d mattes, %d memes"
          % (len(chunks), len(g.cues), len(g.mattes), len(g.memes)))


main()
