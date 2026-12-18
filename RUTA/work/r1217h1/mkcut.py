# -*- coding: utf-8 -*-
"""Reel 1217h1 plate, round 3: shared cutter in work/b1217/hookreel.py (hook on her
first sound, speech-only body at 1.1x, CTA last take).  CUT_SCRATCH=/tmp/cutw python3 work/r1217h1/mkcut.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "work", "b1217"))
import hookreel  # noqa: E402
hookreel.cut("1217h1")
