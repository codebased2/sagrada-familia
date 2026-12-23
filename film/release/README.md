# Cluj airport, 1917 to the late 2020s: release pack

**Status: working pack, round 2, 22 December 2026. Nothing here has been published.** After the first preview the
owner asked for research on the airport's design and on where aircraft park. Four researchers then looked at old
and new photographs and read the official aeronautical publication (AIP Romania, in force 26 November 2026); the
three scene modules were rebuilt from their reports; the subtitles were revised (35 cues); and the preview was
rendered again (480 x 270, 3 samples, 12 fps; that render was still running when this text was written, so confirm
it finished). `Round2-changes.md` lists what changed for the owner. The sound master was made again on the new
clock; its loudness check in `../sound/Sound-check.txt` is older than that master, and nobody has listened to it.
There is no thumbnail. `../review/REPORT.md` is the independent review of round 1; its text fixes are applied here.

## What the film is

A 240-second construction timelapse of Avram Iancu Cluj International Airport in Romania: 5,760 frames at 24 fps,
16:9, blue hour throughout, no voice. English subtitles carry the story.

It opens on a question: "What do you do when there's a river parked on your runway?" The Someșul Mic crosses the
line of the runway about 160 m past its east threshold (an estimate from the official runway data and a satellite
image). The film's answer is that the river
is being moved, so that the 2,040 m runway can grow to a planned 3,400 m. The clock then runs back to 1917 and
forward again: grass field, civil airport, the bombing of 1944, the concrete runway and terminal of the 1960s, the
halls of 2008 and 2009, the new runway of 2013, the river works, the yellow arcade of 2024. Everything after
December 2026 is a forecast and is labelled as one.

What to compare while watching: the bend of the river just past the east end of the runway at about 0:10, and the same
place at about 3:50, when the forecast shows the old loop filled. `Field-Guide.md` lists what to look for in each
chapter, the evidence, and what is estimated, illustrative or forecast.

## Files

| File | What it is |
|---|---|
| `cues_src.json` | The subtitles as written: chapter, seconds into the chapter, duration, text. Edit this one. |
| `make_cues.py` | Checks every rule and writes the five files below. Standard library only. |
| `cues.json` | `[[start_s, end_s, "text"], ...]`, the form `../finish_film.py` reads. |
| `new-en.srt`, `en.vtt` | The same 35 cues as SubRip and WebVTT. |
| `timeline.csv`, `chapters.txt` | A copy of the chapter frames (id, title, first_frame, exclusive) and the FFmetadata chapters, for `check_cut.py`. The master is `../timeline.csv`. |
| `Caption-check.txt` | The cue table with clock years and reading speed, and which cue is on screen at each dated event. |
| `Timeline-check.txt` | Output of the skill's `check_cut.py`. |
| `counter.json`, `make_counter.py` | Labels for the passenger counter, from `../research/passengers.csv`. |
| `Field-Guide.md` | Film time, what to look for, evidence and limits, with source URLs. |
| `YouTube.txt` | DRAFT title, description and chapters. Not published. |
| `Round2-changes.md` | For the owner: what changed between the first preview and this one, and what is still open. |

## How the timings derive

`../timeline.csv` is the only source of timing. Each chapter is `[first_frame, exclusive)` at 24 fps. A cue in
`cues_src.json` gives a chapter id, an offset in seconds from the start of that chapter, and a duration. So

    start = first_frame / 24 + offset        end = start + duration

No timecode is typed by hand. If a chapter moves, run `make_cues.py` again and every subtitle, chapter mark and
check file moves with it. The year columns and the `via` column of `../timeline.csv` are not used for timing.
`make_cues.py` reads the year from `../clock.py` only to apply the forecast rule and to print the clock year beside
each cue. Offsets were chosen from `../screen_times.md`, so that each cue is on screen while its event is, or just
before it completes; if the `via` points change, check the list at the end of `Caption-check.txt` and adjust offsets.

Rebuild and check:

    python3 make_cues.py
    python3 make_counter.py
    python3 $SKILL_DIR/scripts/check_cut.py . --frames 5760 --fps 24 --langs en

Rules `make_cues.py` enforces (it stops and lists every failure):

