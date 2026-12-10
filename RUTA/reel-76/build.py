# -*- coding: utf-8 -*-
"""Reel 76 — «Звідки в моїх рілсах взялися меми і як їх вставляє Claude?».
Posts Mon 8 Dec 2026. Batch 2026-12-02 (raw 20261202_115814), level: normal
(the locked look, reel-61 density). STYLE.md §00 + her review of reel 61.

This reel is ABOUT the meme system, so her real setup is the content:

Chain: behind «Звідки в рілсах меми?» (cover frame, from frame 0) -> FULL 1:
her Google Drive «Memes» folder, a grid of 12 real meme files; Claude «looks
at each» (a selection sweeps the grid) -> the instruction he wrote, MEMES.md
as GitHub renders it: real rows; «тема» lights the section, «вайб» the
feeling column, «прикол» the caption column; it scrolls on «передивилася» ->
her: «…штучний інтелект ще не може в постіронію» -> meme 44 «ні бе ні ме» ->
FULL 2: the repo folder on GitHub (MEMES.md + every image), the images light
on «картинкою», MEMES.md at the bottom -> its rules: «Max 3 per reel» lit on
«двох-трьох мемів» with the pill «на один рілс — не більше 2-3 мемів»,
«Match the feeling…» on «реально в тему» -> glass card: this reel's own
timeline (frames of the plate), the two memes it really uses drop onto it
on «в потрібні місця» -> meme 35 «deal with it» on «нічого не треба робити»
-> CTA pill «Дати вам цей файл?».

usage: python3 build.py   (then: sh work/b1021/mattes.sh 76; python3 tools/sfx.py mix 76)
"""
import io
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "tools"))
from gstyle import G, Words, load_caps, mark, esc  # noqa: E402

NN = "76"
DUR = float(io.open(os.path.join(HERE, "DUR.txt")).read())   # (plate frames - 0.5) / 30, floored
g = G(dur=DUR, reel=NN)

# raw-take seconds -> plate seconds (cut.json), so beats can be written against the take
CLIPS = json.load(io.open(os.path.join(ROOT, "work", "r76", "cut.json"), encoding="utf-8"))["clips"]


def R(raw):
    best = None
    for c in CLIPS:
        if c["src_in"] - 0.05 <= raw <= c["src_in"] + c["dur"] + 0.05:
            return round(c["tl"] + raw - c["src_in"], 3)
        d = min(abs(raw - c["src_in"]), abs(raw - c["src_in"] - c["dur"]))
        if best is None or d < best[0]:
            best = (d, c["tl"] + max(0, min(raw - c["src_in"], c["dur"])))
    return round(best[1], 3)


FIX = {
    u"науден": u"на один", (u"на", 36.0): u"не", u"монтуварілся,": u"монтує рілс,", (u"може", 44.3): u"можуть",
    u"роботи": u"робиться в", u"охмари,": u"хмарі,", (u"роботи.", 50.3): u"робити.", (u"роботи.", 51.0): None,
}
CAPS = load_caps(NN, FIX)
W = Words(CAPS)


def S(w, raw):
    return W.s(w, R(raw))


def E(w, raw):
    return W.e(w, R(raw))


B, P, F, C, J = [], [], [], [], []
BLACKOUT, PLACE = [], []


def js(s):
    J.append(s)


EXTRA = u""

# ------------------------------------------------------------------ 1 · BEHIND — the cover
# Her note 2026-12-02: the cover is the hook as a short phrase, readable from frame 0.
# Two sizes so it fits x 90-900 and her hair just overlaps the lower edge of «меми?».
t_memiv = E(u"мемів,", 4.97)
B.append(u'''        <div id="bw1" class="big" data-layout-allow-occlusion style="top:325px; font-size:112px">Звідки в рілсах<br>
          <span style="font-size:232px; line-height:1">меми?</span></div>''')
g.matte("b1", 0.0, round(t_memiv + 0.75, 3))
js(u'  sink("#bw1", %.3f);' % (t_memiv + 0.3))

