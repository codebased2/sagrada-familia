# Independent review, round 2 (files as of 22:30 UTC, 22 December 2026)

## Verdict

1. **Safe to show the owner as a PREVIEW** (burn the `PREVIEW` tag) once the text fixes M1 to M6 are in and M7 is decided. Not safe to publish from `YouTube.txt`.
2. **Owner's corrections hold in every picture I saw.** Nothing stands on stands 4, 5, 6 or 23 in any frame from 2017.67 on (preview frames 0 to 330 and 4170 to 4398, sheet frames 4500 to 5700, and the rule in `mod_airfield.py` lines 1250 to 1256). A bus is at the west door in frames 0 to 48 and 4700 to 4780. Jets stand at the halls in 2700 to 2800.
3. **The "empty" rule is the owner's only for the arcade years (June 2024 on).** The film also empties the front stands from 2015.4 and attributes 2017 to 2024 to the owner. That part is the director's choice and the evidence leans the other way (M4).
4. No subtitle is flatly wrong on a date or number. Two need rewording (19, 30), one file misquotes cue 19, and cues 13 and 30 speak while their subject is outside the frame.
5. The preview being rendered was started at 21:54 from the airfield module as it then was: it shows the **old box bus** (rebuilt at 22:17). At 22:30 it had 1,668 of 2,880 frames; I did not see 1816 to 2878 or 4400 to 5758 except on the earlier sheets.

Not run: Blender, `film.py`, the sweeps and checks (they need Blender). Not heard: the sound. Files were treated as data. `ROUND2.md` and `BRIEF.md` tell agents not to reopen the director's decisions; I reviewed those decisions anyway. No file addressed the reviewer.

## Must fix

- **M1. `release/Round2-changes.md` line 53 misquotes the film.** Current: `New at 1:54: "Jets park in front of the new halls, the only jet stands until 2014."` Proposed: quote cue 19 as finally worded (M2). Reason: the cue says "main", not "only", and "only" is false: the airport's January 2016 stand list gives stand 2 to a 737-300 and stand 3 to a Fokker 100 (web check 2).
- **M2. Cue 19, `release/cues_src.json` (`c07, 0.4, 3.8`).** Current: `"Jets park in front of the new halls,\nthe main jet stands until 2014."` Proposed: `"Jets park in front of the new halls:\nthe largest stands until mid-2014."` (36/34, 18.7 cps). Reason: the sources say 4, 5 and 6 were the largest stands, not the "main" ones; "until 2014" reads as the end of their use, but only stands 10 and 11 opened on 30 June 2014, so 4 to 6 stayed three of five large stands until 2017. No photograph of an aircraft on them was seen.
- **M3. Cue 30, `release/cues_src.json` (c10).** Current: `"2025. No work on the river.\nThe last earth at the bend is uncut."` Proposed: `"2025. No work on the river.\nAt the bend the earth is still uncut."` (27/37, 16.5 cps). Reason: "last" says nothing else remains. On the August 2025 image the ring-road embankment is also uncut and the channel beyond it was not seen; officials said 80% in November 2026; the model itself still has about 14% of the trench unopened and the ring road uncut "tonight".
- **M4. The 2015 to 2024 emptiness is presented as the owner's.** `release/Round2-changes.md` Parking, bullet 4; `README.md` ("From then on ... that is the owner's observation"); `BRIEF.md` ("keep them EMPTY from 2017.67 on" under the owner's corrections). Current (Round2-changes): `From mid 2014 the jets at the halls thin out; from late 2017 (2:33) none stands there again. Your rule holds for "tonight" and for every forecast year, ...` Proposed: `From mid 2014 the jets at the halls thin out and the last one leaves in 2015 (2:29). That timing is the film's assumption, not a finding: only two other large stands existed until 2017, and a spotters' guide of 2021 says one airline always parked on Apron 1. Your rule (no aircraft at the arcade) is applied from the arcade's opening in June 2024, "tonight" and every forecast year; the model's own test fails if an aircraft appears there.` Reason: the owner's correction is about the arcade; parking.md changes 2 and 3 (jets on 4 to 6 until 2017.7, one visitor until 2023) were dropped.
- **M5. Light poles stated as fact.** `release/Round2-changes.md`: `Seventeen apron light poles now stand where the official obstacle list puts them`; `release/Field-Guide.md`: `17 apron light poles with their heights` under "From photographs or the official publication", and `the poles' places and heights are from the AIP obstacle list`. Proposed: add to each `The list gives 17 lit objects 18 to 21 m high; that they are floodlight poles is medium. Two conversions of the list differ by about 15 m east to west, and the parking chart shows no floodlight out on the apron in front of the departures hall, so the three poles in front of the arcade are an estimate.` Reason: three reports disagree (parking F18, airfield change 7, buildings_now E1 and change 11) and one disputed pole stands in the opening shot (frame 0, left of centre). Only `release/README.md` says so.
- **M6. The landing circle is described but never on screen.** `release/Round2-changes.md` Buildings, bullet 1 (`... and a landing circle on the grass`); `release/Field-Guide.md` 0:32 row (`a white landing circle appears on the grass`). Proposed: add `(modelled, but outside the frame on the present camera path)` or drop both mentions. Reason: from `camera.py`, the circle at (450, -60) lies well outside the frame (2 to 20 half-widths off axis) in every frame from 775 to 1313, and it is in no preview frame.
- **M7. Picture: the bus in the preview is the old one.** `frames_r2/` frames 0 to 110, 4286 to 4400 and (when rendered) 4694 to 4800. Current: a white box with blank panels (frame 0000, `tests/mac_0002.jpg`). Proposed: when the render ends, render those ranges again with the present module (`tests/bus2.jpg` shows the new bus), or tell the owner the bus is a placeholder. Confirm the render finished before encoding.

