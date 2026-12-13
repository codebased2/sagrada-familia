# Nativity façade surface study

The public archive contains camera data, source registers and the procedure below. Filenames in code formatting identify inputs and intermediate files from the production working directory. The original images and textures are available separately under their respective terms.

## Using the material

Apply the eight detail maps (`detail`) to the existing Nativity survey in material order. Each is 4096 × 4096, greyscale and indexed exactly like the original **RealityCapture** UV data. Keep the original diffuse map, weathering and lighting in place.

* For material index `i` use `detail/detail{i:02d}.png` with **Non-Color** data, the existing UV channel and linear interpolation. No coordinates depend on the shot camera.
* Sample normalized red `d` and multiply the toned linear RGB albedo by `1 + gain * (d - 128/255)`. Start around 1.1–1.35. This leaves unsupported neutral texels unchanged. A scalar multiply-add with gain 1.35 and offset 0.3223529412 gives the same factor.
* Keep the depth, silhouette and lighting of the triangles. The data contain brightness variation and some residual cast shadows. They cannot supply displacement, absolute roughness or a trustworthy normal map.
* Confidence is already applied. The eight 1024 × 1024 `supportNN.png` files summarize coverage for inspection. They include black outside the UV shells and should stay out of the material.
* Include the [photographer, model and survey credits](CREDITS.md). The [exact sixteen projection sources](detail_sources.csv) comprise CC BY and CC0 photographs. The five ShareAlike comparison inputs and all institutional study previews are excluded from the maps.

The original survey ends at **38.06 m**. These maps carry no new stone above that height. Sparse projected areas, exposed edges, merged heads, missing carved openings and the irregular back of the model still need the host film’s geometry. The landing comparison (`proof/landing.png`) shows the untrimmed 2017 mesh alone. The left half uses the 1024² base images, the right adds the new data. No production lighting, historical filtering or surrounding architecture appears in either half.

For new work on **ICGC belfries at 38–50 m**, use the [separate upper projection helper](upper/methods.md). This corrected coordinate system applies only to that geometry.

## Files and paths

Paths inside the data tables start at the parent directory of this file’s folder, `work/qa/pedra`. Existing original files below `outputs/Research/Modern/raw` remain in place. [Sources](sources.csv) records the exact variant and actual dimensions for each fetched Commons image, including the study thumbnails. [Institutional study images](archives.csv) gives the archive, page and rights status for every other acquired JPEG. Distinct variants can share a Commons page ID.

[cameras.csv](cameras.csv) lists the lens fits and validation figures. [cameras.json](cameras.json) holds their full-precision matrices, unrounded parameters, source path, and SHA-1 of the exact indicated bytes. Each camera file (`cameras`) is a compressed NumPy archive with these fields and the per-face and per-vertex data below. Load with `np.load(path, allow_pickle=False)`.

The index order comes from `work/guests/natal/world.npy` and `survey.npz`. The arrays contain 493,608 vertices and 499,999 triangles. Keep the same order when subsetting or duplicating the survey. Obtain per-loop camera UVs using `vertex_uv[f[pick].ravel()]`. These camera UVs are auxiliary data for further projection. The eight baked maps already use the original survey UVs.

| Source | SHA-256 |
| --- | --- |
| world.npy | `fc032e67648780fd8f518b820064e76e981fbbd14b50ac50b5996871d716569a` |
| survey.npz | `ef96860fb4c165e9d3ee4851741435de31e446433eea62cc0d7ee9b61e2cf093` |

## Coordinate conventions

The church coordinates are metres about the crossing. +X points outward from the Nativity façade. +Y is the viewer’s right toward the apse, +Z up. The camera uses OpenCV axes with +x to the right, +y down, +z forward. Source pixel centres begin at (0, 0) in the upper left. `w` and `h` refer to the exact file listed, even for a published thumbnail.

```python
# X is an N × 3 array of registered positions in metres. a is one camera archive.
q = X @ a["R"].T + a["t"]               # equivalently (X - C) @ R.T
xy = q[:, :2] / q[:, 2:3]
r2 = (xy**2).sum(axis=1, keepdims=True)
k1, k2 = a["D"][:2]
xy *= 1 + r2 * (k1 + k2*r2)
pix = xy * a["K"][0, 0] + a["K"][:2, 2]
uv_from_photo = (pix + 0.5) / [a["w"], a["h"]]
uv_from_photo[:, 1] = 1 - uv_from_photo[:, 1]
ok = (q[:, 2] >= 0.8) & (r2[:, 0] <= 3.24)
ok &= ((uv_from_photo >= 0) & (uv_from_photo <= 1)).all(axis=1)
```

`C` is the camera centre, `t = -R @ C`, and `R` is world-to-camera. `P = K @ [R | t]` projects an undistorted point only. Apply radial distortion to normalized coordinates before multiplying by K. `D` is ordered k1, k2, p1, p2 with tangential terms zero. The 11 fitted parameters are camera centre XYZ, three components of a rotation vector in radians, focal length divided by the longer image side, the two principal-point offsets from image centre divided by that side, then k1 and k2. Blender’s camera-to-world rotation would be `R.T @ diag(1, -1, -1)`.

