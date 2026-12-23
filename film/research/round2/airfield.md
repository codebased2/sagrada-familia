# Round 2 research: airfield (runway, taxiways, lighting, river works)

Compiled 22 December 2026. Everything is paraphrased. Frames used below:
**s** = metres from the west pavement end of runway 07/25 along the centreline (THR 07 is s 240, THR 25 is s 2040);
**n** = metres north (+) or south (−) of the centreline; **model** = film frame (x west, y south) through `lib.MP`.
AIP coordinates (WGS-84, 0.01 to 0.1 arc-second) were converted by me; treat model positions as ±10 m.

**How I looked.** Primary source read in full: AIP Romania LRCL AD 2, issue effective 26 Nov 2026 (text pages
dated 22 Jan, 9 Jul, 3 Sep and 29 Oct 2026). I opened the AIP aerodrome chart AD 2.7-20 and its marking and
lighting sheet AD 2.7-20a in the cloud browser and studied them enlarged. The next browser page then asked for a
permission nobody answered, so I stopped using the browser: **no new satellite dates, cockpit or news photographs
were looked at.** I did look at the project's own crops (`research/_raw`: Landsat 2009, Sentinel-2 of 1 Sep 2017
and 28 Aug 2025). About 62 lookups. No page addressed instructions to me.

## 1. Findings

