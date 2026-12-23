# Round 2: the buildings standing today (researcher: present-day buildings, 22 December 2026)

**How far to trust this.** I looked at 13 photographs of the 2024 extension myself (cloud browser) and at the
Wikimedia Commons category page (thumbnails only). Then the browser stopped being usable: one batch was halted
("the user may have pressed Stop", 7 queued views of the Share Architects gallery not run and not retried), and
the next batch (four Commons photos at full size) raised a permission request that nobody answered. I made no
further browser calls. A `curl` to the Commons API was blocked by the auto-mode classifier and not retried.
After that I used text fetches only, plus one more source: screenshots that other agents of this session had
already saved in the shared tool-results folder (AIP chart, a Google Maps satellite view, the Commons old-terminal
photo at full size, exhibition panels). Those are marked **SIB**; I did not open their pages, so their URLs are
inferred and must be checked against the sibling reports. **SAW** = I opened the photo. **THUMB** = thumbnail
about 100 px wide. **READ** = text. No page contained text addressed to an agent. awards.share-architects.com
showed a "verifying your request" wait page that cleared by itself; I touched nothing.

Frame: model frame as in `BRIEF.md`. Measurements "in H" are fractions of the arcade column height.

## 1. Findings

| # | Date | What | Evidence | Conf. | URL |
|---|---|---|---|---|---|
| A1 | photos undated, published 21 Dec 2025; building opened Jun 2024 | Arcade form: each support is one round yellow tube with a flat trussed fin on each side. A fin is narrow at the soffit, flares in a concave curve to its widest point where it touches the neighbour's fin, then returns to the column foot in a convex curve. So each opening is a pointed arch on the ground storey with a V-shaped gap above it. Fins fold back toward the glass in plan. | SAW, 6 exterior photos | high | https://www.designboom.com/wp-content/uploads/2025/12/ground-studio-de-arhitectura-north-side-departures-extension-avram-iancu-international-airport-cluj-napoca-romania-designboom-1800-1.jpg |
| A2 | same | Proportions measured on the one frontal photo (east end, shift lens): bay = 0.49 H; touching point of fins at 0.34 H; one narrow bay = 0.70 of a normal bay with NO fins in it (third bay from the east end); fascia depth 0.07 H; distances fascia-to-column : column-to-wall about 1 : 2.2. | SAW, measured in pixels | medium | same |
| A3 | same | Absolute scale is NOT published. Two scale clues: the gate doors (pair about 0.88 as wide as tall) and a lift door in the ground-floor stair hall give a ground-floor ceiling near 3.85 m. They put the soffit at 13 m (range 11.5 to 15) and the bay at 6.3 m (5.7 to 7.2). The model's 15 m and 7.2 m need 3.0 m high gate doors. | SAW + arithmetic | low to medium | https://www.designboom.com/wp-content/uploads/2025/12/ground-studio-de-arhitectura-north-side-departures-extension-avram-iancu-international-airport-cluj-napoca-romania-designboom-7.jpg |
| A4 | same | Column count: no published photo shows the whole front; I could not count it. Roof front is 144.2 m long on the map. That gives 21 columns at a 7.2 m bay or 23 to 24 at 6.3 m. | OSM + A2, A3 | low | `site/airport_osm.json` way w175699273 |
| A5 | same | Infill of the fins is yellow expanded metal (diamond mesh, see-through), on rectangular hollow-section trusses with 7 to 8 horizontals and single diagonals. Columns have a bolted ring at every truss level. A small camera sits on some columns at about 0.85 to 0.9 H. | SAW, incl. a look-up close-up | high | https://www.designboom.com/wp-content/dbsub/464756/2025-12-16/new-north-side-departures-terminal-extension-at-avram-iancu-airport-8-69414f8eb0c0e.jpg |
| A6 | same | Wall behind, bottom to top: ground-floor glazing (0 to 0.29 H) with one double sliding door per arch and stairs visible behind; solid pale band (0.29 to 0.49 H); upper glazing two panes high (0.49 to 0.92 H) with fine horizontal louvre lines in the top row; solid pale band to the soffit. Mullions every 0.19 bay, not aligned with columns. Two glazed storeys. | SAW | high (layout), medium (fractions) | as A1 |
| A7 | same | Soffit is flat and the SAME yellow as the steel, in rectangular panels, long side parallel to the front. Fascia is a plain pale grey band with a thin coping, square edge. | SAW | high | https://www.designboom.com/wp-content/uploads/2025/12/ground-studio-de-arhitectura-north-side-departures-extension-avram-iancu-international-airport-cluj-napoca-romania-designboom-1800-5.jpg |
| A8 | same | Soffit lights: one small fixture per COLUMN, in line with the column, about one third of the way back from the fascia to the column. At blue hour they read as single white points. No strip lights, no uplights. | SAW day and dusk | high | https://www.designboom.com/wp-content/dbsub/464756/2025-12-16/new-north-side-departures-terminal-extension-at-avram-iancu-airport-3-69414f8eb0afe.jpg |
| A9 | same | East end: the roof runs past the last column to a sharp point; the east roof edge then runs back diagonally. Below it a pale grey panelled wall leans outward to meet the roof edge; the east extension has ground and first-floor glazing with a white band between. Narrow bay near the east end: an unglazed dark recess at ground level with ceiling downlights and a yellow rail. | SAW | high | https://www.designboom.com/wp-content/dbsub/464756/2025-12-16/new-north-side-departures-terminal-extension-at-avram-iancu-airport-2-69414f8eb0abd.jpg |
| A10 | 5 Jun 2024 | Solid facade parts are a ventilated facade of fibre-cement panels; glazing is an aluminium curtain wall; steel frame with composite floors. | READ | high | https://www.revistabiz.ro/bogart-a-finalizat-extinderea-terminalului-de-pasageri-al-aeroportului-din-cluj/ |
| A11 | 20 Jun 2023 | Added area: ground floor 2,575 m2, first floor 4,625 m2. Over a 144 m front the first floor is therefore about 27 m deep on average, not 18 m. About 270 solar panels on the terminal roof and on the power plant roof. | READ | medium | https://www.airportcluj.ro/wp-content/uploads/2023/06/Prezentare-Extindere-Terminal-Plecari-pt-conferinta-20.06.2023.pdf |
| A12 | 2024 | Architect Ground Studio de Arhitectură (Roxana Burtică/Rotaru, Catinca Joița, Mihai Giurgiu, Adelina Andrei); structure Popp & Asociații (Bogdan Gagionea); services UTI / Electroproiect; photos Marius Șumlea. Each arch opening leads to a gate. | READ | high | https://awards.betacity.eu/en/editions/2024/beta-awards/rezultate/extindere-terminal-pasageri-plecari-pe-latura-de-nord-la-aeroportul-international-avram-iancu-cluj-napoca/ |
| A13 | 2024 to 2026 | The mapped outline of the departures terminal has diagonal ends that match the pointed roof in A9, so it is the ROOF edge, canopy included: north edge at model y = 8.7, x 0.5 to 144.7. The model put the glass wall on that line and the columns 8.8 m north of it. | OSM + A9 | medium | way w175699273 |
| A14 | 9 Jul 2026 | AIP parking chart for Apron 1: stands 4, 5, 6 and 23 face the terminal; their stop points are about 29 m north of the service road centre and about 67 m north of the drawn terminal front. The drawn terminal is 20 m too short, so treat its edge as rough. | SIB | medium (road), low (building) | AIP Romania AD 2.7-22, file LR_AD_2_LRCL_7-22_en.pdf (URL in the airfield researcher's report) |
| B1 | before Jun 2023, date not shown | 2009 departures hall from above: flat dark grey roof with raised parapet lines, chamfered corners, a pointed bay in the middle of the north front, and a row of 8 square pyramid skylights. A pale ribbed lean-to canopy about 70 x 12 m runs along the landside front. Six apron buses are parked nose-in against the north front. | SIB (Google Maps satellite) | medium | maps.google.com, satellite layer (not opened by me) |
| B2 | same | 2008 arrivals hall: flat pale cream roof with a few small pyramid skylights. A glazed ribbed link bridge about 4 m wide joins the two halls on the apron side. A white ribbed shed of about 23 x 15 m already stands north of the arrivals hall. | SIB | medium | same |
| B3 | about 2008 to 2010 (THUMB, date not read) | Arrivals at night: a large canopy or roof plane rising to one side on slim posts, warm orange light, cars in front. Under the canopy: blue lit sign band, cream wall panels, yellow posts. | THUMB | low | https://commons.wikimedia.org/wiki/File:A%C3%A9roport_de_cluj.jpg ; https://commons.wikimedia.org/wiki/File:Cluj-Napoca_International_Airport_-_Arrivals_Terminal.jpg |
| C1 | 1970s (panel caption) | Old terminal as built: flat-roofed two-storey box clad in pale coursed stone; three tall glazed bays between slim piers, a white band over each; solid stone ends with narrow slot windows. A square stone-clad tower rises at one end to about 1.75 times the hall height; its cab has slanted glass and a thick flat roof slab. | SIB (exhibition panel) | medium | probably https://actualdecluj.ro/foto-cum-arata-aeroportul-din-cluj-acum-70-de-ani-plus-ce-fac-romanii-din-istoria-aviatiei-intre-terminalele-de-pasageri/ |
| C2 | 2005 (panel caption) | White rendered two-storey wing with a ribbon of windows upstairs, an entrance canopy carrying the airport's name in letters, flagpoles on a lawn. Tower cab rebuilt: chamfered corners, outward-leaning dark glass, a railed walkway, antennas. | SIB | medium | same |
| C3 | about 2007 to 2012 (dates not read) | Old terminal today, landside: two glazed wings meeting at a shallow angle, bronze reflective curtain wall in a gold grid about 7 panes high, cream piers and cornice, flat roof. Tower behind the join: cream shaft, dark slanted glazing, flat roof, red and white lattice mast. In front: a stone slab sign with the airport's name, a tall conifer, flagpoles. | THUMB + SIB full size | medium to high | https://commons.wikimedia.org/wiki/File:Klausenburg-Kolozsv%C3%A1r,_Flughafen_3.jpeg ; https://commons.wikimedia.org/wiki/File:CLJairportEXTfront1.jpg |
| C4 | 12 May 2014 | Old terminal is used as a logistics centre and offices, with a staff canteen; the old transit hall stood unused. A courier's cargo terminal exists somewhere on the airport. | READ | medium | https://actualdecluj.ro/fantoma-de-la-aeroport-cum-arata-terminalul-vechi-de-jumatate-de-secol-foto-video/ |
| D1 | 2026 | The tower in use is still the one on the old terminal: the aerodrome chart labels TWR there, and the airport lists a new tower only as a plan, to follow the long runway, site not chosen. The 42 m design of 2014 was not built. | SIB + READ | high | https://airportcluj.ro/en/modernizarea-si-dezvoltarea-infrastructurii/ |
| D2 | 30 Apr 2025 | Fire station project declared complete (17.28 million lei). No dimensions given. | READ | high | https://www.airportcluj.ro/wp-content/uploads/2025/04/Comunicat-finalizare-proiect-Remiza-PSI.pdf |
| D3 | Sep 2023 to early 2025 | City-built car park and bus terminal beside the airport: 863 to 889 spaces, 8 bus bays, a terminal building with a canopy, a second bus canopy, a plaza, 280 trees, a new roundabout. Sources call it a parking platform, so a surface car park. Opening was announced for January 2025; I did not confirm the day. | READ | medium | https://actualdecluj.ro/parkingul-de-la-aeroport-construit-de-primarie-in-locul-consiliului-judetean-se-termina-la-finalul-anului-cu-intarziere-fata-de-termenul-anuntat-initial/ ; https://www.romania-insider.com/society/cluj-napoca-international-airport-new-parking-lot-dec-2024 |
| D4 | mapped 2024 to 2026 | Three untagged new ways west of the terminals fit D3: a 2-level building 12 m high (x 733 to 768, y 77 to 112) and two roofs, 6.5 m (x 709 to 790, y 60 to 80) and 12 m (x 735 to 769, y 110 to 135). | OSM, my inference | low to medium | ways w1336779798, w1495460400, w1495460401 |
| D5 | photo undated | Power plant east of the terminal: anthracite ribbed metal cladding, long low shed, with a cluster of 3 or 4 slim silver flues only a few metres above its roof. No tall chimney. | SAW (edge of A1 photo) + SIB | medium | as A1 |
| E1 | 9 Jul 2026 | Apron 1 floodlights on the chart: 2 on the departures front (west part), 5 along the link and arrivals front, 3 on poles around stands 7 to 9 (the chart warns of a pole close to those stands). None stands out on the apron in front of the departures terminal. | SIB | medium | as A14 |
| E2 | 2024 photos | No lettering, gate numbers or signs are visible on the arcade in the architect's photos (taken before or at opening). | SAW | medium | as A1 |

### Dusk and night references (item 6)

| Photo | Light |
|---|---|
| designboom `...designboom-1800-5.jpg` (URL in A7), SAW | Blue hour looking up. Sky saturated cobalt, about sRGB (1, 79, 185). Soffit glows amber-yellow (207, 158, 3), brighter than the sky. Interior reads neutral to cool white, about 4000 K, (140, 150, 165) through the louvred glass. Fascia goes blue-grey (110, 120, 149). |
| designboom `...designboom-1800-6.jpg` (same folder as A1), SAW | Earlier dusk, oblique along the front. Sky azure (1, 110, 202) fading to pale lilac at the horizon; pink sky mirrored in the ground-floor glass. Columns (224, 183, 33), soffit (221, 168, 15). Far apron lights are small cool-white points. |
| designboom `dbsub/.../...-3-69414f8eb0afe.jpg` (URL in A8), SAW | Later blue hour. Sky navy (1, 51, 128). One white-hot downlight per column; soffit (196, 146, 1); columns still the brightest surface. |
| Commons `Aéroport de cluj.jpg` (B3), THUMB | Night, about 2008 to 2010: sodium-orange light over the landside car park, the hall glowing warm yellow. Use for 2008 to about 2015; the arcade era is white LED. |
| Commons `Cluj-Napoca International Airport - Arrivals Terminal.jpg` (B3), THUMB | Under the arrivals canopy at night: a blue internally lit sign band, warm downlights, cream panels. |

## 2. Changes to the model (most valuable first)

1. **Move the arcade south.** Put the canopy fascia on y = 8.7 (not y = -4.2), the column line at about y = 13,
   the glass wall at about y = 21 to 22. Keep x 0.5 to 144.7 for the roof. Supports: A13, A11, A14. READ/OSM plus
   photos; confidence medium. Check one aerial image dated after June 2024 first: if the roof edge really is at
   y = 8.7, do it. In the model today the columns stand on the mapped service road (y 0.7 to 3.7) and the canopy
   edge is 30 to 38 m from the stop points of stands 4, 5, 6 and 23; after the move it is 43 to 51 m.
2. **Fin geometry.** Set the touching point of neighbouring fins to 0.34 H (5.1 m if H stays 15 m; the model has
   6.3 m). Keep bay = 0.49 H and the narrow bay = 0.70 bay with no fins. There is ONE narrow bay near the east
   end, between the 3rd and 4th columns: the model has this right. I saw no second one because I saw no photo
   west of the eighth column. SAW (A1, A2).
3. **Scale and count stay estimates; label them.** Best estimate from the photos: soffit 13 m, bay 6.3 m,
   23 columns (range 21 to 24). The model's 15 m / 7.2 m / 21 is the top of the range. If you rescale, multiply
   every arcade height and the bay by 0.87 and add two bays; canopy becomes about 3.7 m + 7.6 m. SAW + arithmetic,
   low to medium (A3, A4).
4. **Soffit lights.** One fixture per column, at the column's x, about 1.4 m behind the fascia (one third of the
   fascia-to-column distance), not mid-bay at 2 m. Colour neutral white, about sRGB (255, 244, 229), not the warm
   (1, .86, .66) used now. SAW (A8).