| Archive field | Meaning |
| --- | --- |
| vertex_uv | Normalized photograph UV from the projection above. May be outside the frame. Near or extreme off-axis vertices are marked −1. |
| vertex_z | Forward depth in camera metres. Invalid projections use −0.1. |
| face_visibility | Unsigned integer 0–7 counting depth-consistent interior probes. This is geometric visibility with the crop applied. It can include real-world obstructions. |
| face_weight | Approximate 0–1 confidence from incidence, acuity, source quality, depth and manual obstruction masks. Use positive weights before mixing sources. |
| vertex_weight | Maximum incident face confidence followed by a vertex depth and obstruction test. May drop to zero on a silhouette. |
| quality | Hand-set relative source preference between 0 and 1. |
| adapt | True for the sixteen photos selected for the material. False for comparison cameras. |

For new triangles, recompute the projected point at its own 3D position and z-test it against the updated source view. Interpolating the already-divided UVs over large triangles can create sliding and crossing errors. Stale masks cannot predict visibility after a major change in geometry.

### Important exception for the large frontal mosaic

[Wjh31, Sf gp](https://commons.wikimedia.org/wiki/File:Sf_gp.jpg) is a 26,953 × 30,000 JPEG. The effective lens describes the **lower survey**. The camera solution is not a physical calibration of every original exposure in the mosaic. On the lower work, 548 matched points have a median residual of 8.09 native pixels and a 90th percentile of 16.97. At the topmost tower tips horizontal errors can reach 326 native pixels. Use a separate registration there.

K, R, t and vertex UVs refer to the entire original file. To keep memory bounded, the bake used JPEG half-scale decoding and a crop with origin (3456, 8064) and size 7440 × 5632 in the half-scale grid. Full-frame pixel coordinates become `(pix + 0.5)*0.5 - [3456, 8064] - 0.5` in this working crop. The trees block most of the lower right side. The obstruction mask is conservative. `raster_w` and `raster_h` describe the verification z-buffer.

### Fitting, detail and validation

The camera solver iterated RootSIFT matches between an input photo and a freshly rasterized survey view. Perspective-correct barycentric coordinates transferred each match onto a triangle in metres. A robust least-squares fit with soft priors then updated camera position, rotation, focal length, principal point and radial distortion. Three measured tower tips and one approximate fourth tip weakly regularized the mosaic fit. Scaffolding contaminated the return for Matthias. That control uses the measured X, nominal Y 15 m and the opposite outer tower’s elevation of 98.466 m. The photo convention and solver are in [rendercpu.py](../rendercpu.py), [align.py](../align.py), [fit_gp.py](../fit_gp.py) and [gp_refine.py](../gp_refine.py).

The material pass samples actual world points inside UV triangles and rejects hidden texels by camera depth. A local photometric check attenuates areas that disagree with the survey. Fine and medium log-luminance residuals suppress broad source lighting. A fourth-power weight favours a well-placed camera over several grazing rays. Where coverage is weak the signal fades to neutral. A short edge extension into unoccupied UV pixels protects against filtering seams.

Fit residuals in the camera table are measured in pixels of the local file. The additional `check_*` test repeated feature matching at a fresh scale with a stricter descriptor ratio and a 7.9 px search radius. That test is an internal consistency check. The 2017 mesh, scene registration and lens estimates all contribute error. The official elevated photograph is valuable for composition, with only 46 calibration ties and 11 fresh matches. Treat it as a weak geometric estimate.

[Comparison figures](comparison.csv) measure the new material against five photographs withheld from the detail bake. These photos were calibrated against the base survey to place the test cameras. Local RMS-normalized log-luminance correlations use two pairs of Gaussian scales in pixels, 0.65/2.3 and 1.5/5.0. Mid-band agreement rose in all five cases. Fine-band agreement rose in three. It fell from 0.510 to 0.494 in W151714573 and from 0.121 to 0.120 in W27381079. The tests use well-supported interior pixels. They measure agreement of the surface pattern under these lenses. A separate viewing judgement is needed for the film.

[Coverage](coverage.csv) counts screen samples by height in six separate views. Support thresholds are 46 and 120 out of 255. The approximate frame 0396 camera on the untrimmed mesh has 84.14% and 76.21% coverage respectively across the central 32 m from Z 6 to 37.8 m and X > 34.22. See landing measurements (`proof/landing.json`). Weak points include the right flank, the lowest doors, back-facing overhangs and the holes behind the Coronation.

### Reproducing the outputs

Run from `work/qa/pedra` with the project Python environment. The fits in `calibration` are preserved. Rebuilding the maps uses only local inputs, one CPU thread for OpenCV, and no graphics device. The measured peak in the bake pass was 3.44 GiB. If needed, compile the C code for the current Mac before running the scripts.

```sh
mkdir -p tmp
TMPDIR="$PWD/tmp" CLANG_MODULE_CACHE_PATH="$PWD/tmp" clang -O3 -ffast-math -dynamiclib surface.c -o surface.dylib
../../env/bin/python export_lenses.py
../../env/bin/python bake_surface.py
../../env/bin/python probe.py
../../env/bin/python holdout.py
../../env/bin/python chronology.py
../../env/bin/python gables.py
../../env/bin/python catalog.py
```

The period guide (`period/README.md`) describes optional historical exclusions on the same mesh. The screening notes (`screening.md`) refer to the earlier NadalI images and FirstLight, before this work was applied.
