# The screening room

The [website](../docs/index.html) plays the two-minute edit and connects the picture to its construction. Open **Frame details** for the Blender scene, animation time and exposure log. The film and the 12 viewport comparisons both use the one-based edit frame in the [production index](../work/frame-index.csv).

| Where to look | What to try |
|---|---|
| [The last lift](https://sagrada.krish.sh/watch?frame=2314) | Inspect frame 2,314. The timecode is 01:36:09 at 24 fps. |
| [Inside Blender](https://sagrada.krish.sh/#views) | Drag the divider, change cameras, then open the full Blender viewport. |
| [The crew and the stone](https://sagrada.krish.sh/#geometry) | Select a screenshot to see its film frame or [orbit three workers](https://sagrada.krish.sh/#crew) in solid and wireframe views. The [geometry notes](../evidence/geometry/README.md) explain how the workers and building were counted. |
| [The survey](https://sagrada.krish.sh/#measure) | Orbit the 2022 scan or lower the cut height to inspect the apse. See the [survey registration](../outputs/Research/Survey/README.md). |
| [The archive](https://sagrada.krish.sh/#references) | Search by year or subject. Open a photograph to inspect its source and terms. |

The browser copy is a 1920 × 1080 H.264 film with AAC sound. The [4K master](https://github.com/krishnerkar/sagrada-familia/releases/download/v1.0.0/Casa_de_Llum_4K.mp4) is a separate HEVC download. The [release](https://github.com/krishnerkar/sagrada-familia/releases/tag/v1.0.0) includes checksums.

## Run locally

From the repository root, use Python 3 to check the files and serve the site.

```sh
python3 tools/build_viewer.py --check
python3 tools/check_geometry.py
python3 -m http.server 8000 --bind 127.0.0.1 --directory docs
```

Open [localhost](http://127.0.0.1:8000/) and select **Watch film**. Space pauses or resumes the film when the player opens. Left and right step one frame at a time when the frame controls have focus. Escape closes the topmost viewer. No package install or cloud account is needed.

When hosting the site, serve `docs` as the web root and rewrite `/watch` to `/index.html` as in [vercel.json](../docs/vercel.json). The simple Python server supports the player from the home page. Reloading or opening a shared `/watch?frame=2314` URL directly requires the rewrite.

## Trace the data

- [build_viewer.py](build_viewer.py) checks the cuts, camera studies, source links and images, looks up every exposure in the render logs and verifies that the web survey matches the registered PLY. Run it without `--check` to regenerate `docs/catalog.js` and `docs/assets/survey.ply`.
- [reference_previews.cjs](reference_previews.cjs) made the two sizes of the 132 public-domain or CC0 records. The derivatives are included. Rebuilding them requires Node, Sharp and the original research files at the paths recorded in the catalogue.
- [app.js](../docs/app.js) handles the player, comparisons, mesh views and search. [survey.js](../docs/survey.js) projects the 468,539 survey points in the browser. The video and point cloud load on demand.
- [crew.js](../docs/crew.js) loads one still pose at a time from the [crew study](../blender/README.md#inspect-the-riggers). [pack_workers.py](pack_workers.py) writes the three binary glTF files in metres and stores Blender’s original edges for the wireframe. The browser keeps the edges of each polygon, even when it needs multiple triangles to draw a face. [check_geometry.py](check_geometry.py) verifies the part counts and indices.
- [metrics.js](../docs/metrics.js) limits analytics to the film’s public hosts and skips devices sending Global Privacy Control or Do Not Track. Vercel Web Analytics measures visits and page views. [activity.js](../docs/api/activity.js) accepts a fixed set of interaction labels, such as a film start or a download click, once per page load in the client. A completion requires the film to end with at least 95% played. The labels go to short-lived runtime logs. Search text, frame numbers and personal identifiers are excluded from the event body.

See [credits and rights](../CREDITS.md) before reusing any material.