5. **East end.** Extend the roof 0.55 bay past the last column to a point; run the east roof edge diagonally back
   to about (8.1, 35.7); close the triangle below with a pale grey panel wall leaning outward; glaze the east
   extension on both floors with a white band between. Make the narrow bay's ground floor an open dark recess
   with ceiling downlights. SAW (A9).
6. **Old terminal (OSM w175699275) today.** Replace ribbon windows on the landside wings with a bronze reflective
   curtain wall, about sRGB (120, 100, 60), in a gold grid (190, 160, 90) seven panes high; cream piers and
   cornice (225, 215, 185); flat roof. Add a stone slab sign (about 8 x 2 m, my estimate) on the lawn south of the entrance and
   one tall conifer. Before about 2006 show the 2005 state: white render, ribbon windows, lettered canopy.
   For 1969 to 2000 use C1: pale stone box with three tall glazed bays. SIB/THUMB (C1 to C3).
7. **Tower on the old terminal.** Keep the position and about 15 to 17.5 m to the cab roof. Change the cab from a
   regular octagon to a rectangle with chamfered corners, outward-leaning dark glass, a railed walkway below it
   and a red and white lattice mast of 6 to 8 m. For 1969 to about 1990 use the square cab with a thick
   overhanging roof slab. Keep it lit in December 2026: it is the working tower (D1). SIB.