# ------------------------------------------------------------------ 2 · FULL 1 — Drive -> MEMES.md
DRIVE = [u"42-harold-dedlajn-vchora", u"57-khospade-kuda-ia-zhmav-kitten-b", u"30-old-man-nikhuia-sobi",
         u"44-goat-ni-be-ni-me", u"27-mister-kot-vstyhaiem-dedlajn", u"08-cat-screaming-at-laptop",
         u"51-shrek-side-look", u"31-dark-kermit-smoking-ot-by-zaraz-v-durku", u"63-fish-sho-za-khujnia",
         u"28-yeti-vizmesh-shche-proekt-davajte", u"14-cat-shocked-closeup", u"35-hamster-sunglasses"]
cards = []
for i, n in enumerate(DRIVE):
    x, y = 186 + (i % 4) * 146, 146 + (i // 4) * 160
    cards.append(u'<div class="dv-card" id="dc%d" style="left:%dpx;top:%dpx"><div class="dv-cn"><i></i>%s.jpg</div>'
                 u'<img src="assets/drive/%s.jpg"></div>' % (i, x, y, n, n))
# MEMES.md, the real rows of one section, rendered the way GitHub shows a .md
ROWS = [(u"23", u"yakyj-status-po-zadachi-dark-painting", u"який статус по задачі", u"dread, hiding", u"client/manager chasing, \"any update?\""),
        (u"26", u"lovebird-nicho-nicho-vstyhaiem", u"нічо нічо встигаєм", u"calm denial", u"she says she'll make the deadline (she won't)"),
        (u"42", u"harold-dedlajn-vchora", u"зараз подивлюсь, коли дедлайн / Вчора", u"forced smile, pain", u"the deadline was already yesterday"),
        (u"28", u"yeti-vizmesh-shche-proekt-davajte", u"— Візьмеш ще один проект? Я: давайте", u"yes-person gremlin", u"taking on too many projects, can't say no"),
        (u"33", u"dog-old-pc-des-projob-ale-de", u"десь пройоб але де", u"debugging, lost", u"hunting for the mistake, \"something's off but what\"")]
trs = u"".join(u'<tr><td>%s</td><td class="fn">%s</td><td class="cc">%s</td><td class="fc">%s</td><td>%s</td></tr>'
               % tuple(esc(c) for c in r) for r in ROWS)
GHBAR = u'<div class="gh-top"><b>GitHub</b><span>%s</span></div>'
C.append(u"""
        <div id="stage" data-layout-ignore>
          <div id="drv" class="win">
            <div class="dv-top"><span class="dv-logo">%(gd)s</span><b>Drive</b><div class="dv-search">Search in Drive</div></div>
            <div class="dv-new">+&nbsp; New</div>
            <div class="dv-nav" style="top:136px"><div class="on">My Drive</div><div>Shared with me</div><div>Recent</div><div>Starred</div><div>Trash</div></div>
            <div class="dv-crumb">My Drive &nbsp;›&nbsp; <span id="crumb">Memes</span></div>
            <div class="dv-files">Files</div>
            %(cards)s
          </div>
          <div id="md" class="win">
            %(bar_md)s
            <div class="gh-tabs"><span class="on">Preview</span><span>Code</span><span>Blame</span></div>
            <div id="mdb" class="md-body">
              <div class="md-h1">Meme library: comic relief for Ruta's reels</div>
              <div class="md-p">63 files, all in this folder as <code>NN-slug.ext</code>. Read this index, pick by <b>use</b>, never by browsing the images.</div>
              <div class="md-h3"><span id="h3">Deadlines &amp; work (the workhorse set for a freelancer/agency reel)</span></div>
              <table id="tb"><colgroup><col style="width:30px"><col style="width:150px"><col style="width:186px"><col style="width:126px"><col style="width:232px"></colgroup>
                <tr><th>#</th><th>file</th><th class="cc">caption</th><th class="fc">feeling</th><th>use when…</th></tr>%(trs)s</table>
            </div>
          </div>
        </div>""" % {"gd": mark("googledrive", 26), "cards": u"\n            ".join(cards),
                     "bar_md": GHBAR % u"RUTA / assets / memes / <b>MEMES.md</b>", "trs": trs})
EXTRA += u"""
    #cover { background: radial-gradient(120% 80% at 50% 35%, #FFFFFF 0%, #F6EFEF 70%, #F1E7E7 100%); }
    #stage, #stage2 { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; perspective: 2200px; }
    .win { position: absolute; left: 0; top: 0; width: 780px; height: 640px; background: #fff; overflow: hidden;
           border-radius: 16px; font-family: "Google Sans", sans-serif; color: #1f1f1f;
           box-shadow: 0 2px 6px rgba(36,25,25,.10), 0 30px 80px rgba(36,25,25,.22);
           transform-origin: 390px 320px; will-change: transform; opacity: 0; visibility: hidden; }
    .win > div { position: absolute; }
    /* Google Drive, grid view */
    #drv { background: #F8FAFD; }
    .dv-top { left: 0; top: 0; width: 780px; height: 62px; display: flex; align-items: center; gap: 10px; padding-left: 20px; }
    .dv-top b { font-size: 21px; font-weight: 400; color: #444746; }
    .dv-logo .mark { color: #444746; }
    .dv-search { position: absolute; left: 200px; top: 12px; width: 450px; height: 40px; border-radius: 20px; background: #E9EEF6;
                 font-size: 14px; color: #5f6368; line-height: 40px; padding-left: 22px; }
    .dv-new { left: 14px; top: 74px; width: 104px; height: 46px; border-radius: 16px; background: #fff; font-size: 14px; font-weight: 500;
              line-height: 46px; text-align: center; box-shadow: 0 1px 3px rgba(0,0,0,.18); }
    .dv-nav div { width: 160px; height: 32px; line-height: 32px; padding-left: 18px; font-size: 13.5px; color: #1f1f1f; border-radius: 16px; }
    .dv-nav div.on { background: #C2E7FF; font-weight: 500; }
    .dv-crumb { left: 186px; top: 74px; font-size: 21px; color: #444746; }
    #crumb { color: #1f1f1f; border-radius: 8px; padding: 2px 6px; }
    .dv-files { left: 188px; top: 118px; font-size: 13px; font-weight: 500; color: #444746; }
    .dv-card { width: 136px; height: 150px; border-radius: 12px; background: #F0F4F9; }
    .dv-cn { position: absolute; left: 8px; top: 7px; width: 120px; font-size: 11px; font-weight: 500; white-space: nowrap;
             overflow: hidden; text-overflow: ellipsis; display: flex; align-items: center; gap: 6px; }
    .dv-cn i { width: 12px; height: 12px; border-radius: 2px; background: #D93025; flex: none; display: inline-block; }
    .dv-card img { position: absolute; left: 8px; top: 30px; width: 120px; height: 112px; object-fit: cover; border-radius: 6px; }
    /* GitHub, a markdown file and a folder */
    .gh-top { left: 0; top: 0; width: 780px; height: 52px; background: #F6F8FA; border-bottom: 1px solid #D1D9E0;
              display: flex; align-items: center; gap: 16px; padding-left: 20px; font-size: 14px; color: #59636e; }
    .gh-top b { font-size: 17px; color: #1f2328; }
    .gh-top span b { font-size: 14px; color: #1f2328; }
    .gh-tabs { left: 20px; top: 62px; display: flex; gap: 6px; font-size: 13px; }
    .gh-tabs span { padding: 6px 12px; border-radius: 6px; color: #59636e; border: 1px solid transparent; }
    .gh-tabs span.on { color: #1f2328; font-weight: 600; border-color: #D1D9E0; background: #fff; }
    .md-body { left: 28px; top: 108px; width: 724px; color: #1f2328; }
    .md-h1 { font-size: 25px; font-weight: 700; padding-bottom: 8px; border-bottom: 1px solid #D1D9E0; margin-bottom: 12px; }
    .md-p { font-size: 13.5px; line-height: 1.5; margin-bottom: 14px; color: #1f2328; }
    .md-p code, .md-ul code { font-family: monospace; font-size: 12px; background: #EFF2F5; padding: 1px 5px; border-radius: 5px; }
    .md-h3 { font-size: 16px; font-weight: 700; margin-bottom: 10px; }
    .md-h3 span, .hl { border-radius: 4px; padding: 1px 3px; }
    #tb { border-collapse: collapse; font-size: 12px; line-height: 1.35; table-layout: fixed; width: 724px; }
    #tb th, #tb td { border: 1px solid #D1D9E0; padding: 6px 8px; text-align: left; vertical-align: top; }
    #tb th { font-weight: 600; background: #fff; }
    #tb tr:nth-child(odd) td { background: #F6F8FA; }
    #tb td.fn { overflow-wrap: anywhere; color: #59636e; }
    .md-h2 { font-size: 22px; font-weight: 700; padding-bottom: 8px; border-bottom: 1px solid #D1D9E0; margin-bottom: 16px; }
    .md-ul { font-size: 16px; line-height: 1.55; padding-left: 22px; }
    .md-ul li { margin-bottom: 10px; }
    .md-ul li span { border-radius: 5px; padding: 2px 3px; }
    .gh-head { left: 20px; top: 68px; width: 740px; height: 40px; background: #F6F8FA; border: 1px solid #D1D9E0;
               border-radius: 8px 8px 0 0; font-size: 13px; font-weight: 600; color: #59636e; line-height: 40px; padding-left: 16px; }
    .gh-view { left: 20px; top: 108px; width: 740px; height: 512px; overflow: hidden; border: 1px solid #D1D9E0; border-top: 0;
               border-radius: 0 0 8px 8px; }
    #ghl { position: absolute; left: 0; top: 0; width: 738px; }
    .gh-r { height: 34px; line-height: 34px; padding-left: 16px; font-size: 14px; color: #1f2328; border-top: 1px solid #E6EAEF;
            display: flex; align-items: center; gap: 10px; }
    .gh-r:first-child { border-top: 0; }
    .gh-r i { width: 13px; height: 16px; border: 1.6px solid #59636e; border-radius: 2px; display: inline-block; flex: none; }
"""


def cam(px, py, sc, cx=540, cy=800):
    # a window turns and scales about its own centre (390, 320): a point p of it lands
    # at O + s*(p - O) + (x, y); this puts p at (cx, cy)
    return (round(cx - 390 - sc * (px - 390), 1), round(cy - 320 - sc * (py - 320), 1))


def at(p):
    return u"x: %s, y: %s, scale: %s" % (p[1], p[2], p[0])


f0 = S(u"завантажила", 9.34) - 0.12
f1 = E(u"написав.", 25.73) + 0.3
t_papku, t_60, t_kozh = S(u"папку", 10.46), S(u"60", 12.04), S(u"продивитися", 15.58)
t_instr, t_tema, t_vaib, t_pryk = S(u"інструкцію,", 18.06), S(u"тема,", 20.63), S(u"вайб,", 21.39), S(u"прикол", 22.15)
t_pered = S(u"передивилася,", 24.55)
D_WIDE = (1.3,) + cam(390, 320, 1.3)
D_CRUMB = (2.2,) + cam(300, 90, 2.2, cy=760)
D_GRID = (1.55,) + cam(478, 383, 1.55)
M_WIDE = (1.3,) + cam(390, 320, 1.3)
M_H3 = (2.3,) + cam(250, 178, 2.3, cy=760)
M_FEEL = (2.2,) + cam(450, 300, 2.2)
M_CAP = (2.2,) + cam(300, 300, 2.2)
js(u"""
  gsap.set("#drv", {%(dw)s, y: %(dwy)s + 220, scale: %(dws)s * .86, rotationX: 24, rotationY: -20, rotationZ: 5, autoAlpha: 1});
  tl.to("#drv", {%(dw)s, rotationX: 9, rotationY: -12, rotationZ: 2, duration: 1.2, ease: "power3.out"}, %(f0)s + .1);
  tl.to("#drv", {%(dc)s, rotationX: 3, rotationY: 6, rotationZ: 0, duration: 1.0, ease: "power3.inOut"}, %(papku)s - .45);
  tl.fromTo("#crumb", {backgroundColor: "rgba(122,20,36,0)"}, X({backgroundColor: "rgba(122,20,36,.14)", color: "#7A1424", duration: .25}), %(papku)s + .1);
  tl.to("#drv", {%(dg)s, rotationX: 5, rotationY: -6, rotationZ: 1, duration: 1.2, ease: "power3.inOut"}, %(m60)s - .5);
  tl.fromTo("#drv .dv-card", {backgroundColor: "#F0F4F9"}, X({backgroundColor: "#C2E7FF", duration: .12, stagger: .11}), %(kozh)s);
  tl.to("#drv .dv-card", {backgroundColor: "#F0F4F9", duration: .2, stagger: .11}, %(kozh)s + .35);
  tl.to("#drv", {x: %(dwx)s - 1000, rotationY: -35, autoAlpha: 0, duration: .8, ease: "power3.in"}, %(instr)s - .55);
  gsap.set("#md", {%(mw)s, x: %(mwx)s + 1000, rotationX: 8, rotationY: 30});
  tl.set("#md", {autoAlpha: 1}, %(instr)s - .25);
  tl.set("#md", {autoAlpha: 0}, %(f1)s + .9);
  tl.to("#md", {%(mw)s, rotationX: 9, rotationY: -12, rotationZ: 2, duration: 1.0, ease: "power3.out"}, %(instr)s - .2);
  tl.to("#md", {%(mh)s, rotationX: 3, rotationY: 6, rotationZ: 0, duration: 1.0, ease: "power3.inOut"}, %(tema)s - .5);
  tl.to("#h3", {backgroundColor: "#F2C7CA", duration: .25}, %(tema)s);
  tl.to("#md", {%(mf)s, rotationX: 2, rotationY: -5, duration: .75, ease: "power3.inOut"}, %(vaib)s - .45);
  tl.to("#tb .fc", {backgroundColor: "#F9DADC", duration: .25}, %(vaib)s);
  tl.to("#md", {%(mc)s, rotationX: 2, rotationY: 5, duration: .7, ease: "power3.inOut"}, %(pryk)s - .45);
  tl.to("#tb .cc", {backgroundColor: "#F9DADC", duration: .25}, %(pryk)s);
  tl.to("#md", {%(mw)s, rotationX: 10, rotationY: 14, rotationZ: -2, duration: 1.2, ease: "power3.inOut"}, %(pered)s - .4);
  tl.to("#mdb", {y: -70, duration: 1.4, ease: "sine.inOut"}, %(pered)s - .2);
  full(%(f0)s, %(f1)s);
""" % {"dw": at(D_WIDE), "dwy": D_WIDE[2], "dws": D_WIDE[0], "dwx": D_WIDE[1], "dc": at(D_CRUMB), "dg": at(D_GRID),
       "mw": at(M_WIDE), "mwx": M_WIDE[1], "mh": at(M_H3), "mf": at(M_FEEL), "mc": at(M_CAP),
       "f0": "%.3f" % f0, "f1": "%.3f" % f1, "papku": "%.3f" % t_papku, "m60": "%.3f" % t_60,
       "kozh": "%.3f" % t_kozh, "instr": "%.3f" % t_instr, "tema": "%.3f" % t_tema, "vaib": "%.3f" % t_vaib,
       "pryk": "%.3f" % t_pryk, "pered": "%.3f" % t_pered})
g.sfx("whoosh-short", f0); g.sfx("whoosh-short", t_papku - 0.45); g.sfx("click-soft", t_papku + 0.1)
g.sfx("whoosh-short", t_60 - 0.5); g.sfx("click-soft", t_kozh); g.sfx("whoosh", t_instr - 0.55)
g.sfx("click-soft", t_tema); g.sfx("click-soft", t_vaib); g.sfx("click-soft", t_pryk); g.sfx("whoosh-short", f1)

# ------------------------------------------------------------------ 3 · MEME — «ні бе ні ме» on AI and post-irony
t_ironiu = E(u"постіронію.", 31.26)
g.cta_start = S(u"Можливо,", 64.16)
g.meme(F, J, "44", t_ironiu + 0.08, dur=1.15)

# ------------------------------------------------------------------ 4 · FULL 2 — the repo folder -> its rules
FILES = sorted(f for f in os.listdir(os.path.join(ROOT, "assets", "memes")) if not f.endswith(".md")) + [u"MEMES.md"]
ghrows = u"".join(u'<div class="gh-r%s"%s><i></i>%s</div>' % (u" jp" if f.endswith((".jpg", ".png")) else u"",
                                                              u' id="mdrow"' if f == u"MEMES.md" else u"", esc(f)) for f in FILES)
C.append(u"""
        <div id="stage2" data-layout-ignore>
          <div id="gh" class="win">
            %(bar)s
            <div class="gh-head">Name</div>
            <div class="gh-view"><div id="ghl">%(rows)s</div></div>
          </div>
          <div id="rules" class="win">
            %(bar2)s
            <div class="gh-tabs"><span class="on">Preview</span><span>Code</span><span>Blame</span></div>
            <div class="md-body">
              <div class="md-h2">Rules for placing one (her rules, updated 2026-11-23)</div>
              <ul class="md-ul">
                <li><b>Comic relief, after the beat lands.</b> A meme reacts to the line she just said; don't cover a line she is still in the middle of.</li>
                <li><span id="r2"><b>Max 3 per reel</b> (counted as images).</span> <b>Two at once is allowed</b> (a pair, slots <code>l</code> + <code>r</code>), but only when it really makes sense.</li>
                <li><b>Never in the CTA.</b> Nothing from the CTA line's first word to the end.</li>
                <li><b>Profanity is allowed, always.</b></li>
                <li><span id="r5"><b>Match the feeling, not the topic.</b> If nothing fits a moment, put none;</span> 3 is a cap, not a quota.</li>
              </ul>
            </div>
          </div>
        </div>""" % {"bar": GHBAR % u"RUTA / assets / <b>memes</b>", "rows": ghrows,
                     "bar2": GHBAR % u"RUTA / assets / memes / <b>MEMES.md</b>"})
F.append(u'''        <div id="rpill" class="pill hid" style="left:0; right:0; margin:auto; width:max-content; top:300px;
             font-size:44px; padding:26px 48px">на один рілс — не більше 2-3 мемів</div>''')
EXTRA += u"""
    #mdrow { font-weight: 600; }
    #rpill { z-index: 5; }
"""
g0 = S(u"GitHub,", 35.5) - 0.35
g1 = E(u"тему.", 42.78) + 0.3
t_kart, t_prav, t_prop = S(u"картинки.", 37.2), S(u"в правилах", 38.16), S(u"прописано:", 38.47)
t_odyn, t_bilshe, t_real = S(u"на один", 38.97), S(u"більше", 39.74), S(u"реально", 41.87)
ROWH, VIEWH = 34, 512
SCROLL = len(FILES) * ROWH - VIEWH + 2
G_WIDE = (1.3,) + cam(390, 320, 1.3, cy=840)
G_END = (1.75,) + cam(300, 560, 1.75, cy=860)
R_WIDE = (1.3,) + cam(390, 320, 1.3, cy=880)
R_R2 = (1.9,) + cam(280, 228, 1.9, cy=860)
R_R5 = (1.9,) + cam(280, 330, 1.9, cy=860)
js(u"""
  gsap.set("#gh", {%(gw)s, y: %(gwy)s + 220, scale: %(gws)s * .86, rotationX: 24, rotationY: 20, rotationZ: -5});
  tl.set("#gh", {autoAlpha: 1}, %(g0)s);
  tl.to("#gh", {%(gw)s, rotationX: 9, rotationY: 12, rotationZ: -2, duration: 1.1, ease: "power3.out"}, %(g0)s + .1);
  tl.fromTo("#gh .jp", {backgroundColor: "rgba(122,20,36,0)"}, X({backgroundColor: "rgba(122,20,36,.10)", duration: .1, stagger: .025}), %(kart)s - .1);
  tl.to("#ghl", {y: -%(scroll)s, duration: .9, ease: "power2.inOut"}, %(prav)s - .55);
  tl.to("#gh", {%(ge)s, rotationX: 3, rotationY: -5, rotationZ: 0, duration: .9, ease: "power3.inOut"}, %(prav)s - .55);
  tl.fromTo("#mdrow", {backgroundColor: "rgba(122,20,36,0)"}, X({backgroundColor: "#F2C7CA", duration: .2}), %(prav)s + .2);
  tl.to("#gh", {y: %(gwy)s - 1300, rotationX: -20, autoAlpha: 0, duration: .6, ease: "power3.in"}, %(prop)s + .05);
  gsap.set("#rules", {%(rw)s, y: %(rwy)s + 1200, rotationX: 25});
  tl.set("#rules", {autoAlpha: 1}, %(prop)s + .15);
  tl.to("#rules", {%(rw)s, rotationX: 8, rotationY: -10, rotationZ: 1, duration: .8, ease: "power3.out"}, %(prop)s + .2);
  tl.to("#rules", {%(r2)s, rotationX: 3, rotationY: 5, rotationZ: 0, duration: .9, ease: "power3.inOut"}, %(odyn)s - .3);
  tl.to("#r2", {backgroundColor: "#F2C7CA", duration: .3}, %(bilshe)s);
  tl.to("#rules", {%(r5)s, rotationX: 2, rotationY: -5, duration: .9, ease: "power3.inOut"}, %(real)s - .9);
  tl.to("#r5", {backgroundColor: "#F2C7CA", duration: .3}, %(real)s);
  pop("#rpill", %(odyn)s - .05);
  out("#rpill", %(real)s - .35);
  full(%(g0)s, %(g1)s);
""" % {"gw": at(G_WIDE), "gwy": G_WIDE[2], "gws": G_WIDE[0], "ge": at(G_END), "rw": at(R_WIDE), "rwy": R_WIDE[2],
       "r2": at(R_R2), "r5": at(R_R5), "scroll": SCROLL, "g0": "%.3f" % g0, "g1": "%.3f" % g1,
       "kart": "%.3f" % t_kart, "prav": "%.3f" % t_prav, "prop": "%.3f" % t_prop, "odyn": "%.3f" % t_odyn,
       "bilshe": "%.3f" % t_bilshe, "real": "%.3f" % t_real})
g.sfx("whoosh-short", g0); g.sfx("click-soft", t_kart - 0.1); g.sfx("whoosh-short", t_prav - 0.55)
g.sfx("whoosh", t_prop + 0.05); g.sfx("pop", t_odyn - 0.05); g.sfx("click-soft", t_bilshe)
g.sfx("click-soft", t_real); g.sfx("whoosh-short", g1)
BLACKOUT.append((t_odyn - 0.15, E(u"мемів,", 40.56)))     # the pill says it as she does

# ------------------------------------------------------------------ 5 · ABOVE — this reel's own timeline
# (the rebuilt Drive / GitHub screens are camera-zoomed and clipped on purpose: data-layout-ignore)
# Claude picks from the list and drops them into place: the strip is THIS reel (frames of the
# plate), the two thumbnails are the two memes it really uses, landing at their real times.
t_mont, t_vysh, t_dod, t_potr = S(u"монтує рілс,", 46.85), S(u"вишукує", 48.15), S(u"додає", 50.77), S(u"потрібні", 51.53)
t_tak = S(u"так", 58.62)
STRIP = [round(DUR * (i + 0.5) / 6, 2) for i in range(6)]
fr = u"".join(u'<img src="assets/strip/f%d.jpg">' % i for i in range(6))
F.append(u'''
        <div id="tlc" class="glass tlc hid">
          <div class="tl-md" id="tlmd"><i></i>MEMES.md</div>
          <div class="tl-strip" id="tls">%s<b id="tk1"></b><b id="tk2"></b></div>
          <img class="tl-th" id="th1" src="assets/memes/44-goat-ni-be-ni-me.jpg">
          <img class="tl-th" id="th2" src="assets/memes/35-hamster-sunglasses.jpg">
        </div>''' % fr)
EXTRA += u"""
    .tlc { left: 110px; top: 318px; width: 860px; height: 196px; }
    .tl-md { position: absolute; left: 24px; top: 70px; height: 56px; padding: 0 20px; border-radius: 16px; background: #fff;
             display: flex; align-items: center; gap: 10px; font-size: 26px; font-weight: 500; color: #241919;
             box-shadow: 0 1px 3px rgba(36,25,25,.12); }
    .tl-md i { width: 18px; height: 22px; border: 3px solid #7A1424; border-radius: 3px; display: inline-block; }
    .tl-strip { position: absolute; left: 250px; top: 28px; width: 588px; height: 140px; border-radius: 14px; overflow: hidden;
                display: flex; background: #241919; }
    .tl-strip img { width: 98px; height: 140px; object-fit: cover; border-right: 2px solid #241919; }
    .tl-strip b { position: absolute; top: 0; width: 5px; height: 140px; margin-left: -2px; background: #7A1424; opacity: 0;
                  box-shadow: 0 0 0 2px #fff; }
    .tl-th { position: absolute; left: 60px; top: 56px; width: 84px; height: 84px; object-fit: cover; border-radius: 14px;
             border: 4px solid #fff; box-shadow: 0 6px 18px rgba(20,12,12,.25); opacity: 0; visibility: hidden; }
"""

def strip_x(t):
    return 250 + 588 * t / DUR


# ------------------------------------------------------------------ 6 · MEME — «deal with it» on «нічого не треба робити»
t_robyty = E(u"робити.", 61.72)
g.meme(F, J, "35", t_robyty + 0.08, dur=1.1)
x1, x2 = strip_x(g.memes[0][1]), strip_x(g.memes[1][1])
js(u"""
  rise("#tlc", %(mont)s);
  tl.fromTo("#tlmd", {scale: 1}, X({scale: 1.08, duration: .18, yoyo: true, repeat: 1}), %(vysh)s);
  tl.fromTo("#th1", {autoAlpha: 0, scale: .5, x: 0, y: 0}, X({autoAlpha: 1, scale: 1, duration: .35, ease: POP}), %(vysh)s + .15);
  tl.fromTo("#th2", {autoAlpha: 0, scale: .5, x: 0, y: 0}, X({autoAlpha: 1, scale: 1, x: 34, y: -6, duration: .35, ease: POP}), %(vysh)s + .35);
  gsap.set("#tk1", {left: %(k1)s}); gsap.set("#tk2", {left: %(k2)s});
  tl.to("#th1", {x: %(d1)s, y: -44, scale: .9, duration: .55, ease: "power3.inOut"}, %(dod)s);
  tl.to("#tk1", {opacity: 1, duration: .15}, %(dod)s + .5);
  tl.to("#th2", {x: %(d2)s, y: -44, scale: .9, duration: .55, ease: "power3.inOut"}, %(potr)s);
  tl.to("#tk2", {opacity: 1, duration: .15}, %(potr)s + .5);
  sink("#tlc", %(tak)s);
""" % {"mont": "%.3f" % (t_mont - 0.1), "vysh": "%.3f" % t_vysh, "dod": "%.3f" % t_dod, "potr": "%.3f" % t_potr,
       "tak": "%.3f" % (t_tak - 0.1), "k1": round(x1 - 250, 1), "k2": round(x2 - 250, 1),
       "d1": round(x1 - 42 - 60, 1), "d2": round(x2 - 42 - 60, 1)})
g.sfx("pop", t_mont - 0.1); g.sfx("click-soft", t_vysh); g.sfx("click", t_dod + 0.5); g.sfx("click", t_potr + 0.5)

# ------------------------------------------------------------------ 7 · CTA — her question as the pill
t_daty = S(u"дати", 65.58)
F.append(u'''        <div id="ctp" class="pill hid" style="left:0; right:0; margin:auto; width:max-content; top:1404px;
             font-size:42px; padding:26px 48px">Дати вам цей файл? Пиши в коментарях</div>''')
js(u'  pop("#ctp", %.3f);' % (t_daty - 0.1))
g.sfx("pop", t_daty - 0.1)
BLACKOUT.append((t_daty - 0.05, DUR))


def main():
    chunks = g.chunks(CAPS)
    doc = g.document(title=u"Reel 76 — звідки в рілсах меми", plate="assets/base.mp4",
                     behind="\n".join(B), panel="", front="\n".join(F), cover="\n".join(C),
                     js="\n".join(J), chunks=chunks, blackout=BLACKOUT, extra_css=EXTRA)
    g.write(HERE, doc)
    print("index.html  %d caption chunks, %d sfx cues, %d mattes, %d memes" % (len(chunks), len(g.cues), len(g.mattes), len(g.memes)))
    print("strip times", STRIP)


main()
