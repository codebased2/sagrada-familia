# Independent review: Cluj airport film (state of files at 16:05 UTC, 22 December 2026)

## Verdict

1. **Safe to show the owner as a PREVIEW, with conditions:** burn the `PREVIEW` tag (`finish_film.py --tag PREVIEW`), apply the text-only fixes M1 to M6 first (none needs a re-render), and check M7 on the preview frames.
2. No subtitle is flatly wrong on a date or number. 10 of 34 rest only on high-confidence facts; the rest are medium or low and mostly hedged. Two captions contradict the picture (13, 27) and four speak before or without their subject (5, 13, 19, 25).
3. Owner's corrections: no aircraft near the arcade in any still, no voice in the sound cue list, blue hour holds. But **no bus is at the arcade doors** in the three arcade stills (frames 0, 24, 4800); the owner asked for buses to be shown.
4. Tell the owner up front: **no building older than the 2024 arcade was checked against photographs**, including the 2008 and 2009 terminals every local knows, and "tonight" is drawn from an August 2025 satellite image.
5. Do not publish from `YouTube.txt` as it stands: two timestamps and the counter description are wrong, and Wikipedia (2,100 m runway, opened 31 May 2024, 12 gates) disagrees with the film on points viewers will check.

Not seen: the preview render itself (`frames_preview/` untouched), the sound (not auditioned). `finish_film.py` changed during the review (16:04, passenger counter added); this report covers that version. No file, including `research/_raw` (ten PNGs, no text chunks), contains text addressed to a reviewer or agent.

## Must fix (wrong or misleading)

**M1. Cue 27 contradicts the picture and overstates the source.** `release/cues_src.json`
- Current: `"Steel arches rise, one opening per gate.\nThe order of assembly is illustrative."`
- Proposed: `"Steel arches rise along the apron front.\nThe order of assembly is illustrative."` (40/38 characters, 16.5 cps)
- Reason: the model has 21 columns, about 20 openings (`lib.py` lines 21 to 22; visible in frame 24); the airport has 11 gates (facts.md c01; airport release of 5 June 2024). facts.md says each opening "leads to a boarding gate" and that the number of arches is not published. README wrongly lists cue 27 as high-confidence.

**M2. Cue 13 says "one building"; the film draws three sheds.** `release/cues_src.json`
- Current: `"1948. Flights resume. One building\nserves as both terminal and offices."`
- Proposed: `"1948. Flights resume. The small station\nshown here is illustrative."` (39/27, 16.0 cps)
- Reason: `NOTES_terminals.md` models "Provisional station (3 sheds)" and marks it ILLUSTRATIVE; Field-Guide says "three sheds". No c05 cue carries a label. In stills 1680 (cs_a, cs2) the station is one point of light.

**M3. Two timestamps in the first line of the description are wrong.** `release/YouTube.txt`, `release/README.md`
- Current (YouTube.txt): `Watch the bend of the river just past the east end of the runway at 0:05. At 3:40 it is gone: that last part is a forecast for the end of 2027.`
- Proposed: `Watch the bend of the river just past the east end of the runway at 0:10. By 3:50 it is gone: that last part is a forecast.` (confirm both on the encoded film)
- Current (README.md): `the bend of the river just past the east end of the runway at 0:05, and the same place at 3:40, when the forecast shows the river in its new bed.`
- Proposed: `the bend of the river just past the east end of the runway at about 0:10, and the same place at about 3:50, when the forecast shows the old loop filled.`
- Reason: at 0:05 (frame 120) the camera is still beside the arcade (`camera.py` keys 104 and 150); the bend first reads in still 0240. In still 5280 (3:40) the old loop still holds water; it is gone in still 5520 (3:50).

