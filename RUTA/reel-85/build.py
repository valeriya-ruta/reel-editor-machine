# -*- coding: utf-8 -*-
"""Reel 85 — «30 обов'язкових правил монтажу…». Raw 20261215_130739.
STYLE.md §00 + her review of reel 61; skeleton from reel-61/build.py.

The script is a straight list of 30 rules, read one per line, no CTA spoken.
Format: her list-format reference (app-screenshots/list-format/reference.jpg) —
a big title over the head, then the rules — rebuilt in her look:

  0 - 2.9   BEHIND «30 ПРАВИЛ / МОНТАЖУ» (the cover frame), word captions
  2.9 - end header «30 ОБОВ'ЯЗКОВИХ / правил монтажу» over her head, white on
            the dark wall; each rule passes through ONE shuffle slot under it
            as a numbered white card on its first word (the card IS the caption
            -> captions blacked out, STYLE §2b.1)
  memes     07 (side-eye) after «…чи дивишся в камеру», 51 (Shrek) after
            «Меми з папки з описом емоцій»
  FULL      43.8 - 51.3: the whole 30-rule list as the reference's layout
            (title + three numbered columns), a 3D platform-ad camera: in wide,
            zoom into column 3, rules 25-29 fill on their words, pan, out wide
  CTA       rule 30 on her again + the script's CTA pill in the subtitle band

usage: python3 build.py
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "tools"))
from gstyle import G, Words, load_caps, esc  # noqa: E402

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

B, P, F, C, J = [], [], [], [], []
BLACKOUT = []


def js(s):
    J.append(s)


# the 30 rules: card text (her script, in the words she said) + first word / near time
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

EXTRA = u'''
    /* the header over her head: white on her dark wall, like the reference */
    #hdr { position: absolute; left: 0; width: 1080px; top: 286px; text-align: center; color: #fff;
           text-shadow: 0 4px 24px rgba(20,12,12,.35), 0 1px 4px rgba(20,12,12,.25); }
    #hdr b { display: block; font-weight: 700; font-size: 88px; line-height: 1; letter-spacing: -0.03em; }
    #hdr span { display: block; font-weight: 500; font-size: 44px; margin-top: 8px; }
    #hdr span em { font-style: normal; font-weight: 700; }
    /* one rule at a time: a plain white card with its number (her shuffle) */
    .shuf { position: absolute; left: 0; right: 0; margin: auto; width: max-content; max-width: 860px;
            top: 476px; transform-origin: 50% 100%; }
    .rc { display: flex; align-items: center; gap: 20px; background: #fff; border-radius: 28px;
          padding: 18px 30px 18px 22px; font-weight: 500; font-size: 44px; line-height: 1.15;
          color: #241919; box-shadow: 0 1px 3px rgba(36,25,25,.10), 0 10px 30px rgba(36,25,25,.14); }
    .rc .n { flex: none; min-width: 66px; height: 66px; border-radius: 20px; background: #7A1424; color: #fff;
             font-weight: 700; font-size: 34px; display: flex; align-items: center; justify-content: center;
             letter-spacing: -0.02em; }
    .rc .x { text-wrap: balance; }
    .cta { left: 0; right: 0; margin: auto; width: max-content; top: 1372px; flex-direction: column;
           gap: 4px; padding: 22px 52px; white-space: nowrap; }
    .cta b { font-weight: 700; font-size: 48px; } .cta span { font-size: 32px; opacity: .92; }
'''

# 1 · BEHIND — the cover frame: «30 ПРАВИЛ / МОНТАЖУ» -----------------------------
t_hdr = T[2] - 0.25                       # «Обрати»: the header takes over
B.append(u'        <div id="bw1" class="big" data-layout-allow-occlusion style="top:452px; font-size:176px">'
         u'30 ПРАВИЛ<br>МОНТАЖУ</div>')
g.matte("b1", 0.0, round(t_hdr + 0.5, 3))
js(u'  sink("#bw1", %.3f);' % t_hdr)

# 2 · ABOVE — header + one card per rule ------------------------------------------
F.append(u'        <div id="hdr" class="hid"><b>30 ОБОВ\'ЯЗКОВИХ</b><span>правил <em>монтажу</em></span></div>')
f0 = S(u"Кольори", 43.92) - 0.15          # the full screen (rules 25-29)
f1 = S(u"і", 51.47) - 0.12
t_cta = S(u"і", 51.47)
g.cta_start = t_cta
js(u'  rise("#hdr", %.3f, 40); tl.to("#hdr", {autoAlpha: 0, duration: .3}, %.3f); fadein("#hdr", %.3f, .35);'
   % (t_hdr, f0 + 0.6, f1 + 0.5))
g.sfx("whoosh-short", t_hdr)

ON = list(range(2, 24)) + [29]            # rules shown as cards (index); 0-1 are the cover, 24-28 the full screen
for i in ON:
    F.append(u'        <div id="r%d" class="shuf hid" data-layout-allow-overlap><div class="rc"><span class="n">%d</span><span class="x">%s</span></div></div>'
             % (i, i + 1, esc(RULES[i][0])))
for k, i in enumerate(ON):
    t = max(T[i] - 0.06, t_hdr + 0.15) if i == 2 else T[i] - 0.06
    js(u'  tl.fromTo("#r%d", {autoAlpha: 0, y: 90, scale: .92, rotationX: -35}, X({autoAlpha: 1, y: 0, scale: 1, rotationX: 0, duration: .5, ease: "back.out(1.4)"}), %.3f);' % (i, t))
    if i == 23:
        end = f0 + 0.25
    elif i == 29:
        end = None
    else:
        end = T[ON[k + 1]] - 0.06
    if end:
        js(u'  tl.to("#r%d", {autoAlpha: 0, y: -80, scale: .92, rotationX: 35, duration: .35, ease: "power2.in"}, %.3f);' % (i, end - 0.05))
    if i % 2 == 0 or i == 29:
        g.sfx("click-soft", t, db=-4)
BLACKOUT.append((t_hdr, DUR))             # the card says what she says (STYLE §2b.1)

# 3 · memes (MEMES.md): comic relief after the line, before the full screen --------
g.meme(F, J, "07", E(u"камеру", 7.70) + 0.1, dur=1.2)        # not looking at the camera -> the side-eye
g.meme(F, J, "51", E(u"емоцій", 34.98) + 0.1, dur=1.2)       # memes «with the emotions described» -> knowing smirk

# 4 · FULL — the list-format reference rebuilt: title + three numbered columns ------
# window native 900 x 1360; a point p of it lands at O + s*(p-O) + (x, y), O its centre
WW, WH = 900, 1360
cols = []
for c in range(3):
    rows = []
    for r in range(10):
        i = c * 10 + r
        txt = esc(RULES[i][0]) if i < 29 else u""
        hid = u' style="opacity:0"' if 24 <= i < 29 else u""
        rows.append(u'<div class="li" id="li%d"><i>%d.</i><span%s>%s</span></div>' % (i, i + 1, hid, txt))
    cols.append(u'<div class="col">%s</div>' % "".join(rows))
C.append(u'''
        <div id="stage">
          <div id="win" data-layout-allow-overlap>
            <div class="lt" data-layout-allow-overlap>30 ОБОВ'ЯЗКОВИХ</div>
            <div class="ls" data-layout-allow-overlap>правил <b>монтажу</b></div>
            <div class="cols">%s</div>
          </div>
        </div>''' % "".join(cols))
EXTRA += u"""
    #cover { background: radial-gradient(120% 80% at 50% 35%, #FFFFFF 0%, #F6EFEF 70%, #F1E7E7 100%); }
    #stage { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; perspective: 2200px; }
    #win { position: absolute; left: 0; top: 0; width: 900px; height: 1360px; background: #fff;
           border-radius: 36px; padding: 70px 34px 0; color: #241919;
           box-shadow: 0 2px 6px rgba(36,25,25,.10), 0 30px 80px rgba(36,25,25,.22); will-change: transform; }
    #win .lt { text-align: center; font-weight: 700; font-size: 80px; line-height: 1; letter-spacing: -0.03em; color: #7A1424; }
    #win .ls { text-align: center; font-weight: 500; font-size: 38px; margin: 10px 0 44px; color: #241919; }
    #win .cols { display: flex; gap: 14px; }
    #win .col { flex: 1; min-width: 0; }
    #win .li { position: relative; display: flex; gap: 6px; height: 104px; padding: 8px 10px; border-radius: 16px;
               font-size: 23px; line-height: 1.22; font-weight: 500; }
    #win .li i { font-style: normal; font-weight: 700; flex: none; min-width: 38px; }
    #win .li span { opacity: 1; }