- under 19 characters per second, counting letters, spaces and punctuation, with the line break as one space;
- at most two lines of at most 43 characters; no line ends on an article, preposition or conjunction;
- at least 0.25 s between cues; no cue crosses a chapter boundary; each cue lasts 2 to 7 s;
- the first cue starts within 2 s and is the hook question, whole; the final 6 s carry no text; 26 to 36 cues;
- the present runway is written "2,040 m" and the target "planned 3,400 m"; no other runway figure for either;
- a cue on screen after the clock passes December 2026, or naming a later year, contains "Forecast" or "Planned";
- figures the research gives as estimates carry "about" or "Estimate";
- chapters c02, c03, c04, c09 and c10 each have a cue that calls the picture illustrative or an estimate; c04 says
  that who bombed the field is not settled, and no cue names an attacker;
- no operator, airline, builder or aircraft-maker names; no superlatives;
- the checks `../finish_film.py` runs on `cues.json`; and the chapter times in `YouTube.txt` and `Field-Guide.md`.

Subtitles are a timed reading of the on-screen text. The film has no narration.

## The passenger counter

`counter.json` is a list of `[year, "label"]` for the years that have a row in `../research/passengers.csv`.
Counts read "1,395 passengers"; estimates read "about 32,000 (estimate)"; years searched without result read
"no figure found"; 2027 to 2030 read "forecast: no figure found"; 2031 reads "target: 5 million (planned)".
There is no entry for 1917 to 1938 or 1940 to 1995: nothing was found, so draw nothing or "no figure found".

`../finish_film.py` draws less than this file holds: only counted years from 2004 that stay on screen for at least
18 frames (in practice 2007 to 2025), each with its year, plus "over 3.5 million expected in 2026 (estimate)".
Nothing is drawn in the cold open, for years with no figure, or for the 2031 target.
Two counts are weaker than they look: 1,395 for 1939 may be a running total up to that year, and 130,267 for 2002
comes from an uncited page.

## What round 2 settled, and what it did not

Settled by round 2 (ids are findings in `../research/round2/`):

- **Stands today:** 23 on two aprons, on the official charts of 9 July 2026 (parking F1). The airport's page that
  says 18 is out of date.
- **"Apron 4":** it was the pad of stands 10 and 11 with taxiway G, commissioned 30 June 2014 (F8). The east apron
  grew in three steps: 2014, 2017 (stands 13 to 18), 29 February 2024 (stands 19 to 22).
- **Where jets stood from 2008 to mid 2014:** in front of the two halls, on stands 4, 5 and 6 (F7, F8). The film
  now shows that; round 1 had them on the west apron.
- **Walking:** not "never". The official publication allows passengers on foot on Apron 1 only, between the
  terminals and stands 4, 5, 6 and 23 (F5). In October 2013 it was forbidden on both aprons (F7). Five trip reports
  from 2018 to 2024 all describe a bus to a remote stand (F13). The subtitle says "mainly by apron bus".
- **The paved end past the east threshold** is not a stopway (none is declared), and 900 m of approach lights have
  run east across the river since 2013 (airfield report, changes 1 and 4).
- **Looks of the old buildings:** seven hangars in a row (1932 air photograph), the first station, the 1939
  building, the timber station, the 1969 terminal front and the tower built 1964 to 1968 are from photographs
  (history report, P1 to P11). The picture round 1 listed as "1960, first phase" is the 1937 to 1939 building site.
- **The arcade's place:** the mapped edge is the roof edge, so the arcade stands 13 m further from the stands than
  in round 1 (buildings report, A13).