**M4. Release text describes a counter the film does not show.** `release/YouTube.txt`, `release/Field-Guide.md`
- Current (YouTube.txt): `- The passenger counter shows counts where a figure was found, "about" for round figures, and "no figure found" otherwise. The last figure, 5 million for 2031, is a target, not a count.`
- Proposed: `- The passenger counter under the clock shows a count where one was found and "about" for round figures and estimates. Years with no figure show nothing. The 2026 figure is an estimate.`
- Current (Field-Guide.md, last table row): `The counter's "target: 5 million (planned)" for 2031 is a strategy target, not a count.` Proposed: delete the sentence. Also delete `- The passenger target of 5 million for 2031.` under "Forecast".
- Current (Field-Guide.md, 1:29 row): `1:32: international flights return and the counter starts.` Proposed: `1:32: international flights return and the counter runs from here (it also shows 1,395 for 1939 at about 0:44).`
- Reason: `finish_film.py` line 57 hides every "no figure" label; the clock ends at 2030.99, so the 2031 entry is never drawn; `counter.json` has a 1939 entry that shows at 43.3 to 45.7 s.

**M5. The "illustrative" list in the description leaves out most of what is illustrative.** `release/YouTube.txt`
- Current: `- "Illustrative" marks things drawn without a source for their look: the pre-war hangars and the 1939 building, the ruins of 1944, the order in which the yellow arcade was assembled, and the unbuilt stretch of the new river channel.`
- Proposed: `- "Illustrative" marks things drawn without a source for their look. No building older than the 2024 arcade was checked against photographs. The hangars, the 1932 hut and the 1939 building are placed and shaped by guesswork. From 1948 on the footprints come from the map, but every height, facade and roof is an estimate: the 1948 station, the 1969 terminal and its tower, and the 2008 and 2009 halls. Also illustrative: the ruins and craters of 1944, the order of every construction, the ring-road bridge, the unbuilt stretch of the new channel and the filling of the old loop. The works shown for December 2026 are an estimate; the newest satellite image used is from 28 August 2025.`
- Reason: `NOTES_terminals.md` states "no building form in this module is checked against a picture"; `NOTES_airfield.md` lists crater positions, the bridge and the December 2026 state as imagined or estimated. A Cluj local will judge the 2008 and 2009 terminals first.

**M6. "3,400 m in every 2025 and 2026 statement" is false.** `release/README.md`, `release/Field-Guide.md` (and facts.md c11)
- Current (README.md): `3,400 m in every 2025 and 2026 statement, 3,420 m on the airport's projects page, 3,500 m in the project name and much of the press.`
- Proposed: `3,400 m in the county council's statements of November 2026; 3,500 m in the project name and in a statement of 19 October 2026; 3,420 m in the text of the airport's projects page.`
- Current (Field-Guide.md): `Planned length 3,400 m in every 2025 and 2026 statement; 3,420 m and 3,500 m are also quoted.`
- Proposed: `Planned length 3,400 m in the November 2026 statements; 3,420 m and 3,500 m are also quoted, 3,500 m as late as October 2026.`
- Reason: facts.md itself notes a 3,500 m article from October 2026; the Monitorul de Cluj report of 19 October 2026 gives 3,500 m (web check 9). `YouTube.txt` already says "recent statements" and is fine.

**M7. Owner's correction "show buses": check before showing.** `camera.py`, `modules/mod_airfield.py` (picture, not text)
- Current: stills 0000 (cs_a), 24 (k.jpg) and 4800 (cs_b) show the arcade with no bus at the doors; frame 24 has one small white box far beyond the east end. No aircraft is readable on the far apron. `camera.py` comments c01 as "buses at the doors"; cue 28 says "Boarding is still by apron bus"; Field-Guide says "Buses still wait at the doors".
- Proposed: look at preview frames 0 to 100 and 4700 to 4800. If no bus stands at the doors, fix the bus phase so one is at a door stop (x 32, 76 or 119) in both windows before the owner sees it.
- Reason: the owner's correction is non-negotiable and these are the two shots that carry it.