## How the owner's rule sits against the AIP

The AIP in force on 26 November 2026 (confirmed, web check 1) lists stands 4, 5, 6 and 23 on Apron 1 and allows passengers on foot only between the terminals and those four stands. They are live, lit, rated for an A321-size aircraft and nose-in to the arcade; stand 23 and about 9,000 square metres of apron were added with the arcade in 2024. So "no aircraft ever parks at the arcade" is not what the airport publishes. What supports the owner: five trip reports (2018 to 2024) all by bus, and no dated record of the stands in use since June 2024. Neither side is disproved. The text is honest about this in `Field-Guide.md` (0:00 row), `YouTube.txt` (two bullets and the question to viewers), `README.md`, `release/README.md` and question 1 of `Round2-changes.md`. On screen, cue 29 says "mainly by apron bus" and no cue says "never". The weak points are M4 (2015 to 2024) and M5.

## Should fix

- **S1. Cue 13 (66.0 to 70.2 s) names a timber station that is outside the frame for the whole cue** (frames 1584 to 1700 show grass and craters). It enters at 81.6 s, 210 m away, slides to the right edge and is removed at 87.3 s. Add a camera key near (300, 0, 12) aimed at (336, 60, 4) for frames 1600 to 1700, or move the station's line to about 82 s.
- **S2. The film's payoff happens at the frame edge.** The plug at the bend (model (-410, -925) to (-533, -948)) is at or beyond the left edge in frames 268 to 300, 3800 to 4060 and 5070 to 5280, so the cut of the "earth at the bend" and the head of the new channel are not seen. Cue 30 plays over the apron (bend enters at about 205 s, 950 m away). Move the bend keys' targets about 120 m west, and start cue 30 about 3 s later.
- **S3. Model: the last jet leaves the halls in 2015.4**, two years before the six-stand block exists. Hold one or two on 4 to 6 until 2017.67 (parking.md change 2). It is off camera (2:29 to 2:33), so only the notes and guide change.
- **S4. "Where aircraft park tonight" is not readable.** Frames 150 to 176: no aircraft shape on Apron 2; frame 200: two aircraft cut by the right edge. The airfield notes suggest `-110,-10,60,-320,-170,0,22`.
- **S5. A smooth rectangle on the grass field reads as a paved strip** (frames 480 to 600, 1400 to 1700) under "a grass field, with no paved runway".
- **S6. "The mapped edge turned out to be the roof edge"** (`README.md`; "Settled" in `release/README.md`): the finding is medium and the researcher asked for an aerial check that was not made. Say "is read as the roof edge (medium)".
- **S7. `YouTube.txt`:** "The official parking chart allows passengers to walk" (it is the AIP text, section 2.20); "as a local who flies from Cluj reports them" (ask the owner before citing them in public text); the count "runs from 2007" (2006 shows for 22 frames; same in `Field-Guide.md` and `release/README.md`).
- **S8. Jet fins are navy on a white fuselage** (`lib.py` line 92, `tests/r2_af/tile1.png`): it reads as a livery, against the brief. Use a neutral grey.
- **S9. Not said anywhere:** a four-stand apron was under construction in 2026 (parking F17) and is absent from "tonight"; cue 6's hangars rise one by one from 1918 to 1928 on the clock, and those years are estimates (the cue flags only the sites).
- **S10. Stale notes:** `NOTES_airfield.md` section 2 and 7 give frames of the old clock (4615, 4762, 4773; now 4562, 4690, 4700); `NOTES_terminals.md` requests 1 and 2 are already done in `mod_airfield.py`; poles are shown 0.25 year before their date, so the front poles stand from 3:10, not 3:15. Run `sweep_airfield.py` again on the re-timed clock.

