# -*- coding: utf-8 -*-
"""Reel 92 — «Що Claude робить з моїм відео? (40 правок)». Posts 2026-12-27.
Batch 2026-12-15 (raw 20261215_131603). LIST FORMAT (work/b1215/LIST-FORMAT.md,
her 12-15 spec, wins over the standing brief where they clash):

  - the whole list is on screen from the first frame: title + subtitle on top,
    40 empty numbers in 3 columns (14/13/13), white text over her footage
  - each item types in next to its number the moment she says it, and stays;
    the item being said carries a dark-red pill for a beat
  - a few small phone-frame mockup cards pop up in the lower part (1-1.4 s)
  - no intro, no captions (the list IS the caption), no behind-me word, no
    half / full screen (the list owns the top half the whole time)
  - her plate is moved down 200 px (wall mirrored into the top band, baked in
    assets/voice.mp4 — the unshifted cut is work/scratch/r92/voice-unshifted.mp4)
    so the list ends above her hair
  - CTA (follow) is a pill in the subtitle band at the end

usage: python3 build.py   (then: python3 tools/sfx.py mix 92)
"""
import io
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "tools"))
from gstyle import G, esc  # noqa: E402

NN = "92"
DUR = 42.283           # (1269 plate frames - 0.5) / 30
g = G(dur=DUR, reel=NN)

TITLE = u"40 ПРИЙОМІВ AI-МОНТАЖУ"
SUB = u"у <b>Claude-файлі</b>, який я готую під тебе до <b>консультації</b>"

# her script (work/r92/script.txt), spelled right, and how many whisper words each took
ITEMS = [
    (u"Субтитри", 1), (u"Вирізання пауз", 2), (u"Невдалі дублі", 2), (u"Слова-паразити", 2),
    (u"Зуми", 1), (u"Джамп-кати", 1), (u"Б-рол", 1), (u"Меми", 1), (u"Звукові ефекти", 2),
    (u"Фонова музика", 2), (u"Приглушення музики", 2), (u"Кольорокорекція", 2),
    (u"Чистка звуку", 2), (u"Рівень гучності", 2), (u"Хромакей", 1), (u"Запис екрана", 2),
    (u"Анімовані заголовки", 4), (u"Виділення слів", 2), (u"Емодзі", 1),
    (u"Логотипи інструментів", 2), (u"Переклад субтитрів", 2), (u"Вертикальний формат", 2),
    (u"Трекінг обличчя", 2), (u"Прискорення", 1), (u"Стоп-кадр", 2), (u"Спліт-скрін", 1),
    (u"Плашки з іменем", 3), (u"Стрілки й кола", 3), (u"Анімовані графіки", 2),
    (u"Вотермарка", 1), (u"Текст хука", 2), (u"Плашка", 1), (u"Переходи", 1),
    (u"Обкладинка", 1), (u"Пакетний експорт", 2), (u"Варіанти хуків", 2),
    (u"Ефект друкування", 2), (u"Таймкоди для YouTube", 4), (u"Монтаж під біт", 3),
    (u"Опис до посту", 1),
]
WORDS = json.load(io.open(os.path.join(ROOT, "work", "r" + NN, "words.json"), encoding="utf-8"))["words"]
assert sum(n for _, n in ITEMS) == len(WORDS), (sum(n for _, n in ITEMS), len(WORDS))
T = []          # (start, end) of each item, plate time
k = 0
for txt, n in ITEMS:
    T.append((WORDS[k]["s"], WORDS[k + n - 1]["e"]))
    k += n

F, J, B = [], [], []


def js(s):
    J.append(s)


# ------------------------------------------------------------------ the list
COLS = [(0, 14, 92), (14, 27, 386), (27, 40, 696)]     # items [a, b) and the column's left x
TOP0, ROW = 432, 31
rows = []
for a, b, x in COLS:
    for i in range(a, b):
        y = TOP0 + (i - a) * ROW
        rows.append(u'        <div class="li" style="left:%dpx; top:%dpx"><span class="n">%d.</span>'
                    u'<span class="tx" id="it%d"><span class="hl" id="hl%d"></span><span class="tt">%s</span></span></div>'
                    % (x, y, i + 1, i, i, esc(ITEMS[i][0])))
F.append(u'        <div id="ttl">%s</div>' % esc(TITLE))
F.append(u'        <div id="sub">%s</div>' % SUB)
F.extend(rows)

for i, (a, b) in enumerate(T):
    n = len(ITEMS[i][0])
    typ = max(0.22, min(0.55, b - a))       # typing lasts the word, capped
    nxt = T[i + 1][0] if i + 1 < len(T) else DUR
    js(u'  tl.fromTo("#it%d", {clipPath: "inset(-8px 100%% -8px -12px)"}, X({clipPath: "inset(-8px -12px -8px -12px)", duration: %.2f, ease: "steps(%d)"}), %.3f);'
       % (i, typ, n, max(0.0, a - 0.04)))
    js(u'  tl.fromTo("#hl%d", {opacity: 0}, X({opacity: 1, duration: .12}), %.3f);' % (i, max(0.0, a - 0.04)))
    js(u'  tl.to("#hl%d", {opacity: 0, duration: .25}, %.3f);' % (i, min(nxt - 0.06, b + 0.5)))
    g.sfx("key-press", a, db=-3)