| Date | What | Evidence | Conf. | URL |
|---|---|---|---|---|
| AIP 22 Jan 2026 | Runway 07/25: 2,040 x 45 m concrete, true bearing 071.83 / 251.84. THR 07 displaced 240 m. THR 07 elevation 1,037 ft, THR 25 1,023 ft (east end 4.3 m lower). Ends from AIP coordinates: west model (1445, −326), east model (−562, −697); length 2,040.9 m. The mapped way in the model is 2,027 m. | AD 2.12 text | high | https://www.aisro.ro/aip/2026-11-26/DOCS/AIP/AD/AD2/AD_2_7_LRCL/LR_AD_2_LRCL_en.pdf |
| AIP 22 Jan 2026 | Declared distances. 07: TORA 2,040, TODA 2,100, ASDA 2,040, LDA 1,800. 25: 2,040 / 2,100 / 2,040 / 2,040. **Stopway: none at either end.** Clearway 60 x 180 m at each end. Strip 2,160 x 210 m as printed (text and chart). RESA 90 x 150 m in the RWY 07 row, 100 x 150 m in the RWY 25 row. | AD 2.12, 2.13; chart label | high | same |
| AIP chart 9 Jul 2026 | Pavement continues about 125 to 140 m east of THR 25 and carries **yellow chevrons**: a pre-threshold area, not a declared stopway. On the Sept 2017 image I measure the pale pavement ending about 130 m past the threshold and the river bank 15 to 40 m beyond that. | AD 2.7-20a seen; `_raw/east_2017.png` seen | high / medium | https://www.aisro.ro/aip/2026-11-26/DOCS/AIP/AD/AD2/AD_2_7_LRCL/LR_AD_2_LRCL_7-20_en.pdf |
| computed | If the RWY 07 row's RESA is the one beyond the east end, strip end (60 m) plus RESA (90 m) ends 150 m past THR 25; the river crosses the centreline at about 160 m (my reading, s about 2,200; round 1 said 175 to 180). The safety area stops at the river. | AIP figures + image | medium | same + round 1 crops |
| AIP chart 9 Jul 2026 | Markings (white): threshold stripes, "07" and "25", centreline, touchdown-zone pairs, aiming-point blocks, side stripes, a transverse bar and centreline arrows for the displaced THR 07. Yellow: turn-pad guide loops at the west end and at THR 25, chevrons east of THR 25, taxiway lines. A red "07-25" sign and pattern-A holding marking on G. | AD 2.9 text; chart seen | high | same |
| AIP 22 Jan 2026 | **Approach lights: RWY 25 ALSF-II, 900 m, high intensity. RWY 07 ALSF-I, 810 m, high intensity.** On the chart the RWY 25 system runs straight out over the paved end, across the river loop and about 700 m into the fields; two long crossbars are drawn near the river. The RWY 07 system starts at the displaced threshold, so its inner 240 m is on the pavement and 570 m lies west of it, passing the localiser. Scaled on the chart: about 890 m and about 860 m. | AD 2.14 text; chart seen and measured against its scale bar | high (type, length); medium (how it crosses the river: structure not seen) | same |
| AIP 22 Jan 2026 | Threshold lights green with wing bars, both ends. Runway end lights red. On the chart the red end bar for runway 07 shares the line of THR 25 (not the end of the paved area). PAPI 3 degrees at both ends (MEHT 53 ft on 07, 55 ft on 25), drawn on the **left** of each approach: north side for 07, south side for 25 just east of taxiway G. Distance from threshold not published. | AD 2.14; chart seen | high (exists, side as drawn); low (distance) | same |
| AIP 22 Jan 2026 | Edge lights every 60 m: for a landing on 07, 1,200 m white then 600 m yellow; on 25, 1,440 m white then 600 m yellow. Centreline lights every 15 m (LED): on 07, 900 m white, 600 m alternating red and white, 300 m red; on 25, 1,140 / 600 / 300 m. The chart shows the edge and centreline lights of the 240 m before THR 07 as red towards an aircraft approaching 07. | AD 2.14; chart seen | high | same |
| AIP Jan and Jul 2026 | **Touchdown-zone lights on RWY 25 only: 900 m, white, LED.** The chart sheet's change note says they were added; the Oct 2013 supplement had none. | AD 2.14; chart note | high | same; https://www.aisro.ro/files/sup/LR_Sup_A_2013_03_en.pdf |
| AIP 9 Jul 2026 | Taxiways A, B, C, D, E, F, G, H, J, K (no I, no L). Widths: A, C, D, K 18 m; B, E, H, J 23 m; F, G 25 m. Green centreline lights on all ten. Blue edge lights only on A, D, E, F, G, H, J (not B, C, K). Lead-off lights on F and G are coded green/yellow. Red stop bars with yellow runway guard lights on G and at the F/H junction; stop bars stay lit except when the tower clears an aircraft on. Intermediate holding positions at taxiway crossings, unnamed. | AD 2.8, 2.9, 2.15, 2.20; chart seen | high | same |
| AIP 9 Jul 2026 | Layout as drawn: F curves from the west end of the runway to the west end of H; H runs parallel to the runway, 150 to 185 m south, to G; G is the only mid-field link (meets the runway at about s 1,640); D is the surviving middle of the old runway, E its rebuilt east part; J links H to K; K is the lane in front of the terminals; A links the west apron to D; C and B are the Apron 2 lanes. All departures from 25 enter at G and backtrack; landings on 25 roll to the west end and leave by F. | chart seen; AD 2.20 routes | high | same |
| AIP 2026 | No de-icing pad: de-icing units (5 diesel, 2 electric) are listed but no place; a controllers' training page says de-icing is done on the stand. No rotating beacon. Illuminated wind indicators near the RWY 25 touchdown zone, near THR 07 and at the west edge of A. | AD 2.4, 2.9, 2.15 | medium | same; https://rovacc-training-docs.readthedocs.io/en/latest/airports/napoc-tma/LRCL.html |
| AIP 3 Sep 2026; 27 Oct 2026 | ILS RWY 25 is now **category III**; announced in service 27 Oct 2026 (minimum visibility from 300 m to 75 m; 8.4 million lei). Localiser on the centreline 249 m west of the west pavement end, model (1690, −281). Glide path mast 121 m south of the centreline, 316 m in from THR 25, model (−274, −521), 25 ft, red obstacle light. No ILS on 07. | AD 2.19; press | high | AIP; https://actualdecluj.ro/aeroportul-cluj-a-pus-in-functiune-sistemul-cat-iii-care-permite-aterizarea-avioanelor-pe-ceata-densa-investitie-de-84-milioane-de-lei/ |
| AIP 22 Jan 2026 | **17 lit poles, 18.4 to 21.1 m high, on the aprons** (obstacle list, red top lights): these are the floodlight masts. Lit buildings: 24.4 m (old terminal tower), 15.2 m, 18.4 m. A lit 44.5 m stack 2.9 km west. Positions in section 2. | AD 2.10 Area 3 | high (exist), medium (that every one is a floodlight mast) | same |
| AIP 9 Jul 2026 | Passengers may walk on Apron 1 only, between the terminals and stands 4, 5, 6 and 23, to board and leave aircraft ("Pedestrian displacement of passengers and crew is allowed only on APRON 1"). For the stands researcher: this is the published rule, and it names the four stands in front of the terminals. | AD 2.20 item 7 | high | same |
| 2025 | New airport fire station: works accepted in 2025. Mapped (start date 2025) 176 to 194 m **north** of the runway at s 1,470 to 1,535, about 64 x 18 m, model centre (1, −779). On the 28 Aug 2025 crop I see a new bright roof there with a paved link to the runway; nothing there on 1 Sep 2017. | airport report; OSM extract; images seen | medium | https://www.airportcluj.ro/wp-content/uploads/2026/04/Raport-activitate-AN_2025.pdf |
| 2025 to 2026 | Perimeter fence rehabilitation finished 2025. West car park extended by 127 spaces (2026). Fuel: 796 cubic metres of storage; one mapped fuel tank at model (488, 15). Fire-water and drinking-water tanks east of the departures hall at model (−45, 13) and (−35, 107). | airport reports; AIP AD 2.4; OSM extract | medium | https://www.airportcluj.ro/wp-content/uploads/2026/07/Raport-activitate-Trim-II-2026.pdf |
| Airport data reported 2011 | Old runway 08/26 before closure: 2,100 x 30 m, **threshold 08 displaced 165 m, threshold 26 displaced 85 m**. So the 2005-06 lengthening was 165 m at the west and 85 m at the east and the landing thresholds stayed at the 1965 ends. On the 2009 Landsat crop both ends show as brighter new concrete, the west block the longer. | manufacturer's airport noise page; `_raw/airport_2009.png` seen | medium | https://www.boeing.com/resources/boeingdotcom/commercial/noise/cluj.html |
| 14 May 2010 | County council approved a study to reconfigure the category II approach lighting of the old runway to new declared distances, and a 3,500 m runway study (about 504 million lei). | press release | medium | https://www.bursa.ro/avizare-lucrari-la-aeroportul-international-cluj-napoca-4154482 |
| 17 Oct 2013 | New runway at opening: approach lights "CAT I" 840 m (07) and 900 m (25), no touchdown-zone lights, same edge and centreline coding as today, ILS 25 category II. **Taxiways listed: A, B (10 m), D, F only.** F was the one link between the new runway and D (the old runway); D's east end was closed. | AIP SUP 03/13 | high | https://www.aisro.ro/files/sup/LR_Sup_A_2013_03_en.pdf |
| Oct 2013 to Sep 2014 | "Apron 4" built end Oct 2013 to Mar 2014; runway contract accepted 9 Sep 2014. Works contract 2011: 32.4 million euro, over 42 million after 24 addenda. | press | medium | https://adevarul.ro/locale/cluj-napoca/pista-blestemata-aeroportului-cluj---sesizarile-facute-dna-guvern-avertizeaza-In-cazul-unui-accident-dezastrul-unul-proportii-1_569faad437115986c6b82e86/index.html |
| 31 Jan 2013 | The 3,500 m design put the runway end under 200 m from the Vâlcele-Apahida ring road (opened Oct 2011, begun 2006), with the approach-light zone reaching the road. Ideas then: shift the runway 200 m towards the city, lower or re-route the road. Growth is at the Apahida (east) end in every source. | two press reports | medium | https://www.digi24.ro/stiri/economie/cluj-pista-aeroportului-prelungita-pana-pe-centura-dintr-o-eroare-de-proiectare-38290 ; https://www.economica.net/?p=44484 |
| 20 Oct 2014 | River bed beside the airport reported fully moved; 53% of the EU-funded part done. River funds were released March 2013. | press | medium | https://actualdecluj.ro/cat-s-a-lucrat-pentru-devierea-somesului-si-la-ce-ne-ajuta/ |
| Summer 2021; 8 Jul 2022 | The new bed east of the runway was excavated in summer 2021, dykes on both banks after; in July 2022 the diggers cut a 600 mm water main in Apahida. | press | medium | https://www.transilvaniabusiness.ro/2022/07/09/dorel-de-la-devierea-somesului-a-lasat-aeroportul-cluj-fara-apa/ |
| 2023 (official strategy) | Flood-risk strategy lists the works still to do on this project: **channel improvement, L = 3.4525 km**, and 3.4 km of dyke; status in progress, held up by money. | water authority planning document | medium | https://inundatii.ro/wp-content/uploads/2023/05/RO-C2-PoM-APSFR-STR-Vol2-09-X012-Somesul_Mic_Gadalin-RO-FI.pdf |
| map extract (2025-26) | The corridor round 1 used is a mapper's polygon tagged as a construction site, not a drawing: 45 to 50 m wide, **dead straight and parallel to the runway, 222 to 278 m north of the extended centreline, from s 1,935 to s 4,100**, then swinging north-east to rejoin the river at s about 5,150, 550 to 600 m north of the centreline (about 1.4 km beyond the ring road). Centre line 3.29 km, close to the official 3.45 km. It crosses the ring road at model (−2215, −1260), where the map has a *proposed* 2-lane bridge about 38 m long tagged with the metropolitan ring road tender of 28 Apr 2026. | `site/airport_osm.json` read | medium (line), low (bridge) | https://www.openstreetmap.org/way/1192504281 |
| 28 Aug 2025 (seen) | New channel: wide, pale-banked section from model (−536, −960) to (−1582, −1164), about 1.06 km; narrower cut on to the ring road at (−2201, −1265), about 0.63 km. West end about 50 to 100 m short of the river bend. The ring road embankment is intact: no bridge. East of the ring road is off the crop. Nothing of this on 1 Sep 2017. | `_raw/east_2025.png`, `east_2017.png` seen | low to medium | (project files) |
| 25 Nov 2026 | County council president: river works about 80% done, finish end of 2027; runway tender early 2027, about 50 million euro, 2,100 to 3,400 m; runway works can start from the Apahida side while the river is finished from the Cluj side. | press quoting regional radio | medium | https://trumedia.ro/actualitate/pista-aeroportului-international-avram-iancu-din-cluj-extinsa-cu-1-300-de-metri/ |
| 19 Aug 2025 (strategy) | PLANNED: runway extension about 90,000 square metres of pavement plus 217,600 of strip works, 38 million euro, 36 months, target December 2030, conditional on the river. Strip levelling about 318,000 square metres, 17.3 million euro, December 2029. Also planned: 4-stand apron 24,900 sq m (Dec 2026), second apron 31,400 (Dec 2028), new terminal with 10 air bridges and a 33,000 sq m apron (Mar 2031), cargo terminal, hangar, long-term car park 30,300 sq m (Sep 2027), 4.99 MW solar park on 8.2 ha (Mar 2027). No positions published. | press report of the strategy | medium | https://www.monitorulcj.ro/administratie/131373-strategia-de-dezvoltare-a-aeroportului-international-cluj-10-milioane-de-pasageri-pana-in-2045-alin-tise-realizam-impreuna-imvestitii-in-beneficiul-comunitatii |
| 2019 to 2026 | Length figures. **3,420 m**: the airport's own written documents (projects page, modified 9 Dec 2025; board selection plan, Aug 2026). **3,400 m**: county president 2025-26, airport noise plan. "About 3,450": deputy director on the 2019 feasibility study. **3,500 m**: the 2010 project and the title of stage I. 90,000 sq m divided by a 60 m paved width (45 m plus two 7.5 m shoulders) gives about 1,400 m, consistent with 1,360 to 1,380 m added plus a turn pad. No document says what each figure counts. | documents and press | medium | https://airportcluj.ro/en/modernizarea-si-dezvoltarea-infrastructurii/ ; https://www.airportcluj.ro/wp-content/uploads/2026/08/Proiect-Componenta-integrala-Aeroport-Cluj-finala-aprobata-CSN.pdf ; https://www.monitorulcj.ro/economie/75068-primii-pasi-pentru-extinderea-pistei-de-la-aeroport-in-cati-ani-se-va-zbura-de-la-cluj-la-new-york |
| map extract (tags dated 28 Apr 2026) | PLANNED, not built: the metropolitan ring road (lot 6) is mapped as a proposed road running east-west north of the river: about 500 m north of the channel opposite the runway's east end, closing to about 150 m at s 3,000, and meeting the existing ring road by the channel crossing. A future band of road lights north of the river; forecast chapters only. | `site/airport_osm.json` read | low | https://www.openstreetmap.org/way/1151078797 |
| measured | Ring road crosses the extended centreline at s about 3,770 (model (−2264, −1012)): 270 m beyond a 3,500 m end, 350 m beyond 3,420 m, 370 m beyond 3,400 m (±30 m). A 900 m approach system for a new east threshold would cross the road and, about 300 m further, the river again. | AIP axis + Aug 2025 crop | low to medium | (project files) |