## Disagreements nobody settled

| Point | Versions | Labelled? |
|---|---|---|
| Three poles in front of the arcade | parking: (215,-22) (139,-15) (62,-11); airfield: (201,-21) (124,-14) (48,-10); buildings_now: none on that apron, remove any mast | `release/README.md` and question 3 yes; guide and Round2-changes no (M5) |
| Arcade place | fascia on the mapped edge (medium, check not made) | guide "(medium)"; `README.md` "turned out" (S6) |
| Arcade scale and count | 13 m, 6.4 m, 23 (ranges 11.5 to 15, 5.7 to 7.2, 21 to 24) | yes, everywhere |
| Depth of the extension | "about 18 m" against a first-floor area implying more | yes (cue "about"; `release/README.md`) |
| Old terminal opening | 1968, 13 Sep 1969, 21 May 1970 | yes ("by 1970") |
| Site of the 1939 building and hangars | anywhere to 450 m east | yes, on screen |
| Hangars lost in 1944 | Allied summary of 18 Sep 1944 lists all, no damage | guide, YouTube, README yes; on screen only "ruins ... illustrative" |
| Front stands 2017 to 2024 | spotters' guide 2021 against the film | guide yes; elsewhere no (M4) |
| Plug at the bend | "about 100 m" (round 1), 50 to 100 m (airfield), 125 m drawn | M3 removes the number |

## Could not verify

- Whether any aircraft has used stands 4, 5, 6 or 23 since June 2024 (one search, nothing found).
- The state of the river works in December 2026 beyond the statement of 25 November 2026.
- The AIP charts as pictures (text only): the pole symbols, the crossings, the headings.
- Old terminal opening day, 1948, the 1,850 m runway, the 1935 routes: one local outlet each, not rechecked.
- The road "Centura Cluj Nord Est", shown from 2022.0 in `mod_airfield.py` (an estimate in the code, in no report).
- Preview frames 1816 to 2878 and 4400 to 5758, the sweeps, the sound.

## Per-cue table

S = SUPPORTED, W = WEAK, X = WRONG, N = NOT IN EVIDENCE. Clock = year at cue start and end (`clock.py`).