8. **2009 departures hall roof** (visible in every aerial shot from 2009): add a row of 8 square pyramid
   skylights, each about 5 m, along the east-west middle; raised parapet lines; chamfer the corners. Before
   June 2023 give the north front its pointed central bay and park 6 buses nose-in against it east of the point.
   Landside: a pale grey ribbed lean-to canopy about 70 x 12 m. SIB (B1), medium.
9. **Annex north of arrivals** (w1513977235): it is a white ribbed shed and it already existed before June 2023.
   Change its start from 2025.5 to "by 2022" (exact year not found). SIB (B2), medium.
10. **Power plant** (w277372322): anthracite ribbed cladding, about sRGB (51, 63, 68); replace the single 19 m
    flue with 3 or 4 slim silver flues ending about 4 m above the roof; add solar panels on the roof from 2024.
    SAW/READ (D5, A11).
11. **Apron lighting near the terminals.** Put floodlights on the building fronts: 2 on the west part of the
    departures front, 5 along the link and arrivals front, and poles only around stands 7 to 9. Remove any 25 m
    mast standing in front of the arcade. SIB (E1), medium.
12. **Car park and bus terminal, from 2023.7 to 2025.0,** on ways w1336779798, w1495460400 and w1495460401: a
    2-level building 12 m high, a 6.5 m bus canopy 80 m long, a second 12 m roof, a tree-planted surface car park
    for about 800 cars. READ + OSM inference (D3, D4), low to medium.