"""
CAM = {"WIDE": (1.02, 450, 680), "C3A": (2.05, 750, 860), "C3B": (2.05, 750, 1080)}


def cam(name, cx=540, cy=980):
    s, px, py = CAM[name]
    ox, oy = WW / 2.0, WH / 2.0
    return s, round(cx - ox - s * (px - ox), 1), round(cy - oy - s * (py - oy), 1)


WI, A, Bc = cam("WIDE"), cam("C3A"), cam("C3B")
t_shr, t_oks, t_nov = T[25], T[27], T[28]
js(u"""
  gsap.set("#win", {transformOrigin: "450px 680px"});
  gsap.set("#win", {x: %(wx)s, y: %(wy)s + 240, scale: %(ws)s * .86, rotationX: 24, rotationY: -18, rotationZ: 4});
  tl.to("#win", {x: %(wx)s, y: %(wy)s, scale: %(ws)s, rotationX: 8, rotationY: -10, rotationZ: 1.5, duration: .8, ease: "power3.out"}, %(f0).3f + .15);
  tl.to("#win", {x: %(ax)s, y: %(ay)s, scale: %(as)s, rotationX: 3, rotationY: 7, rotationZ: 0, duration: 1.1, ease: "power3.inOut"}, %(shr).3f - .1);
  tl.to("#win", {x: %(bx)s, y: %(by)s, scale: %(bs)s, rotationX: -3, rotationY: 5, duration: 1.1, ease: "power3.inOut"}, %(oks).3f - .45);
  tl.to("#win", {x: %(wx)s, y: %(wy)s, scale: %(ws)s, rotationX: 9, rotationY: 12, rotationZ: -1.5, duration: 1.2, ease: "power3.inOut"}, %(nov).3f + .55);
  full(%(f0).3f, %(f1).3f);