## 2. Changes to the model (most valuable first)

1. **Give runway 25 its real approach lights (from 2013.80).** Replace the single lamp with a 900 m line from THR 25:
   30 stations at 30 m, s 2,070 to 2,940, ending at model (−1446, −860). Each station a short white bar (5 lamps
   across about 4 m). Crossbars about 30 m wide at 150 m and 300 m (s 2,190 and 2,340; model (−708, −724) and
   (−856, −751)). From about 2025.1 (ESTIMATE; certain by Jan 2026) add red side rows each side of the centreline
   for the inner 270 m (s 2,070 to 2,310): that is what makes it ALSF-II. Stations at s 2,070 to about 2,170 are
   set in the paved end; from s about 2,185 to 2,225 the line is over the river, so put those lamps on masts
   (form is an ESTIMATE); the rest stand in the fields. Brightest thing in the hook shot: the lights already
   stand beyond the river. FORECAST: remove this line when the extension's concrete reaches it.
2. **Runway 07 approach lights (from 2013.80):** 810 m from the displaced threshold: 27 stations at 30 m from
   s 210 down to s −570, outer end model (2005, −222). The 7 stations at s 0 to 210 are inset in the pavement;
   one crossbar at s −60 (300 m before the threshold, model (1504, −315)); the line passes the localiser array
   at s −249. The module now stops at 420 m west of the pavement.
