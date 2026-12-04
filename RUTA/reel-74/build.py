# -*- coding: utf-8 -*-
"""Reel 74 — «Чому моя консультація коштує 150€?». Posts Sat 6 Dec 2026.
Batch 2026-12-02 (raw 20261202_115428), level: normal (the locked look,
reel-61 density). STYLE.md §00 + her review of reel 61.

Chain: behind «150 € — це д*хуя?» (cover frame) -> meme «НІХУЯ СОБІ» on the
comments -> card «консультація 150 €  ≠  курс $5–10» on «не та сама річ» ->
HALF 1, the course column: курс $10 -> шукаєш / купуєш / налаштовуєш сама
(ringed on «найдовша частина») -> залежність від компʼютера -> shuffle: who
comes to her (бізнес і послуги, бережуть час, не хочуть розбиратись самі) ->
meme «deal with it» on «експертка з автоматизації, між іншим» -> HALF 2, the
same column again on the left, the consultation column drawn beside it:
консультація -> твої процеси -> Клод під тебе -> готовий файл за 1,5–2 год ->
shuffle of the course chores (пройти, залогінитись, знайти, відтворити) ->
meme Shrek on «купують курси і не проходять» -> the ≠ card returns:
консультація ≠ курс, flipping to 🍊 ≠ 🍅 -> CTA: her question as a pill, the two
options through one slot.

usage: python3 build.py   (then: sh work/b1021/mattes.sh 74; python3 tools/sfx.py mix 74)
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "tools"))
from gstyle import G, Words, load_caps  # noqa: E402

NN = "74"
DUR = 101.950          # (3059 plate frames - 0.5) / 30, floored
g = G(dur=DUR, reel=NN)
g.PANEL_TOP = 705      # panel captions: box bottom 823, her pushed hair at ≈ 860 (in-shots)

FIX = {
    u"прилетіли.": u"прилетіли", u"тець.": u"Threads.",                     # whisper «в тець» / «в ТЕЦ»: she says «в Threads»
    u"почемаємо": u"починаємо", (u"зробити", 43.9): u"з «зроби", u"так».": u"так»,",
    u"ти взагалі": u"ти взагалі-то", (u"то", 45.7): None, u"можеш,": u"можеш", u"спитай": u"спитати",
    u"вклада.": u"в Клода.",
    (u"взагалі", 51.2): u"взагалі-то", u"то експерка": u"експертка", u"міжопрочим.": u"між прочим.",
    u"дай": u"де", u"залогінити,": u"залогінитись,", u"Якщо": u"якщо", u"що продаєте": u"що продають", u"зробиш": u"«зробиш».",
    u"і налаштовуєш": u"і налаштовуєш.", u"чесно": u"чесно:",
    u"години?": u"години,", (u"євро.", 101.5): u"євро?",
}
CAPS = load_caps(NN, FIX)
W = Words(CAPS)
S, E = W.s, W.e
g.cta_start = S(u"Тому", 93.80)

B, P, F, C, J = [], [], [], [], []
BLACKOUT, PLACE, HALF = [], [], []


def js(s):
    J.append(s)


P.append(u'<svg class="sk" id="skP" data-layout-allow-occlusion width="1080" height="1240" viewBox="0 0 1080 1240"></svg>')
EXTRA = u"""
    @font-face { font-family: "Noto Color Emoji"; src: local("Noto Color Emoji"); }
    /* the comparison card: two white cards, a red ≠ between them */
    .vs { position: absolute; left: 0; right: 0; margin: auto; width: max-content; top: 310px;
          display: flex; align-items: center; gap: 22px; }
    .vs .card { position: relative; padding: 22px 34px; min-width: 300px; text-align: center; }
    .vs .card .lbl { margin-bottom: 6px; font-size: 30px; }
    .vs .card .ttl { font-size: 60px; }
    .vs .ne { width: 86px; height: 86px; border-radius: 50%; background: #7A1424; color: #fff;
              font-weight: 700; font-size: 60px; line-height: 86px; text-align: center; flex: none;
              box-shadow: 0 8px 24px rgba(122,20,36,.28); }
    .vs .fr { position: absolute; left: 0; right: 0; top: 0; bottom: 0; display: flex; align-items: center;
              justify-content: center; font-size: 96px; opacity: 0;
              font-family: "Noto Color Emoji", "Google Sans", sans-serif; }
    .shuf { top: 350px; }
