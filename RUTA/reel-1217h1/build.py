# -*- coding: utf-8 -*-
"""Reel 1217h1, round 3: built by the shared batch-1217 hook-reel builder
(work/b1217/hookreel.py, HOOKS["1217h1"]). Plate: python3 work/b1217/hookreel.py cut 1217h1
then python3 build.py, then tools/sfx.py mix 1217h1."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "work", "b1217"))
import hookreel  # noqa: E402
hookreel.build("1217h1")
