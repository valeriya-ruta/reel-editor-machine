#!/bin/sh
# prep.sh NN STEM DRIVE_ID RUTA_ID  -> work/rNN/{SOURCE.txt,RUTA_ID.txt,utt.jsonl}. Run from RUTA/.
# script.txt still has to be written from RUTA get_content (spoken text of the reel blocks).
set -e
NN=$1; STEM=$2; mkdir -p work/r$NN work/inbox-1215
F=work/inbox-1215/$STEM.mp4
[ -s $F ] || curl -sSL -o $F "https://drive.usercontent.google.com/download?id=$3&export=download&confirm=t"
echo "$PWD/$F" > work/r$NN/SOURCE.txt; printf %s "$4" > work/r$NN/RUTA_ID.txt
RAW=$PWD/work/inbox-1215/ ORDER=r$NN:$STEM python3 work/b1005/utt_env.py 2>&1 | grep -v Warn | tail -1
