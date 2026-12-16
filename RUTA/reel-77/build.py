# -*- coding: utf-8 -*-
"""Reel 77 — «Це можна зробити в antigravity». Batch 1215 (raw 20261215_125859).
STYLE.md §00 + her review of reel 61; reel-61 / reel-72 skeleton.

The written hook (the «Кидаєш посилання в Antigravity — і все.» comment) was not
recorded: the plate opens on «Звичайно, можна було б взяти для цього Antigravity».
Her head sits high on this plate (top ≈ y 400-470), so: no half screen (her face
would sit under the panel), the scheme is a full screen, and everything above her
is one short row at y 292-385.

Chain: behind «Antigravity» (cover) -> shuffle what-for-what (картинки · ChatGPT,
презентації · NotebookLM, пошук · Gemini) -> meme 43 «Бля шо куда» -> chip
«Експертка з автоматизацій» -> FULL the scheme: 4 platforms -> одна задача,
struck; одна платформа -> задача ✓ (camera pans top -> bottom -> out) -> a row of
tool tiles that keeps scrolling on «знайдеш ще більше» -> shuffle «розповідаю про
ШІ» / meme 35 / «працюю щодня» -> behind «без виїбонів» -> meme 07 side-eye ->
checklist shuffle (сама тестувала ✓, дійсно корисне ✓, гарно виглядає онлайн ✗)
-> CTA pill «Подобається? Підпишись».

usage: python3 build.py [-v]
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "tools"))
from gstyle import G, Words, load_caps, mark  # noqa: E402

NN = "77"
DUR = float(open(os.path.join(HERE, "DUR")).read())
g = G(dur=DUR, reel=NN)

FIX = {}
exec(open(os.path.join(HERE, "fix.py"), encoding="utf-8").read())
CAPS = load_caps(NN, FIX)
W = Words(CAPS)
S, E = W.s, W.e

B, P, F, C, J = [], [], [], [], []
BLACKOUT, PLACE = [], []

g.cta_start = S(u"Якщо", 55.17)


def js(s):
    J.append(s)


EXTRA = u'''
    /* her head is high on this plate (top ≈ 400-470): the slot sits at 292 */
    .shuf { top: 292px; }
    .shuf .chip { font-size: 44px; padding: 16px 30px; gap: 14px; }
    .shuf .chip .mark { width: 46px; height: 46px; color: #7A1424; }
    .shuf .chip b { font-weight: 700; color: #7A1424; }
    .shuf .chip .sep { color: #8A7373; }
    .shuf .chip .check { width: 40px; height: 40px; }
    .shuf .chip .check.on::after { left: 11px; top: 4px; width: 10px; height: 20px; }
    .xbox { width: 40px; height: 40px; border-radius: 12px; border: 3px solid #DEBFBF; position: relative; flex: none; }
    .xbox::before, .xbox::after { content: ""; position: absolute; left: 6px; top: 15px; width: 22px; height: 4px;
                                  border-radius: 2px; background: #7A1424; }
    .xbox::before { transform: rotate(45deg); } .xbox::after { transform: rotate(-45deg); }
    .strk { position: relative; }
    .strk u { position: absolute; left: -4px; right: -4px; top: 52%; height: 4px; border-radius: 2px;
              background: #7A1424; transform-origin: 0 50%; transform: scaleX(0); }

    /* the row of tools above her head that keeps going */
    #tools { position: absolute; left: 90px; top: 292px; width: 900px; height: 100px; overflow: hidden;
             -webkit-mask-image: linear-gradient(90deg, transparent 0, #000 60px, #000 840px, transparent 900px);
                     mask-image: linear-gradient(90deg, transparent 0, #000 60px, #000 840px, transparent 900px); }
    #trow { position: absolute; left: 0; top: 4px; display: flex; gap: 16px; }
    .tt { width: 88px; height: 88px; border-radius: 24px; background: #fff; flex: none;
          display: flex; align-items: center; justify-content: center;
          box-shadow: 0 1px 3px rgba(36,25,25,.10), 0 6px 16px rgba(36,25,25,.14); color: #7A1424; }
    .tt .mark { width: 46px; height: 46px; }

    /* the scheme's full screen */
    #cover { background: radial-gradient(120% 80% at 50% 35%, #FFFFFF 0%, #F6EFEF 70%, #F1E7E7 100%); }
    #camC { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; will-change: transform; }
'''

# 1 · BEHIND — «Antigravity», the hook word and the cover frame ---------------------
t_ag = S(u"для цього Antigravity,", 1.75)
B.append(u'        <div id="bw1" class="big hid" data-layout-allow-occlusion style="top:300px; font-size:170px">Antigravity</div>')
g.matte("b1", 0.0, 3.0)
js(u'  rise("#bw1", 0.05); sink("#bw1", 2.35);')
g.sfx("whoosh-short", 0.1)
BLACKOUT.append((t_ag - 0.03, E(u"для цього Antigravity,", 1.75)))

# 2 · SHUFFLE — a tool for every job ---------------------------------------------------
SH1 = [(u'%s<span>Картинки</span><span class="sep">·</span><b>ChatGPT</b>' % mark("openai", 40), S(u"картинок", 2.65) - 0.1),
       (u'<i></i><span>Презентації</span><span class="sep">·</span><b>NotebookLM</b>', S(u"презентацій", 4.05) - 0.1),
       (u'%s<span>Пошук</span><span class="sep">·</span><b>Gemini</b>' % mark("googlegemini", 40), S(u"пошуку", 5.45) - 0.1)]
for i, (html, _) in enumerate(SH1):
    F.append(u'        <div id="sa%d" class="shuf hid"><span class="chip">%s</span></div>' % (i, html))
js(u'  shuffle(["#sa0", "#sa1", "#sa2"], [%s], %.3f);' % (", ".join("%.3f" % t for _, t in SH1), S(u"одночасно.", 7.85) + 0.2))
for _, t in SH1:
    g.sfx("pop", t)

# meme — «юзати все це одночасно» -> «Бля шо куда»
g.meme(F, J, "43", E(u"одночасно.", 7.85) + 0.1, dur=1.2)

# 3 · ABOVE — who she is -----------------------------------------------------------------
t_exp = S(u"експертка", 12.23)
F.append(u'        <div id="ex" class="shuf hid"><span class="chip"><i></i>Експертка з автоматизацій</span></div>')
js(u'  rise("#ex", %.3f, 50); sink("#ex", %.3f);' % (t_exp - 0.15, S(u"рутину", 16.21) + 0.2))
g.sfx("pop", t_exp - 0.15)

# 4 · FULL — the scheme: many platforms for one job (no) / one platform set up (yes) ----
f0 = S(u"моя", 18.50) - 0.3
t_mil, t_odn, t_zad = S(u"мільйон", 20.14), S(u"однієї", 21.42), S(u"задачі,", 21.76)
t_nal, t_odnu = S(u"налаштувати", 22.63), S(u"одну", 23.17)
t_vona, t_kor = S(u"вона", 24.13), S(u"корисною.", 25.17)
f1 = E(u"корисною.", 25.17) + 0.05
C.append(u'''
        <div id="camC"><svg class="sk" id="skC" data-layout-allow-occlusion width="1080" height="1920" viewBox="0 0 1080 1920"></svg></div>''')
js(u'''
  gsap.set("#camC", {y: 190});
  sketch("c1", "skC"); box("c1", 330, 700, 420, 140, {seed: 3, fill: true});
  label("c1", 540, 788, "одна задача", {size: 60});
  draw("c1", %(f0).3f + .25, .55);
  sketch("c2", "skC");
  box("c2", 110, 330, 390, 120, {seed: 5}); label("c2", 305, 408, "Antigravity", {size: 52});
  box("c2", 580, 330, 390, 120, {seed: 7}); label("c2", 775, 408, "ChatGPT", {size: 52});
  box("c2", 110, 480, 390, 120, {seed: 9}); label("c2", 305, 558, "NotebookLM", {size: 52});
  box("c2", 580, 480, 390, 120, {seed: 11}); label("c2", 775, 558, "Gemini", {size: 52});
  draw("c2", %(mil).3f - .1, .4);
  sketch("c3", "skC");
  arrow("c3", 305, 608, 430, 690, {seed: 13, bend: -.1}); arrow("c3", 775, 608, 650, 690, {seed: 15, bend: .1});
  draw("c3", %(odn).3f - .2, .35);
  sketch("c4", "skC");
  ln("c4", 95, 315, 985, 860, {stroke: "#7A1424", strokeWidth: 9, seed: 21});
  ln("c4", 95, 860, 985, 315, {stroke: "#7A1424", strokeWidth: 9, seed: 23});
  draw("c4", %(zad).3f + .25, .3);
  tl.to("#camC", {y: -240, duration: 1.0, ease: "power3.inOut"}, %(nal).3f - .35);
  sketch("c5", "skC"); box("c5", 95, 1010, 480, 170, {seed: 25, fill: true});
  label("c5", 335, 1110, "одна платформа", {size: 54});
  draw("c5", %(odnu).3f - .25, .5);
  sketch("c6", "skC"); arrow("c6", 590, 1095, 690, 1095, {seed: 27, bend: -.12});
  box("c6", 700, 1010, 285, 170, {seed: 29}); label("c6", 842, 1110, "задача", {size: 56});
  draw("c6", %(vona).3f - .1, .4);
  sketch("c7", "skC");
  ln("c7", 770, 1235, 825, 1290, {stroke: "#7A1424", strokeWidth: 10, seed: 31});
  ln("c7", 825, 1290, 925, 1195, {stroke: "#7A1424", strokeWidth: 10, seed: 33});
  draw("c7", %(kor).3f - .1, .25);
  tl.to("#camC", {y: -110, duration: .9, ease: "power3.inOut"}, %(kor).3f + .1);
  full(%(f0).3f, %(f1).3f);
''' % {"f0": f0, "f1": f1, "mil": t_mil, "odn": t_odn, "zad": t_zad, "nal": t_nal,
       "odnu": t_odnu, "vona": t_vona, "kor": t_kor})
g.sfx("whoosh-short", f0); g.sfx("click-soft", t_mil); g.sfx("click", t_zad + 0.25)
g.sfx("whoosh-short", t_nal - 0.35); g.sfx("click-soft", t_odnu); g.sfx("click", t_kor); g.sfx("whoosh-short", f1)

# 5 · ABOVE — a row of tools that never ends ----------------------------------------------
TOOLS = ["openai", "googlegemini", "claude", "notion", "make", "perplexity", "canva", "figma", "zapier",
         "airtable", "mistralai", "huggingface", "ollama", "kling", "openrouter", "slack", "googlesheets", "trello"]
F.append(u'        <div id="tools" class="hid"><div id="trow">%s</div></div>'
         % "".join(u'<div class="tt">%s</div>' % mark(s, 46) for s in TOOLS))
t_isn, e_bil = S(u"існує", 26.96), E(u"більйон.", 27.34)
t_shuk, t_bil2 = S(u"шукати,", 30.31), S(u"більше.", 31.49)
js(u'''
  tl.set("#tools", {autoAlpha: 1}, %(a).3f);
  tl.fromTo("#trow .tt", {autoAlpha: 0, y: 40, scale: .7}, X({autoAlpha: 1, y: 0, scale: 1, duration: .4, ease: POP, stagger: .07}), %(a).3f);
  tl.fromTo("#trow", {x: 0}, X({x: -880, duration: %(d).3f, ease: "power1.in"}), %(s).3f);
  tl.to("#tools", {autoAlpha: 0, y: -30, duration: .35, ease: "power2.in"}, %(o).3f);
''' % {"a": t_isn - 0.2, "s": t_shuk - 0.1, "d": E(u"більше.", 31.49) + 0.3 - (t_shuk - 0.1), "o": E(u"більше.", 31.49) + 0.1})
g.sfx("pop", t_isn - 0.2); g.sfx("whoosh-short", t_shuk - 0.1)

# 6 · SHUFFLE — the two stances; meme 35 on «яка я крута» ----------------------------------
t_roz, e_svit = S(u"розповідаю", 33.63), E(u'світі"', 37.59)
t_prac = S(u"працюю", 38.40)
F.append(u'        <div id="sq0" class="shuf hid"><span class="chip"><i></i>«Я розповідаю про ШІ»</span></div>')
F.append(u'        <div id="sq1" class="shuf hid"><span class="chip"><i></i>«Я працюю щодня»</span></div>')
js(u'  shuffle(["#sq0"], [%.3f], %.3f);' % (t_roz - 0.15, e_svit - 0.05))
g.sfx("pop", t_roz - 0.15)
g.meme(F, J, "35", e_svit + 0.08, dur=1.0)
t_sq1 = e_svit + 1.15
js(u'  shuffle(["#sq1"], [%.3f], %.3f);' % (t_sq1, S(u"без", 42.08) - 0.35))
g.sfx("pop", t_sq1)

# 7 · BEHIND — «без виїбонів» ----------------------------------------------------------------
t_bez, e_vy = S(u"без", 42.08), E(u'виїбонів".', 42.64)
B.append(u'        <div id="bw2" class="big hid" data-layout-allow-occlusion style="top:300px; font-size:150px">без виїбонів</div>')
g.matte("b2", round(t_bez - 0.55, 3), round(e_vy - t_bez + 1.25, 3))
js(u'  rise("#bw2", %.3f); sink("#bw2", %.3f);' % (t_bez - 0.3, e_vy + 0.3))
g.sfx("whoosh-short", t_bez - 0.3)
BLACKOUT.append((t_bez - 0.03, e_vy))

# meme — «користуйтесь тим, користуйтесь цим» -> side-eye
g.meme(F, J, "07", E(u'цим".', 47.26) + 0.08, dur=1.1)

# 8 · SHUFFLE — the checklist: what she shows ------------------------------------------------
CK = [(u'<span class="check on"></span>Сама тестувала', S(u"тестувала", 49.78) - 0.1),
      (u'<span class="check on"></span>Дійсно корисне', S(u"дійсно", 51.93) - 0.1),
      (u'<span class="xbox"></span><span class="strk">Просто гарно виглядає<u></u></span>', S(u"гарно", 53.71) - 0.1)]
for i, (html, _) in enumerate(CK):
    F.append(u'        <div id="sc%d" class="shuf hid"><span class="chip">%s</span></div>' % (i, html))
js(u'  shuffle(["#sc0", "#sc1", "#sc2"], [%s], %.3f);' % (", ".join("%.3f" % t for _, t in CK), g.cta_start - 0.1))
js(u'  tl.to("#sc2 .strk u", {scaleX: 1, duration: .35, ease: "power2.out"}, %.3f);' % (E(u"онлайн.", 54.77) - 0.35))
for _, t in CK:
    g.sfx("pop", t)
g.sfx("click", E(u"онлайн.", 54.77) - 0.35)

# 9 · CTA — the pill in the subtitle band -------------------------------------------------------
F.append(u'''        <div id="ctp" class="pill hid" style="left:0; right:0; margin:auto; width:max-content; top:1404px;
             font-size:46px; padding:28px 56px">Подобається? Підпишись</div>''')
js(u'  pop("#ctp", %.3f);' % (g.cta_start - 0.05))
g.sfx("pop", g.cta_start)
BLACKOUT.append((g.cta_start - 0.05, DUR))


def main():
    chunks = g.chunks(CAPS, place=PLACE)
    doc = g.document(title=u"Reel 77 — Це можна зробити в Antigravity", plate="assets/base.mp4",
                     behind="\n".join(B), panel="\n".join(P), front="\n".join(F), cover="\n".join(C),
                     js="\n".join(J), chunks=chunks, blackout=BLACKOUT, extra_css=EXTRA)
    g.write(HERE, doc)
    print("index.html  %d caption chunks, %d sfx cues, %d mattes, memes %s" % (
        len(chunks), len(g.cues), len(g.mattes), [(m[0][:2], round(m[1], 2)) for m in g.memes]))
    if "-v" in sys.argv:
        print(" ".join(u"%s/%.1f" % (c["w"], c["s"]) for c in CAPS))


main()
