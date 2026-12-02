# Setting up a fresh cloud session for batch 2026-12-02 (≈ 10-15 min)

```bash
cd /home/user/reel-editor-machine
pip install -q faster-whisper "rembg[cpu]"
python3 -c "from rembg import new_session; new_session('u2net_human_seg')"   # 176 MB model
mkdir -p $HOME/hf && (cd $HOME/hf && npm init -y >/dev/null && npm i hyperframes@0.8.33 --onnxruntime-node-install-cuda=skip)
export HF=$HOME/hf/node_modules/.bin/hyperframes
cd RUTA && python3 tools/sfxsynth.py && python3 tools/sfx.py synth   # the shared stand-in sound kit (gitignored)
mkdir -p work/scratch /home/user/raw-1202
# the raw takes (public Drive links; only download the ones you build):
grep -E "<HHMMSS>|<HHMMSS>" work/b1202/DRIVE-IDS.txt | while read id n; do
  curl -sSL -o /home/user/raw-1202/$n.mp4 "https://drive.usercontent.google.com/download?id=$id&export=download&confirm=t"; done
```
`work/rNN/SOURCE.txt` already points at `/home/user/raw-1202/<take>.mp4`; `utt.jsonl` (ASR) is done
for every reel — don't re-run ASR. Use `$HF` wherever the briefs say `$HF`.
If faster-whisper's audio decode errors (`metadata_errors`), it's an `av` version clash — not needed here.
