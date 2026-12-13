# Sagrada Família survey · 1 June 2022

Use [the aligned LAZ](Sagrada_Familia_20220601_aligned.laz), [XYZ](Sagrada_Familia_20220601_aligned.xyz) or [colour PLY](Sagrada_Familia_20220601_aligned.ply) to check the architecture. Each contains the same 468,539 samples in local metres. The scan includes scaffolding, cranes, nearby roofs and 58 source returns classified as low noise. The study plots exclude those 58. The sample is dense across roofs and sparser on near-vertical and occluded surfaces. The scan provides no interior coverage.

### Registration

[Registration metadata](registration.json) provides the two tile URLs, SHA-256 checksums, flight times, vertical offsets and the homogeneous transformation matrix for column vectors. Return times fall between 12:49:27 and 12:56:17 UTC. The 2025 dates in the LAS headers refer to processing.

| Product | Ground reference | Orientation |
| --- | --- | --- |
| Files without suffix | Z = 0 at estimated street grade beneath the crossing, 32.316 m above the ICGC vertical datum | Positive X toward Nativity at 44°, Y toward apse at 314°. This matches [the mapped plan](plan.json). |
| Files ending in _aligned | Z = 0 at estimated church floor, 35.316 m above the ICGC datum | Positive X at 45.025° and Y at 315.025°. Ten repeated nave finials constrain this registration. |

To convert the first group to the second, subtract (0.437, 0.282, 3.000) and rotate 1.025° counterclockwise about Z. The robust fit to ground-classified points gives a street slope of −0.0096 along X and +0.0311 along Y in the first frame. Ground residuals have a median absolute value of 0.19 m. The church floor datum is an inference from bell tower tips and the 30 m side roofs. The ten finials have an average half-spacing of 22.66 m and fit the nominal longitudinal grid within 0.025 m RMS. That figure describes repeated geometry, not survey accuracy.

### What to check

* [Bell tower elevations](Figures/bell_towers.png) show the difference between the inner and outer pairs. The [measured upper envelopes](bell_tower_tops.csv) place the outer Passion crowns near 102.1 m, about 10 m below their inner neighbours. Secondary lists often quote 107.4 m for these outer crowns. The two direct observations support using 102.1 m for the silhouette. Matthias had scaffolds, and there are a few isolated returns above Bartholomew.
* [Fitted profiles](bell_tower_pairs.csv) give horizontal radii, not diameters. [Individual fits](bell_tower_sections.csv) use robust, constrained ellipses over 3 m slices. A low sector count, the finials, scaffolds, porches and connecting bridges weaken those estimates.
* [The wall sheet](Figures/walls.png) folds four bays from either side about a 7.5 m grid. [Depth bands](nave_wall_bands.csv) distinguish the field, shoulder and projecting pier. [The nave section](Figures/nave.png) shows flat roof levels and temporary equipment.
* [The apse sections](Figures/apse.png) compare a full sector to the chapel centre lines. [The radial table](apse_roof.csv) uses a centre of (0.10, 23.50). [Mary’s profile](mary_sections.csv) uses the outward-facing sector to limit crane contamination. [The finial table](roof_finials.csv) records sample medians in plan and uppermost observed Z values.

### Credit

[Institut Cartogràfic i Geològic de Catalunya (ICGC), Territorial LiDAR v3.1](https://www.icgc.cat/en/Geoinformation-and-Maps/Data-and-products/Elevations/Territorial-elevations/Territorial-LiDAR), sheets 430583 and 431583, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The two sheets were joined, clipped to a 132 m square, transformed into church coordinates and used to derive the profiles and plots. PLY colours were reduced to eight bits per channel. The LAZ retains intensity, 16-bit colour, survey time, classification and the original return index in the source_echo field. Pulse counts and scanning angles are omitted.
