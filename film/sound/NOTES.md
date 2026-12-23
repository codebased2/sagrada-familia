# Sound notes: Cluj airport timelapse, 240 s

Everything in `master.wav` is computed by `score.py` with NumPy and SciPy. There are no samples, no
soundfonts, no downloads and no quoted tune. Nobody has listened to this yet: it was checked with
meters and spectrograms only (see "Known weaknesses"). Please audition it on headphones and on a phone
before it is locked.

## Files

| File | What it is |
|---|---|
| `score.py` | Composition, synthesis and mix. `python3 score.py` (single thread, about 1 minute, 2.7 GB of memory at its peak; the same input gives the same files bit for bit). |
| `master.wav` | Stereo, 48 kHz, 24-bit, 11,520,000 samples per channel = 240.000 s. |
| `music.wav`, `effects.wav` | Stems, same length. They add up to the master exactly (to the last bit or two). |
| `cues.csv` | `start_s, end_s, chapter, heard` for 104 cues; `heard` starts with `music:` or `fx:`. |
| `Sound-check.txt` | ffprobe facts, the ffmpeg `ebur128` summary, the output of `check.py`, level per second. |
| `check.py` | Independent check: length, clipping, stems sum, no silent chapter, every cue inside its chapter. `--cues` lists each cue's level against the other stem. |

Measured on the delivered master: **-15.5 LUFS integrated, true peak -2.6 dBTP, loudness range 13.1 LU.**

## Timing: one clock

`score.py` reads `../timeline.csv` (frames at 24 fps, years, and the optional `via` year points, read the
same way as `clock.py`). Nothing is placed at a typed film time.

- Music phrases are fractions of their chapter and stretch with it (free rhythm, no bar lines in the lead).
- Effects tied to something on screen are placed at the **year** of that event through `when(chapter, year,
  fallback)`, so they move if the clock is re-dated. The years are the ones in `../screen_times.md`.
- Three things the timeline cannot know are named constants at the top: `REWIND_FRAMES = 48` (end of c01),
  `HOLD_SECONDS = 8` (the last chord) and `RAID_YEAR = 1944.70`.
- Proof: `python3 score.py other.csv /some/folder` renders against another clock without touching the
  delivery. A trial with c04 moved 2 s later and made 3 s longer, and the raid moved inside it, put the
  detonations 10.8 s into the new c04 and still passed `check.py`.

Where the effects land now (seconds into the chapter, event from `screen_times.md`):

| Chapter | Effect | At | Event |
|---|---|---|---|
| c02 | biplane, closest point | 13.9 | air service begins, 14.0 |
| c03 | radial airliner, closest point | 12.6 | 1939 building opens, 12.6 |
| c04 | four muffled detonations | 4.6, 5.5, 6.6, 7.7 | bombing, 4.6; near-silence after 10 s (one second at -52 dBFS) |
| c05 | mixer and shovels; tampers; roller | 7.7; 11.6; 14.4 | first concrete runway works, 7.7; old terminal starts, 11.4 |
| c06 | older jet, closest point | 3.1 | international flights resume, 3.1 |
| c07 | vibrating roller; a little water; jet arrival peaks | 4.0; 12.1; 24.9 | runway works, 4.0; first straight bed, 12.1; opening, 25.2 |
| c08 | excavator and gravel end; wind only; excavator again | 9.8; 10.2 to 14.9; 15.2 | works stall, 9.9; resume, 15.2 |
| c09 | crane; first clank; bus doors open | 1.4; 6.8; 23.4 | work starts, 1.4; first yellow columns, 6.8; extension opens, 23.4 |
| c10 | wind only; excavator; water arrives | 0.3 to 6.0; 6.6; 16.4 to 20.0 | no river work in 2025; works resume, 6.6; new course at the chapter's end |
| c11 | river full width; roller; jet lifts off | 0.0; 2.0; 16.8 | new course, 0.0; extension works, 2.0; 3,400 m runway, 16.8 |

## The music

