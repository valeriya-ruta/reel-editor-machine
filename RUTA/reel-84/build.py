# -*- coding: utf-8 -*-
"""Reel 84 — «Скільки часу Клод монтує відео». Raw 20261215_133105 (inbox-1215).
STYLE.md §00 + her review of reel 61 (natural editing). Skeleton: reel-61/build.py.

Chain: behind «Клод» (hook, cover frame) -> meme 44 «ні бе ні ме» on the myth ->
HALF the scheme: паузи + субтитри -> ≈10 хв, анімації -> 15–20 хв -> a white
card: the source video is only 2–3 хв -> meme 27 (the deadline moves) on «тим
довше буде монтаж» -> her question (her own cut) -> shuffle: «супер швидкий»
struck, «безкоштовний», «працює будь-коли» -> a glass day card: ранок 15–20
рілсів -> вечір, перші вийшли -> CTA pill in the subtitle band.

No real app UI in this script (she never shows a screen), so no full screen.

usage: python3 build.py   (then: sh work/b1021/mattes.sh 84; python3 tools/sfx.py mix 84)
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "tools"))
from gstyle import G, Words, load_caps  # noqa: E402

NN = "84"
DUR = 47.416           # (1423 plate frames - 0.5) / 30
g = G(dur=DUR, reel=NN)
g.PANEL_TOP = 700      # panel captions: bottom 818; her pushed hair ≈ y 855-895 on this plate

FIX = {
    u"Це": u"це", u"паузою": u"паузи", (u"на", 10.9): u"і", u"класе": u"накласти",
    u"хвилей.": u"хвилин.", u"Недорожки": u"На трошки", u"який і": u"яке і",
    u"в оригінали": u"в оригіналі", (u"2", 20.9): u"2-3", (u"3", 21.1): None,
    u"хванини.": u"хвилини.",
    # her improvised question, re-heard: «Тож в чому плюс монтування в Клоді?» (first word unsure)
    u"Ти": u"Тож", u"має": None, u"модування": u"монтування", u"холоді?": u"Клоді?",
    u"головний": u"Головний", u"клод": u"Клод",
    (u"15", 38.4): u"15-20", (u"2", 38.7): None, u"ТЛС": u"рілсів", (u"в", 39.3): None,
    u"мотивуватися": u"монтувати", u"з клодом)": u"з Клодом",
}
CAPS = load_caps(NN, FIX)
W = Words(CAPS)
S, E = W.s, W.e

B, P, F, C, J = [], [], [], [], []
BLACKOUT, PLACE, HALF = [], [], []


def js(s):
    J.append(s)


t_cta = S(u"Підпишись,", 44.10)
g.cta_start = t_cta

P.append(u'<svg class="sk" id="skP" data-layout-allow-occlusion width="1080" height="1240" viewBox="0 0 1080 1240"></svg>')

EXTRA = u'''
    /* the source video card: small, above her head */
    .vc { position: absolute; left: 0; right: 0; margin: auto; width: max-content; top: 330px;
          display: flex; align-items: center; gap: 22px; padding: 22px 34px 22px 22px; border-radius: 36px; }
    .vc .pl { width: 84px; height: 84px; border-radius: 24px; background: #7A1424; position: relative; flex: none; }
    .vc .pl::after { content: ""; position: absolute; left: 33px; top: 24px; border-style: solid;
                     border-width: 18px 0 18px 28px; border-color: transparent transparent transparent #fff; }
    .vc .tx { font-size: 44px; font-weight: 500; color: #241919; }
    .vc .n { font-size: 56px; font-weight: 700; color: #7A1424; letter-spacing: -0.02em; margin-left: 6px; }

    /* shuffle chips (her note: a plain white card, no glass) */
    .shuf .chip { position: relative; }
    .shuf .st { position: absolute; left: 18px; right: 18px; top: 50%; height: 5px; margin-top: -2px;
                border-radius: 3px; background: #7A1424; transform-origin: 0 50%; transform: scaleX(0); }

    /* her day: morning -> evening, a little glass */
    .day { left: 140px; top: 300px; width: 800px; padding: 26px 34px 28px; }
    .day .ends { display: flex; justify-content: space-between; font-size: 30px; font-weight: 500;
                 color: #574142; margin-bottom: 14px; }
    .day .trk { position: relative; height: 14px; border-radius: 7px; background: rgba(122,20,36,.14); }
    .day .fill { position: absolute; left: 0; top: 0; bottom: 0; width: 100%; border-radius: 7px;
                 background: #7A1424; transform-origin: 0 50%; transform: scaleX(0); }
    .day .dot { position: absolute; top: -9px; width: 32px; height: 32px; border-radius: 50%;
                background: #fff; border: 6px solid #7A1424; }
    .day .row { display: flex; justify-content: space-between; margin-top: 22px; }
    .day .chip { font-size: 32px; padding: 12px 20px; background: #fff; border-color: #fff; }
    .day .chip.on { background: #7A1424; border-color: #7A1424; color: #fff; }
'''

# 1 · BEHIND — «Клод» (the hook word, the cover frame) -------------------------------
t_klod, e_klod = S(u"Клод", 1.53), E(u"Клод", 1.53)
B.append(u'        <div id="bw1" class="big" data-layout-allow-occlusion style="top:385px; font-size:250px">Клод</div>')
g.matte("b1", 0.0, 3.4)
js(u'  tl.fromTo("#bw1", {y: 0}, X({y: -6, duration: 2.6, ease: "none"}), 0); sink("#bw1", %.3f);' % 2.75)
BLACKOUT.append((t_klod - 0.03, e_klod))

# 2 · MEME — the myth: «кинув відео і за секунду готовий рілс» --------------------
g.meme(F, J, "44", E(u"рілс.", 5.25) + 0.1, dur=1.2)

# 3 · HALF — the scheme: what takes how long --------------------------------------
k0 = S(u"На", 8.70) - 0.1
k1 = S(u"Але", 17.63) - 0.1
HALF.append((k0, k1))
t_pauz, t_10 = S(u"паузи", 10.55), S(u"10", 12.87)
t_anim, t_1520 = S(u"анімаційний", 15.14), S(u"15-20", 16.10)
js(u'''
  sketch("a1", "skP"); box("a1", 90, 300, 470, 112, {seed: 3});
  label("a1", 325, 374, "паузи + субтитри", {size: 50});
  draw("a1", %.3f);
  sketch("a2", "skP"); arrow("a2", 575, 356, 745, 356, {seed: 5, bend: .12});
  draw("a2", %.3f);
  sketch("a3", "skP"); box("a3", 760, 300, 250, 112, {seed: 7, fill: true});
  label("a3", 885, 374, "≈10 хв", {size: 56});
  draw("a3", %.3f);
  sketch("b1", "skP"); box("b1", 90, 500, 470, 112, {seed: 9});
  label("b1", 325, 574, "анімації", {size: 50});
  draw("b1", %.3f);
  sketch("b2", "skP"); arrow("b2", 575, 556, 745, 556, {seed: 11, bend: .12});
  draw("b2", %.3f);
  sketch("b3", "skP"); box("b3", 760, 500, 250, 112, {seed: 13, fill: true});
  label("b3", 885, 574, "15–20 хв", {size: 52});
  draw("b3", %.3f);
  ["a1","a2","a3","b1","b2","b3"].forEach(function (n) { erase(n, %.3f); });
''' % (t_pauz - 0.35, t_10 - 0.75, t_10 - 0.3, t_anim - 0.35, t_1520 - 0.75, t_1520 - 0.3, k1))
g.sfx("whoosh-short", k0); g.sfx("click-soft", t_10); g.sfx("click-soft", t_1520); g.sfx("whoosh-short", k1)
BLACKOUT.append((t_10 - 0.03, E(u"хвилин.", 13.27)))
BLACKOUT.append((t_1520 - 0.03, E(u"хвилин.", 17.16)))

# 4 · ABOVE — the source video is only 2–3 хв -----------------------------------------
t_vid, t_23, e_23 = S(u"відео,", 18.90), S(u"2-3", 20.94), E(u"хвилини.", 21.34)
F.append(u'''
        <div id="vc" class="card vc hid"><span class="pl"></span><span class="tx">відео</span>
          <span class="n hid" id="vcn">2–3 хв</span></div>''')
js(u'  rise("#vc", %.3f); pop("#vcn", %.3f); sink("#vc", %.3f);' % (t_vid - 0.1, t_23 - 0.05, min(e_23 + 0.25, 21.85)))
g.sfx("pop", t_vid - 0.1); g.sfx("click-soft", t_23)
BLACKOUT.append((t_23 - 0.03, e_23))

# 5 · MEME — «тим довше буде монтаж» -> the deadline moves --------------------------
g.meme(F, J, "27", E(u"монтаж", 26.27) + 0.1, dur=1.3)

# 6 · SHUFFLE — not fast; free; any time ----------------------------------------------
t_shv, t_ale = S(u"швидкий,", 32.91), S(u"а", 33.41)
CH = [(u"супер швидкий", S(u"супер", 32.53) - 0.15), (u"безкоштовний", S(u"безкоштовний", 34.53) - 0.1),
      (u"працює будь-коли", S(u"працює", 35.85) - 0.1)]
end = S(u"Я", 37.27) - 0.15
for i, (txt, _) in enumerate(CH):
    F.append(u'        <div id="sh%d" class="shuf hid"><span class="chip"><i></i>%s%s</span></div>'
             % (i, txt, u'<b class="st"></b>' if i == 0 else u""))
js(u'  shuffle(["#sh0", "#sh1", "#sh2"], [%s], %.3f);' % (", ".join("%.3f" % t for _, t in CH), end))
js(u'  tl.fromTo("#sh0 .st", {scaleX: 0}, X({scaleX: 1, duration: .3, ease: "power2.out"}), %.3f);' % (t_ale - 0.1))
g.sfx("pop", CH[0][1]); g.sfx("click", t_ale - 0.1); g.sfx("kaching", CH[1][1] + 0.1); g.sfx("pop", CH[2][1])

# 7 · ABOVE — her day: 15–20 reels in the morning, the first out by the evening ------
t_ya, t_15, t_zran = S(u"Я", 37.27), S(u"15-20", 38.38), S(u"зранку", 39.48)
t_vech, t_vyh = S(u"вечора", 41.80), S(u"виходять", 42.96)
F.append(u'''
        <div id="day" class="glass day hid">
          <div class="ends"><span>ранок</span><span>вечір</span></div>
          <div class="trk"><i class="fill" id="dfill"></i><i class="dot" style="left:-6px"></i><i class="dot" style="right:-6px"></i></div>
          <div class="row"><span class="chip hid" id="dc1"><i></i>15–20 рілсів знято</span>
            <span class="chip on hid" id="dc2"><i></i>перші вийшли</span></div>
        </div>''')
js(u'''
  rise("#day", %.3f);
  pop("#dc1", %.3f);
  tl.fromTo("#dfill", {scaleX: 0}, X({scaleX: 1, duration: %.3f, ease: "power1.inOut"}), %.3f);
  pop("#dc2", %.3f);
  sink("#day", %.3f);
''' % (t_ya - 0.1, t_15 - 0.05, t_vech - t_zran, t_zran, t_vyh - 0.05, t_cta - 0.3))
g.sfx("pop", t_ya - 0.1); g.sfx("click-soft", t_15); g.sfx("notification", t_vyh - 0.05)

# 8 · CTA — the pill in the subtitle band ------------------------------------------------
F.append(u'''        <div id="ctp" class="pill hid" style="left:0; right:0; margin:auto; width:max-content; top:1404px;
             font-size:46px; padding:28px 56px">Підпишись — монтаж з Клодом</div>''')
js(u'  pop("#ctp", %.3f);' % (t_cta - 0.05))
g.sfx("pop", t_cta)
BLACKOUT.append((t_cta - 0.05, DUR))

# ---------------------------------------------------------------- half screens + their mattes
for i, (a, b) in enumerate(HALF):
    g.matte("half%d" % (i + 1), round(a - 0.1, 3), round(b - a + 1.2, 3))
    js("  half(%.3f, %.3f);" % (a, b))


def main():
    print(" ".join(u"%s/%.1f" % (c["w"], c["s"]) for c in CAPS))
    chunks = g.chunks(CAPS, place=PLACE)
    doc = g.document(title=u"Reel 84 — скільки часу Клод монтує відео", plate="assets/base.mp4",
                     behind="\n".join(B), panel="\n".join(P), front="\n".join(F), cover="\n".join(C),
                     js="\n".join(J), chunks=chunks, blackout=BLACKOUT, extra_css=EXTRA)
    g.write(HERE, doc)
    print("index.html  %d caption chunks, %d sfx cues, %d mattes, %d memes"
          % (len(chunks), len(g.cues), len(g.mattes), len(g.memes)))


main()