"""

# 1 · BEHIND — the hook, «150 € — це д*хуя?» (the cover frame) -------------------------
t_150, t_za, t_doh = S(u"150", 0.0), S(u"за", 1.11), S(u"це дохуя,", 2.43)
e_doh = E(u"це дохуя,", 2.43)
B.append(u'        <div id="bw1" class="big hid" data-layout-allow-occlusion style="top:292px; font-size:145px">150 € —<br>це д*хуя?</div>')
g.matte("b1", 0.0, 3.6)
js(u'  rise("#bw1", %.3f); sink("#bw1", %.3f);' % (0.05, S(u"судячи", 3.27) - 0.05))
g.sfx("whoosh-short", 0.05)
BLACKOUT.append((0.0, t_za - 0.02))
BLACKOUT.append((t_doh - 0.03, e_doh))

# 2 · MEME — «НІХУЯ СОБІ БЛЯТЬ»: the comments she got -------------------------------------
t_vchora = E(u"Threads.", 5.38)
g.meme(F, J, "30", t_vchora + 0.05, dur=1.1)

# 3 · ABOVE — the card: консультація 150 € ≠ курс $5–10 -----------------------------------
t_kursom, t_ne, e_rich = S(u"курсом", 11.72), S(u"не", 13.60), E(u"річ.", 14.34)
F.append(u'''
        <div id="vs1" class="vs hid">
          <div class="card" id="vs1a"><span class="lbl">консультація</span><span class="ttl">150 €</span></div>
          <div class="ne hid" id="vs1n">≠</div>
          <div class="card hid" id="vs1b"><span class="lbl">курс</span><span class="ttl">$5–10</span></div>
        </div>''')
js(u'''
  rise("#vs1", %.3f);
  pop("#vs1b", %.3f);
  pop("#vs1n", %.3f);
  sink("#vs1", %.3f);
''' % (t_kursom - 0.45, t_kursom + 0.35, t_ne, e_rich + 0.1))
g.sfx("pop", t_kursom - 0.45); g.sfx("pop", t_kursom + 0.35); g.sfx("click", t_ne)

# 4 · HALF 1 — the course column (Excalidraw) ---------------------------------------------
# one column, the layout reused in HALF 2: header box, three steps beside a long
# arrow down the left, the result box at the bottom. Sketch zone y 290-710.
def column(name, x, items, res, o):
    """the course column at left edge x (width 420); returns the js that builds it"""
    n = name
    L = [u'sketch("%sh", "skP"); box("%sh", %d, 296, 300, 84, {seed: 3, fill: true});' % (n, n, x + 60),
         u'label("%sh", %d, 352, "курс $10", {size: 50});' % (n, x + 210)]
    for i, txt in enumerate(items):
        L.append(u'sketch("%si%d", "skP"); label("%si%d", %d, %d, "%s", {size: 46, anchor: "start"});'
                 % (n, i, n, i, x + 70, 446 + 54 * i, txt))
    L.append(u'sketch("%sr", "skP"); ell("%sr", %d, %d, 440, 78, {seed: 19, stroke: "#7A1424", strokeWidth: 5, fill: false});'
             % (n, n, x + 258, 446 + 54 * 2 - 15))
    L.append(u'sketch("%sa", "skP"); arrow("%sa", %d, 392, %d, 590, {seed: 5, bend: .08});' % (n, n, x + 34, x + 60))
    L.append(u'box("%sa", %d, 596, 400, 108, {seed: 9});' % (n, x + 10))
    L.append(u'label("%sa", %d, 640, "%s", {size: 40}); label("%sa", %d, 686, "%s", {size: 40});'
             % (n, x + 210, res[0], n, x + 210, res[1]))
    return u"\n  ".join(L)


ITEMS = [u"шукаєш, обираєш", u"купуєш", u"налаштовуєш сама"]
RES = [u"залежність", u"від компʼютера"]
h1a = S(u"сама", 20.90) + 0.15
h1b = E(u"комп'ютера.", 33.22) - 0.15
HALF.append((h1a, h1b))
t_obyr, t_kup, t_nal = S(u"обираєш,", 21.98), S(u"купуєш,", 22.50), S(u"і налаштовуєш", 23.26)
t_naid, t_rez, t_zal = S(u"найдовша", 26.14), S(u"Клоді", 31.86), S(u"й залежність", 32.35)
js(u"  " + column(u"c", 330, ITEMS, RES, {}))
js(u'''
  draw("ch", %.3f, .5);
  draw("ci0", %.3f); draw("ci1", %.3f); draw("ci2", %.3f);
  draw("cr", %.3f, .6);
  draw("ca", %.3f, .45);
  ["ch", "ci0", "ci1", "ci2", "cr", "ca"].forEach(function (n) { erase(n, %.3f); });
''' % (h1a + 0.3, t_obyr - 0.1, t_kup - 0.05, t_nal, t_naid - 0.1, t_rez - 0.2, h1b))
g.sfx("whoosh-short", h1a); g.sfx("click-soft", t_obyr); g.sfx("click-soft", t_kup)
g.sfx("click-soft", t_nal); g.sfx("pencil", t_naid - 0.1); g.sfx("click", t_zal)

# 5 · ABOVE — who comes to her, one slot (shuffle) ------------------------------------------
t_biz, t_ber, t_nekh, e_rozb = S(u"з бізнесом", 37.23), S(u"бережуть", 39.49), S(u"не", 40.71), E(u"розбиратись.", 41.87)
SH1 = [(u"a1", u"бізнес і послуги", t_biz - 0.05), (u"a2", u"бережуть свій час", t_ber - 0.05),
       (u"a3", u"не хочуть розбиратись самі", t_nekh - 0.05)]
for sid, txt, _ in SH1:
    F.append(u'        <div id="sh%s" class="shuf hid"><span class="chip"><i></i>%s</span></div>' % (sid, txt))
js(u'  shuffle([%s], [%s], %.3f);' % (", ".join('"#sh%s"' % s for s, _, _ in SH1),
                                    ", ".join("%.3f" % t for _, _, t in SH1), e_rozb + 0.2))
for _, _, t in SH1:
    g.sfx("pop", t)

# 6 · MEME — hamster in sunglasses: «я взагалі-то експертка з автоматизації, між іншим» ---
t_mizh = E(u"між прочим.", 52.98)
g.meme(F, J, "35", t_mizh + 0.05, dur=1.05)

# 7 · HALF 2 — the course column on the left, the consultation drawn beside it ------------
h2a = S(u"використати", 55.68) - 0.45
h2b = E(u"файлом,", 66.83) + 0.1
HALF.append((h2a, h2b))
t_nal2, t_dzv, t_got = S(u"налаштовуємо", 57.77), S(u"за", 61.82), S(u"готовим,", 63.68)
js(u"  " + column(u"l", 90, ITEMS, RES, {}))
XR = 570
js(u'''
  ["lh", "li0", "li1", "li2", "lr", "la"].forEach(function (n) { draw(n, %(pre)s, .02); tl.set("#sk-" + n, {opacity: .55}, %(pre)s); });
  sketch("vs", "skP"); label("vs", 540, 352, "vs", {size: 46, color: "#7A1424"});
  sketch("rh", "skP"); box("rh", %(rx)d, 296, 360, 84, {seed: 13, fill: true});
  label("rh", %(rc)d, 352, "консультація", {size: 48});
  sketch("ri0", "skP"); label("ri0", %(ri)d, 446, "твої процеси", {size: 46, anchor: "start"});
  sketch("ri1", "skP"); label("ri1", %(ri)d, 500, "Клод під тебе", {size: 46, anchor: "start"});
  sketch("ra", "skP"); arrow("ra", %(ra)d, 392, %(ra2)d, 590, {seed: 15, bend: .08});
  label("ra", %(rt)d, 562, "1,5–2 год", {size: 40, anchor: "start", color: "#7A1424"});
  sketch("rb", "skP"); box("rb", %(rbx)d, 596, 400, 108, {seed: 17, fill: true});
  label("rb", %(rc)d, 640, "готовий файл", {size: 44}); label("rb", %(rc)d, 686, "під твій стиль", {size: 40});
  draw("vs", %(t0)s); draw("rh", %(t0)s, .5);
  draw("ri0", %(t1)s); draw("ri1", %(t2)s);
  draw("ra", %(t3)s, .5);
  draw("rb", %(t4)s, .5);
  ["lh", "li0", "li1", "li2", "lr", "la", "vs", "rh", "ri0", "ri1", "ra", "rb"].forEach(function (n) { erase(n, %(end)s); });
''' % {"pre": "%.3f" % (h2a - 0.3), "rx": XR + 30, "rc": XR + 210, "ri": XR + 70, "ra": XR + 34, "ra2": XR + 60,
       "rt": XR + 92, "rbx": XR + 10, "t0": "%.3f" % (h2a + 0.3), "t1": "%.3f" % (h2a + 0.75),
       "t2": "%.3f" % (t_nal2 - 0.05), "t3": "%.3f" % (t_dzv - 0.1), "t4": "%.3f" % (t_got - 0.2),
       "end": "%.3f" % h2b})
g.sfx("whoosh-short", h2a); g.sfx("click-soft", h2a + 0.75); g.sfx("click-soft", t_nal2)
g.sfx("pencil", t_dzv - 0.1); g.sfx("chime", t_got - 0.2)

# 8 · ABOVE — the course chores, one slot (shuffle) -----------------------------------------
t_proy, t_zal2, t_zna, t_vid, e_vid = (S(u"пройти,", 69.65), S(u"залогінитись,", 70.47), S(u"знайти", 71.15),
                                      S(u"самостійно", 72.55), E(u"відтворити.", 73.11))
SH2 = [(u"b1", u"пройти курс", t_proy - 0.05), (u"b2", u"залогінитись", t_zal2 - 0.05),
       (u"b3", u"знайти", t_zna - 0.05), (u"b4", u"відтворити самій", t_vid - 0.05)]
for sid, txt, _ in SH2:
    F.append(u'        <div id="sh%s" class="shuf hid"><span class="chip"><i></i>%s</span></div>' % (sid, txt))
js(u'  shuffle([%s], [%s], %.3f);' % (", ".join('"#sh%s"' % s for s, _, _ in SH2),
                                    ", ".join("%.3f" % t for _, _, t in SH2), e_vid + 0.25))
for _, _, t in SH2:
    g.sfx("pop", t)

# 9 · MEME — Shrek's knowing look: «скільки людей купують курси і їх не проходять» -------------
t_prokh = E(u"проходять.", 78.25)
g.meme(F, J, "51", t_prokh + 0.05, dur=1.1)

# 10 · ABOVE — the ≠ card returns: консультація ≠ курс, then 🍊 ≠ 🍅 ---------------------------
t_dvi, t_riz, t_apel, t_tom = S(u"це дві", 90.04), S(u"різні", 90.42), S(u"апельсини", 92.22), S(u"томатами.", 93.05)
F.append(u'''
        <div id="vs2" class="vs hid">
          <div class="card" id="vs2a"><span class="tx"><span class="lbl">&nbsp;</span><span class="ttl">консультація</span></span><span class="fr" id="fr1">🍊</span></div>
          <div class="ne hid" id="vs2n">≠</div>
          <div class="card" id="vs2b"><span class="tx"><span class="lbl">&nbsp;</span><span class="ttl">курс</span></span><span class="fr" id="fr2">🍅</span></div>
        </div>''')
EXTRA += u"""
    #vs2 .card { min-width: 0; width: 360px; height: 150px; display: flex; align-items: center; justify-content: center; }
    #vs2 #vs2a { width: 420px; }
    #vs2 .card .lbl { display: none; }
    #vs2 .card .ttl { font-size: 50px; }