**Motif (the question):** G4 D5 E5 C♯5 D5, then B♭4 A4 with a scoop upward. It stops on the second degree
and does not resolve. **The answer (c11 only):** G4 D5 E5 C♯5 D5, B4 A4 G4.

The idea: the C♯ is the raised fourth of the Transylvanian doină modes, an odd note parked in the middle
of the scale, and it never moves. The notes around it are moved one at a time, like the river bend:

| Chapters | Mode on G | What changed |
|---|---|---|
| c01 to c08 | G A B♭ C♯ D E F (minor with raised fourth) | |
| c09, c10 | G A B C♯ D E F (the "acoustic" scale of Bihor pipes) | B♭ becomes B as the yellow arcade goes up |
| c11 | G A B C♯ D E F♯ (Lydian) | F becomes F♯ (the reed's last note in c10), then G major is held for 8 s |

Doină influence is in the manner only: free rhythm, a grace note from the scale tone below, a quick upper
mordent, a four-note turn into the next note, late vibrato on long notes, phrases that fall away. The
ornaments are computed from the mode (`g`, `m`, `t`, `u`, `f`, `v` suffixes in the phrase strings).

The wry part of the cold open: after the question, two dry plucks answer, G then C♯ (tonic, then the note
that is in the way), and three reversed plucks swell into the cut as the clock rewinds.

### Instruments (all in `score.py`)

- **Reed** (`line('reed', ...)`): a wide conical wooden bore with a single reed, the family of the
  taragot. Up to 30 harmonics, a formant near 500 Hz, even harmonics held back; it brightens as it gets
  louder; glides between notes; breath noise.
- **Pipe** (`line('pipe', ...)`): a small shepherd's flute. Nearly a sine with a little octave and twelfth,
  breath, and a chiff on each attack.
- **Low strings** (`sustain(..., 'str')`): three detuned players per note from a single-cycle table with
  random harmonic phases; top end set per era.
- **Flue pedal** (`sustain(..., 'flue')`): a stopped wooden organ pipe, quiet, from c05 on.
- **Plucked double strings** (`pluck`): two slightly detuned strings over a small box (cobză and țambal are
  the cousins). It plays the slow pulse (c03, c05 to c07, c09) and the running six-note river figure (c08,
  c10, c11).

### Era, room and register

| Chapter | Register and forces | Room | Band and width |
|---|---|---|---|
| c01 | reed at G4, bare fifth in low strings | close, a little hall | full, fairly narrow |
| c02, c03 | pipe at G5, drone on G3-D4, first pulse in c03 | "far": 70 ms pre-delay, hill echo, 3.4 s thin tail, mostly reverb | lows cut to 20 to 30 %, narrow |
| c04 | reed alone, two broken fragments, no pulse, no harmony | "booth": 0.4 s, dull | highs cut to 20 %, almost mono |
| c05 | reed an octave down (G3), no ornaments, pedal, square pulse | "slab": hard slaps, 1.35 s | full lows, soft top |
| c06 | reed back at G4; brightens from 2008 to the second hall | hall | opens up |
| c07 to c10 | reed and pipe in octaves, upper strings, pulse or river figure | hall, 2.9 s | top +1 dB, width 1.3 |
| c11 | the answer; G major held from 232.0 s to the end | hall | width 1.4 |

## The effects

Each is a small physical sketch, not a recording: engines are trains of exhaust pulses with a different
weight per cylinder (7 and 9 for the radials, 6 for the bus, 4 for the excavator, 1 for the concrete
mixer); fly-bys use real pass geometry for Doppler and level; the jet has a moving ground-reflection
notch; gravel is thousands of random impulses through short noise kernels; water is tiny upward-chirping
bubbles that start as single drops; steel uses the bending modes of a free bar plus a bounce; the crane
is gear whine over mains hum with a brake clunk; bus doors are an air-valve hiss and two knocks.

## Mix

Rooms by convolution with generated impulse responses; music set to a reference loudness; music gives way
by up to 4 dB under effects (0.5 s smoothing); sum trimmed to -15.5 LUFS; look-ahead limiter with a
-2.6 dBFS ceiling (deepest reduction 1.3 dB, active 0.5 % of the time). The limiter's gain is applied to
both stems, which is why they add up to the master. To remix: change levels in `compose()` (effect levels
are dBFS RMS in the master, `peak=True` means dBFS peak) or the constants at the top, and run again.

## What is original, what is borrowed

- Original: the motif, all phrases and harmony, the instrument and effect models, the mix.
- Borrowed as general knowledge only: the three modes named above and the manner of doină ornament.
- Read as working examples, not copied: the skill's `organ.py`, `composition.py`, `effects.py` (the idea
  of phrases stretched between two times, and of band-shaped noise for a room) and the archived
  `SevenScore.py` and `Sound.py` (read as text, never run). The skill's organ voluntary is in D and begins
  D E F E F G♯ A; this score is in G with a different contour.