13. **Fire station** (w1420692229): finish it by 2025.33, not 2025.8. READ (D2).
14. **Colours of the arcade.** Steel and soffit: one yellow, about sRGB (235, 190, 15) in neutral light (photos
    read 232/186/15 in low sun); it resembles signal or traffic yellow, RAL not published. The model's values are
    close; make soffit and steel the same hue. Fascia and solid bands: pale warm grey fibre-cement, about
    (180, 172, 160), matt, not metallic. SAW + READ (A7, A10).
15. **No lettering on the arcade** and no gate numbers unless someone finds a photo from 2025 or 2026. SAW (E2).

## 3. Wrong in the current film

- `lib.py` and `mod_extension.py` treat the mapped north edge as the glass wall. It is the roof edge (A13). The
  arcade is drawn about 13 m too close to the stands.
- "Projects about 18 m" (cue 26, facts c09) is the architect's round figure. The first-floor area implies about
  27 m of new depth. The cue can stay if it says "about 18 m" as the sources do; do not use 18 m to place walls.
- `NOTES_terminals.md`: "old terminal: ribbon windows above" is right only for about 2005; "octagonal cab";
  "the pointed south bay is an open entrance canopy on three posts" (not seen; the 2005 canopy is a lettered slab);
  "flue 19 m"; annex dated 2025.5; fire station 2025.8; hall north facade as a flat plane at y = 27.2 (27 is the
  tip of the pointed bay, the facade line lies further south).
