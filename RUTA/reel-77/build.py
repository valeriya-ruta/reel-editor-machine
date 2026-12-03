# -*- coding: utf-8 -*-
"""Reel 77 — «Що таке Claude Duet і чи варто ним користуватися?».
Posts Tue 9 Dec 2026. Batch 2026-12-02 (raw 20261202_120712), level: WAY LESS
(her call). So: captions, the cover text behind her in the first seconds, her own
cuts and punch-ins, one meme, and one small moment (a numbered chip «1 / 2 / 3»
on По-перше / По-друге / По-третє). No half screens, no full-screen UI, no
shuffles, no CTA pill.

Chain: behind «Чи варто Claude Duet?» (cover frame, from frame 0) -> her cuts
and punch-ins («Ні! … Ні!») -> meme 62 «була зроблена грандіозна робота, але
вийшло погано» on «Ідея дуже класна. Але реалізація фігова.» -> chip «1» on
«По-перше» (proactivity is late) -> her punch-ins («Чуєш? А ти не зробила це…»,
«Боже! Правда.») -> chip «2» on «По-друге» (cut off from main Claude) -> chip «3»
on «По-третє» (writes to other chats, but «дозволити, дозволити, дозволити»)
-> verdict, waitlist, «поділись враженнями», corporate America -> «підпишись».

usage: python3 build.py   (then: sh work/b1021/mattes.sh 77; python3 tools/sfx.py mix 77)
"""
import io
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "tools"))
from gstyle import G, Words, load_caps  # noqa: E402

NN = "77"
DUR = float(io.open(os.path.join(HERE, "DUR.txt")).read())   # (plate frames - 0.5) / 30, floored
g = G(dur=DUR, reel=NN)

# raw-take seconds -> plate seconds (cut.json), so beats can be written against the take
CLIPS = json.load(io.open(os.path.join(ROOT, "work", "r77", "cut.json"), encoding="utf-8"))["clips"]


def R(raw):
    best = None
    for c in CLIPS:
        if c["src_in"] - 0.05 <= raw <= c["src_in"] + c["dur"] + 0.05:
            return round(c["tl"] + raw - c["src_in"], 3)
        d = min(abs(raw - c["src_in"]), abs(raw - c["src_in"] - c["dur"]))
        if best is None or d < best[0]:
            best = (d, c["tl"] + max(0, min(raw - c["src_in"], c["dur"])))
    return round(best[1], 3)