- **Old runway:** 30 m of concrete, not 45 m; lengthened by 165 m at the west and 85 m at the east in 2005 to 2006
  (medium: one report of the airport's data).
- **East channel:** excavated from summer 2021, not 2019 (medium: one press report).

Still not resolved:

- **Whether any aircraft has used stands 4, 5, 6 or 23 since June 2024.** The owner, who flies from Cluj, says
  none parks there; the official chart marks them as live stands. No dated photograph or report was found either
  way. The film shows them empty from late 2017 on. How quickly jets left them after June 2014 is the film's
  assumption.
- **Every position before 1969.** No map, plan or vertical photograph before 1985 was found.
- **Eye-level facades of the 2008 and 2009 halls.** Only their roofs were seen.
- **Scale and column count of the arcade:** 13 m, 6.4 m bays and 23 columns are estimates (ranges 11.5 to 15 m,
  5.7 to 7.2 m, 21 to 24). No published photograph shows the whole front.
- **Light poles in front of the arcade.** The obstacle list has three lit objects 18.4 m high on the apron in front
  of the terminal, and the film draws them as poles from June 2024. The parking chart, which still draws the
  terminal as it was before 2024, shows floodlights on the building fronts and none out on the apron there. The
  two researchers' conversions of the same list also differ by about 15 m east to west; the model follows the
  parking report, which checked its conversion against the mapped stand lines.
- **Target length of the runway:** 3,400 m in the county council's statements of November 2026, 3,500 m in a
  statement of 19 October 2026 and in the project name, 3,420 m in the airport's own papers. The film says
  "planned 3,400 m".
- **Who bombed the airfield in September 1944, on which days, and what was lost.** Sources agree on the 1939
  building. An Allied summary dated 18 September 1944 still lists every hangar. The film does not say who, and
  shows the hangars lost with the building as an estimate.
- **When the airfield changed hands in 1944:** late September or October.
- **The founding act of 15 December 1917:** a county land grant or a ministry order.
- **First passenger flight:** 2 August 1928 or April 1932. **Bucharest route:** 1 May or 2 June 1933.
- **The 1939 building:** "1939" or 15 June 1939. Its architect and exact position are unknown.
- **Old terminal opening:** 1968, 13 September 1969, or 21 May 1970. The film says "by 1970".
- **Domestic-only years:** to 1990 or to 1995. The film gives only the start, 1971, and the return in 1996.
- **Start of the new runway works:** 8 September or November 2011. Its cost: four different figures.
- **Gates before the 2024 extension:** 8 or 9. **Opening day:** 31 May, 5 June or 7 June 2024. **Cost:** four figures.
- **How far the extension projects:** "about 18 m" is the designers' round figure; the added floor area implies
  more. The subtitle keeps the round figure with "about".
- **Value of the river project:** 147.6 million lei (2023) or about 174 million lei (2019, 2025).
- **River progress:** 53% in 2014 counted only the EU-funded part; 51% in 2025 and 80% in 2026 are officials'
  figures for the whole project. They are not one series.
- **Route of the new channel:** no drawing was found. The line is a mapper's outline of the site, an official
  length of 3.45 km, and what one satellite image of August 2025 shows as far as the ring road.
- **State of the river works in December 2026,** and the month work restarted in 2026.
- **Opening day of stands 13 to 18** (between January 2016 and 1 September 2017). **Buses before October 2013.**
  **Where aircraft stood before 2008.**

Resolved in round 1, for the record: the runway is 2,040 m of pavement; 2,100 m is the project's round figure and
the declared take-off distance. "Over 3 km" is the length of river moved by August 2025; 7.35 km is the length of
river works in the whole project.

## Cues that rest on a medium or low confidence fact

Numbers are those of the 35 cues in `Caption-check.txt`. Medium or low: cues 1, 4, 5, 6, 8, 9, 10, 13, 14, 15, 16,
19, 20, 21, 23, 24, 25, 26, 30, 31, 32, 33, 34 and 35. The eleven cues that rest only on high-confidence facts are
2, 3, 7, 11, 12, 17, 18, 22, 27, 28 and 29. Every forecast is medium at best: it reports what officials said they
intend. Round 2 changed the footing of five cues: the shapes named in cues 6, 9, 13 and 15 are now from
photographs while their positions stay estimates, and cue 19 rests on the official stand lists, with no photograph
of an aircraft on those stands seen.

## Not in this pack yet

- The rendered film, `Video-check.txt`, a `Sound-check.txt` for the present master, and a thumbnail cut from the encoded film.
- Romanian subtitles. Only English was asked for.
- The map data in an open format (it is in `../site/`).

## Credits to keep with the film

- Map data © OpenStreetMap contributors, ODbL 1.0.
- Stand, light, runway and obstacle data: AIP Romania (ROMATSA), edition in force 26 November 2026, and AIP supplement 03/13.
- Contains modified Copernicus Sentinel data (2017, 2025) used to read positions.
- Landsat imagery (1985 to 2009) courtesy of the U.S. Geological Survey.
- Photographs consulted for the shapes of buildings, none reproduced; the list is in `YouTube.txt` and `Field-Guide.md`.
- Skies and textures from Poly Haven, CC0.
- Method after the krishnerkar/sagrada-familia project, no code copied.
