# -*- coding: utf-8 -*-
"""Whisper mangling in captions.json -> her words (run after align.py)."""
import json, os
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "captions.json")
FIX = {u"аммираж,": u"MRR.", u"міждупрочим,": u"Мєжду прочім,", u"я запасила": u"я записала", u"трез,": u"Threads,",
       u"ті": u"їй", u"вправе": u"в правильну", u"пишуть": u"пише", u"Я самаю,": u"Я сама", u"ну її": u"її", u"40": u"14"}
c = json.load(open(P, encoding="utf-8"))
for w in c["words"]:
    if w["w"] in FIX:
        w["w"], w["src"] = FIX[w["w"]], "fixcaps"
json.dump(c, open(P, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
