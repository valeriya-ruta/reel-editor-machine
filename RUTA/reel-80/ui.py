# -*- coding: utf-8 -*-
"""Reel 80 — two rebuilt Claude screens as clean HTML (no screenshot of these
exists in app-screenshots/): «Заплановані задачі» (нагадування / повторювана
задача) and «Customize» (інструкції, контекст, памʼять, конектори, скіли).
Labels are only the words she says. Imported by build.py."""

SIDE = u"""
            <div class="cl-side">
              <div class="cl-brand"><span class="cl-star">✳</span>Claude</div>
              <div class="cl-nav">Новий чат</div>
              <div class="cl-nav">Чати</div>
              <div class="cl-nav">Проєкти</div>
              <div class="cl-nav%s">Заплановані</div>
              <div class="cl-nav%s">Customize</div>
            </div>"""

TASKS = u"""
        <div id="stage1" class="stage">
          <div id="win1" class="win">""" + (SIDE % (" on", "")) + u"""
            <div class="cl-main">
              <div class="cl-h">Заплановані задачі</div>
              <div class="cl-sub">Claude виконує їх сам, за розкладом</div>
              <div id="tr0" class="cl-row">
                <div class="cl-ic">◷</div>
                <div class="cl-txt"><b>Нагадування</b><span>Щодня · 9:00</span></div>
                <div class="tg"><u></u></div>
              </div>
              <div id="tr1" class="cl-row">
                <div class="cl-ic">↻</div>
                <div class="cl-txt"><b>Повторювана задача</b><span>Щопонеділка</span></div>
                <div class="tg"><u></u></div>
              </div>
              <div class="cl-row ghost"><div class="cl-ic g"></div><div class="cl-txt"><b>&nbsp;</b><span>&nbsp;</span></div></div>
            </div>
          </div>
        </div>"""

ITEMS = [(u"Інструкції", u"✎"), (u"Контекст", u"▤"), (u"Памʼять", u"◉"), (u"Конектори", u"⇄"), (u"Скіли", u"✦")]

CUST = u"""
        <div id="stage2" class="stage">
          <div id="win2" class="win">""" + (SIDE % ("", " on")) + u"""
            <div class="cl-main">
              <div class="cl-h">Customize</div>
              <div class="cl-sub">Твій Claude</div>
%(rows)s
            </div>
          </div>
        </div>"""


def cust_rows():
    out = []
    for i, (n, ic) in enumerate(ITEMS):
        out.append(u'              <div id="cr%d" class="cl-row sm"><div class="cl-ic">%s</div>'
                   u'<div class="cl-txt"><b>%s</b></div><div class="ok"><span>✓</span></div></div>' % (i, ic, n))
    return "\n".join(out)


CSS = u"""
    #cover { background: radial-gradient(120% 80% at 50% 35%, #FFFFFF 0%, #F6EFEF 70%, #F1E7E7 100%); }
    .stage { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; perspective: 2200px; }
    .win { position: absolute; left: 0; top: 0; width: 800px; height: 520px; background: #FAF9F5; display: flex;
           border-radius: 16px; font-family: "Google Sans", sans-serif; color: #1f1f1f; overflow: hidden;
           box-shadow: 0 2px 6px rgba(36,25,25,.10), 0 30px 80px rgba(36,25,25,.22);
           transform-origin: 0 0; will-change: transform; }
    .cl-side { width: 190px; background: #F3F1EA; padding: 20px 14px; border-right: 1px solid #E6E2D8; flex: none; }
    .cl-brand { font-size: 19px; font-weight: 700; display: flex; align-items: center; gap: 8px; margin-bottom: 22px; }
    .cl-star { color: #C15F3C; font-size: 20px; }
    .cl-nav { font-size: 14px; color: #3d3929; padding: 9px 10px; border-radius: 8px; margin-bottom: 2px; }
    .cl-nav.on { background: #E6E2D8; }
    .cl-main { flex: 1; padding: 26px 30px; }
    .cl-h { font-size: 24px; font-weight: 700; margin-bottom: 4px; }
    .cl-sub { font-size: 13px; color: #73716a; margin-bottom: 18px; }
    .cl-row { height: 64px; border: 1px solid #E6E2D8; border-radius: 12px; background: #fff; display: flex;
              align-items: center; gap: 14px; padding: 0 16px; margin-bottom: 10px; }
    .cl-row.sm { height: 60px; margin-bottom: 9px; }
    .cl-row.ghost { opacity: .4; }
    .cl-ic { width: 36px; height: 36px; border-radius: 9px; background: #F3F1EA; display: flex; align-items: center;
             justify-content: center; font-size: 18px; color: #3d3929; flex: none; }
    .cl-ic.g { background: #EFEDE6; }
    .cl-txt { flex: 1; } .cl-txt b { display: block; font-size: 16px; } .cl-txt span { font-size: 12px; color: #73716a; }
    .tg { width: 40px; height: 22px; border-radius: 11px; background: #D6D3CA; position: relative; flex: none; }
    .tg u { position: absolute; left: 2px; top: 2px; width: 18px; height: 18px; border-radius: 50%; background: #fff;
            box-shadow: 0 1px 3px rgba(0,0,0,.25); }
    .ok { width: 26px; height: 26px; border-radius: 50%; border: 2px solid #D6D3CA; position: relative; flex: none; }
    .ok span { position: absolute; left: 0; right: 0; top: 0; line-height: 22px; text-align: center; font-size: 15px;
               color: #fff; opacity: 0; }
"""