- Soffit downlights are warm and mid-bay; in the photos they are white and at the columns.
- Field guide and cue 28 "buses still wait at the doors" agree with what I saw for the years before 2023 (B1).
  I found no dated photo of buses under the arcade itself.

## 4. Could not find / still a guess

- A straight-on or aerial photo of the whole arcade: column count, the west end, the roof of the extension, any
  second narrow bay, gate numbers and signs. The Share Architects gallery (8 images) was not viewed.
- Absolute height, bay and canopy depth of the arcade (no drawing found; Popp & Asociații's page gives none).
- Facades of the 2008 and 2009 halls at eye level, landside and airside: materials, colours, glazing pattern,
  heights, the name sign, the drop-off road, night lighting. Only roofs (SIB) and two night thumbnails.
- Date of the satellite image in B1/B2 (it predates June 2023 because the old north front is still there).
- Whether the tower stands exactly where the model has it; C1 only shows it at one end of the 1969 block.
- Cargo terminal, hangars, fuel farm: nothing seen or read beyond a 2014 mention of a courier's cargo terminal.
- Jet-blast fences and the terminal's lit name lettering: nothing found.
- Whether the three new mapped ways in D4 are the bus terminal, and whether the car park opened in January 2025.
- Sources disagree on the opening of the extension (5 June against 31 May 2024) and on the car park's capacity
  (863 against 889).