3. **Runway light colours and spacing.** Centreline lights every 15 m (now 30 m), s 0 to 2,040, 136 lamps.
   The lamps are two-way. Face seen from the east (hook shot, any camera looking west): centreline white
   s 2,040 to 900, alternating red/white s 900 to 300, red s 300 to 0; edges (60 m, unchanged) white s 2,040
   to 600, amber s 600 to 0. Face seen from the west: centreline red s 0 to 240, white s 240 to 1,140,
   alternating s 1,140 to 1,740, red s 1,740 to 2,040; edges red s 0 to 240, white s 240 to 1,440, amber
   s 1,440 to 2,040. Build each lamp as two half-glows (east face, west face). If only one colour per lamp is
   possible, use the east-facing set. Add green wing bars (5 lamps reaching about 10 m outside each edge) at
   s 240 and s 2,040.
4. **East end is not a stopway.** Move the red runway-end bar from the end of the paved area to s 2,040 (same
   line as the green THR 25 bar, red facing west). Keep the 125 to 140 m of pavement beyond and its yellow
   chevrons (apex towards the threshold). Rename it in notes and captions: "paved end" or "pre-threshold area".
   Lengthen the runway object to 2,040 m (east end about 13 m further; AIP-derived east end model (−562, −697)).
5. **Touchdown-zone lights, runway 25 only, from about 2025.1 (ESTIMATE; in the AIP by 22 Jan 2026):** white
   bars of 3 lamps each side of the centreline, inner lamp about 9 m out, for 900 m, s 2,040 to 1,140. Use 60 m
   between pairs (15 pairs); the spacing is an ESTIMATE (30 m is also allowed).
