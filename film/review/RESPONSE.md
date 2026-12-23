# What changed after the independent review (22 December 2026)

The review is in `REPORT.md`. It was written by a reviewer with no part in the build. This file lists what was done about each item.

## Must fix

| Item | Done |
| --- | --- |
| M1 cue 27 "one opening per gate" | Reworded: "Steel arches rise along the apron front." |
| M2 cue 13 "one building" against three sheds | Reworded: "The small station shown here is illustrative." |
| M3 two wrong timestamps | Changed to 0:10 and 3:50 in `release/YouTube.txt` and `release/README.md`, then checked on the preview |
| M4 text described a counter the film does not show | Release text rewritten. The count now runs 2007 to 2025 with the year named, plus a 2026 estimate. Nothing in the cold open, nothing for the 2031 target |
| M5 "illustrative" list too short | Replaced with the reviewer's full list in `release/YouTube.txt` |
| M6 "3,400 m in every statement" | Corrected in `release/README.md` and `release/Field-Guide.md` |
| M7 no bus at the arcade doors | Confirmed on the first preview frames. The bus cycle in `modules/mod_airfield.py` was rewritten: buses wait at the doors for two thirds of a 25-second cycle and one stands at the west door in the opening shot and when the extension opens. The affected frames were rendered again |
| M8 title stated the hook as fact | Title A dropped. The hook stays as a question in the first subtitle |

## Should fix

- Done: S1 (cue 10 dated), S2 (cue 26 tense), S3 (cue 30 no longer says work "resumes"), S4 (cues 5 and 6), S5 (cue 25 moved to 2:44), S6 (cue 12 covers craters), S7 (cue 15 labels the terminal's form), S8 and S9 (count hidden for 1939, 2002 and the rewind; no flicker), S11 (Wikipedia note), S12 (stale notes marked), S13 (cues 20 and 33), S14 (Landsat credit, titles end on the 2030 forecast), the "2026 FORECAST" flash in S15.
- Not done: S10. Aircraft stand on the west apron from 2005 to 2014 in the film. Whether they stood in front of the terminals in those years is a question for the owner. The description says it was not checked.
- Not done: the other small disagreements in S15 (plug 100 m against 125 m drawn, 1,360 m against the press's 1,300 m, two readings of the forecast east end). They are within the stated estimates and are listed in the report.
- Kept: cue 22 "the runway's line". The proposed wording does not fit the 43-character line.

## Found after the review

- Black shards on taxiway junctions in aerial shots from 2013 on. Taxiways of two eras lay on the same level. Each now has its own level in `modules/mod_airfield.py`. The closest pass (3:24 to 3:29) was rendered again. Smaller spots remain in the preview's other aerial shots.
- Cues 29 and 30 were moved by about a second so that "2025" and "November 2026" appear under those years on the clock.

## Still open

- No building older than the 2024 arcade was checked against photographs.
- The sound has not been listened to.
- "End of 2027" for the river, that work restarted in 2026, and the 5 million passenger target could not be confirmed on the open web. The film words the first as a forecast and no longer says the other two.
