# What is on screen when (generated from timeline.csv; regenerate after any change)

Regenerated on 22 December 2026 for round 2, from the clock as it now stands (chapter c09 has a new `via`) and the
year constants at the top of the three modules (`grep "^Y_" modules/*.py`; a few rows use the dated tables beside
them: `ROW`, `Y39_*`, `T_ARR`, `T_DEP`, `RIV_E_DIG`). Method: for each year, the first frame from 336 on at which
`clock.Ctx().year(frame)` reaches it, found by binary search; film time is frame / 24. Chapter c01 (frames 0 to 335)
is the cold open and is skipped: frames 0 to 287 hold December 2026 (2026.95) and frames 288 to 335 are the rewind
to 1917. Years are decimal years as the modules write them. A row says when a thing happens on the clock, not
whether the camera is looking at it. "estimate" marks a year with no source. Rows after 2026.95 are FORECAST.

| Film time | Frame | Chapter | Seconds into chapter | Year | Event |
|---|---|---|---|---|---|
| 0:15.17 | 364 | c02 | 1.2 | 1917.96 | airfield laid out, 15 Dec 1917 (Y_LAND) |
| 0:15.46 | 371 | c02 | 1.5 | 1918.20 | first hangar begun; build years are estimates |
| 0:16.42 | 394 | c02 | 2.4 | 1919.00 | double hangar complete (estimate) |
| 0:23.00 | 552 | c02 | 9.0 | 1924.50 | track joining the hangar doors (Y_TRACK) |
| 0:27.08 | 650 | c02 | 13.1 | 1927.90 | hangar row of seven complete (estimate) |
| 0:27.92 | 670 | c02 | 13.9 | 1928.59 | first air service (Y_FIRST_SVC) |
| 0:31.54 | 757 | c02 | 17.5 | 1931.60 | barracks and block behind the row complete |
| 0:32.08 | 770 | c03 | 0.1 | 1932.05 | first station begun (Y_HUT) |
| 0:32.29 | 775 | c03 | 0.3 | 1932.25 | civil airport, 1 Apr 1932; landing circle |
| 0:32.50 | 780 | c03 | 0.5 | 1932.45 | first station complete (Y_HUT) |
| 0:36.21 | 869 | c03 | 4.2 | 1935.87 | twin-engine airliners (Y_TWINS) |
| 0:38.29 | 919 | c03 | 6.3 | 1937.30 | 1939 building: work starts (Y39_A) |
| 0:40.33 | 968 | c03 | 8.3 | 1938.00 | first electric light (Y_ELEC, estimate) |
| 0:42.54 | 1021 | c03 | 10.5 | 1938.75 | 1939 building: bare shell, scaffold |
| 0:44.62 | 1071 | c03 | 12.6 | 1939.45 | 1939 building opens, lit (Y39_OPEN) |
| 0:54.62 | 1311 | c04 | 4.6 | 1944.70 | bombing: buildings lost (Y_BOMB) |
| 0:54.71 | 1313 | c04 | 4.7 | 1944.71 | craters; landing circle gone (Y_BOMB) |
| 1:05.17 | 1564 | c05 | 0.2 | 1946.60 | ruins cleared (Y_RUIN_END) |
| 1:06.96 | 1607 | c05 | 2.0 | 1947.70 | timber station begun (Y_PROV) |
| 1:07.75 | 1626 | c05 | 2.8 | 1948.20 | timber station complete (Y_PROV) |
| 1:07.92 | 1630 | c05 | 2.9 | 1948.30 | flights resume (Y_RESUME) |
| 1:12.71 | 1745 | c05 | 7.7 | 1964.00 | concrete runway: work starts (Y_OLD_RWY) |
| 1:13.92 | 1774 | c05 | 8.9 | 1964.50 | control tower: shaft begun (Y_TWR) |
| 1:17.08 | 1850 | c05 | 12.1 | 1965.80 | 1969 terminal: ground broken (Y_OLD_A) |
| 1:17.33 | 1856 | c05 | 12.3 | 1965.90 | concrete runway and apron complete |
| 1:22.46 | 1979 | c05 | 17.5 | 1968.00 | tower shaft complete (Y_TWR) |
| 1:23.21 | 1997 | c05 | 18.2 | 1968.30 | tower cab on |
| 1:26.62 | 2079 | c05 | 21.6 | 1969.70 | 1969 terminal opens; tower lit |
| 1:27.33 | 2096 | c05 | 22.3 | 1970.00 | timber station gone; runway lights |
| 1:30.46 | 2171 | c06 | 1.5 | 1985.00 | larger tower cab (Y_CAB2, estimate) |
| 1:32.12 | 2211 | c06 | 3.1 | 1996.70 | international flights return (Y_JETS) |
| 1:33.92 | 2254 | c06 | 4.9 | 2000.30 | old terminal additions begun (Y_OLDX) |
| 1:34.25 | 2262 | c06 | 5.2 | 2001.00 | old terminal additions complete |
| 1:35.88 | 2301 | c06 | 6.9 | 2005.20 | old runway lengthening begun (Y_OLD_EXT) |
| 1:36.12 | 2307 | c06 | 7.1 | 2005.80 | apron enlarged; west apron poles |
| 1:36.17 | 2308 | c06 | 7.2 | 2006.00 | ring road earthworks (Y_BYPASS) |
| 1:36.42 | 2314 | c06 | 7.4 | 2006.60 | old runway 2,100 m (Y_OLD_EXT) |
| 1:39.88 | 2397 | c06 | 10.9 | 2007.48 | new terminals: work starts (Y_NEW_A) |
| 1:45.17 | 2524 | c06 | 16.2 | 2008.39 | arrivals hall opens; jets on stands 4-6 |
| 1:50.88 | 2661 | c06 | 21.9 | 2009.37 | departures hall opens (Y_HALL_2009) |
| 1:53.38 | 2721 | c06 | 24.4 | 2009.85 | link between the halls complete (Y_LINK) |
| 1:58.00 | 2832 | c07 | 4.0 | 2011.69 | new runway: work starts (Y_RWY) |
| 1:59.08 | 2858 | c07 | 5.1 | 2011.80 | ring road open (Y_BYPASS) |
| 2:05.08 | 3002 | c07 | 11.1 | 2012.40 | streams and west river reach begun |
| 2:18.92 | 3334 | c07 | 24.9 | 2013.79 | walking forbidden: three buses; Apron 4 |
| 2:19.04 | 3337 | c07 | 25.0 | 2013.80 | runway and approach lights (Y_RWY_LIGHTS) |
| 2:19.21 | 3341 | c07 | 25.2 | 2013.82 | runway 07/25 opens, 26 Oct 2013 |
| 2:22.17 | 3412 | c08 | 2.2 | 2014.25 | stands 10, 11 and taxiway G built |
| 2:23.71 | 3449 | c08 | 3.7 | 2014.50 | stands 10, 11 in use; front stands taper |
| 2:24.33 | 3464 | c08 | 4.3 | 2014.60 | west river reach complete (Y_RIV_W) |
| 2:32.04 | 3649 | c08 | 12.0 | 2016.90 | stands 13 to 18: work starts (Y_BLOCK) |
| 2:32.92 | 3670 | c08 | 12.9 | 2017.67 | stands 13 to 18 in use; front stands empty |
| 2:40.04 | 3841 | c08 | 20.0 | 2020.30 | pandemic year |
| 2:43.42 | 3922 | c08 | 23.4 | 2021.00 | annex north of arrivals begun (estimate) |
| 2:45.33 | 3968 | c08 | 25.3 | 2021.40 | east channel: digging starts |
| 2:47.75 | 4026 | c08 | 27.8 | 2021.90 | east channel: wide part open |
| 2:51.62 | 4119 | c08 | 31.6 | 2022.70 | taxiway H: work starts (estimate) |
| 2:56.21 | 4229 | c09 | 1.2 | 2023.46 | north extension: work starts (Y_START) |
| 2:57.00 | 4248 | c09 | 2.0 | 2023.50 | stands 19 to 22: work starts |
| 3:00.58 | 4334 | c09 | 5.6 | 2023.68 | first yellow column (Y_WAVE0) |
| 3:00.96 | 4343 | c09 | 6.0 | 2023.70 | glazed volume up; old north front hidden |
| 3:03.33 | 4400 | c09 | 8.3 | 2023.82 | taxiways H and J in use (Y_TWY_H) |
| 3:10.08 | 4562 | c09 | 15.1 | 2024.16 | stands 19 to 22 open (Y_APRON2_E) |
| 3:14.83 | 4676 | c09 | 19.8 | 2024.40 | last yellow column (Y_WAVE1) |
| 3:15.42 | 4690 | c09 | 20.4 | 2024.43 | extension opens; stand 23, front poles |
| 3:15.83 | 4700 | c09 | 20.8 | 2024.45 | buses at the arcade doors (Y_DOORS) |
| 3:20.38 | 4809 | c10 | 0.4 | 2024.60 | fire station begun; car park asphalt |
| 3:21.50 | 4836 | c10 | 1.5 | 2024.90 | east channel cut nears the ring road |
| 3:21.88 | 4845 | c10 | 1.9 | 2025.00 | car park open (Y_PARK); 2025: river idle |
| 3:22.21 | 4853 | c10 | 2.2 | 2025.10 | touchdown-zone lights (Y_ALSF2, estimate) |
| 3:23.08 | 4874 | c10 | 3.1 | 2025.33 | fire station complete (Y_FIRE) |
| 3:26.25 | 4950 | c10 | 6.2 | 2026.20 | river works resume (estimate of month) |
| 3:29.00 | 5016 | c10 | 9.0 | 2026.95 | December 2026: forecast from here |
| 3:29.58 | 5030 | c10 | 9.6 | 2027.00 | FORECAST ring-road bridge begun (Y_BRIDGE) |
| 3:33.08 | 5114 | c10 | 13.1 | 2027.30 | FORECAST last earth at the bend cut |
| 3:36.54 | 5197 | c10 | 16.5 | 2027.60 | FORECAST water enters the new bed |
| 3:38.29 | 5239 | c10 | 18.3 | 2027.75 | FORECAST runway extension: work starts |
| 3:40.00 | 5280 | c11 | 0.0 | 2027.90 | FORECAST river in its new course |
| 3:41.96 | 5327 | c11 | 2.0 | 2028.20 | FORECAST old loop drained (Y_DRAIN) |
| 3:45.83 | 5420 | c11 | 5.8 | 2028.80 | FORECAST old loop filled (Y_FILL) |
| 3:56.79 | 5683 | c11 | 16.8 | 2030.50 | FORECAST 3,400 m runway (Y_EXT) |
