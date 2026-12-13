# Evidence

[Back to the film](../README.md) · [Shot guide](../work/README.md) · [Blender files](../blender/README.md)

[**Crew meshes and polygon counts**](geometry/README.md) · Inspect one worker, compare three poses and isolate the basilica from the rest of Barcelona.

## Follow a shot

1. Pick a frame in the [twelve camera pairs](cameras.md). The film stills were exported without the year graphics. The Blender screenshots show the production sets.
2. Read the [viewport capture metadata](../work/qa/mirada/shots.json) for its timecode, scene, subframe, camera and triangle count.
3. Find the matching entry in [the edit index](../work/frame-index.csv). The edit number, sequence frame, roll frame and source animation time are different coordinates.
4. Follow the film roll into [the render records](../work/render/) and compare it with the [selected cuts](../work/finish/Llevant/). [The lookup tool](../tools/frame.py) does this in one step.

For example, edit **2314** is frame **158** of sequence **DX13**. The [cut decision](../work/finish/Llevant/DX13.cut.json) uses **CX13** there. Its [render record](../work/render/CX13/frames.jsonl#L17) identifies the scene, camera, frame dimensions, sample cap and render duration. The camera was sampled between two animation keys.

[![The star of the Virgin Mary over Barcelona](../docs/assets/11-film.jpg)](cameras.md)

## What was measured

| Material | What it establishes |
|:---|:---|
| [Historical catalogue](../outputs/Research/History/index.csv) | 650 entries, including photographs, plans, engineering studies and moving-image sources. [532 local research copies](../outputs/Research/History/inventory.csv) were inventoried. |
| [Four public plates](plates/README.md) | A selection from the catalogue with item-level [credits](plates/source-credits.csv). |
| [Modern photographs](../outputs/Research/Modern/index.csv) | 137 records. [Registration notes](../outputs/Research/Modern/registration.md) cover window contours, openings, urban texture, sun angles and camera position. |
| [Local survey](../outputs/Research/Survey/README.md) | 468,539 measured returns from two ICGC tiles. The [roof plan](../outputs/Research/Survey/Figures/roof_plan.png) locates the structure. [Bell sections](../outputs/Research/Survey/Figures/bell_towers.png) constrain the silhouette. |
| [Nativity surface study](../work/qa/pedra/delivery/README.md) | Camera alignment, coverage, source credits and the limits of projecting photographic detail onto a mesh. |
| [Street controls](../outputs/Research/History/map-controls.csv) | Nineteen-thirties street junctions registered against a modern aerial survey. |

The inventories preserve original study filenames and checksums. For material held by other archives, use the source URL and rights field in each catalogue. Additional research leads are separate from the inventories. Counts overlap across collections.

## What was interpreted

[The changing worksite](../outputs/Research/History/visual-evidence.md) records construction milestones, uncertain dates and how the setting changed. The film compresses years into seconds. A date on screen can describe a period rather than a documented day. The last 392 frames depict a possible completion.

The two-minute cut contains 2,880 principal exposures. Sixty early stained-glass frames predate the switch to GPU-only production. The tracked visitor is extended for another 16 frames from existing images. The [index](../work/frame-index.csv) marks those and the other overlaps in **Other exposure**. Tests and alternate takes remain in the logs, so the total row count across all render logs exceeds the film length.

## Verify the files

- [Film and edit downloads](release.sha256) and [Blender studies](studies.sha256) use SHA-256. Each release includes its own `SHA256SUMS`.
- [Export receipts](../work/finish/Llevant/) give dimensions, durations and hashes for the graded strips. [Transfer receipts](../work/edit/) cover earlier roll segments.
- [Original production manifest](original-project.sha256) records the working files at delivery. These hashes identify the original sets and working edit. The public studies are separate exports. Use the release hashes to check downloads.

To check one file on macOS, run `shasum -a 256 The_apse.blend` and compare the output with [the manifest](studies.sha256). On Linux, use `sha256sum`.

[Credits and rights](../CREDITS.md)