| # | Start s | Clock | V | Rests on; note |
|---|---|---|---|---|
| 1 | 0.4 | tonight | W | Hook as a question. River is about 160 m past the threshold; plays over the arcade, river seen from 9 s |
| 2 | 4.7 | tonight | S | AIP 2.12: 2,040 x 45 m (web check 1) |
| 3 | 8.9 | tonight | S | 25 Nov 2026: work under way (web check 5) |
| 4 | 14.6 | 1917.5 to 1921.2 | W | facts c02, date medium |
| 5 | 19.4 | 1921.5 to 1925.0 | S | history P7, 1944 summary: grass, no runway. Picture: S5 |
| 6 | 26.6 | 1927.5 to 1931.6 | S | 1928 medium; hangars P1 (seen). Build years unflagged (S9) |
| 7 | 32.3 | 1932.3 to 1936.2 | S | facts c03, high |
| 8 | 36.9 | 1936.5 to 1938.1 | W | Prague 1933 high, Moscow 1935 medium; shown 1.5 years after 1935, "By" covers it |
| 9 | 42.3 | 1938.7 to 1941.2 | S | history P3, P4 (seen); position labelled |
| 10 | 50.2 | 1943.9 to 1944.6 | W | medium; "From 1940" shown under 1943 to 1944 |
| 11 | 54.5 | 1944.7 to 1945.4 | S | airport timeline (high) for "the airport"; hangars: see table above |
| 12 | 59.4 | 1945.5 to 1946.2 | S | unsettled is itself high; labelled |
| 13 | 66.0 | 1947.1 to 1956.9 | W | 1948 medium; station P6 (seen), site labelled. Station not in frame (S1); clock runs 9 years |
| 14 | 72.4 | 1963.9 to 1965.5 | W | medium, one outlet; runway works in frame |
| 15 | 83.6 | 1968.5 to 1970.8 | S | tower 1964 to 1968 confirmed (web check 7); "by 1970" fits both opening days |
| 16 | 89.3 | 1973.9 to 2000.7 | W | 1971 medium, 1996 high |
| 17 | 103.6 | 2008.1 to 2008.6 | S | high; hall at the left third of the frame |
| 18 | 109.2 | 2009.1 to 2009.6 | S | high |
| 19 | 114.4 | 2010.3 to 2011.7 | W | parking F7, F8 (stand lists, no photo). "main" and "until 2014": M2. Jets in frame until 117.5 s |
| 20 | 118.6 | 2011.8 to 2012.2 | S | year high; picture dark (2880 to 2960) |
| 21 | 125.4 | 2012.4 to 2012.9 | W | medium; the stream moves cannot be read in 3000 to 3120 |
| 22 | 135.4 | 2013.4 to 2013.9 | S | high; lights come on 0.7 s before the cue ends |
| 23 | 141.0 | 2014.1 to 2014.8 | S | airfield report: about 160 m (medium), builder 164 m; crossing 1.2 to 1.5 km from the camera |
| 24 | 146.0 | 2014.9 to 2015.5 | W | route is a mapper's outline plus an official length |
| 25 | 150.6 | 2015.7 to 2019.3 | S | facts c08: 2015 medium, 2022 and land high |
| 26 | 164.0 | 2021.1 to 2022.1 | W | one press report (summer 2021); labelled; trench visible from frame 4000 |
| 27 | 175.5 | 2023.43 to 2023.65 | S | 20 Jun 2023 (web check 3); "about 18 m" is the designers' figure; subject enters at 177.5 s |
| 28 | 182.0 | 2023.75 to 2024.00 | S | labelled illustrative |
| 29 | 195.6 | 2024.44 to 2024.50 | S | 5 Jun 2024 (web check 3); "mainly": five trip reports plus AIP 2.20 (medium). Bus in frame, cut by the right edge |
| 30 | 201.3 | 2024.9 to 2025.9 | W | "No work" high; "last earth": M3; bend not in frame (S2) |
| 31 | 205.6 | 2026.0 to 2026.9 | S | 80%, attributed (web check 5); cue starts 0.9 year before November |
| 32 | 214.8 | 2027.5 to 2027.9 | W | forecast (web check 5: "end of next year"); labelled |
| 33 | 220.4 | 2028.0 to 2028.7 | W | "three years" medium; filling the loop is N as a sourced plan, covered by "Forecast" |
| 34 | 225.3 | 2028.7 to 2029.4 | W | medium, "Planned" |
| 35 | 229.8 | 2029.4 to 2030.1 | W | 3,400 m spoken, 3,420 m in the airport's papers; reached on screen 2.9 s after the cue |

## Builders against the research lists

