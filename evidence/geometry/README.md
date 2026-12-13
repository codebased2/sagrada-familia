# The people and the stone

[Film](../../README.md) · [Counts by mesh and collection](counts.json) · [Check the arithmetic](../../tools/check_geometry.py) · [Source credits](../../CREDITS.md)

## The last lift · 01:36:09

[![The upper section of the cross in its slings, frame 2314](../../docs/assets/12-film.jpg)](../../work/qa/mirada/DX13.158-cam.json)

The crew started with Mint’s [Carpenter Character](https://mint.gg/free-3d-models/carpenter-character) and six [portrait heads](../../work/src/rostres.py). The [body preparation](../../work/guests/palms.py) adapts the original hands and cuffs. The [costume code](../../work/guests/sastre.py) shapes the cloth and gloves. [The final assembly](../../work/src/muntadors.py) adds a hard hat, reflective strips, a harness and a lanyard.

The [motion transfer](../../work/guests/retarget.py) uses takes from the [Carnegie Mellon University Motion Capture Database](https://mocap.cs.cmu.edu/). The database was created with funding from NSF EIA-0196217. [The pose pass](../../work/guests/cim.py) adjusts foot drift and the position of each hand. The [crane sequence](../../work/src/pontX.py) times those movements against the arriving load.

| Worker 02 | Three poses from the same frame |
|:---:|:---:|
| [![Helmet, gloves and wireframe of worker 02](worker.png)](worker.png) | [![Three workers separated for inspection](crew.png)](crew.png) |

These are Blender viewport screenshots. The poses were frozen at frame 2314 of the edit, then separated and turned for inspection. The three workers are numbers 01, 02 and 18. Textures and rig controls are hidden. No character assets are required to inspect the [breakdown](counts.json).

| Geometry in CreuX | Vertices | Faces | Triangles |
|:---|---:|---:|---:|
| Worker 02, including head and equipment | 29,866 | 48,809 | 52,002 |
| All 15 workers in the platform collection | 440,743 | 731,306 | 779,201 |

The 15 workers range from **51,392 to 52,387 triangles** each. These counts apply to the crane crew. Other scenes use different figures, including visitors and pedestrians listed in the [credits](../../CREDITS.md#survey-models-and-figures).

## The basilica · 01:52:13

[![The imagined finished basilica isolated in Blender with geometry statistics visible](basilica.png)](basilica.png)

The night shot imagines a completed basilica. At edit frame 2702, the building occupies **38 collections, 2,555 objects, 12,106,904 vertices, 9,280,470 polygon faces and 15,641,914 triangles**.

This count includes the portals, cloisters, skylights, towers, walkways, ornament and cross. It excludes the school, paving, people, vehicles, vegetation, city and landscape. The [whole scene](../../work/qa/mirada/DH14.214-cam.json) reports 40,969,637 triangles in Blender. The [downloadable camera study](../../blender/README.md) uses a separate [selection of objects](../../tools/extract_study.py) for portability.

The [collection totals](counts.json) come from evaluated meshes in Blender 4.5.17 LTS. A face with *n* corners contributes *n* − 2 triangles. The totals were cross-checked against the statistics displayed with the building isolated. Geometry changes across the film.
