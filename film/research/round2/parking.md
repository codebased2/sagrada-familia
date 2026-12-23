# Round 2: where aircraft park at Cluj, and how passengers reach them

Researcher's report, 22 December 2026. Everything is paraphrased. Model frame: +x west, +y south (`lib.MP`).
Positions marked "AIP" were converted from the AIP's coordinates with `research/round2/_parking_conv.py`; they agree
with the mapped stand lines to within about 3 m.

**How this was done, and its limits.** I looked at three AIP charts myself in the cloud browser (Apron 1, Apron 2,
Aerodrome chart, all dated 9 July 2026). After that every browser call needed an approval nobody answered: Google Maps
satellite, the 2013 AIP supplement as a picture, and further screenshots were refused. So **no satellite image and no
photograph was viewed**; the rest is text read through page fetches (AIP text, airport documents, press, trip reports).
AIP text and tables were extracted by a fetch tool, not read by eye: check a number against the PDF before it goes on
screen. Nothing I read addressed me with instructions. caa.ro showed a "read the code in the image" check: left alone.

## 1. Findings

| # | Date | What | Evidence | Conf. | URL |
|---|---|---|---|---|---|
| F1 | chart 9 Jul 2026, AIP in force 26 Nov 2026 | 23 stands on two aprons. Apron 1 (in front of the terminals and west of them): stands 1 to 9 and 23. Apron 2 (east): stands 10 to 22. No other apron is named (no separate cargo, GA, de-icing or military apron). | Seen: both parking charts and the aerodrome chart | high | https://www.aisro.ro/aip/2026-11-26/DOCS/AIP/AD/AD2/AD_2_7_LRCL/LR_AD_2_LRCL_7-22_en.pdf ; .../LR_AD_2_LRCL_7-23_en.pdf ; .../LR_AD_2_LRCL_7-20_en.pdf |
| F2 | 9 Jul 2026 | Size limits. Stands 1, 2: wingspan under 25 m (ATR 42, Saab 2000). Stand 3: under 20 m (Citation-size). Stands 4, 5, 6 and 23: under 36 m, largest type A321. Stands 7 to 9: under 28 m (ATR 72). Stands 10 to 22: under 36 m, A321 or 737-800 with winglets. | Seen: stand tables on the two charts | high | same charts |
| F3 | 9 Jul 2026 | Facing. Stands 4, 5, 6, 23: lead-in lines run south from taxiway K, stop point at the south end, so the nose points at the terminal. Stands 1 to 3: stop point at the north end (nose north, away from the buildings). Stands 7 to 9: stop at the south end, in front of the old terminal. Apron 2: 14, 16, 18 nose west-south-west; 13, 15, 17 nose east-north-east (taxilane C between them); 19 to 22 enter from taxiway B and stop nose west-south-west; 10, 11 enter from taxiway G and stop nose east-north-east; 12 is a loop off taxiway E at the far east. | Seen: stop marks and lead-in lines on the charts | high | same charts |
| F4 | text page dated 22 Jan 2026 | Every stand is left by push-back except stand 12. Parking is guided by a marshaller at all stands. Follow-me car on request and in low visibility. Stand 12 is the isolated position for emergencies. In low visibility stands 1, 2, 3, 7, 8, 9 and 12 are not used. | AIP AD 2.20 and 2.22 (fetched text); the Apron 2 chart repeats "push-back and marshaller" in a note I read myself | high | https://www.aisro.ro/aip/2026-11-26/DOCS/AIP/AD/AD2/AD_2_7_LRCL/LR_AD_2_LRCL_en.pdf |
| F5 | text page dated 22 Jan 2026 | **Passengers and crew may walk on the apron only on Apron 1, between the terminals and stands 4, 5, 6 and 23.** The AIP wording begins "Pedestrian displacement of passengers and crew is allowed only on APRON 1". Nothing is said about buses; by exclusion every other stand needs a vehicle. | AIP AD 2.20 (fetched twice, same answer) | high (the rule), unknown (how often it is used) | same PDF |
| F6 | 9 Jul 2026 | The Apron 1 chart draws a service road between the heads of stands 4, 5, 6, 23 and the terminal, with four pedestrian crossings, one beside each stand head on its east side (the side of an aircraft's passenger doors when it faces south). A second road loops behind the tails, south of taxiway K. | Seen on the chart | high (drawn), medium (my reading of the crossings as passenger routes) | Apron 1 chart |
| F7 | 17 Oct 2013 | AIP supplement for the new runway: only "Apron 1" and "Apron 2" exist; stands 1 to 6 are self-manoeuvring (taxi in and out under own power), 7 to 9 with a marshaller; push-back is not mentioned; **passengers on foot are "strictly forbidden" on both aprons.** The 2013 "Apron 2" is a light pavement (PCN 20) reached by a 10 m wide taxiway B; where it lay is not stated. | AIP SUP 03/13 (fetched text) | high | https://www.aisro.ro/files/sup/LR_Sup_A_2013_03_en.pdf |
| F8 | Jan 2016 | Airport's own presentation: Apron 1 has 9 stands: 1, 7, 8 for Saab 2000; 2 for Boeing 737-300; 3 for Fokker 100; **4, 5, 6 for Boeing 737 BBJ size**; 9 for ATR 72. "Apron 4" has 2 stands, 10 and 11, for 737-800 with winglets, **commissioned 30 June 2014** with taxiway Golf. Total 11 stands. An "Apron 4 extension" is planned for 2015 to 2016. Departures terminal has 6 gates, arrivals 3. | County council copy of the presentation (fetched text) | high | https://storage.googleapis.com/stateless-cjcluj-ro/2022/01/Prezentare-AIAIC-RO-ianuarie-2016.pdf |
| F9 | 25 to 26 Sep 2016 | Tender, 30.5 million lei without VAT, 9 months: a new apron, stage I, with **6 stands for code C aircraft**, a platform for handling equipment and one access taxiway. The tender papers say stands for code D and E aircraft would follow with a 3,500 m runway. | Press reports of the tender | medium | https://www.profit.ro/stiri/licitatie-de-30-5-mil-lei-pentru-modernizarea-aeroportului-avram-iancu-din-cluj-napoca-15575219 ; https://www.romania-insider.com/cluj-airport-invests-eur-8-6-mln-modernization-work |
| F10 | 1 Sep 2017 | The pavement of the six-stand block (today's 13 to 18) is already on the Sentinel-2 image in the project: a bright strip E 7867 to 8067, N 1583 to 2000, wider at its south end. So stands 13 to 18 were built between January 2016 and September 2017; opening day not found. | Seen: `research/_raw/airport_2017.png` (10 m image, pavement only, no aircraft countable) | medium | project file |
| F11 | 2015 to 2022 (page revision undated) | Virtual-ATC briefing drawn from the AIP of those years: Apron 1 stands 1 to 6 self-manoeuvring, 7 to 9 marshaller; stand 12 self-manoeuvring; stands 13 to 18 leave by push-back; turboprops use 1 to 3 and 7 to 9; cargo between stands 10 and 12. | Fetched text | medium | https://rovacc-training-docs.readthedocs.io/en/latest/airports/napoc-tma/LRCL.html |
| F12 | Fall 2021 | Local spotters' guide: Lufthansa and Air Dolomiti flights are the only ones that regularly taxi along D, the reason given being that they park on Apron 1; the low-cost base carrier makes most movements. By implication everyone else goes to Apron 2. | Fetched text | medium | https://www.spotterguide.net/?p=57047 |
| F13 | Dec 2018, 15 Aug 2019, Nov 2023, 13 Dec 2023, 24 Jun 2024 | Five trip reports, all boarded or left by bus at a remote stand: an E195 (Dec 2018), A320-family (2019, 2023, 2024), a 737-700 (Nov 2023). 13 Dec 2023: aircraft "far" because of the works, about 5 minutes by bus, boarding by the rear door. 24 Jun 2024: about 5 minutes by bus again. None describes walking. | Fetched text; the photographs were not viewed | high (bus on those five flights) | https://simpleflying.com/air-dolomiti-economy-class-review-cluj-to-munich/ ; https://flight-report.com/fr/report/42324/wizz-air-hungary-w63371-cluj-napoca-clj-bale-eap/ ; https://knaviation.net/?p=39285 ; https://flight-report.com/en/report/65871/wizz-air-w43331-cluj-napoca-clj-beauvais-bva/ ; https://flight-report.com/en/report/68420/wizz-air-w43329-cluj-napoca-clj-nice-nce/ |
| F14 | 16 Sep 2025 | A travel-trade guide says buses are "often" used to reach the aircraft (not "always"), nine gates. | Fetched text | low to medium | https://www.travelextra.ie/?p=87018 |
| F15 | 29 Dec 2023 (works), 29 Feb 2024 (opening) | Four stands (today's 19 to 22): 222.6 m x 71 m, 32,251 square metres with shoulders, about 15,800 square metres of stands; said to take code C and D aircraft; new lighting and marking. | Airport pages and press | high | https://www.airportcluj.ro/en/platforma-de-stationare/ ; https://www.stiripesurse.ro/aeroportul-din-cluj-are-de-astazi-o-noua-platforma-pentru-stationarea-avioanelor_3246979.html |
| F16 | Jun 2023 to Jun 2024 | Terminal extension project also extended Apron 1 by about 9,000 square metres in rigid pavement. Stand 23 is on the July 2026 chart and not in the 2016 list of nine, and has its own strength figure equal to the 2024 stands (102), so it most likely dates from this project. | Airport presentation 20 Jun 2023; AIP 2.8 | high (9,000 square metres), medium (stand 23 is from 2024) | https://www.airportcluj.ro/wp-content/uploads/2023/06/Prezentare-Extindere-Terminal-Plecari-pt-conferinta-20.06.2023.pdf |
| F17 | Jun 2025 to Q1 2026 | A further four-stand apron: tendered 26 Jun 2025 (over 35.4 million lei, 10 months, design and build), contracted in 2025, building permit and start of works in Q1 2026, "taking shape" on 31 Mar 2026. Location never published ("next to existing infrastructure"). It is **not** in the AIP in force on 26 Nov 2026. | Airport Q1 2026 report; press | high (exists, under way), unknown (where) | https://www.airportcluj.ro/wp-content/uploads/2026/04/Raport-activitate-Trim-I-2026.pdf ; https://turdanews.net/aeroportul-din-cluj-va-avea-o-parcare-noua-pentru-avioane/ ; https://foaiatransilvana.ro/extindere-majora-la-aeroportul-cluj-napoca-constructii-realizeaza-lucrari-de-zeci-de-milioane-pentru-parcarea-avioanelor/ |
| F18 | AIP in force 26 Nov 2026 | Lit poles 18 to 21 m high in the obstacle table sit exactly where the charts draw floodlights. Model positions (AIP): Apron 1 front (18.4 m): (215, -22), (139, -15), (62, -11). West apron north edge (20.5 m): (392, -84), (332, -88). West apron south edge by stands 7 to 9 (18.5 to 20 m): (369, 41), (324, 41), (267, 36). Apron 2 west edge (21 m): (-169, -108), (-153, -185). Apron 2 south end (20.3 m): (-241, -73). East of stands 13/15/17 and 10/11 (20.5 to 21 m): (-338, -238), (-348, -158), (-343, -355). West of stands 19 to 22 (21 m): (-357, -219), (-372, -143), (-387, -63). The Apron 1 chart also draws seven floodlights on the terminal roofs and warns of poles close to stands 7 to 9. | AIP AD 2.10 (fetched text) matched against floodlight symbols I saw on the charts | medium (they are the floodlights), high (a pole of that height is there) | same AIP PDF and charts |
| F19 | AIP in force 26 Nov 2026 | Lights and markings: yellow taxi guidance lines; red apron safety lines boxing each stand head; yellow high-intensity guidance lights set along the lead-in lines of stands 4, 5, 6, 10, 11 and 13 to 23 (four or five per line on the charts); green centre-line lights on every taxiway, blue edge lights; yellow-and-black "to stand" number boards where each lead-in leaves the taxilane. Aprons and taxiways are concrete. | AIP 2.9, 2.15 and chart legends (seen) | high | same |
| F20 | AIP in force 26 Nov 2026 | Equipment listed: 5 fuel trucks (2 of 18,000 l, 2 of 21,000 l, 1 of 30,000 l), no hydrants mentioned; 5 diesel and 2 electric de-icing trucks; for cargo 10 electric and 2 diesel tractors, 41 dollies, 7 belt loaders, 1 high loader. Stairs, buses and tugs are not listed. | AIP AD 2.4 (fetched text) | medium | same PDF |
| F21 | 27 Sep 2023, 19 Dec 2024, Dec 2025 | Apron buses: one battery-electric BYD apron bus bought in 2023 (about 110 passengers, low floor, middle door with a ramp), presented 19 Dec 2024. A driverless electric minibus, about 8 m, 52 passengers, was tested on the apron in December 2025 with a driver aboard. How many diesel apron buses there are, and their colour, I could not find. An apron bus of this class is about 14 m x 3.0 m x 3.1 m. | Airport release and report; press; maker's leaflet for the size class | high (electric bus), low (size is the class, not this bus) | https://www.airportcluj.ro/wp-content/uploads/2023/09/Comunicat-Aeroportul-International-Avram-Iancu-Cluj-27.09.2023.pdf ; https://playtech.ro/2025/autobuzul-electric-fara-sofer-se-testeaza-la-cluj-cum-functioneaza-vehiculul-complet-autonom-in-romania/ |
| F22 | 22 and 23 Dec 2026 | Airport timetable: 27 to 30 arrivals a day. Types: A320 and A321 (about two thirds), 737-800, one or two ATR 72 visits, one E195. My count from the times: about **5 or 6 aircraft on the ground at 17:10** (3 or 4 A320-family of the base carrier, one 737-800 on a 30-minute turn, one A320 parked all day); **1 or 2 at 07:30** (the first wave leaves 05:45 to 07:10); **8 or 9 overnight**. Sunset is about 16:40. | Fetched timetable; the count is my arithmetic and assumes 6 or 7 base aircraft | high (timetable), medium (count) | https://www.airportcluj.ro/en/informatii-zboruri/program-zboruri-sosiri/ ; https://www.airportcluj.ro/en/informatii-zboruri/program-zboruri-plecari/ |
| F23 | May 2026; Oct 2012 | The main low-cost carrier bases seven aircraft at Cluj (May 2026); it announced its third Cluj aircraft in October 2012. | Carrier's news pages (search result title for 2012) | medium | https://ssr-weu2.wizzair.com/en-gb/information-and-services/about-us/news/2026/05/15/wizz-air-celebrates-the-18th-anniversary-of-its-base-in-cluj-napoca |
| F24 | 2025; Q1 2026 | 30,040 aircraft movements in 2025, about 82 a day; 6,285 in Q1 2026. General aviation, military and humanitarian flights together are under 3% (853 in 2025). | Airport reports | high | https://www.airportcluj.ro/wp-content/uploads/2026/04/Raport-activitate-AN_2025.pdf |
| F25 | 11 Dec 2018 | Two new international gates opened on the upper floor of the departures terminal. | Press | medium | https://actualdecluj.ro/aeroportul-din-cluj-deschide-porti-noi-de-imbarcare-pe-zborurile-externe-creste-capacitatea-de-procesare-cu-75/ |
| F26 | 2016 to 2026 | Future: code D and E stands tied to the 3,500 m runway (2016 tender papers, no location); a de-icing platform and cargo movement areas (2016 plan, not built); a maintenance hangar (site study 2025); floodlight piers on the south-east side of the extended boarding apron (airport projects page, undated); a new terminal (no design). | Airport and press | low to medium | https://airportcluj.ro/en/modernizarea-si-dezvoltarea-infrastructurii/ ; F8, F9 sources |

### What the evidence adds up to

- **Today (2024 to 2026).** The owner is right about what a passenger normally meets: airline flights go to Apron 2 by
  bus (F12, F13), and Apron 2's twelve push-back stands hold the whole December 2026 timetable with room to spare
  (F22). But "no aircraft ever parks at the arcade" is not what the airport publishes: stands 4, 5, 6 and 23 are
  marked, lit, rated for an A321, pointed nose-first at the arcade, and are the only stands passengers may walk to
  (F1 to F6). I found no dated photograph or report of them in use after June 2024, and none saying they are unused.
- **2008 to mid 2014.** Jets stood in front of the 2008 and 2009 terminals. Until 30 June 2014 the airport had only
  stands 1 to 9, and 4, 5, 6 were the only ones for 737/A320-size aircraft (F7, F8). The modeller's note is right; the
  west-apron jets in the film are wrong for those years.
- **Bus rule.** Walking on the apron was forbidden in writing by October 2013 (F7), when the jets stood 60 to 100 m
  from the doors. Today's AIP allows walking to the four front stands only (F5). When the rule changed is not found.
- **Apron 2 was built in three steps, not two:** stands 10 and 11 with taxiway G (30 June 2014); stands 13 to 18 with
  taxilane C (2017); stands 19 to 22 with taxiway B (29 February 2024).

## 2. Changes to the model

Stop points (aircraft nose wheel, AIP, model frame): 1 (396, -57), 2 (359, -60), 3 (322, -63), 4 (227, -45),
5 (178, -42), 6 (128, -39), 23 (78, -36), 7 (391, 33), 8 (338, 29), 9 (262, 20), 10 (-281, -390), 11 (-290, -345),
12 (-627, -299), 13 (-311, -229), 14 (-167, -203), 15 (-320, -180), 16 (-177, -153), 17 (-329, -131),
18 (-186, -104), 19 (-388, -222), 20 (-397, -173), 21 (-407, -124), 22 (-416, -74).

1. **2008.4 to 2014.5: put the jets on stands 4, 5 and 6, not on 1 to 3** (F7, F8). At once: 1 or 2 at dusk, 3 at
   most (three base aircraft from 2013, F23; the number before that was not found). There is no arcade yet, so the owner's rule is not touched;
   the aircraft stand about 65 to 70 m north of the 2009 glass front. Heading: NOT nose-in (they left under their own
   power). Park them broadside, fuselage parallel to the facade, centred on the stand points above, and label the
   heading illustrative. Remove 737/A320-size aircraft from stands 1 and 3 in every year (span limits F2).
2. **Split Apron 2 west into two dates** (F8, F9, F10). `Y_APRON2_W` 2013.79 to 2014.5 should build only taxiway G
   and the north pad with stands 10 and 11 (opened 30 June 2014). Add a new step, about 2016.9 to 2017.7, for the
   six-stand block 13 to 18 with taxilane C and its masts. Jets: 2014.5 to 2017.7 on 4, 5, 6 plus 10 and 11
   (2 to 4 at once); from 2017.8 mostly on 13 to 18 (3 to 5 at once), 10 and 11 as overflow.
3. **2017.8 to 2023.45: leave one aircraft at most on stands 4 to 6** (the one airline of F12), everything else on
   Apron 2 with buses. **2023.47 to 2024.43 (extension works): stands 4, 5, 6 empty and fenced**, all aircraft on
   Apron 2, buses on the long run east (one report, F13: medium).
4. **2024.43 to tonight: keep 4, 5, 6 and 23 empty of aircraft, as the owner asks, but draw them as live stands**:
   yellow lead-in lines with four yellow lights each, red safety outline, number boards at taxiway K, the service
   road with four zebra crossings at about x 221, 172, 122, 72 (6 m east of each stand line). Add stand 23 and about
   9,000 square metres of new concrete in front of the arcade at 2024.43 (F16).
5. **Tonight (December 2026, evening blue hour): 5 or 6 aircraft on Apron 2** (F22): four A320/A321-size and one
   737-size mid-turn, one A320-size parked dark. Suggested stands (choice is mine): 19, 20, 21 and 13, 15 active, 16
   dark. No turboprop at that hour. A morning scene would show 1 or 2 only; a night scene 8 or 9.
6. **Headings on Apron 2** (F3): 14, 16, 18 nose toward +x (west); 13, 15, 17 nose toward -x; 19 to 22 nose toward
   +x; 10, 11 nose toward -x. So 13/15/17 and 19 to 22 face each other across the gap at x -340 to -390: that gap,
   with its mast row, is where buses and stairs belong for both rows. Stands 1 to 3: nose at the NORTH end (the
   module's stand table takes the south end as the stop). Stands 7 to 9: nose south.
7. **Floodlight masts: replace the nine guessed 25 m masts with the 17 surveyed poles of F18**, heights 18.4 to
   21 m. Dates: west-apron poles with the 2005 apron; the three front poles at 2024.43 (their survey numbers are new;
   before that use the roof floodlights of the chart); (-169, -108), (-153, -185), (-241, -73), (-338, -238),
   (-348, -158) with the 2017 block; (-343, -355) with stands 10 and 11 in 2014; the three at x -357 to -387 in 2024.
   The poles and heights are surveyed; which year each went up is my assignment from the survey numbering.
8. **Bus route: take buses off taxilane C.** Doors, east along the service road in front of the stands, then the
   mapped service roads to the stand heads: west edge of Apron 2 for 14/16/18, the gap for 13/15/17 and 19 to 22.
   Bus body about 14 m x 3.0 m x 3.1 m; one may be electric. More than one bus per departure (the 2019 report
   speaks of riding the last bus).
9. **At each occupied stand** (F4, F20): a push-back tug on the nose for departures, a marshaller figure for
   arrivals, front and rear stairs on A320-size aircraft, a fuel truck (no hydrant pits), a belt loader and carts.
   In December add a de-icing truck beside one aircraft.
10. **Stand 12** (-627, -299), on the east pad: always empty; it is the emergency position. The east pad is not a
    parking apron.
11. **Turboprops** (2014 onward, when shown): ATR 72-size on stand 7, 8 or 9 in front of the old terminal, nose
    south. Do not put them on 4 to 6. None is on the ground at the December 2026 evening hour (F22).
12. **Do not add the 2026 four-stand apron** (F17): position unknown and not in the November 2026 AIP.
13. Taxiway names for any label: the link from H to K is **J** in the AIP (the map calls it I).

## 3. Wrong in the current film

- `mod_airfield`: jets on stands 1, 2, 3 from 2005.8 to 2014.25. Stands 1 and 3 are too small for them at any date
  on record, and from 2008 the jet stands were 4, 5, 6 (F2, F8). Review item S10 is settled against the film.
- `mod_airfield`: Apron 2 west column (stands 10 to 18) all appearing in 2013.79 to 2014.25. Only 10 and 11 date
  from 2014; 13 to 18 are from 2017 (F8 to F10). facts.md's "Apron 4 = unknown" is answered: Apron 4 was the pad of
  stands 10 and 11.
- `mod_airfield`: nine masts 25 m high at guessed places; the survey has 17 poles of 18 to 21 m (F18).
- `mod_airfield`: bus route along taxilane C (an aircraft taxilane).
- BRIEF.md, README.md, facts.md c01: "passengers never walk to aircraft" and "no source describes walking". The AIP
  in force permits walking to stands 4, 5, 6, 23 (F5). Keep the stands empty if the owner wishes, but do not say
  "never" or "always by bus" in any caption or description. Cue 28 "Boarding is still by apron bus" is safe as
  "Most boarding is still by apron bus."
- facts.md c06: "buses from 2008 at the latest" has no source. The earliest evidence is October 2013 (F7).
- facts.md c01: "Apron 1 has stands 1 to 9 and 23; Apron 2 has 10 to 18, 12 and 19 to 22": right, now confirmed by
  the AIP; the airport's "18 positions" page is out of date (23).
- facts.md c09 says stands 19 to 22 are "nose-in on lines running west-south-west to east-north-east": right, and
  the nose is at the west end.

## 4. Could not find / still a guess

- **Whether any aircraft has used stands 4, 5, 6 or 23 since June 2024, and how often.** Needs dated satellite
  images or spotter photographs; the browser was refused before I could open any. The owner's observation and the
  AIP's permission both stand; neither is disproved.
- Heading of aircraft on stands 4 to 6 in 2008 to about 2018 (self-manoeuvring is documented; broadside is my guess).
- When stands 4 to 6 changed from self-manoeuvring to nose-in with push-back, and when walking to them was allowed
  (between October 2013 and January 2026; I suspect June 2024 with the new pavement, unproven).
- Opening date of stands 13 to 18 (between January 2016 and 1 September 2017 for the pavement).
- Whether buses were used from the first day of the 2008 terminal; how passengers reached aircraft at the 1969
  terminal (1970s to 2000s). No source read. Walking is likely but is a guess.
- Where aircraft stood from 1965 to 2005 beyond "on the 101 m x 80 m apron", and stand numbering before 2008.
- The 2005 apron (20,000 square metres): which pavement it is. The 2016 stand list (737-300 on stand 2, Fokker 100
  on stand 3) suggests small jets used the west apron in 2005 to 2008; not confirmed.
- Where the 2013 "Apron 2" (PCN 20) was, and where today's cargo, general aviation and helicopter parking is.
- Number, make and colour of the diesel apron buses, stairs, tugs; exact size of the electric bus.
- Location and December 2026 state of the new four-stand apron; any plan showing wide-body stands.
- Which Apron 2 stands are preferred, and whether de-icing is done on stand.
- Roof floodlights on the terminals (seven symbols on the chart): the chart still draws the pre-2024 terminal outline,
  so their present positions are unknown.