# ------------------------------------------------------------------ mockup cards (lower part)
SLOT = {"l": (96, 1036), "r": (656, 1036)}
MOCKS = []


def mock(mid, slot, t, inner, dur=1.3):
    x, y = SLOT[slot]
    F.append(u'        <div id="%s" class="mk hid" style="left:%dpx; top:%dpx">%s</div>' % (mid, x, y, inner))
    js(u'  tl.fromTo("#%s", {autoAlpha: 0, scale: .7, y: 40, rotation: %d}, X({autoAlpha: 1, scale: 1, y: 0, rotation: %d, duration: .4, ease: POP}), %.3f);'
       % (mid, -8 if slot == "l" else 8, -3 if slot == "l" else 3, t))
    js(u'  tl.to("#%s", {autoAlpha: 0, scale: .9, y: 30, duration: .22, ease: "power2.in"}, %.3f);' % (mid, t + dur - 0.22))
    g.sfx("pop", t)
    MOCKS.append((mid, t, t + dur))


def S(i):
    return T[i - 1][0]      # item number (1-based) -> its start


# 1 Субтитри: her frame with the word captions of her reels
t = S(1)
mock("m1", "l", t, u'<img src="assets/mock/her.jpg"><div class="mcap" id="m1c">СУБТИТРИ</div>', 1.35)
js(u'  tl.fromTo("#m1c", {autoAlpha: 0, scale: .8}, X({autoAlpha: 1, scale: 1, duration: .25, ease: POP}), %.3f);' % (t + 0.3))
# 5 Зуми: the frame punches in
t = S(5)
mock("m5", "r", t, u'<img id="m5i" src="assets/mock/her.jpg">')
js(u'  tl.fromTo("#m5i", {scale: 1}, X({scale: 1.5, duration: .35, ease: "power3.out"}), %.3f);' % (t + 0.35))
# 15 Хромакей: green screen -> a new background
t = S(15)
mock("m15", "l", t, u'<div class="gs" id="m15b"></div><div class="bgn" id="m15n"></div><img class="cut" src="assets/mock/her-cut.png">')
js(u'  tl.fromTo("#m15n", {clipPath: "inset(0 100%% 0 0)"}, X({clipPath: "inset(0 0%% 0 0)", duration: .4, ease: "power2.inOut"}), %.3f);' % (t + 0.45))
# 19 Емодзі: three pop onto the frame
t = S(19)
mock("m19", "r", t, u'<img src="assets/mock/her2.jpg">'
     u'<img class="em" id="e1" src="assets/mock/fire.png" style="left:18px; top:70px; width:62px">'
     u'<img class="em" id="e2" src="assets/mock/heart-eyes.png" style="left:146px; top:40px; width:66px">'
     u'<img class="em" id="e3" src="assets/mock/mind-blown.png" style="left:130px; top:210px; width:60px">')
for j, e in enumerate(("e1", "e2", "e3")):
    js(u'  tl.fromTo("#%s", {autoAlpha: 0, scale: .3}, X({autoAlpha: 1, scale: 1, duration: .3, ease: POP}), %.3f);' % (e, t + 0.25 + j * 0.13))
# 26 Спліт-скрін: her on top, a screen recording slides into the bottom half
t = S(26)
mock("m26", "l", t, u'<img src="assets/mock/her.jpg" style="object-position:50% 62%">'
     u'<div class="scr" id="m26s"><i class="bar"></i><i class="ln" style="width:70%"></i><i class="ln" style="width:85%"></i>'
     u'<i class="ln" style="width:55%"></i><i class="btn"></i></div>')
js(u'  tl.fromTo("#m26s", {yPercent: 100}, X({yPercent: 0, duration: .35, ease: "power3.out"}), %.3f);' % (t + 0.3))
# 34 Обкладинка: her frame becomes a cover with the reel's title
t = S(34)
mock("m34", "r", t, u'<img src="assets/mock/her2.jpg"><div class="cvs"></div><div class="cvt" id="m34t">40<br>ПРИЙОМІВ</div>')
js(u'  tl.fromTo("#m34t", {autoAlpha: 0, scale: 1.4}, X({autoAlpha: 1, scale: 1, duration: .3, ease: "power3.out"}), %.3f);' % (t + 0.3))

# ------------------------------------------------------------------ memes (comic relief)
t_cta = S(39) - 0.05
g.cta_start = t_cta
g.meme(F, J, "58", T[2][1] + 0.1, dur=1.1, slot="l")      # «Невдалі дублі» -> я дебільна дебілка
g.meme(F, J, "35", T[7][1] + 0.1, dur=1.1, slot="r")      # «Меми» -> a meme, deal-with-it

# ------------------------------------------------------------------ CTA: follow
F.append(u'        <div id="ctp" class="pill hid" style="left:0; right:0; margin:auto; width:max-content; top:1440px;'
         u' font-size:42px; padding:24px 48px">Підпишись, щоб не загубити</div>')