# whisper's token -> what she said (align.txt has the rest restored from script.txt)
FIX = {
    u"бау,": u"вау,", u"Вуууу": None, u"Фіхови.": u"фігова.", (u"була.", 39.9): u"була",
    (u"По", 42.2): u"По-перше,", (u"перше", 42.5): None, u"ця тача": u"ця задача",
    u"Кхах!": None, u"Йоууууууу": None,
    (u"до", 132.4): u"замість", (u"землі", 132.5): u"того,", u"СООЩОБ": u"щоб",
    u"«Руби": u"«Роби!»", u"асистенції.": u"асистента.", u"за компітором": u"за комп'ютером",
    u"слайці.": u"Slack.", (u"з", 204.1): u"зі Slack, з", u"націлював": u"не цільова", u"деторію": u"аудиторія",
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
# geometry, measured on this plate: her hair top is y≈490-500 from 1.5 s to the
# cover's end (443 on frame 0, she bobs to ~597 at 0.7 s); her head top on the wide
# shots of the chip beats is y≈480-500. Two lines at 118 px from y 322: the foot of
# «Claude Duet?» sits just behind her hair, the lines stay inside x 90-900.
COVER_TOP, COVER_PX = 322, 118
CHIP_TOP = 300          # 132 px chip, ends y 432: clear of her hair
g.cta_start = S(u"А", 268.12)

# 1 · BEHIND — the cover: «Чи варто Claude Duet?», readable from frame 0 --------------
t_skaz = E(u"сказати.", 5.86)
B.append(u'''        <div id="bw1" class="big" data-layout-allow-occlusion style="top:%dpx; font-size:%dpx">Чи варто<br>Claude Duet?</div>''' % (COVER_TOP, COVER_PX))
g.matte("b1", 0.0, round(t_skaz + 0.3, 3))
js(u'  sink("#bw1", %.3f);' % (t_skaz - 0.2))
BLACKOUT.append((S(u"Claude", 2.50) - 0.03, E(u"Duet,", 2.72)))     # the cover says «Claude Duet» as she does

# 1b · ABOVE — the app itself, her ask 2026-12-03: its real icon (App Store artwork,
# 1024 px) and its name in a Claude-like serif. Lands on «Claude Duet — це новий
# застосунок від Claude» and once more on «Якщо в тебе вже був Claude Duet».
EXTRA += u"""
    @font-face { font-family: "DuetSerif"; src: url("assets/fonts/SourceSerif4-600.ttf"); font-weight: 600; }
    .duet { position: absolute; left: 0; right: 0; margin: auto; top: 300px; width: max-content;
            display: flex; align-items: center; gap: 26px; }
    .duet img { width: 150px; height: 150px; border-radius: 34px; display: block;
                box-shadow: 0 2px 6px rgba(20,12,12,.18), 0 16px 40px rgba(20,12,12,.28); }
    .duet .nm { font-family: "DuetSerif", Georgia, serif; font-weight: 600; font-size: 92px; color: #fff;
                letter-spacing: -0.02em; line-height: 1; overflow: hidden; padding: 6px 4px 12px 0;
                text-shadow: 0 6px 30px rgba(20,12,12,.35), 0 2px 8px rgba(20,12,12,.25); }
    .duet .nm span { display: inline-block; }
"""
def duet(i, t0, t1):
    F.append(u'        <div id="du%d" class="duet hid"><img src="assets/claude-duet.png" alt=""><div class="nm"><span>Claude Duet</span></div></div>' % i)
    js(u'''
  tl.set("#du%(i)d", {autoAlpha: 1}, %(a).3f);
  tl.fromTo("#du%(i)d img", {scale: .2, rotation: -25, autoAlpha: 0}, X({scale: 1, rotation: 0, autoAlpha: 1, duration: .6, ease: "back.out(1.7)"}), %(a).3f);
  tl.fromTo("#du%(i)d .nm span", {xPercent: -105}, X({xPercent: 0, duration: .55, ease: "power3.out"}), %(a).3f + .22);
  tl.to("#du%(i)d", {autoAlpha: 0, y: -40, duration: .35, ease: "power2.in"}, %(b).3f);
''' % {"i": i, "a": t0, "b": t1})
    g.sfx("pop", t0)
duet(1, S(u"Claude", 7.25) - 0.05, E(u"проактивним.", 12.45) + 0.15)
duet(2, S(u"Claude", 214.2) - 0.05, E(u"враженнями,", 216.3) - 0.1)

# 2 · MEME — 62 «грандіозна робота, але вийшло погано» on «реалізація фігова» ----------
t_fig = S(u"фігова.", 48.21) + 0.70     # its caption end runs on over the held second; the word itself is ~0.7 s
t_m = t_fig
assert t_m + 1.0 <= S(u"По-перше,", 52.00) - 0.08, (t_m, S(u"По-перше,", 52.00))   # off «По-перше» and chip 1
g.meme(F, J, "62", t_m, dur=1.0)

# 3 · ABOVE — the one small moment: a numbered chip on По-перше / По-друге / По-третє ---
NUMS = [(u"1", S(u"По-перше,", 52.00), E(u"затримана.", 55.2)),
        (u"2", S(u"По-друге,", 117.11), E(u"відірваний", 120.19)),
        (u"3", S(u"По-третє,", 147.84), E(u"чати", 151.10))]
for n, t0, t1 in NUMS:
    F.append(u'        <div id="n%s" class="nchip hid">%s</div>' % (n, n))
    js(u'  tl.fromTo("#n%s", {autoAlpha: 0, y: 70, scale: .9}, X({autoAlpha: 1, y: 0, scale: 1, duration: .55, ease: "back.out(1.4)"}), %.3f);' % (n, t0 - 0.05))
    js(u'  tl.to("#n%s", {autoAlpha: 0, y: -60, scale: .94, duration: .4, ease: "power2.in"}, %.3f);' % (n, t1 + 0.1))
    g.sfx("pop", t0 - 0.05)
EXTRA += u"""
    .nchip { position: absolute; left: 0; right: 0; margin: auto; top: %dpx; width: 132px; height: 132px;
             border-radius: 40px; background: #fff; color: #7A1424; font-weight: 700; font-size: 84px;
             letter-spacing: -0.04em; display: flex; align-items: center; justify-content: center;
             box-shadow: 0 1px 3px rgba(36,25,25,.10), 0 10px 30px rgba(36,25,25,.14); }
""" % CHIP_TOP


def main():
    chunks = g.chunks(CAPS, place=PLACE)
    doc = g.document(title=u"Reel 77 — чи варто Claude Duet", plate="assets/base.mp4",
                     behind="\n".join(B), panel="\n".join(P), front="\n".join(F), cover="\n".join(C),
                     js="\n".join(J), chunks=chunks, blackout=BLACKOUT, extra_css=EXTRA)
    g.write(HERE, doc)
    print("index.html  %d caption chunks, %d sfx cues, %d mattes, %d memes" % (len(chunks), len(g.cues), len(g.mattes), len(g.memes)))


main()
