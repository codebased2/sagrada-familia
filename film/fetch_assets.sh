#!/bin/bash
# Poly Haven sky and textures, CC0 (https://polyhaven.com/license). About 30 MB. Run once before film.py.
set -euo pipefail
cd "$(dirname "$0")"; mkdir -p assets; cd assets
test -s qwantani_dusk_2_puresky.hdr || curl -sSfL -o qwantani_dusk_2_puresky.hdr "https://dl.polyhaven.org/file/ph-assets/HDRIs/hdr/4k/qwantani_dusk_2_puresky_4k.hdr"
for t in brushed_concrete aerial_grass_rock; do
  for m in Diffuse Rough nor_gl; do
    test -s "${t}_$m.jpg" || curl -sSfL -o "${t}_$m.jpg" "$(curl -sSf "https://api.polyhaven.com/files/$t" | python3 -c "import json,sys;print(json.load(sys.stdin)['$m']['2k']['jpg']['url'])")"
  done
done
ls -la
