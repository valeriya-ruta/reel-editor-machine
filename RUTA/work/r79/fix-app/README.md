# Reel 79: old app screen replaced (Dec 16)

Reel 79 (clip 20261215_132532) has no build sources in git, so the fix patches the
rendered file instead of rebuilding it. Only 20.8–27.3 s changed (the full-screen app
shot «а сам застосунок вайбкодила майже рік...»); everything else is the approved render.

- Screen: `assets/screenshots/57-app-phone-01-home-today.jpg` (Drive
  «RUTA app screenshots/phone/01-home-today.png»), copied next to index.html as app.jpg,
  plus `assets/captions/ProductSans-Black.woff`.
- `edges.json`: the white panel's top edge per frame (frame 0 = 20.8 s = frame 624),
  measured from the old render, so the slide in/out over her face-cam stays identical.
- `render.js <dir> 0 193`: Playwright renders each frame (transparent outside the panel)
  with the word captions in ink (frame ranges read off the old render) plus a soft
  white halo so they read over the magenta card.
- Overlay onto the old 1080p file:
  `ffmpeg -i REEL-79.mp4 -framerate 30 -start_number 624 -itsoffset 20.8 -i ov/%04d.png -filter_complex "[0:v][1:v]overlay=eof_action=pass:format=auto[v]" -map "[v]" -map 0:a -c:v libx264 -crf 17 -pix_fmt yuv420p -r 30 -c:a copy -movflags +faststart out.mp4`
- `blue.py file.mp4`: flags frames with the old blue «Дай мені ідеї» colour (2 fps).
  On Dec 16 it found the old screen only in 79; reels 74–94 are clean.