js(u'  pop("#ctp", %.3f);' % t_cta)
g.sfx("pop", t_cta)

EXTRA = u"""
    /* the list over her footage: a soft shade on the wall keeps white text readable */
    #shade { position: absolute; left: 0; top: 0; width: 1080px; height: 1000px;
             background: linear-gradient(180deg, rgba(18,22,36,.34) 0%, rgba(18,22,36,.26) 60%, rgba(18,22,36,0) 100%); }
    #ttl { position: absolute; left: 0; width: 1080px; top: 290px; text-align: center; color: #fff;
           font-family: "ProductSans", sans-serif; font-weight: 900; font-size: 68px; line-height: 1;
           letter-spacing: -0.01em; white-space: nowrap;
           text-shadow: 0 3px 14px rgba(10,12,24,.45), 0 1px 3px rgba(10,12,24,.35); }
    #sub { position: absolute; left: 0; width: 1080px; top: 374px; text-align: center; color: #fff;
           font-weight: 400; font-size: 29px; white-space: nowrap;
           text-shadow: 0 2px 8px rgba(10,12,24,.5); }
    #sub b { font-weight: 700; }
    .li { position: absolute; height: 31px; line-height: 31px; white-space: nowrap; color: #fff;
          font-size: 22.5px; font-weight: 500; letter-spacing: -0.005em;
          text-shadow: 0 1px 3px rgba(10,12,24,.55), 0 0 10px rgba(10,12,24,.25); }
    .li .n { display: inline-block; width: 40px; text-align: right; margin-right: 7px; font-weight: 700; }
    .li .tx { position: relative; display: inline-block; clip-path: inset(-8px 100% -8px -12px); }
    .li .hl { position: absolute; left: -7px; right: -7px; top: 1px; bottom: 1px; border-radius: 999px;
              background: #7A1424; opacity: 0; box-shadow: 0 2px 8px rgba(36,25,25,.25); }
    .li .tt { position: relative; }

    /* small phone-frame mockups in the lower part (her reference's bottom row) */
    .mk { position: absolute; width: 228px; height: 405px; border-radius: 30px; overflow: hidden;
          border: 6px solid #fff; background: #222;
          box-shadow: 0 2px 6px rgba(20,12,12,.20), 0 16px 40px rgba(20,12,12,.30); }
    .mk > img { position: absolute; left: 0; top: 0; width: 100%; height: 100%; object-fit: cover; }
    .mk .mcap { position: absolute; left: 0; right: 0; top: 262px; text-align: center; color: #fff;
                font-family: "ProductSans", sans-serif; font-weight: 900; font-size: 30px;
                text-shadow: 0 2px 6px rgba(0,0,0,.6), 0 0 2px rgba(0,0,0,.6); }
    .mk .gs { position: absolute; inset: 0; background: #11B24A; }
    .mk .bgn { position: absolute; inset: 0;
               background: radial-gradient(90% 60% at 50% 30%, #C2414F 0%, #7A1424 55%, #3A0A12 100%); }
    .mk img.cut { position: absolute; left: 0; top: 0; width: 100%; height: 100%; object-fit: cover; }
    .mk img.em { position: absolute; height: auto; }
    .mk .scr { position: absolute; left: 0; right: 0; bottom: 0; height: 50%; background: #fff;
               border-top: 3px solid #fff; padding: 18px 16px; }
    .mk .scr i { display: block; border-radius: 6px; }
    .mk .scr .bar { height: 18px; width: 100%; background: #F1E7E7; margin-bottom: 14px; }
    .mk .scr .ln { height: 12px; background: #E4D8D8; margin-bottom: 11px; }
    .mk .scr .btn { height: 26px; width: 46%; background: #7A1424; border-radius: 13px; margin-top: 16px; }
    .mk .cvs { position: absolute; inset: 0; background: linear-gradient(180deg, rgba(0,0,0,.45) 0%, rgba(0,0,0,0) 55%); }
    .mk .cvt { position: absolute; left: 0; right: 0; top: 40px; text-align: center; color: #fff;
               font-family: "ProductSans", sans-serif; font-weight: 900; font-size: 40px; line-height: 1.02;
               text-shadow: 0 2px 8px rgba(0,0,0,.5); }

    /* memes sit in the same lower slots as the mockups (the list owns the top) */
    .meme.l { left: 90px; top: 1030px; width: 250px; height: 420px; }
    .meme.r { left: 650px; top: 1030px; width: 250px; height: 420px; }
"""
B.append(u'        <div id="shade"></div>')


def main():
    doc = g.document(title=u"Reel 92 — 40 прийомів AI-монтажу", plate="assets/base.mp4",
                     behind="\n".join(B), front="\n".join(F), js="\n".join(J),
                     chunks=[], blackout=[], extra_css=EXTRA)
    g.write(HERE, doc)
    print("index.html  %d items, %d mockups, %d memes, %d sfx cues" % (len(ITEMS), len(MOCKS), len(g.memes), len(g.cues)))
    for i, (a, b) in enumerate(T):
        print("%2d %-22s %.2f-%.2f" % (i + 1, ITEMS[i][0], a, b))


main()