**M8. Title option A states the hook as fact.** `release/YouTube.txt`
- Current: `A. There's a river parked on the runway: Cluj airport, 1917 to the 2020s (3D timelapse)`
- Proposed: drop A; use `B. Moving a river to lengthen a runway: Cluj airport in 4 minutes, 1917 to a 2030 forecast`.
- Reason: the river crosses the extended centreline about 180 m beyond the pavement (an estimate); it is not on the runway. As a question (cue 1, the owner's hook) it is answered by cues 3 and 22; as a title it is a false statement.

## Should fix

- **S1. Cue 10, undated "now"** at clock 1943 to 1944. Current: `"The city is now part of Hungary.\nThe airfield is a military base."` Proposed: `"From 1940 the city is part of Hungary.\nThe airfield is a military base."` (38/32, 17.8 cps). The transfer was 30 August 1940; a local will want the year.
- **S2. Cue 26 tense.** Current: `"June 2023. The departures hall is extended\nabout 18 m towards the runway."` Proposed: `"June 2023. Work starts to extend the hall\nabout 18 m towards the runway."` Works started 20 June 2023 and ended June 2024.
- **S3. Cue 30 "Work resumes" is the researcher's inference** (facts.md c10: start month unknown; no source fetched says work restarted). Proposed: `"November 2026. Officials say the river\nworks are about 80% done."`
- **S4. Cue 5 labels hangars that are not in view** (stills 0480, 0540). Proposed: cue 5 `"It is a grass field, with no paved surface."`; cue 6 at offset 12.6, duration 4.9: `"1928. An air service to Bucharest begins.\nThe hangars shown are illustrative."` (41/35, 15.7 cps). The biplane named in cue 6 is not in stills 0700 or 0720 either.
- **S5. Cue 25 runs before any digging is visible** (still 3840, 2:40). Move it from c08 offset 17.2 to about 24.0 (164.0 to 168.8 s, clock 2021 to 2022); the trench reads in still 4080. This also shortens the 13.5 s silent gap before cue 26.
- **S6. Cue 12** covers ruins, not the 46 imagined craters. Proposed line 2: `"Ruins and craters shown are illustrative."` (17.8 cps).
- **S7. Cue 15**: the old terminal and tower forms are estimates and carry no label. Proposed, offset 18.6, duration 5.0: `"By 1970 a terminal with a control tower\nis open. Its form is an estimate."`
- **S8. Counter, `counter.json` / `passengers.csv`:** 1939 reads "1,395 passengers" though facts.md c03 says label it "about"; 2002 (130,267) is from an uncited page and reads as a count; 2026 "about 3.5 million (estimate)" reads as a fall from 3,582,134 while the source says "over 3.5 million" and the 3 millionth passenger came 18 days earlier than in 2025. Proposed: "about 1,400 (to 1939)", drop 2002 or mark "(unconfirmed)", "over 3.5 million (estimate)".
- **S9. Counter drawing, `finish_film.py` line 56:** the counter flashes through 14 labels in the 2 s rewind, and 1996 to 2006 change every 0.4 to 0.5 s. Hide it during the rewind (chapter c01) and consider holding labels. At 22 px on 1080p it is small for a phone.
- **S10. Jets on stands 1 to 3 from 2005.8 to 2014.25** (`NOTES_airfield.md`: "In reality jets then stood in front of the terminals"). The owner's rule was applied to years before the arcade. Ask the owner; otherwise add it to the description as illustrative.
- **S11. `YouTube.txt`, add one bullet for checkers:** `- Wikipedia gives 2,100 m for the runway and 31 May 2024 for the extension. The film uses the airport's own figures: 2,040 m of pavement (2,100 m is the declared take-off distance) and the inauguration on 5 June 2024.`
- **S12. Stale notes.** `NOTES_terminals.md` sections 5 and 6 give frames from an older clock (bombing at 1539, now 1311 per `screen_times.md`; 1939 building 1055 to 1171, now 919 to 1071; arrivals hall 2698 to 2712, now 2525). README says the pack has no sound check, but `sound/Sound-check.txt` exists.
- **S13. Wording.** Cue 20 "a straight bed alongside" (alongside what: say "beside it"); cue 22 "the runway's line" ("the line of the runway"); cue 33 `"Planned: larger aircraft and longer routes.\nDates may change."`; captions say "arrivals hall, departures hall" while the chapter and locals say "terminal". Cue 1 is true only as a metaphor (see M8).
- **S14. Credits:** Landsat images of 1985 and 2007 were used (`research/_raw`); add "Landsat imagery courtesy of the U.S. Geological Survey". Titles A and C say "to the 2020s"; the clock ends on 2030.
- **S15. Small disagreements between files:** plug "about 100 m" (cue 29, facts) versus 125 m drawn (`NOTES_airfield.md`); crossing 180 m and "50 m beyond the stopway" (facts.md) versus 175 m and 35 m (`NOTES_airfield.md`), and 180 minus the 140 m stopway is 40; forecast east end (-1875, -957) versus the researcher's (-1891, -948); extension 1,360 m (film) versus the press's 1,300 m (from the round 2,100 m); old terminal "opening date sourced" (`NOTES_terminals.md`) versus "unresolved" (facts.md); Field-Guide "timber hangar at 0:15" though stills 0436 to 0540 show no hangar; for about 8 frames from 3:29.25 the clock reads "2026" with the FORECAST tag.

Checked and consistent: `counter.json` equals `passengers.csv` (37 rows); `passengers.csv` equals the Wikipedia table for 2004 to 2025; `cues.json` equals `cues_src.json` plus `timeline.csv`; `en.vtt` and `new-en.srt` have the same 34 cues; `chapters.txt` and the YouTube chapter list match `timeline.csv`; extension dates 2023.46 and 2024.43 match cues 26 and 28; "2,040 m" and "planned 3,400 m" are used the same way in every release file; old terminal "by 1970" matches the model (opens 1969.70).

## Caption craft

All 34 pass: fastest 16.9 cps (limit under 19), longest line 43, two lines at most, smallest gap 0.30 s, none crosses a chapter, hook first at 0.4 s. Notes: the 0.25 s fades at each end leave cues 5, 13 and 33 fully opaque for 3.7 to 4.3 s, about 19 cps of clear reading time; cues 21, 28 and 31 end 0.25 s before a chapter change; the hook question plays over the arcade, and the river is not seen until about 0:09. Diacritics are correct (ș is U+0219 everywhere; Someșul Mic, Someș, Aerogară, Avram Iancu) and Inter is installed.

## Could not verify

- "End of 2027" for the river (the Cluj1 page says "next year"), and that work restarted in 2026.
- The 5 million target for 2031 (the airport's page gives 7 million in 2040; never shown on screen anyway).
- "Each arch opening leads to a gate" (BETA page not fetched); the 180 m and 100 m satellite readings.
- 1917, 1928, 1932 and 1939 agree with Wikipedia; the 1,850 m runway of 1964 to 1965, the 1935 routes, 1948 and "domestic only from 1971" rest on one local outlet each.
- Whether buses reach the doors and aircraft read on the far apron in the rendered frames; whether the runway is in frame during cue 14.
- Whether any building form resembles the real one: I opened no photographs either.
- The AIP supplement itself (2,040 m confirmed on the airport's data page instead).

## Per-cue table (checks 1 and 2)

Verdict: S = SUPPORTED, W = WEAK. "Clock" is the on-screen year at cue start and end.

| # | Start s | Clock | Verdict | facts.md basis and note |
|---|---|---|---|---|
| 1 | 0.4 | TONIGHT | W | Hook. River is about 180 m past the pavement, not on it (c01 row 2, medium estimate). River not on screen. |
| 2 | 4.7 | TONIGHT | S | c01 row 1, high. Wikipedia says 2,100 m. |
| 3 | 8.9 | TONIGHT | W | c01 Nov 2026 row, medium; December state unknown. |
| 4 | 14.6 | 1917 to 1921 | W | c02 15 Dec 1917: date medium, who low; "laid out" is stronger than "land given". Clock runs 3 years past the date. |
| 5 | 19.4 | 1921 to 1925 | W | c02 1918 row, low; labelled. Hangars not in view (S4). |
| 6 | 26.6 | 1927 to 1930 | W | c02 1928, medium. Aircraft not in stills. |
| 7 | 32.3 | 1932 to 1936 | S | c03 1 Apr 1932, high. Clock runs 4 years past the date. |
| 8 | 36.9 | 1936 to 1938 | W | Prague 1933 high; Bucharest, Moscow medium. Shown after 1935; "By" covers it. |
| 9 | 42.3 | 1938 to 1941 | W | c03 1939, medium; labelled. |
| 10 | 50.2 | 1943 to 1944 | W | c04 30 Aug 1940, medium. Undated "now" (S1). |
| 11 | 54.5 | 1944 to 1945 | S | c04 Sep 1944, high. |
| 12 | 59.4 | 1945 to 1946 | S | c04, high that it is unsettled. Craters unlabelled (S6). |
| 13 | 66.0 | 1947 to 1956 | W | c05 1948, medium. Contradicts picture (M2). Clock runs 8 years on; subject is a dot. |
| 14 | 72.4 | 1963 to 1965 | W | c05 1964 to 1965, medium. |
| 15 | 84.4 | 1968 to 1970 | W | c05, medium, day unresolved; "By 1970" is fair. Opens on screen at 86.6 s. |
| 16 | 89.3 | 1973 to 2000 | W | 1971 medium; 1996 high. |
| 17 | 103.6 | 2008 | S | c06 22 May 2008, high. Hall dark in still 2520. |
| 18 | 109.2 | 2009 | S | c06 15 May 2009, high. |
| 19 | 116.4 | 2011 | S | c07 8 Sep 2011, year high. Works not readable in still 2880. |
| 20 | 125.4 | 2012 | W | c07 2012 to 2013, medium. Water enters the bed in 2014 in the model. |
| 21 | 135.4 | 2013 | S | c07 17 and 26 Oct 2013, high. Opening shows 0.5 s before the cue ends. |
| 22 | 141.0 | 2014 | W | c01 row 2, medium estimate; "About" present. Bend tiny in frame 3405. |
| 23 | 146.0 | 2014 to 2015 | W | c01 row 3, low to medium. |
| 24 | 150.6 | 2015 to 2019 | W | 2015 medium; 2022 and land high. |
| 25 | 157.2 | 2019 to 2020 | W | c08 2023 row, low to medium; labelled. No digging visible yet (S5). |
| 26 | 175.5 | JUN to AUG 2023 | S | c09, high. Tense (S2). |
| 27 | 182.0 | SEP to DEC 2023 | W | c09: stronger than source; contradicts picture (M1). |
| 28 | 195.6 | APR to JUN 2024 | S | c09 5 Jun 2024 and bus rows, high. Wikipedia says 31 May. No bus in still 4800. |
| 29 | 200.5 | 2024 to 2025 | S / W | No work in 2025: high. "About 100 m": low to medium, labelled. |
| 30 | 204.9 | 2025 to 2026 | W | 80%: medium, attributed. "Work resumes" inferred (S3). |
| 31 | 214.8 | 2027 FORECAST | W | c10 forecast, medium; labelled. |
| 32 | 220.4 | 2027 to 2028 FORECAST | W | "Three years": medium. Filling the loop is NOT IN FACTS as a sourced plan; it is the modellers' assumption. |
| 33 | 225.3 | 2028 to 2029 FORECAST | W | c11, medium; "planned" present. |
| 34 | 229.8 | 2029 to 2030 FORECAST | W | c11, medium; 3,420 and 3,500 also quoted. 3,400 m reached on screen at 236.8 s. |

No superlatives. Every statement about the future carries "Forecast" or "planned". Cause and effect (cues 3, 23) is supported: the airport's projects page makes the extension depend on the diversion.

## Stills (check 8)

- **0000, 24, 4800:** the strongest frames, but no bus at the doors and no readable aircraft (M7).
- **0480, 0540:** empty: dark parcels and a mown strip, no subject. **1680:** empty, one point of light. **1500:** ruins are specks.
- **2400:** two thirds flat dark polygons; the old terminal is cut off at the upper left. **2520:** a black wedge fills the lower left third and the arrivals hall is unlit as its caption says it opens. **2640** and v.jpg lower right: the same black shape in the corner.
- **2880, 3000, 3120, 3300, 3360:** the floodlit apron is blown out and cut by the bottom edge; no sky; new runway works unreadable before 3120; the stream and river moves cannot be seen at all.
- **3840:** caption says the bed is being dug, nothing is. Riverside trees read as black balls (0300, 3840, 4080, 5040, 5280).
- **4320:** bland facade, half the frame empty apron. **3405:** aircraft are black silhouettes.
- **v.jpg** (no frame numbers burned in): upper left is empty grass; upper right, craters read as discs or targets and one is cut by the frame edge.
- Good: 0240, 4080, 5040 (the bend), 1200, 1335 (the fire), 1920, 2160, 4560, 5520, 5750.

## Web spot-check (10 lookups)

1. Runway 2,040 m by 45 m: **confirmed** on the airport's data page. https://www.airportcluj.ro/date-generale-aeroportuare/ . **Disagrees:** Wikipedia's infobox and the airport's projects page give 2,100 m. https://en.wikipedia.org/wiki/Cluj_International_Airport
2. Runway in operation 26 October 2013, works from 8 September 2011: **confirmed** (Wikipedia, same URL).
3. Extension: airport release dated 5 June 2024, inaugurated that day, 7 Schengen and 4 non-Schengen gates (11). **Confirmed.** https://www.airportcluj.ro/en/aeroportul-international-avram-iancu-cluj-inaugureaza-extinderea-terminalului-de-pasageri-plecari-si-devine-aeroportul-regional-cu-cele-mai-mari-spatii-pentru-pasageri/ . **Disagrees:** Wikipedia says opened 31 May 2024 and 9 gates became 12.
4. River works about 80% (county council, 24 November 2026), tender early 2027, 2,100 to 3,400 m, about EUR 50 million: **confirmed.** https://ziarulfaclia.ro/aeroportul-cluj-se-pregateste-pentru-bursa-consiliul-judetean-continua-investitiile-in-trei-spitale/
5. River to be finished "next year", target 3,400 m: **confirmed**; "end of 2027" **not confirmed.** https://cluj1.ro/tise-aeroportul-cluj-va-lansa-in-2027-licitatia-pentru-prelungirea-pistei-pana-la-3-400-de-metri/
6. Airport's projects page: heading 3,500 m, text 2,100 to 3,420 m, extension depends on the diversion; passenger goal 7 million in 2040. https://airportcluj.ro/en/modernizarea-si-dezvoltarea-infrastructurii/
7. 2025 passengers 3,582,134: **confirmed** (Wikipedia table; an Actual de Cluj headline says over 3.58 million). https://actualdecluj.ro/record-de-pasageri-la-aeroportul-cluj-in-2025-peste-358-milioane-de-calatori/
8. Boarding by bus, no boarding bridges, three new gates (7 June 2024): **confirmed.** https://www.puterea.ro/modernizare-de-mantuiala-la-aeroportul-cluj-napoca-pasagerii-se-simt-ca-intr-o-autogara/
9. 19 October 2026: 3 millionth passenger, 18 days earlier than 2025; 2026 expected "over 3.5 million"; runway works three years; target given as **3,500 m**; no word on whether river work was under way. https://www.monitorulcj.ro/actualitate/141234-aeroportul-cluj-a-sarbatorit-pasagerul-cu-numarul-3-milioane-in-2026-alin-tise-obiective-marete-in-urmatorii-ani-sa-ajungem-la-10-milioane-de-pasageri
10. Two searches (river status, 2025 traffic) found nothing newer than 24 November 2026 on the river.
