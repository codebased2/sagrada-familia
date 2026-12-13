# Inside the production

[Film archive](../README.md) · [Blender files](../blender/README.md) · [Evidence](../evidence/README.md) · [Frame index](frame-index.csv)

The 17 sequences run at 24 fps. The edit counts frames from 1, while the clock starts at 00:00:00. The original 3D scenes have their own animation clocks. A fractional key such as 1293.45863 means that Cycles sampled between two animation frames.

## Shot guide

Each entry links to a production script and to the list of takes used in the edit. A single move can cross several source sets.

| In | Period | Sequence | Frames | Scene code | Cut |
|:---|:---|:---|---:|:---|:---|
| `00:00:00` | 1882 | [The first stone](../blender/README.md#dp01) | 98 | [feixes.py](src/feixes.py) | [DP01](finish/Llevant/DP01.cut.json) |
| `00:04:02` | 1883–1884 | [The crypt](../blender/README.md#dp02) | 83 | [crypt.py](src/crypt.py) | [DP02](finish/Llevant/DP02.cut.json) |
| `00:07:13` | 1884–1889 | [The vaults](../blender/README.md#dc02) | 114 | [crypt.py](src/crypt.py) | [DC02](finish/Llevant/DC02.cut.json) |
| `00:12:07` | 1889–1893 | [The apse](../blender/README.md#da03) | 146 | [marges.py](src/marges.py) | [DA03](finish/Llevant/DA03.cut.json) |
| `00:18:09` | 1893–1910 | [The Nativity façade](../blender/README.md#dr04) | 145 | [llarg.py](src/llarg.py) | [DR04](finish/Llevant/DR04.cut.json) |
| `00:24:10` | 1910–1934 | [Four bells](../blender/README.md#dt05) | 218 | [bell.py](src/bell.py) | [DT05](finish/Llevant/DT05.cut.json) |
| `00:33:12` | 1936 | [The workshop](../blender/README.md#dg06) | 94 | [tauler.py](src/tauler.py) | [DG06](finish/Llevant/DG06.cut.json) |
| `00:37:10` | 1954–1977 | [The Passion façade](../blender/README.md#dv07) | 235 | [travessa.py](src/travessa.py) | [DV07](finish/Llevant/DV07.cut.json) |
| `00:47:05` | 1978–2009 | [The nave rises](../blender/README.md#dn08) | 294 | [naus.py](src/naus.py) | [DN08](finish/Llevant/DN08.cut.json) |
| `00:59:11` | 2010 | [The dedication](../blender/README.md#dd09) | 147 | [dedicacio.py](src/dedicacio.py) | [DD09](finish/Llevant/DD09.cut.json) |
| `01:05:14` | 2014 | [Stained glass](../blender/README.md#dm10) | 145 | [rosassa.py](src/rosassa.py) | [DM10](finish/Llevant/DM10.cut.json) |
| `01:11:15` | 2016–2021 | [The star of Mary](../blender/README.md#ds11) | 292 | [ascensor.py](src/ascensor.py) | [DS11](finish/Llevant/DS11.cut.json) |
| `01:23:19` | 2022 | [The lion of Mark](../blender/README.md#dl11) | 74 | [matinada_marc.py](src/matinada_marc.py) | [DL11](finish/Llevant/DL11.cut.json) |
| `01:26:21` | 2024 | [Hand to stone](../blender/README.md#dw12) | 71 | [cota.py](src/cota.py) | [DW12](finish/Llevant/DW12.cut.json) |
| `01:29:20` | 2025–2026 | [Seven lifts](../blender/README.md#dx13) | 218 | [pontX.py](src/pontX.py) | [DX13](finish/Llevant/DX13.cut.json) |
| `01:38:22` | 2026 | [The celebration](../blender/README.md#de13) | 114 | [estany.py](src/estany.py) | [DE13](finish/Llevant/DE13.cut.json) |
| `01:43:16` | Epilogue | [A vision of completion](../blender/README.md#dh14) | 392 | [gloria.py](src/gloria.py) | [DH14](finish/Llevant/DH14.cut.json) |

## From a measured section to a shot

* [Survey processing](geometry/) aligns the measured cloud with the church axes. [Photography](photography/) records features and camera matches. [Archival research](archival/) keeps the period evidence separate from the modern form.
* [Bell towers](src/bell.py) start with paired horizontal sections. [The western portal](src/passio.py) and [the nave](src/naus.py) have their own construction systems. [The Eixample](src/eixample.py) supplies a changing neighbourhood. [Character preparation](guests/) brings movement and tools into those spaces.
* [Geometry and light](geo/) includes [light transfer](geo/transfer.cpp) and [prelighting](geo/prelight.py). [The crane sequence](src/pontX.py) choreographs the galleries, scaffold, crew and ropes. The [stained-glass plate](src/rosassa_plate.py) keeps the visitor mesh separate.
* [Render plans](farm/) assign animation times and shutters. [Render records](render/) contain per-frame reports from tests and selected takes. [Edit receipts](edit/) identify transfer segments by size, dimensions and hashes.
* [Timing](finish/vol.py) expands two camera moves using measured screen motion. [Llevant](finish/llevant.py) assembles the revised rolls, [the image pipeline](finish/positiu.py) applies the grade and [Metal kernels](finish/llum.metal) handle finishing. [Typography](finish/foneria.py) and [the final conform](finish/concert.py) carry the film into the exports.
* [Sound design](audio/) includes [location cues](audio/taulaJ.py) and [the final mix revision](audio/esclatK.py). [The timeline builder](finish/seqJ.py) lays out seventeen graded picture strips and two audio tracks.

## Reading the working files

The original set names stay intact so the scripts, edit index and evidence can refer to one another. **Llevant** is the final picture conform, **K** is the sound print and **F** is the type treatment. Earlier versions, tests and rework scripts are part of the production record. Some scripts target the same files at different stages.

The production used Blender 4.5.17 LTS, Python 3.11, Cycles and FFmpeg. Blender scripts import `bpy`. Offline analysis uses packages including NumPy, SciPy, Pillow, OpenCV, Shapely, laspy and fontTools. Finishing includes macOS-specific Metal and VideoToolbox code. Scripts assume this directory as their working directory unless they set it themselves.

To explore without any production dependencies, use the [frame tool](../tools/frame.py) and the [self-contained scene studies](../blender/README.md). A complete rerender would require the original working sets, raw plates, caches and separately licensed assets. The main timeline uses graded video with baked-in typography. The editable studies preserve evaluated shapes and camera placement. They omit the original character rigs, environments and material libraries.

The farm scripts expect a separately configured facility. Credentials, hostnames, machine configuration, remote volumes and local environments are excluded. Some of the original scripts download assets, modify sets, send render jobs or replace intermediate files. Read individual entry points before using them. Nothing in the public inspection path starts a cloud job.