"""
js(u'''
  rise("#vs2", %.3f);
  pop("#vs2n", %.3f);
  tl.to("#vs2a .tx", {autoAlpha: 0, scale: .8, duration: .2}, %.3f);
  tl.fromTo("#fr1", {opacity: 0, scale: .5}, X({opacity: 1, scale: 1, duration: .45, ease: POP}), %.3f);
  tl.to("#vs2b .tx", {autoAlpha: 0, scale: .8, duration: .2}, %.3f);
  tl.fromTo("#fr2", {opacity: 0, scale: .5}, X({opacity: 1, scale: 1, duration: .45, ease: POP}), %.3f);
  sink("#vs2", %.3f);
''' % (t_dvi - 0.3, t_riz, t_apel - 0.05, t_apel, t_tom - 0.05, t_tom, t_tom + 0.95))
g.sfx("pop", t_dvi - 0.3); g.sfx("click", t_riz); g.sfx("pop", t_apel); g.sfx("pop", t_tom)

# 11 · CTA — her question as a pill in the subtitle band; the two options through one slot ---
t_tsik, t_kurs, t_got2 = S(u"цікаво,", 94.33), S(u"це курс,", 95.65), S(u"готовий", 98.48)
F.append(u'''        <div id="ctp" class="pill hid" style="left:0; right:0; margin:auto; width:max-content; top:1404px;
             font-size:46px; padding:28px 56px">Курс чи готовий результат?</div>''')
SH3 = [(u"c1", u"курс за $10, пройти самій", t_kurs - 0.05), (u"c2", u"готовий результат за 2 год", t_got2 - 0.05)]
for sid, txt, _ in SH3:
    F.append(u'        <div id="sh%s" class="shuf hid"><span class="chip"><i></i>%s</span></div>' % (sid, txt))
js(u'  pop("#ctp", %.3f);' % (t_tsik - 0.1))
js(u'  shuffle([%s], [%s], %.3f);' % (", ".join('"#sh%s"' % s for s, _, _ in SH3),
                                    ", ".join("%.3f" % t for _, _, t in SH3), DUR + 1))
g.sfx("pop", t_tsik - 0.1)
for _, _, t in SH3:
    g.sfx("pop", t)
BLACKOUT.append((t_tsik - 0.15, DUR))

# ---------------------------------------------------------------- half screens + their mattes
for i, (a, b) in enumerate(HALF):
    g.matte("half%d" % (i + 1), round(a - 0.1, 3), round(b - a + 1.2, 3))
    js("  half(%.3f, %.3f);" % (a, b))
    PLACE.append((a + 0.4, b + 0.2, "bottom", 850))


def main():
    chunks = g.chunks(CAPS, place=PLACE)
    doc = g.document(title=u"Reel 74 — чому консультація коштує 150 €", plate="assets/base.mp4",
                     behind="\n".join(B), panel="\n".join(P), front="\n".join(F), cover="\n".join(C),
                     js="\n".join(J), chunks=chunks, blackout=BLACKOUT, extra_css=EXTRA)
    g.write(HERE, doc)
    print("index.html  %d caption chunks, %d sfx cues, %d mattes, %d memes" % (len(chunks), len(g.cues), len(g.mattes), len(g.memes)))


main()
