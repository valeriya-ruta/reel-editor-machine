#!/bin/sh
# sync check: PSNR of a 500x400 face crop, render at T vs base at T+d (d = -0.4..0.4)
# usage: sh work/r79/synccheck.sh NN t1 t2 t3   (run from RUTA/)
NN=$1; shift
R=reel-$NN/renders/REEL-$NN.mp4; B=reel-$NN/assets/base.mp4
for T in "$@"; do
  best=""; bd=""
  for d in -0.4 -0.2 -0.1 0 0.1 0.2 0.4; do
    tb=$(python3 -c "print(max(0,$T+$d))")
    p=$(ffmpeg -v error -ss $T -i $R -ss $tb -i $B -filter_complex "[0:v]trim=end_frame=1,crop=500:400:290:450[a];[1:v]trim=end_frame=1,crop=500:400:290:450[b];[a][b]psnr" -f null - 2>&1 | grep -o 'average:[0-9.inf]*' | cut -d: -f2)
    [ -z "$p" ] && p=$(ffmpeg -ss $T -i $R -ss $tb -i $B -filter_complex "[0:v]trim=end_frame=1,crop=500:400:290:450[a];[1:v]trim=end_frame=1,crop=500:400:290:450[b];[a][b]psnr" -f null - 2>&1 | grep -o 'average:[0-9.inf]*' | cut -d: -f2)
    echo "  t=$T d=$d psnr=$p"
  done
done