## What a human should listen for

1. 0:04 to 0:11: does the reed read as a warm woodwind or as an organ stop? If organ, raise `breath` and
   `vib` in `REED`.
2. 0:11 to 0:14: the two dry plucks and the reversed swell. It should feel like a raised eyebrow, then a
   rewind. Three small ticks end the swell right on the cut.
3. 0:14 to 0:50: the pipe should sound far away, not just quiet.
4. 0:54 to 0:58: the detonations must be felt more than heard. On a phone they may nearly vanish.
5. 2:18 to 2:20: the jet arrival is cut by the chapter change (the opening is 0.8 s before c08).
6. 2:20 to 2:55: is the river figure heard as flow, or as busy ticking?
7. 3:36 to 3:40 and 3:40 on: water arrives in the last 3.6 s of c10 and is full width at c11.
8. 3:52 to 4:00: the held G major, with the jet lifting off at 3:56.8 underneath. The film ends 3.2 s later.
9. Any pumping when an effect starts (the 4 dB of give in the music).

## Changes from the first brief (director's notes during the work)

- 1944 detonations moved to the raid itself (4.6 s into c04), with engines before and near-silence after.
- Running water is no longer in c08. The river figure in the music carries c08; real water is a trickle in
  c07 (first straight bed), arrives at the very end of c10 under the forecast, and runs through the start
  of c11. The excavators fall silent in the middle of c08.
- Every effect was moved to within a second of its event in `screen_times.md`.
- Added, not in the first brief, all quiet: wind in the stalled or idle stretches (c05 start, c08 middle,
  c10 start) and a far-off roller for the runway extension works in c11. Remove their `fx(...)` lines if
  unwanted.
- Removed: a second pipe phrase late in c02, to leave the biplane alone.

## Known weaknesses

1. **Not auditioned.** Levels, spectra, stereo correlation and timing were measured, but timbre and
   phrasing were never heard. The reed is the biggest risk: static harmonic phases can sound synthetic.
2. **Engines are low.** Bus, excavator, roller and mixer keep most of their energy under 200 Hz even after
   it was halved, and sit 8 to 10 dB under the music. On small speakers they may be reduced to clatter.
3. **Wide dynamics.** c02 to c04 are 8 to 13 LU below the main body (c04 is -27 LUFS by design). After
   platform normalisation the early chapters will be quiet on a phone.
4. **No full rests after c05.** Strings and pedal run through c05 to c11; "patient" is carried by the
   lead's long gaps, not by silence. c10 and c11 are about 1.5 LU hotter than c07 to c09.
5. **Two events sit against a chapter edge.** The c07 jet is cut 0.8 s after its peak, and the c11
   departure has only 6.4 s, so its climb-away fades with the final chord.
6. **Busy moments.** In c05 the third shovel and the tampers overlap (76.5 to 78.6 s); in c08 the first
   excavator and gravel run for 8.8 s without a gap before the stall.
7. Effect tails from the open-air reverb (0.9 s) can ring up to a second past a chapter line; `cues.csv`
   gives the dry extent.
