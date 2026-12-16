# -*- coding: utf-8 -*-
"""Reel 88 — «Claude як рада директорів». RUTA 5a711f20-1644-42d9-ac16-dbfc5b14cf3e.
Raw 20261215_133340. STYLE.md §00 + her review of reel 61; skeleton from reel-61/build.py.

Chain: behind «Claude» (hook, cover frame) -> FULL her GitHub screenshot gh-2 rebuilt
1:1 (flies in tilted; repo name lit on «founder-skill»; zoom on the About line, its
«Eleven free Claude skills» / «test a business before you launch it» marked; zoom on
Fork 865, the star turns on) -> HALF 1 founder-board: ідея -> Hormozi / Thiel / Jobs
(the repo's own About text) -> shuffle slot: the skills one by one (folder-style chips)
-> HALF 2 founder-consumer: 100 buyers -> shuffle continues to founder-plan -> meme 60
-> CTA: the repo card returns + «Пиши СКІЛ в коментарях».

usage: python3 build.py   (then: sh work/b1021/mattes.sh 88; python3 tools/sfx.py mix 88)
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "tools"))
from gstyle import G, Words, load_caps  # noqa: E402

NN = "88"
DUR = 57.083           # (1713 plate frames - 0.5) / 30
g = G(dur=DUR, reel=NN)

# whisper -> what she said (script spelling). Re-heard 44.9-47.5 with whisper medium:
# the script's «founder-plan збирає все в один бізнес-план» scores best (-0.13 vs -0.32).
FIX = {
    u"Біжи": u"Більшість", u"зазнаєш,": u"не знає,",
    (u"фаундер", 18.8): u"founder-consumer", u"консумер,": None, u"тістої": u"тестує",
    u"дейністі.": u"ідею на", (u"та", 20.9): u"100",
    u"видеоколон": u"від якого",
    (u"фаундер", 44.9): u"founder-plan", u"план,": None, u"але": u"збирає", (u"я", 45.9): u"все",
    u"вважаю,": u"в", (u"що", 46.5): u"один", u"це не": None, (u"бізнес", 46.8): u"бізнес-план.",
    u"план.": None,
    (u"бізнес", 51.4): u"бізнес-процеси.", u"процеси": None,
    u"сказала,": u"скинула,", u"щодня": u"щодня.", u"запуск": u"запуск.",
}
CAPS = load_caps(NN, FIX)
W = Words(CAPS)
S, E = W.s, W.e
g.cta_start = S(u"Якщо", 52.47)

B, P, F, C, J = [], [], [], [], []
BLACKOUT, PLACE, HALF = [], [], []


def js(s):
    J.append(s)


P.append(u'<svg class="sk" id="skP" data-layout-allow-occlusion width="1080" height="1240" viewBox="0 0 1080 1240"></svg>')

EXTRA = u'''
    @font-face { font-family: "Inter"; font-weight: 100 900; font-display: block;
                 src: url("assets/fonts/Inter.ttf") format("truetype"); }
    .shuf .chip { font-size: 44px; padding: 18px 32px; gap: 16px; }
    .shuf .chip svg { width: 40px; height: 40px; flex: none; }
    .shuf .chip svg path { fill: #7A1424; }
'''

# 1 · BEHIND — «Claude» (the hook; also the cover frame) ----------------------------
t_cl = S(u"Claude", 1.11)
B.append(u'        <div id="bw1" class="big" data-layout-allow-occlusion style="top:430px; font-size:250px">Claude</div>')
g.matte("b1", 0.0, round(S(u"Більшість", 3.63) + 0.3, 3))
e_bw = S(u"Більшість", 3.63) - 0.2
js(u'  tl.fromTo("#bw1", {scale: .96}, {scale: 1, duration: %.3f, ease: "power1.out"}, 0);' % t_cl)
js(u'  sink("#bw1", %.3f);' % e_bw)
BLACKOUT.append((t_cl - 0.03, E(u"Claude", 1.11)))

# 2 · FULL — her GitHub screenshot gh-2 (841x622), rebuilt 1:1 in HTML --------------
# Coordinates are the screenshot's own pixels; GitHub light theme, real text only.
f0 = S(u"безкоштовний", 4.94) - 0.5
f1 = E(u"вечір.", 11.32) - 0.05
EYE = u'<svg width="26" height="26" viewBox="0 0 16 16"><path fill="#59636e" d="M8 2c1.981 0 3.671.992 4.933 2.078 1.27 1.091 2.187 2.345 2.637 3.023a1.62 1.62 0 0 1 0 1.798c-.45.678-1.367 1.932-2.637 3.023C11.67 13.008 9.981 14 8 14c-1.981 0-3.671-.992-4.933-2.078C1.797 10.83.88 9.576.43 8.898a1.62 1.62 0 0 1 0-1.798c.45-.677 1.367-1.931 2.637-3.022C4.33 2.992 6.019 2 8 2ZM1.679 7.932a.12.12 0 0 0 0 .136c.411.622 1.241 1.75 2.366 2.717C5.176 11.758 6.527 12.5 8 12.5c1.473 0 2.825-.742 3.955-1.715 1.124-.967 1.954-2.096 2.366-2.717a.12.12 0 0 0 0-.136c-.412-.621-1.242-1.75-2.366-2.717C10.824 4.242 9.473 3.5 8 3.5c-1.473 0-2.825.742-3.955 1.715-1.124.967-1.954 2.096-2.366 2.717ZM8 10a2 2 0 1 1-.001-3.999A2 2 0 0 1 8 10Z"/></svg>'
FORK = u'<svg width="24" height="24" viewBox="0 0 16 16"><path fill="#59636e" d="M5 5.372v.878c0 .414.336.75.75.75h4.5a.75.75 0 0 0 .75-.75v-.878a2.25 2.25 0 1 1 1.5 0v.878a2.25 2.25 0 0 1-2.25 2.25h-1.5v2.128a2.251 2.251 0 1 1-1.5 0V8.5h-1.5A2.25 2.25 0 0 1 3.5 6.25v-.878a2.25 2.25 0 1 1 1.5 0ZM5 3.25a.75.75 0 1 0-1.5 0 .75.75 0 0 0 1.5 0Zm6.75.75a.75.75 0 1 0 0-1.5.75.75 0 0 0 0 1.5Zm-3 8.75a.75.75 0 1 0-1.5 0 .75.75 0 0 0 1.5 0Z"/></svg>'
STAR_O = u'<svg id="star0" width="26" height="26" viewBox="0 0 16 16" style="position:absolute;left:0;top:0"><path fill="#59636e" d="M8 .25a.75.75 0 0 1 .673.418l1.882 3.815 4.21.612a.75.75 0 0 1 .416 1.279l-3.046 2.97.719 4.192a.751.751 0 0 1-1.088.791L8 12.347l-3.766 1.98a.75.75 0 0 1-1.088-.79l.72-4.194L.818 6.374a.75.75 0 0 1 .416-1.28l4.21-.611L7.327.668A.75.75 0 0 1 8 .25Zm0 2.445L6.615 5.5a.75.75 0 0 1-.564.41l-3.097.45 2.24 2.184a.75.75 0 0 1 .216.664l-.528 3.084 2.769-1.456a.75.75 0 0 1 .698 0l2.77 1.456-.53-3.084a.75.75 0 0 1 .216-.664l2.24-2.183-3.096-.45a.75.75 0 0 1-.564-.41L8 2.694Z"/></svg>'
STAR_F = u'<svg id="star1" width="26" height="26" viewBox="0 0 16 16" style="position:absolute;left:0;top:0;opacity:0"><path fill="#E3B341" d="M8 .25a.75.75 0 0 1 .673.418l1.882 3.815 4.21.612a.75.75 0 0 1 .416 1.279l-3.046 2.97.719 4.192a.751.751 0 0 1-1.088.791L8 12.347l-3.766 1.98a.75.75 0 0 1-1.088-.79l.72-4.194L.818 6.374a.75.75 0 0 1 .416-1.28l4.21-.611L7.327.668A.75.75 0 0 1 8 .25Z"/></svg>'
CARET = u'<svg width="16" height="16" viewBox="0 0 16 16"><path fill="#59636e" d="m4.427 7.427 3.396 3.396a.25.25 0 0 0 .354 0l3.396-3.396A.25.25 0 0 0 11.396 7H4.604a.25.25 0 0 0-.177.427Z"/></svg>'
CARET_K = CARET.replace(u"#59636e", u"#1f2328")
SEARCH = u'<svg width="28" height="28" viewBox="0 0 16 16"><path fill="#59636e" d="M10.68 11.74a6 6 0 0 1-7.922-8.982 6 6 0 0 1 8.982 7.922l3.04 3.04a.749.749 0 0 1-.326 1.275.749.749 0 0 1-.734-.215ZM11.5 7a4.499 4.499 0 1 0-8.997 0A4.499 4.499 0 0 0 11.5 7Z"/></svg>'
TERM = u'<svg width="28" height="28" viewBox="0 0 16 16"><path fill="#59636e" d="M.72 2.22a.75.75 0 0 1 1.06 0l3.5 3.5a.75.75 0 0 1 0 1.06l-3.5 3.5a.749.749 0 1 1-1.06-1.06L3.69 6.25.72 3.28a.75.75 0 0 1 0-1.06ZM6.5 9.75a.75.75 0 0 1 .75-.75h7a.75.75 0 0 1 0 1.5h-7a.75.75 0 0 1-.75-.75Z"/></svg>'
INBOX = u'<svg width="28" height="28" viewBox="0 0 16 16"><path fill="#59636e" d="M2.8 2.06A1.75 1.75 0 0 1 4.41 1h7.18c.7 0 1.333.417 1.61 1.06l2.74 6.395c.04.093.06.194.06.295v4.5A1.75 1.75 0 0 1 14.25 15H1.75A1.75 1.75 0 0 1 0 13.25v-4.5c0-.101.02-.202.06-.295Zm1.61.44a.25.25 0 0 0-.23.152L1.887 8H4.75a.75.75 0 0 1 .6.3L6.625 10h2.75l1.275-1.7a.75.75 0 0 1 .6-.3h2.863L11.82 2.652a.25.25 0 0 0-.23-.152Zm10.09 7h-2.875l-1.275 1.7a.75.75 0 0 1-.6.3h-3.5a.75.75 0 0 1-.6-.3L4.375 9.5H1.5v3.75c0 .138.112.25.25.25h12.5a.25.25 0 0 0 .25-.25Z"/></svg>'
MENU = u'<svg width="28" height="28" viewBox="0 0 16 16"><path fill="#59636e" d="M1 2.75A.75.75 0 0 1 1.75 2h12.5a.75.75 0 0 1 0 1.5H1.75A.75.75 0 0 1 1 2.75Zm0 5A.75.75 0 0 1 1.75 7h12.5a.75.75 0 0 1 0 1.5H1.75A.75.75 0 0 1 1 7.75ZM1.75 12h12.5a.75.75 0 0 1 0 1.5H1.75a.75.75 0 0 1 0-1.5Z"/></svg>'
# her identicon (green 5x5 blocks on light grey), as in the screenshot
IDENT = u''.join(u'<rect x="%d" y="%d" width="10" height="10" fill="#5CC879"/>' % (x, y) for x, y in [
    (5, 5), (35, 5), (15, 15), (25, 15), (5, 25), (15, 25), (25, 25), (35, 25), (15, 35), (25, 35), (5, 35), (35, 35)])
C.append(u"""
        <div id="stage">
          <div id="win" data-layout-allow-overlap data-layout-allow-overflow>
            <div class="gh-top"></div>
            <div class="gh-btn" style="left:28px;top:24px;width:56px;height:56px">%(menu)s</div>
            <div class="gh-t" style="left:108px;top:33px;color:#1f2328">Jakeschincariol</div>
            <div class="gh-t" style="left:286px;top:33px;color:#818b98">/</div>
            <div class="gh-t" style="left:316px;top:33px;font-weight:600"><span id="hlT" class="hl">founder-skill</span></div>
            <div style="left:472px;top:44px">%(caretk)s</div>
            <div class="gh-btn" style="left:573px;top:24px;width:110px;height:56px;justify-content:space-around">%(search)s<i class="sep"></i>%(term)s</div>
            <div class="gh-btn" style="left:697px;top:24px;width:56px;height:56px">%(inbox)s</div>
            <div style="left:741px;top:20px;width:14px;height:14px;border-radius:50%%;background:#0969da;border:2px solid #f6f8fa"></div>
            <div style="left:766px;top:22px;width:58px;height:58px;border-radius:50%%;background:#F0F0F0;border:1px solid #d1d9e0;overflow:hidden">
              <svg width="58" height="58" viewBox="-4 -4 58 58">%(ident)s</svg></div>
            <div class="gh-tab" style="left:42px;font-weight:600">Code</div>
            <div style="left:28px;top:165px;width:86px;height:4px;border-radius:2px;background:#fd8c73"></div>
            <div class="gh-tab" style="left:143px">Issues</div><div class="gh-ct" style="left:222px;top:115px">13</div>
            <div class="gh-tab" style="left:309px">Pull requests</div><div class="gh-ct" style="left:463px;top:115px">7</div>
            <div class="gh-tab" style="left:541px">Actions</div>
            <div style="left:678px;top:106px;width:1px;height:46px;background:#d1d9e0"></div>
            <div class="gh-tab" style="left:709px">More</div><div style="left:787px;top:122px">%(caret)s</div>
            <div class="gh-av" style="left:28px;top:200px"><b></b><i></i><u></u></div>
            <div style="left:84px;top:200px;font-size:31px;font-weight:600;color:#1f2328;line-height:44px">founder-skill</div>
            <div style="left:277px;top:206px;height:33px;padding:0 12px;border:1px solid #d1d9e0;border-radius:17px;font-size:20px;font-weight:500;color:#59636e;line-height:31px">Public</div>
            <div class="gh-btn" style="left:28px;top:260px;width:251px;height:54px;justify-content:flex-start;padding-left:22px;gap:14px">%(eye)s<span class="bt">Watch</span><span class="gh-ct2">40</span><span style="margin-left:14px">%(caret)s</span></div>
            <div id="forkb" class="gh-btn" style="left:294px;top:263px;width:218px;height:49px;justify-content:flex-start;padding-left:18px;gap:10px">%(fork)s<span class="bt" style="font-size:22px">Fork</span><span class="gh-ct2" style="padding:0 11px">865</span>
              <i class="sep" style="position:absolute;left:171px;top:0;height:47px"></i><span style="position:absolute;left:186px;top:15px">%(caret)s</span></div>
            <div id="starb" class="gh-btn" style="left:526px;top:263px;width:48px;height:49px"><span style="position:relative;width:26px;height:26px">%(staro)s%(starf)s</span></div>
            <div style="left:28px;top:350px;width:795px;height:1px;background:#d1d9e0"></div>
            <div style="left:28px;top:384px;font-size:26px;font-weight:600;color:#1f2328">About</div>
            <div class="gh-p" data-layout-allow-overlap style="left:28px;top:446px"><span id="hl1" class="hl">Eleven free Claude skills</span> that <span id="hl2" class="hl">test a business before you launch</span></div>
            <div class="gh-p" data-layout-allow-overlap style="left:28px;top:488px"><span id="hl2b" class="hl">it</span>: a board trained on Hormozi, Thiel and Jobs, a marketing</div>
            <div class="gh-p" data-layout-allow-overlap style="left:28px;top:530px">director, a CFO, and a consumer panel of 100 buyer agents.</div>
            <div class="gh-p" data-layout-allow-overlap style="left:28px;top:572px">Free, MIT.</div>
          </div>
        </div>""" % {"menu": MENU, "caretk": CARET_K, "caret": CARET, "search": SEARCH, "term": TERM, "inbox": INBOX,
                     "ident": IDENT, "eye": EYE, "fork": FORK, "staro": STAR_O, "starf": STAR_F})
EXTRA += u"""
    #cover { overflow: hidden; background: radial-gradient(120% 80% at 50% 35%, #FFFFFF 0%, #F6EFEF 70%, #F1E7E7 100%); }
    #stage { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; perspective: 2200px; }
    #win { position: absolute; left: 0; top: 0; width: 841px; height: 622px; background: #fff;
           border-radius: 16px; overflow: hidden; font-family: "Inter", "Google Sans", sans-serif; color: #1f2328;
           box-shadow: 0 2px 6px rgba(36,25,25,.10), 0 30px 80px rgba(36,25,25,.22);
           transform-origin: 0 0; will-change: transform; }
    #win > div { position: absolute; white-space: nowrap; }
    .gh-top { left: 0; top: 0; width: 841px; height: 169px; background: #f6f8fa; border-bottom: 1px solid #d1d9e0; }
    .gh-t { font-size: 24px; line-height: 36px; }
    .gh-btn { display: flex; align-items: center; justify-content: center; border: 1px solid #d1d9e0;
              border-radius: 10px; background: #f6f8fa; box-shadow: 0 1px 0 rgba(31,35,40,.04); }
    .gh-btn .sep { display: block; width: 1px; height: 54px; background: #d1d9e0; }
    .gh-btn .bt { font-size: 24px; font-weight: 500; color: #1f2328; }
    .gh-tab { top: 112px; font-size: 24px; line-height: 36px; color: #1f2328; }
    .gh-ct, .gh-ct2 { height: 30px; min-width: 30px; padding: 0 12px; border-radius: 15px; background: #e6eaef;
                      font-size: 20px; font-weight: 500; color: #1f2328; line-height: 30px; text-align: center; }
    .gh-ct2 { display: inline-block; }
    .gh-av { width: 42px; height: 42px; border-radius: 50%; background: #2F6FB3; overflow: hidden; border: 1px solid #d1d9e0; }
    .gh-av b { position: absolute; left: 11px; top: 9px; width: 20px; height: 24px; border-radius: 45%; background: #C98F62; }
    .gh-av i { position: absolute; left: 8px; top: 3px; width: 26px; height: 13px; border-radius: 13px 13px 4px 4px; background: #2A1A12; }
    .gh-av u { position: absolute; left: 4px; top: 31px; width: 34px; height: 18px; border-radius: 16px 16px 0 0; background: #3A3F47; }
    .gh-p { font-size: 25.5px; line-height: 42px; color: #1f2328; }
    .hl { background-image: linear-gradient(rgba(122,20,36,.24), rgba(122,20,36,.24)); background-repeat: no-repeat;
          background-position: 0 60%; background-size: 0% 82%; border-radius: 4px; }
"""
t_fs, t_dalyi = S(u"«founder-skill»,", 6.52), S(u"він", 7.78)
t_biz, t_usikh, t_odyn = S(u"бізнес-ідею", 8.90), S(u"усіх", 9.82), S(u"один", 11.12)


def cam(px, py, sc, cx=540, cy=800):
    # the window turns and scales about its centre (420.5, 311): point p lands at
    # O + s*(p - O) + (x, y); this puts p at (cx, cy)
    return (round(cx - 420.5 - sc * (px - 420.5), 1), round(cy - 311 - sc * (py - 311), 1))


WIDE = (1.08,) + cam(420.5, 311, 1.08)
ABOUT = (1.26,) + cam(420.5, 500, 1.26, cy=880)
FORKC = (2.35,) + cam(434, 288, 2.35, cy=640)
js(u"""
  gsap.set("#win", {transformOrigin: "420.5px 311px"});
  gsap.set("#win", {x: %(wx)s, y: %(wy)s + 240, scale: %(ws)s * .84, rotationX: 26, rotationY: -22, rotationZ: 5});
  tl.to("#win", {x: %(wx)s, y: %(wy)s, scale: %(ws)s, rotationX: 10, rotationY: -13, rotationZ: 2, duration: 1.3, ease: "power3.out"}, %(f0)s + .15);
  tl.to("#win", {rotationX: 7, rotationY: -8, rotationZ: 1, duration: 1.2, ease: "sine.inOut"}, %(f0)s + 1.45);
  tl.to("#hlT", {backgroundSize: "100%% 82%%", duration: .4, ease: "power2.out"}, %(fs)s);
  tl.to("#win", {x: %(ax)s, y: %(ay)s, scale: %(as)s, rotationX: 4, rotationY: 7, rotationZ: 0, duration: 1.15, ease: "power3.inOut"}, %(dalyi)s - .45);
  tl.to("#hl1", {backgroundSize: "100%% 82%%", duration: .45, ease: "power2.out"}, %(dalyi)s + .5);
  tl.to("#hl2", {backgroundSize: "100%% 82%%", duration: .45, ease: "power2.out"}, %(biz)s);
  tl.to("#hl2b", {backgroundSize: "100%% 82%%", duration: .15, ease: "none"}, %(biz)s + .45);
  tl.to("#win", {x: %(kx)s, y: %(ky)s, scale: %(ks)s, rotationX: -3, rotationY: -9, rotationZ: 0, duration: 1.1, ease: "power3.inOut"}, %(usikh)s - .35);
  tl.fromTo("#forkb", {boxShadow: "0 0 0 0 rgba(122,20,36,0)"}, X({boxShadow: "0 0 0 5px rgba(122,20,36,.22)", duration: .35}), %(usikh)s + .75);
  tl.to("#star1", {opacity: 1, duration: .15}, %(odyn)s);
  tl.fromTo("#starb", {scale: 1}, X({keyframes: {scale: [1, 1.25, 1]}, duration: .35, ease: "power2.out"}), %(odyn)s);
  tl.to("#win", {y: "-=120", rotationX: 12, duration: .9, ease: "power2.in"}, %(f1)s);
  tl.set("#stage", {autoAlpha: 0}, %(f1)s + .9);
  full(%(f0)s, %(f1)s);
""" % {"wx": WIDE[1], "wy": WIDE[2], "ws": WIDE[0], "ax": ABOUT[1], "ay": ABOUT[2], "as": ABOUT[0],
       "kx": FORKC[1], "ky": FORKC[2], "ks": FORKC[0], "f0": "%.3f" % f0, "f1": "%.3f" % f1,
       "fs": "%.3f" % t_fs, "dalyi": "%.3f" % t_dalyi, "biz": "%.3f" % t_biz,
       "usikh": "%.3f" % t_usikh, "odyn": "%.3f" % t_odyn})
g.sfx("whoosh-short", f0); g.sfx("click-soft", t_fs); g.sfx("whoosh-short", t_dalyi - 0.45)
g.sfx("whoosh-short", t_usikh - 0.35); g.sfx("click", t_odyn); g.sfx("whoosh-short", f1)

# 3 · HALF 1 — founder-board: the idea through three experts' eyes -------------------
# (the repo's own About: "a board trained on Hormozi, Thiel and Jobs")
t_board, t_otsin = S(u"founder-board", 11.87), S(u"оцінює", 12.80)
h1a, h1b = t_board - 0.15, E(u"експертів", 14.50) + 0.05
HALF.append((h1a, h1b))
X3 = [(70, u"Hormozi", 21), (400, u"Thiel", 23), (730, u"Jobs", 25)]
js(u'''
  sketch("a1", "skP"); box("a1", 300, 300, 480, 112, {seed: 3, fill: true});
  label("a1", 540, 372, "founder-board", {size: 50});
  draw("a1", %.3f);''' % (h1a + 0.55))
for i, (x, name, seed) in enumerate(X3):
    js(u'''  sketch("a%d", "skP"); arrow("a%d", %d, 418, %d, 596, {seed: %d, bend: %.2f});
  box("a%d", %d, 606, 280, 112, {seed: %d}); label("a%d", %d, 678, "%s", {size: 48});
  draw("a%d", %.3f, .4);''' % (i + 2, i + 2, 440 + 100 * i, x + 140, seed, [-.12, 0, .12][i],
                             i + 2, x, seed + 1, i + 2, x + 140, name, i + 2, t_otsin + 0.1 + 0.35 * i))
js(u'  ' + u" ".join(u'erase("a%d", %.3f);' % (k, h1b) for k in range(1, 5)))
g.sfx("whoosh-short", h1a); g.sfx("click-soft", t_otsin + 0.6); g.sfx("click-soft", t_otsin + 1.4)

# 4 · HALF 2 — founder-consumer: the idea tested on 100 simulated buyers -------------
t_cons, t_100 = S(u"founder-consumer", 18.77), S(u"100", 20.87)
h2a, h2b = t_cons - 0.15, E(u"покупцях", 22.17) - 0.1
HALF.append((h2a, h2b))
js(u'''
  sketch("c0", "skP"); box("c0", 270, 296, 540, 112, {seed: 31, fill: true});
  label("c0", 540, 368, "founder-consumer", {size: 50});
  draw("c0", %.3f);''' % (h2a + 0.55))
for r in range(5):
    js(u'  sketch("c%d", "skP");' % (r + 1))
    for c in range(20):
        js(u'  ell("c%d", %d, %d, 30, 30, {seed: %d, strokeWidth: 3.5, stroke: "%s"});'
           % (r + 1, 122 + 44 * c, 478 + 56 * r, 40 + r * 20 + c, "#7A1424" if (r * 20 + c) % 7 == 3 else "#1E1E1E"))
    js(u'  draw("c%d", %.3f, .05);' % (r + 1, t_100 - 0.45 + 0.12 * r))
js(u'  sketch("c6", "skP"); label("c6", 540, 790, "100 покупців", {size: 52}); draw("c6", %.3f);' % (t_100 + 0.5))
js(u'  ' + u" ".join(u'erase("c%d", %.3f);' % (k, h2b) for k in range(0, 7)))
g.sfx("whoosh-short", h2a); g.sfx("sparkle", t_100 - 0.3)

# 5 · SHUFFLE — the rest of the skills, one slot, a folder chip each -----------------
FOLDER = (u'<svg viewBox="0 0 16 16"><path d="M1.75 1A1.75 1.75 0 0 0 0 2.75v10.5C0 14.216.784 15 1.75 15h12.5A1.75 1.75 0 0 0 16 13.25v-8.5'
          u'A1.75 1.75 0 0 0 14.25 3H7.5a.25.25 0 0 1-.2-.1l-.9-1.2C6.07 1.26 5.55 1 5 1H1.75Z"/></svg>')
SK = [(u"founder-competitors", 15.10), (u"founder-pricing", 22.87), (u"founder-offer", 25.94),
      (u"founder-cfo", 29.17), (u"founder-marketing", 32.62), (u"founder-brand", 36.29),
      (u"founder-ops", 39.33), (u"founder-launch", 42.33), (u"founder-plan", 44.90)]
for i, (name, near) in enumerate(SK):
    t, e = S(name, near), E(name, near)
    F.append(u'        <div id="sh%d" class="shuf hid"><span class="chip">%s%s</span></div>' % (i, FOLDER, name))
    tin = max(t - 0.1, h1b + 0.35) if i == 0 else (max(t - 0.1, h2b + 0.3) if i == 1 else t - 0.1)
    if i == 0:
        tout = h2a - 0.1
    elif i + 1 < len(SK):
        tout = S(SK[i + 1][0], SK[i + 1][1]) - 0.1
    else:
        tout = E(u"бізнес-план.", 46.83) + 0.1
    js(u'  tl.fromTo("#sh%d", {autoAlpha: 0, y: 90, scale: .92, rotationX: -35}, X({autoAlpha: 1, y: 0, scale: 1, rotationX: 0, duration: .55, ease: "back.out(1.4)"}), %.3f);' % (i, tin))
    js(u'  tl.to("#sh%d", {autoAlpha: 0, y: -80, scale: .92, rotationX: 35, duration: .4, ease: "power2.in"}, %.3f);' % (i, tout - 0.05))
    g.sfx("pop", tin)
    BLACKOUT.append((t - 0.03, e))     # the chip says the name she is saying

# 6 · MEME — «збирає все в один бізнес-план»: the conspiracy board -------------------
g.meme(F, J, "60", E(u"бізнес-план.", 46.83) + 0.15, dur=1.2)

# 7 · CTA — the repo card comes back; «Пиши СКІЛ в коментарях» in the subtitle band --
t_pidk, t_pyshy = S(u"підключити", 54.02), S(u"напиши", 55.50)
F.append(u'''        <div id="repo" class="card hid" style="left:0; right:0; margin:auto; width:max-content; top:330px;
             padding:22px 34px; display:flex; align-items:center; gap:18px; font-family:Inter, sans-serif">
          <svg width="46" height="46" viewBox="0 0 16 16"><path fill="#59636e" d="M2 2.5A2.5 2.5 0 0 1 4.5 0h8.75a.75.75 0 0 1 .75.75v12.5a.75.75 0 0 1-.75.75h-2.5a.75.75 0 0 1 0-1.5h1.75v-2h-8a1 1 0 0 0-.714 1.7.75.75 0 1 1-1.072 1.05A2.495 2.495 0 0 1 2 11.5Zm10.5-1h-8a1 1 0 0 0-1 1v6.708A2.486 2.486 0 0 1 4.5 9h8ZM5 12.25a.25.25 0 0 1 .25-.25h3.5a.25.25 0 0 1 .25.25v3.25a.25.25 0 0 1-.4.2l-1.45-1.087a.25.25 0 0 0-.3 0L5.4 15.7a.25.25 0 0 1-.4-.2Z"/></svg>
          <span style="font-size:46px; font-weight:600; color:#1f2328">founder-skill</span>
          <span style="font-size:26px; font-weight:500; color:#59636e; border:2px solid #d1d9e0; border-radius:22px; padding:4px 16px">Public</span>
        </div>''')
F.append(u'''        <div id="ctp" class="pill hid" style="left:0; right:0; margin:auto; width:max-content; top:1404px;
             font-size:46px; padding:28px 56px">Пиши СКІЛ в коментарях</div>''')
js(u'  rise("#repo", %.3f);' % (t_pidk - 0.1))
js(u'  pop("#ctp", %.3f);' % (t_pyshy - 0.1))
g.sfx("pop", t_pidk - 0.1); g.sfx("pop", t_pyshy - 0.1)
BLACKOUT.append((t_pyshy - 0.05, DUR))

# ---------------------------------------------------------------- half screens + their mattes
for i, (a, b) in enumerate(HALF):
    g.matte("half%d" % (i + 1), round(a - 0.1, 3), round(b - a + 1.2, 3))
    js("  half(%.3f, %.3f);" % (a, b))


def main():
    shutil.copy(os.path.join(ROOT, "assets", "fonts", "Inter.ttf"), os.path.join(HERE, "assets", "fonts", "Inter.ttf"))
    chunks = g.chunks(CAPS, place=PLACE)
    doc = g.document(title=u"Reel 88 — Claude як рада директорів", plate="assets/base.mp4",
                     behind="\n".join(B), panel="\n".join(P), front="\n".join(F), cover="\n".join(C),
                     js="\n".join(J), chunks=chunks, blackout=BLACKOUT, extra_css=EXTRA)
    g.write(HERE, doc)
    print("index.html  %d caption chunks, %d sfx cues, %d mattes" % (len(chunks), len(g.cues), len(g.mattes)))
    print(" ".join(u"%s/%.2f" % (c["w"], c["s"]) for c in CAPS))


main()