""" % {"wx": WI[1], "wy": WI[2], "ws": WI[0], "ax": A[1], "ay": A[2], "as": A[0], "bx": Bc[1], "by": Bc[2], "bs": Bc[0],
       "f0": f0, "f1": f1, "shr": t_shr, "oks": t_oks, "nov": t_nov})
# rules 25-29 fill in on their words; the one she is on sits in the red pill
for i in range(24, 29):
    js(u'  tl.fromTo("#li%d span", {opacity: 0, x: -14}, X({opacity: 1, x: 0, duration: .35, ease: "power2.out"}), %.3f);' % (i, T[i] - 0.05))
    js(u'  tl.to("#li%d", {backgroundColor: "#7A1424", color: "#FFFFFF", duration: .2}, %.3f);' % (i, T[i] - 0.05))
    nxt = T[i + 1] - 0.05 if i < 28 else f1 - 0.3
    js(u'  tl.to("#li%d", {backgroundColor: "rgba(122,20,36,0)", color: "#241919", duration: .2}, %.3f);' % (i, nxt))
    g.sfx("click-soft", T[i], db=-2)
g.sfx("whoosh-short", f0); g.sfx("whoosh-short", t_shr - 0.1); g.sfx("whoosh-short", t_nov + 0.55); g.sfx("whoosh-short", f1)

# 5 · CTA — rule 30 back on her; the script's CTA in the subtitle band -------------------
F.append(u'        <div id="ctp" class="pill cta hid"><b>+ в коментарях</b><span>налаштую такий файл під тебе</span></div>')
js(u'  pop("#ctp", %.3f);' % (t_cta + 0.5))
g.sfx("pop", t_cta + 0.5)


def main():
    chunks = g.chunks(CAPS)
    doc = g.document(title=u"Reel 85 — 30 обов'язкових правил монтажу", plate="assets/base.mp4",
                     behind="\n".join(B), panel="\n".join(P), front="\n".join(F), cover="\n".join(C),
                     js="\n".join(J), chunks=chunks, blackout=BLACKOUT, extra_css=EXTRA)
    g.write(HERE, doc)
    print("index.html  %d caption chunks, %d sfx cues, %d mattes" % (len(chunks), len(g.cues), len(g.mattes)))
    print(" ".join(u"%s/%.2f" % (c["w"], c["s"]) for c in CAPS))


main()