6. **Taxiway lights.** Add green centreline lamps on every taxiway and apron lane (about 30 m apart, 15 m on
   curves). Keep blue edge lamps only on A, D, E, F, G, H, J; remove them from B, C, K. On F and G alternate
   green and amber from the runway centreline out to the stop bar. Add red stop bars across G about 95 m south
   of the centreline (model about (−181, −530); half-way between runway and H on the chart) and across the
   F/H junction (model about (1323, −192)), each with a pair of amber guard lights either side and a red
   "07-25" sign on G. Taxiway D on the old runway is 18 m wide: move its blue edge lamps in to ±10.5 m (now
   ±16.5 m); E ±13 m. Rename OSM "I" to **J** anywhere it is labelled.
7. **Floodlight masts: replace the 9 guessed positions with the 17 published poles** (model x, y; heights
   18 to 21 m; red light on top). Terminal front: (48, −10), (124, −14), (201, −21) (18.4 m, about 77 m apart,
   10 to 20 m out from the arcade line). Old terminal front: (253, 37), (310, 42), (355, 42). West apron:
   (318, −87), (379, −82). Apron 2 west edge: (−184, −106), (−168, −183), (−256, −72). Apron 2 spine between
   the two stand columns: (−358, −354), (−353, −236), (−364, −157) from 2014.25 and (−372, −218), (−387, −141),
   (−402, −61) from 2024.16 (their list numbers are the newest batch). No mast on the far east edge. Dates of
   the Apron 1 masts are unknown: keep 2008.4, except the three at the terminal front, which carry newest-batch
   numbers and stand in front of the 2024 arcade: before 2024.4 draw them 18 m further south (ESTIMATE).
   Keep at most the present 9 real spot lights (nearest the camera's aprons); the other masts can be glows.
8. **PAPI sides.** Four units each: runway 07 on the north side at s about 540 (model about (923, −474));
   runway 25 on the south side at s about 1,740 (model about (−275, −592)), units from 15 m outside the edge at
   9 m spacing. Distance from threshold is my ESTIMATE from the eye heights. Check the sign of the offset in
   the module: both must be on the pilot's left.
9. **Add the 2025 fire station north of the runway:** a single-storey lit building about 64 x 18 m centred
   model (1, −779), long side parallel to the runway, with a paved link south to the runway edge. Show from
   2025.5 (ESTIMATE within 2025).
10. **Navigation aids as small lit objects:** localiser array (a low row of orange antennas about 30 m wide
    with red lights; its form is the usual one, not seen) at model (1690, −281); glide path mast 7.6 m with a
    red light at about (−265, −530), a lit wind cone beside it; lit wind cones also at the west edge of A near
    (313, −142) and south of the west end near F.
11. **Old runway 2006 to 2013:** concrete 30 m wide. Put the "08" and "26" numbers and threshold stripes back
    at the 1965 ends (165 m in from the west end, 85 m in from the east end) and paint centreline arrows on the
    two added blocks. Field guide: say 1,850 m with 30 m of concrete, not "by 45 m".
12. **East channel timing.** Start the eastern trench at 2021.4 (not 2019.9): wide section open by 2021.9,
    dykes and lining 2022 to 2023, narrow cut to the ring road by 2024.9 (ESTIMATE between sourced points:
    summer 2021 excavation, July 2022 incident in Apahida, June 2023 site photographs, Aug 2025 image).
    Keep the route: it is straight, 250 m north of the extended centreline, to s 4,100, then north-east.
13. **Ring road and bridge.** Ring road opens 2011.8 (earthworks visible from 2006 to 2011), not 2010.5.
    Remove the 230 m ramped deck dated 2026.3: nothing shows a bridge under construction in 2026. If a bridge
    is shown at (−2215, −1260), make it about 38 m long, 2 lanes, and only in the FORECAST part (2027 on).
    The ring road embankment is a second uncut barrier besides the plug at the bend.
14. **Opening state, October 2013:** only F joins the new runway to the old one; G, C and Apron 2 follow in
    2014.25 (already so in the module: keep). From 2013.82 to 2014.25 aircraft should taxi the length of D to F.
15. **FORECAST extension:** length 3,420 m in the airport's documents (east end model (−1918, −948)) or 3,400 m
    as spoken (−1899, −944); either is fine, label "planned, about 3,400 m". Timetable 36 months to December
    2030; start from the Apahida end. Do not draw a 900 m approach line for the new threshold: none is
    published and it would cross the ring road at about 350 m. A short illustrative line stopping before the
    road, labelled as such, is the most that the evidence carries.

## 3. Wrong in the current film

- `mod_airfield.py`, runway 25 approach lights: the comment says the river leaves no room and one lamp is drawn.
  The AIP gives 900 m of approach lights there since October 2013, crossing the river.
- `mod_airfield.py` and NOTES call the paved area beyond THR 25 a stopway and end the runway lights there.
  The AIP declares no stopway; the end lights are at the threshold.
- All runway edge lamps white, centreline at 30 m, no touchdown-zone lights, blue edge lamps on every taxiway
  and no green centrelines: each differs from AD 2.14 and AD 2.9 as listed above.
- NOTES "taxiways K and I": the AIP designator is J. There is no I or L.
- facts.md stops at "ILS category II (2009)": add category III on runway 25, announced 27 October 2026.
- Subtitle 3:21 "About 100 m of earth remains at the bend": true at the bend (Aug 2025 image), but the ring
  road is also uncut and the official list still had 3.45 km of channel works open in 2023. Suggest
  "At the bend about 100 m of earth is still uncut (2025 image)."
- Field guide "digging of the eastern channel begins" at 2:35 (2019.9 in the module): the only dated report
  puts the excavation in summer 2021.
- Field guide "1,850 m by 45 m": the concrete was 30 m wide (2,100 x 30 m reported in 2011).
- NOTES "Ring road 2010.5" and the 230 m bridge built in 2026: the road opened October 2011; no bridge evidence.
- Not wrong, but worth a caption: "About 180 m past the east end" (my reading is about 160 m; within error).

## 4. Could not find / still a guess

- **A published drawing of the new channel.** None found (water authority, environment agency, county council,
  tender portals searched). The line is a mapper's polygon plus an official length (3.45 km) plus what the
  Aug 2025 image shows as far as the ring road. Where it rejoins the river, bed width east of the wide
  section, sills, and how the Zăpodie stream is handled: not found.
- **State of the river works in December 2026.** Only "about 80%" (25 Nov 2026). What was built during 2026,
  and whether any bridge at the ring road has begun: not found, not seen.
- **Dated imagery between Sept 2017 and Aug 2025 and after Aug 2025:** not looked at (browser stopped).
  The 2021 to 2024 spread in item 12 rests on three press dates.
- **How the runway 25 approach lights cross the river** (masts, a gantry, a footbridge): the chart shows only
  the light symbols. The red side rows and the exact crossbar widths are the standard pattern for the named
  type, not something I saw.
- **When the approach lights were upgraded from the 2013 "CAT I" pattern, and the month the touchdown-zone
  lights went in:** between Dec 2023 and Jan 2026.
- **PAPI distances, stop-bar distances, touchdown-zone light spacing, green centreline spacing:** estimates.
- **Old runway 08/26 lights:** year first lit, approach-light type and length (a category II system is implied
  for 2009 to 2013): not found. Order of the 2011 to 2013 works: not found.
- **Designed runway length and what it counts; new taxiways, turn pads, approach lights and RESA of the
  extension:** no design document found. 3,420 m is the figure in the airport's own papers.
- **Positions of the planned aprons, terminal, hangar, cargo terminal, solar park, long-term car park.**
- **Fuel depot:** the map has a tank west of the old terminal; one reading of the 2025 report places the depot
  beside the planned east car park. Unresolved.
- **Strip width 210 m:** printed so in text and chart, narrower than usual for this runway type; not explained.
- **Perimeter road and fence line, car-park lighting, village lighting:** not researched beyond the map extract.
