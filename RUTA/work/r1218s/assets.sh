#!/bin/sh
# Re-fetch reel-1218's non-git assets in a fresh container (run from RUTA/).
# Fonts (all with full Ukrainian) from google/fonts; wall tiles = frames of her
# own posted reels from Cloudinary + reels-grid tiles 24-28 from the library.
set -e
F=reel-1218s/assets/fonts; mkdir -p $F reel-1218s/assets/wall reel-1218s/assets/js reel-1218s/assets/refs
B=https://raw.githubusercontent.com/google/fonts/main/ofl
for p in playfairdisplay/PlayfairDisplay%5Bwght%5D.ttf playfairdisplay/PlayfairDisplay-Italic%5Bwght%5D.ttf \
  cormorantgaramond/CormorantGaramond%5Bwght%5D.ttf cormorantgaramond/CormorantGaramond-Italic%5Bwght%5D.ttf \
  nunito/Nunito%5Bwght%5D.ttf caveat/Caveat%5Bwght%5D.ttf unbounded/Unbounded%5Bwght%5D.ttf \
  comfortaa/Comfortaa%5Bwght%5D.ttf oswald/Oswald%5Bwght%5D.ttf jetbrainsmono/JetBrainsMono%5Bwght%5D.ttf \
  rubikmonoone/RubikMonoOne-Regular.ttf russoone/RussoOne-Regular.ttf pacifico/Pacifico-Regular.ttf \
  lobster/Lobster-Regular.ttf pressstart2p/PressStart2P-Regular.ttf badscript/BadScript-Regular.ttf \
  amaticsc/AmaticSC-Bold.ttf yesevaone/YesevaOne-Regular.ttf marckscript/MarckScript-Regular.ttf \
  ptmono/PTM55FT.ttf rubikbeastly/RubikBeastly-Regular.ttf ruslandisplay/RuslanDisplay-Regular.ttf \
  kellyslab/KellySlab-Regular.ttf neucha/Neucha.ttf montserratalternates/MontserratAlternates-Black.ttf \
  rubikglitch/RubikGlitch-Regular.ttf; do
  f=$(basename "$p" | sed 's/%5Bwght%5D/VF/'); curl -sfL -o "$F/$f" "$B/$p"
done
curl -sfL -o $F/Tinos-Bold.ttf https://raw.githubusercontent.com/google/fonts/main/apache/tinos/Tinos-Bold.ttf || true
for n in 74 75 76 77 79 80 81 82 84 85 86 87 88 91 92 93; do
  curl -sf -o reel-1218s/assets/wall/r$n.jpg "https://res.cloudinary.com/vi6dvmfv/video/upload/so_2.5,w_420,h_746,c_fill/reels/REEL-$n.jpg"
done
cp assets/screenshots/2[4-8]-*.jpg reel-1218s/assets/wall/
cp assets/js/rough-4.6.6.js reel-1218s/assets/js/   # + gsap.min.js from `npm pack gsap@3.12.5`
cp /mnt/project-files/sfx-lib/glitch.wav assets/sfx/glitch-1.wav 2>/dev/null || true
# her 3 ref reels for «три референси» (12-18): crops of her screenshots
python3 - <<'PY'
from PIL import Image
R = "/mnt/project-files/reel-1218-showcase/refs/"
for i, (f, x0, x1) in enumerate([("62f9e427-Screenshot_20261218_162838_Instagram.jpg", 0, .86),
                                  ("72187844-Screenshot_20261218_162850_Instagram.jpg", .04, .84),
                                  ("a326eb17-Screenshot_20261218_162907_Instagram.jpg", 0, .86)]):
    im = Image.open(R + f).convert("RGB"); W, H = im.size
    w = int(W * (x1 - x0)); h = int(w * 1.25); y = int(H * .105); x = int(W * x0)
    im.crop((x, y, x + w, y + h)).resize((480, 600), Image.LANCZOS).save("reel-1218s/assets/refs/ref%d.jpg" % (i + 1), quality=90)
PY
# scaffold bits: rough, Google Sans, ProductSans, underlay; Tinos via fontsource if google/fonts 404s
cp assets/js/rough-4.6.6.js reel-1218s/assets/js/; cp assets/fonts/GoogleSans-*.ttf assets/fonts/Pangolin.ttf $F/
cp assets/captions/ProductSans-Black.woff $F/; cp reel-08/assets/underlay.png reel-1218s/assets/
[ -s $F/Tinos-Bold.ttf ] || curl -sfL -o $F/Tinos-Bold.ttf https://cdn.jsdelivr.net/fontsource/fonts/tinos@latest/cyrillic-700-normal.ttf
