# -*- coding: utf-8 -*-
"""Reel 83 — «Чи можуть Whiteboards у Claude замінити Miro для команди?».
Posts Tue 15 Dec 2026. Batch 2026-12-02 (raw 20261202_122257), level: LESS, but
not zero (her call): behind-me cover + 2 graphic moments + 2 memes; her own
cuts and punch-ins carry the pacing.

Chain: behind «Whiteboards замість Miro?» (cover frame) -> meme «stop» on her
«ні» -> what Miro has, through one slot (колаборація, дизайн, інтерактив) ->
her cuts -> meme «deal with it» on «прям топчик» -> HALF: a mind map; she asks
to recolour the whole scheme, only part of it changes -> CTA pill «Напиши в
коментарях» above her head.

usage: python3 build.py   (then: sh work/b1021/mattes.sh 83; python3 tools/sfx.py mix 83)
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "tools"))
from gstyle import G, Words, load_caps, mark  # noqa: E402

NN = "83"
DUR = 78.217           # (2347 plate frames - 0.5) / 30, floored (end re-cut 2026-12-03)
g = G(dur=DUR, reel=NN)
g.PANEL_TOP = 730

# whisper's token -> what she said (spelled right); None drops it
FIX = {
    u"Байтборне.": u"Whiteboards.", u"Міру,": u"Miro,", u"гнибив": u"згнобив", u"Міру.": u"Miro.",
    (u"ще", 13.6): u"що", u"мій": u"Miro.", u"рах.": None, u"Уміруйте!": u"У Miro",
    u"купа": u"купа", u"Увай,": u"У Whiteboards", u"Борда!": None, (u"Всього", 20.3): u"цього",
    u"Із": u"Але це", u"ін": u"не", u"роботів": u"робить його", u"я б...": None,
    (u"у", 27.9): None, u"байтборда": u"Whiteboards", (u"та", 33.2): u"там",
    u"пофесу": u"по факту", u"Топчо!": u"топчик!", u"вайтбордів.": u"Whiteboards.",
    (u"що", 62.4): u"ще", u"ближче": u"тільки", u"міри": u"Miro",
}
CAPS = load_caps(NN, FIX)
W = Words(CAPS)
S, E = W.s, W.e
g.cta_start = S(u"Якщо", 67.97)

B, P, F, C, J = [], [], [], [], []
BLACKOUT, PLACE, HALF = [], [], []


def js(s):
    J.append(s)


P.append(u'<svg class="sk" id="skP" data-layout-allow-occlusion width="1080" height="1240" viewBox="0 0 1080 1240"></svg>')
EXTRA = u""

# 1 · BEHIND — the cover: «Whiteboards замість Miro?» ------------------------------
B.append(u'        <div id="bw1" class="big hid" data-layout-allow-occlusion '
         u'style="top:290px; font-size:112px; line-height:1.02">Whiteboards<br>замість Miro?</div>')
t_vsi = S(u"І", 4.09)
g.matte("b1", 0.0, 3.9)
js(u'  rise("#bw1", %.3f); sink("#bw1", %.3f);' % (0.15, t_vsi - 0.45))
g.sfx("whoosh-short", 0.15)

# 2 · MEME — «stop» on «Коротко — ні» -------------------------------------------------
t_ni = E(u"то ні,", 12.04)
g.meme(F, J, "13", t_ni + 0.08, dur=1.1)

# 3 · ABOVE (shuffle) — what Miro has: колаборація, дизайн, інтерактив ---------------
t_kol, t_diz, t_int = S(u"колаборації,", 16.90), S(u"дизайну,", 17.82), S(u"інтерактиву.", 18.44)
t_nem = E(u"немає.", 21.73)
SH = [(u"kol", u"Колаборація", t_kol - 0.1),
      (u"diz", u"Дизайн", t_diz - 0.08),
      (u"int", u"Інтерактив", t_int)]
for sid, txt, _ in SH:
    F.append(u'        <div id="sh%s" class="shuf hid"><span class="chip"><b class="mir">Miro</b>%s</span></div>' % (sid, txt))
EXTRA += u"""
    .shuf { top: 330px; }
    .shuf .chip { font-size: 52px; padding: 20px 36px; }
    .shuf .chip .mir { font-weight: 700; color: #7A1424; margin-right: 14px; }
"""
# the last card leaves as she says «у Whiteboards цього всього немає»
js(u'  shuffle([%s], [%s], %.3f);' % (", ".join('"#sh%s"' % s for s, _, _ in SH),
                                    ", ".join("%.3f" % t for _, _, t in SH), S(u"У Whiteboards", 19.27) + 0.6))
for _, _, t in SH:
    g.sfx("pop", t)

# 4 · MEME — «deal with it» on «прям топчик!» ----------------------------------------
t_top = E(u"топчик!", 48.85)
g.meme(F, J, "35", t_top + 0.05, dur=1.1)

# 5 · HALF — the mind map: recolour «в усій схемі» -> only a part changes -------------
h1a = S(u"це", 51.83) - 0.2
h1b = E(u"все.", 57.19) + 0.15
HALF.append((h1a, h1b))
t_kol2, t_usii, t_chast, t_vse = S(u"кольори", 53.90), S(u"усій", 54.40), S(u"частину,", 56.39), S(u"все.", 57.19)
# a small mind map: centre + four branches (demo labels, not her data)
NODES = [(u"Ідеї", 540, 500, 230, 110), (u"Контент", 270, 360, 240, 100), (u"Продажі", 810, 360, 240, 100),
         (u"Клієнти", 270, 640, 240, 100), (u"Команда", 810, 640, 240, 100)]
LINES = [(430, 470, 340, 412), (650, 470, 740, 412), (430, 530, 340, 588), (650, 530, 740, 588)]
mm = [u'  sketch("mm", "skP");']
for x1, y1, x2, y2 in LINES:
    mm.append(u'  ln("mm", %d, %d, %d, %d, {seed: %d});' % (x1, y1, x2, y2, x1 + y2))
CHANGE = (1, 4)          # the two branches the recolour reaches; they swap layers, not stack
for i, (txt, cx, cy, w, h) in enumerate(NODES):
    sk = "c%d" % i if i in CHANGE else "mm"
    if i in CHANGE:
        mm.append(u'  sketch("%s", "skP");' % sk)
    mm.append(u'  box("%s", %d, %d, %d, %d, {seed: %d});' % (sk, cx - w // 2, cy - h // 2, w, h, 5 + i))
    mm.append(u'  label("%s", %d, %d, "%s", {size: %d});' % (sk, cx, cy + 15, txt, 50 if i == 0 else 44))
js(u"\n".join(mm))
# the recolour: only two branches pick up the new colour
rc = [u'  sketch("rc", "skP");']
for txt, cx, cy, w, h in (NODES[1], NODES[4]):
    rc.append(u'  box("rc", %d, %d, %d, %d, {seed: %d, fill: true, stroke: "#7A1424"});' % (cx - w // 2, cy - h // 2, w, h, cx))
    rc.append(u'  label("rc", %d, %d, "%s", {size: 44, color: "#7A1424"});' % (cx, cy + 15, txt))
js(u"\n".join(rc))
js(u'''
  draw("mm", %.3f, .12); draw("c1", %.3f, .12); draw("c4", %.3f, .12);
  draw("rc", %.3f, .2);
  erase("c1", %.3f); erase("c4", %.3f);
  erase("mm", %.3f); erase("rc", %.3f);
''' % (h1a + 0.55, h1a + 0.9, h1a + 1.3, t_chast - 0.25, t_chast - 0.3, t_chast - 0.3, h1b, h1b))
g.sfx("whoosh-short", h1a); g.sfx("click", t_chast - 0.2)

# 6 · CTA — «Напиши в коментарях» above her head ---------------------------------------
t_nap = S(u"то напиши", 70.69)
F.append(u'''        <div id="ctp" class="pill hid" style="left:0; right:0; margin:auto; width:max-content; top:340px;
             font-size:46px; padding:28px 56px">Напиши в коментарях</div>''')
js(u'  pop("#ctp", %.3f);' % (t_nap - 0.05))
g.sfx("pop", t_nap - 0.05)

# ---------------------------------------------------------------- half screens + their mattes
for i, (a, b) in enumerate(HALF):
    g.matte("half%d" % (i + 1), round(a - 0.1, 3), round(b - a + 1.2, 3))
    js("  half(%.3f, %.3f);" % (a, b))
    PLACE.append((a + 0.4, b + 0.2, "bottom", 850))


def main():
    chunks = g.chunks(CAPS, place=PLACE)
    doc = g.document(title=u"Reel 83 — Whiteboards замість Miro?", plate="assets/base.mp4",
                     behind="\n".join(B), panel="\n".join(P), front="\n".join(F), cover="\n".join(C),
                     js="\n".join(J), chunks=chunks, blackout=BLACKOUT, extra_css=EXTRA)
    g.write(HERE, doc)
    print("index.html  %d caption chunks, %d sfx cues, %d mattes, %d memes" % (len(chunks), len(g.cues), len(g.mattes), len(g.memes)))


main()
