#!/bin/sh
# Fresh cloud container -> her toolchain. ~5-8 min, no tokens. Run from RUTA/.
set -e
mkdir -p /tmp/hf && (cd /tmp/hf && npm i -s hyperframes@0.8.33 >/dev/null 2>&1) &
pip install -q torch --index-url https://download.pytorch.org/whl/cpu
pip install -q openai-whisper "rembg[cpu]"
wait
[ -d assets/sfx ] || python3 tools/sfxsynth.py   # sound kit missing in cloud containers
echo "HF=/tmp/hf/node_modules/.bin/hyperframes ready"