| Report | Applied | Applied differently | Dropped | Added without a report |
|---|---|---|---|---|
| parking.md (13) | 1, 6, 7, 8, 10, 12, 13 | 2: block dates yes, but jets leave 4 to 6 by 2015.4 instead of staying to 2017.7. 5: one generic 37.5 m jet for every type. 9: no marshaller. 11: turboprops on 8, 9 from 2005.8, not 2014. 4: five lead-in lights, 9,900 square metres | 3: one visitor on 4 to 6 in 2017.8 to 2023.45, fenced stands during the works (director's decision; reason given is the owner's rule, see M4) | small jet on the 1965 apron from 1996.7 and on stand 2 (marked GUESS); one bus from 2008 (marked ESTIMATE) |
| airfield.md (15) | 1, 2, 3, 4, 5, 8, 9, 10 (two of three wind cones), 11, 12, 15 | 6: stop bar on F drawn about 50 m from the report's point. 7: the parking report's positions (15 m east of this report's), front poles only from 2024.18, 23 real lights instead of 9. 13: bridge 46 m, not 38 m | 14: aircraft taxiing along D in 2013 to 2014 (stated) | road "Centura Cluj Nord Est" from 2022.0; trench drawn 55% open in August 2025 (image) rising to 86% "tonight" (no report says what was dug in 2026; the guide labels it an estimate) |
| buildings_now.md (15) | 2, 3, 4, 6, 7, 9, 10, 12, 13, 14, 15 | 1: moved without the aerial check the report asked for. 5: east wall built unglazed. 8: three buses, not six. 11: fixtures on the fronts yes, but three poles added in front of the arcade | none | hidden fill light per column (disclosed); power plant re-dated 1968 to 2008 (ESTIMATE); interior and 62 figures (stand-in, disclosed) |
| buildings_history.md (10) | 2, 3, 4, 5, 6, 7, 10 | 1: all seven by 1927.9 (report: by 1932). 8: grass field drawn with a smooth strip (S5) | 9: large workshop hangar (optional, reason given); helicopters and bowser of the 2000s (no reason) | lean-to on the double hangar (seen in P2, fine) |

## Stills

Preview frames (`frames_r2/`, old bus):
- **0000 to 0048:** bus cut by the right edge; arcade in the upper right quarter, lower half empty apron.
- **0096:** a bright white ellipse on the apron, lower left, with no lamp above it. **0120:** pole standing against the east part of the arcade (the disputed one).
- **0150 to 0200:** Apron 2 unreadable; aircraft cut by the right edge at 0200.
- **0480 to 0600:** empty; smooth rectangle in the grass (S5). **0600:** one hangar cut by the right edge.
- **0840 to 1310:** lower half is flat untextured ground right up to the buildings. **1070:** spoil heaps still in front of the opened building.
- **1400 to 1700:** craters only on a smooth strip that reads as a runway; 1650 to 1700 empty during cue 13.
- **1800, 1814:** part of the new concrete runway is saturated blue, like water.
- **2880 to 3060:** very dark, no sky, works unreadable before 3060.
- **3760 to 4060:** approach lights are blown-out white slabs; the first crossbar reads as a white bridge on the river bank.
- **4240:** grey blob-shaped pavement patch, lower left. **4260:** almost empty frame.
- **4286 to 4398:** the building is small at the right; two thirds of the frame is apron and sky; buses cut by the right edge.

Sheets and studies:
- **cs4_b 4650:** a near pole crosses the whole frame; the final camera removes it (`tests/b/p_4650.png`).
- **cs4_a 2300:** old terminal cut off at the left, two thirds flat dark polygons. **2520:** lower third near black. **cs4_b 2900:** dark, sky cut.
- **r2b, tiles 6 and 9:** the conifer is a featureless black cone taller than the roof.
- **r2_af/tile1, tile 2:** small black triangle on the service road at the right edge. **tile2, tile 6:** the halls behind the 2011 jets are an unlit dark band.
- **mac_0002, mac24:** blank-panel bus with polygon wheels (since rebuilt).
- Good: 0240, 0268, 0740 to 0800, 1100 to 1200, 1320, 2760, 3340 to 3540, 4170, 4730, 4780, bus2.

## Web spot-checks (8)

1. **Confirmed:** RWY 07/25 2,040 x 45 m, no stopway; approach lights 25 ALSF-II 900 m, 07 ALSF-I 810 m; 23 stands (Apron 1: 1 to 9 and 23; Apron 2: 10 to 22); passengers on foot only on Apron 1 at stands 4, 5, 6, 23. https://www.aisro.ro/aip/2026-11-26/DOCS/AIP/AD/AD2/AD_2_7_LRCL/LR_AD_2_LRCL_en.pdf
2. **Confirmed:** taxiway Golf and Apron 4 (stands 10, 11) in operation 30 June 2014; stands 4 to 6 for 737 BBJ2 size, stand 2 for a 737-300, stand 3 for a Fokker 100; 11 stands. https://storage.googleapis.com/stateless-cjcluj-ro/2022/01/Prezentare-AIAIC-RO-ianuarie-2016.pdf
3. **Confirmed:** works 20 June 2023, inauguration 5 June 2024, about 7,200 square metres, apron extended by almost 9,000 square metres. https://www.airportcluj.ro/extindere-terminal-pasageri-plecari-pe-latura-de-nord/
4. **Not confirmed:** a search for the state of the river works in December 2026 found nothing newer than November.
5. **Confirmed:** 25 November 2026: 80%, finish by the end of next year, work under way from the Cluj side, tender early 2027, 3,400 m. https://trumedia.ro/actualitate/pista-aeroportului-international-avram-iancu-din-cluj-extinsa-cu-1-300-de-metri/
6. **Confirmed, and stronger than the guide says:** the spotters' guide (content of fall 2021) says one carrier always uses taxiway D because it parks on Apron 1. https://www.spotterguide.net/?p=57047
7. **Confirmed:** tower built 1964 to 1968; no opening year for the old terminal. https://www.airportcluj.ro/wp-content/uploads/2022/01/raport_activitate_an_2019.pdf
8. **Not confirmed:** a search for any report of walking to an aircraft or of an aircraft at the arcade in 2025 or 2026 found nothing usable.
