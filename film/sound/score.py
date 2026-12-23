#!/usr/bin/env python3
"""Blue hour on the airfield | original score and effects for the Cluj airport timelapse.

Everything here is synthesised with NumPy and SciPy: no samples, no soundfonts, no downloads.
Run from this folder:  python3 score.py
Writes master.wav, music.wav, effects.wav (stereo, 48 kHz, 24-bit) and cues.csv.
To try another clock without touching the delivery:  python3 score.py other.csv /some/folder

TIMING. The only clock is ../timeline.csv. Every phrase and effect is placed as a fraction of
its chapter, in seconds from a chapter edge, or at a year on the film's year counter (the
1944 raid, the 2008 brightening, the forecast line after "Tonight"), so if a chapter moves,
stretches or is re-dated, the score follows. The timings that timeline.csv cannot know are
named constants below: the rewind at the end of the cold open, the closing held chord and
the date of the raid.

MUSIC. One motif in G, heard in every era: G4 D5 E5 C#5 D5 | Bb4 A4 (a question that stops on
the second degree). The C# is the raised fourth of the Transylvanian doina modes and it never
moves. The notes around it do, one at a time: Bb becomes B in c09, F becomes F# in c11, and
the last statement finally walks down B4 A4 G4.
"""
import os
for _v in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS', 'NUMEXPR_NUM_THREADS'):
    os.environ[_v] = '1'
import csv, re, sys, time, wave
from functools import lru_cache
from math import pi, log2, floor, ceil
import numpy as np
from scipy import signal
from scipy.ndimage import maximum_filter1d

HERE = os.path.dirname(os.path.abspath(__file__))
TIMELINE = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', 'timeline.csv')
OUT = sys.argv[2] if len(sys.argv) > 2 else HERE
S = 48000                     # sample rate
FPS = 24                      # film frame rate (BRIEF.md)
REWIND_FRAMES = 48            # c01: the last 48 frames rewind to 1917 (BRIEF.md)
HOLD_SECONDS = 8.0            # the held resolution before the last frame
TARGET_LUFS = -15.5           # integrated loudness target (window -16 to -15)
TRUE_PEAK_DB = -2.0           # true peak must stay at or below this
RAID_YEAR = 1944.70           # the bombing of September 1944 (its frame comes from timeline.csv)
MUSIC_REF_LUFS = -14.3        # music stem alone, before effects are added
DUCK_FROM_DB, DUCK_FULL_DB, DUCK_DEPTH_DB = -46., -28., 4.0   # music gives way under effects
T_START = time.time()


def log(*a):
    print('[%6.1fs]' % (time.time() - T_START), *a, flush=True)


# --------------------------------------------------------------------------- the clock
class Chapter:
    def __init__(s, row):
        s.id, s.title = row['id'], row['title']
        s.f0, s.f1 = int(row['first_frame']), int(row['exclusive'])
        s.y0, s.y1 = float(row['year_from']), float(row['year_to'])
        s.start, s.end = s.f0 / FPS, s.f1 / FPS
        s.len = s.end - s.start
        # optional via column: fraction:year points, so a chapter can dwell on its busy years
        mid = [tuple(float(v) for v in p.split(':')) for p in (row.get('via') or '').split(';') if p.strip()]
        s.via = [(0., s.y0)] + mid + [(1., s.y1)]

    def t(s, frac):
        """Seconds on the film clock for a fraction of this chapter."""
        return s.start + frac * s.len

    def frac(s, sec):
        return (sec - s.start) / s.len

    def t_of_year(s, y):
        """Film time at which this chapter's year counter reaches y, or None."""
        for (k0, v0), (k1, v1) in zip(s.via, s.via[1:]):
            if v0 <= y <= v1 and v1 > v0:
                return s.t(k0 + (k1 - k0) * (y - v0) / (v1 - v0))
        return None


with open(TIMELINE, newline='') as fh:
    CHAPTERS = [Chapter(r) for r in csv.DictReader(fh)]
C = {c.id: c for c in CHAPTERS}
need = ['c%02d' % i for i in range(1, 12)]
assert [c.id for c in CHAPTERS] == need, 'score expects chapters c01..c11 in order'
for a, b in zip(CHAPTERS, CHAPTERS[1:]):
    assert a.f1 == b.f0, 'timeline has a gap or overlap at ' + b.id
DUR = CHAPTERS[-1].end
N = int(round(DUR * S))


def t_year(y):
    """Film time at which the year counter passes y (the cold open c01 is skipped)."""
    for c in CHAPTERS[1:]:
        t = c.t_of_year(y)
        if t is not None:
            return t
    raise ValueError('year %s is not on the timeline' % y)


def when(ch, year, fallback):
    """Film time of a dated event that belongs to chapter ch. If a re-dated timeline moves the
    year out of the chapter, fall back to a fraction of the chapter so the cue stays inside."""
    t = ch.t_of_year(year)
    return t if t is not None else ch.t(fallback)


# --------------------------------------------------------------------------- small tools
def db(x):
    return 10 ** (x / 20)


def cosenv(x):
    return .5 - .5 * np.cos(pi * np.clip(x, 0, 1))


def sos(kind, fc, order=2):
    return signal.butter(order, fc, kind, fs=S, output='sos')


def lp(x, f, order=2):
    return signal.sosfilt(sos('lowpass', f, order), x)


def hp(x, f, order=2):
    return signal.sosfilt(sos('highpass', f, order), x)


def bp(x, lo, hi, order=2):
    return signal.sosfilt(sos('bandpass', (lo, min(hi, S * .49)), order), x)


def rms(x):
    return float(np.sqrt(np.mean(np.square(x)) + 1e-20))


def unit_rms(x):
    return x / rms(x)


def unit_peak(x):
    return x / max(float(np.max(np.abs(x))), 1e-9)


def white(n, r):
    return r.standard_normal(n).astype('f4')


def wander(n, rate, r, lo=0., hi=1.):
    """Smooth random curve: one new value every 1/rate seconds, cosine interpolated."""
    p = r.uniform(lo, hi, int(n / S * rate) + 3)
    x = np.arange(n) * (rate / S)
    i = x.astype(np.int64)
    f = x - i
    f = .5 - .5 * np.cos(pi * f)
    return p[i] * (1 - f) + p[i + 1] * f


def edges(n, a=.02, b=.02):
    t = np.arange(n) / S
    return cosenv(t / a) * cosenv((n / S - t) / b)


NOTE = dict(C=0, D=2, E=4, F=5, G=7, A=9, B=11)


def midi(name):
    m = re.fullmatch(r'([A-G])([#b]?)(-?\d)', name)
    return 12 + int(m[3]) * 12 + NOTE[m[1]] + {'': 0, '#': 1, 'b': -1}[m[2]]


def hz(m):
    return 440. * 2 ** ((np.asarray(m, dtype='f8') - 69) / 12)


# The three modes of the film, as pitch classes. C# (1) is in all of them.
DOR4 = (7, 9, 10, 1, 2, 4, 5)     # G A Bb C# D E F   minor with the raised fourth
ACOU = (7, 9, 11, 1, 2, 4, 5)     # G A B  C# D E F   the "acoustic" scale of Bihor pipes
LYDI = (7, 9, 11, 1, 2, 4, 6)     # G A B  C# D E F#  open and bright


def neighbour(p, mode, d):
    q = p + d
    while q % 12 not in mode:
        q += d
    return q


# --------------------------------------------------------------------------- buses and cues
MUSIC_BUSES = ('dry', 'far', 'booth', 'slab', 'hall')
FX_BUSES = ('fx', 'air')
BUS = {k: np.zeros((N, 2), 'f4') for k in MUSIC_BUSES + FX_BUSES}
CUES = []
STAT = {}                     # dry energy per (voice, chapter): a balance table for the log


def cue(ch, t0, t1, text):
    t1 = min(t1, ch.end)
    assert ch.start - 1e-6 <= t0 < t1 <= ch.end + 1e-6, (ch.id, t0, t1, text)
    CUES.append((t0, t1, ch.id, text))


def place(x, t, mix, pan=0., tag=None):
    """Add mono or stereo x at time t to the buses named in mix = {bus: gain}."""
    j = int(round(t * S))
    if tag:
        cid = next((c.id for c in CHAPTERS if c.start <= t + len(x) / S / 2 < c.end), CHAPTERS[-1].id)
        g0 = mix.get('dry', mix.get('fx', 1.)) or max(mix.values())
        STAT[tag, cid] = STAT.get((tag, cid), 0.) + float(np.sum(np.square(x, dtype='f8'))) * g0 * g0
    if x.ndim == 1:
        g = np.sqrt(np.clip([(1 - pan) / 2, (1 + pan) / 2], 0, 1)) * 1.41421
        x = x[:, None] * g[None, :]
    a = max(0, -j)
    L = min(len(x), N - j)
    if L <= a:
        return
    for name, gain in mix.items():
        if gain:
            BUS[name][j + a:j + L] += (x[a:L] * gain).astype('f4')


def pan_curve(x, p):
    """Mono x with a moving pan p(t) in [-1, 1] -> stereo."""
    p = np.clip(p, -1, 1)
    return np.stack([x * np.sqrt((1 - p) / 2), x * np.sqrt((1 + p) / 2)], 1) * 1.41421


# =========================================================================== instruments
# ---- lead voices: one monophonic line with glides, grace notes, turns and a late vibrato
LOGF = np.linspace(log2(40), log2(18000), 512)


def formant_table(peaks, tilt_from, tilt_db_oct):
    f = 2 ** LOGF
    g = np.zeros_like(f)
    for fc, bw, gain in peaks:
        g += gain * np.exp(-.5 * ((f - fc) / bw) ** 2)
    g -= tilt_db_oct * np.maximum(0, np.log2(f / tilt_from))
    return 10 ** (g / 20)


# The reed: a wide conical wooden bore played with a single reed (the family of the taragot).
# All harmonics, a strong woody formant near 500 Hz, and a tone that brightens as it gets loud.
REED = dict(form=formant_table([(480, 190, 7.), (1250, 360, 4.5), (2650, 600, 2.5)], 1500, 9.5),
            tilt_soft=2.15, tilt_gain=.95, even=.72, nmax=30, vib=17., vib_rate=5.1, glide=.014,
            breath=.03, level=.1)
# The pipe: a small end-blown shepherd's flute. Nearly a sine, with breath and a chiff.
PIPE = dict(vib=9., vib_rate=4.6, glide=.008, breath=.11, level=.085)

TOKEN = re.compile(r'(-|[A-G][#b]?\d)(?::([\d.]+))?([a-zA-Z]*)')


def parse(pattern, shift=0):
    out = []
    for tok in pattern.split():
        m = TOKEN.fullmatch(tok)
        assert m, tok
        out.append((None if m[1] == '-' else midi(m[1]) + shift, float(m[2] or 1), m[3]))
    return out


def line(inst, ch, f0, f1, pattern, vel=.8, mode=DOR4, pan=0., mix=None, shift=0, text='',
         seed=0, t_abs=None, reg=True):
    """Play a free-rhythm phrase. The pattern's relative lengths are stretched to fit
    [ch.t(f0), ch.t(f1)], so there is no bar line anywhere in a lead part.

    Suffix letters after a length:  g/G grace note from below/above   m/w upper/lower mordent
    t turn into the next note   u scoop up at the end (a question)   f fall away   v wide vibrato
    """
    T0, T1 = t_abs if t_abs else (ch.t(f0), ch.t(f1))
    toks = parse(pattern, shift)
    unit = (T1 - T0) / sum(w for _, w, _ in toks)
    r = np.random.default_rng(9000 + seed + int(T0 * 1000))
    par = REED if inst == 'reed' else PIPE
    pre, post = .12, .35
    n = int((T1 - T0 + pre + post) * S)
    t = np.arange(n) / S - pre                        # time from phrase start
    ev_t, ev_p = [-pre], [next(p for p, _, _ in toks if p is not None)]
    lev_t, lev_v = [-pre], [0.]
    on_t = [-pre]
    cents = np.zeros(n)
    shade = np.ones(n)
    vibmul = np.ones(n)
    a = 0.
    for p, w, flags in toks:
        d = w * unit
        b = a + d
        if p is None:
            lev_t.append(a); lev_v.append(0.)
            a = b
            continue
        on_t.append(a)
        up, dn = neighbour(p, mode, 1), neighbour(p, mode, -1)
        gr = min(.065, d * .25)
        if 'g' in flags:
            ev_t += [a, a + gr]; ev_p += [dn, p]
        elif 'G' in flags:
            ev_t += [a, a + gr]; ev_p += [up, p]
        else:
            ev_t.append(a); ev_p.append(p)
        if 'm' in flags and d > .35:
            ev_t += [a + .085, a + .17]; ev_p += [up, p]
        if 'w' in flags and d > .35:
            ev_t += [a + .085, a + .17]; ev_p += [dn, p]
        if 't' in flags:
            q = min(.09, d / 7)
            ev_t += [b - 4 * q, b - 3 * q, b - 2 * q, b - q]; ev_p += [up, p, dn, p]
        lev_t.append(a); lev_v.append(1.)
        sel = (t >= a) & (t < b)
        x = (t[sel] - a) / d
        if d > .9:
            shade[sel] *= .86 + .2 * np.sin(pi * x)            # each long note swells and fades
        if 'u' in flags:
            y = np.clip((x - .62) / .38, 0, 1)
            cents[sel] += 95 * y ** 2
            shade[sel] *= 1 - .75 * y ** 2
        if 'f' in flags:
            y = np.clip((x - .5) / .5, 0, 1)
            cents[sel] -= 170 * y ** 2
            shade[sel] *= (1 - y) ** 1.2
        if 'v' in flags:
            vibmul[sel] = 1.6
        a = b
    lev_t.append(a); lev_v.append(0.)
    ev_t, ev_p = np.array(ev_t), np.array(ev_p, 'f8')
    pitch = ev_p[np.clip(np.searchsorted(ev_t, t, 'right') - 1, 0, len(ev_p) - 1)]
    k = np.exp(-1 / (par['glide'] * S))
    pitch = signal.lfilter([1 - k], [1, -k], pitch, zi=[pitch[0] * k])[0]   # portamento
    level = np.array(lev_v)[np.clip(np.searchsorted(lev_t, t, 'right') - 1, 0, len(lev_v) - 1)]
    for o in on_t[2:]:                                       # a small catch between slurred notes
        level *= 1 - .2 * np.exp(-.5 * ((t - o) / .018) ** 2)
    w = np.hanning(int(.11 * S))
    level = signal.oaconvolve(level, w / w.sum(), 'same')
    X = np.clip(t / (T1 - T0), 0, 1)
    amp = np.clip(level * shade * (.8 + .2 * np.sin(pi * X ** .9)), 0, None)
    onset = np.array(on_t)[np.clip(np.searchsorted(on_t, t, 'right') - 1, 0, len(on_t) - 1)]
    age = t - onset
    depth = par['vib'] * cosenv((age - .3) / .5) * vibmul
    rate = par['vib_rate'] * (1 + .07 * (wander(n, .5, r) - .5))
    vph = 2 * pi * np.cumsum(rate) / S
    cents = cents + depth * np.sin(vph) + 9 * (wander(n, .8, r) - .5)
    f = hz(pitch + cents / 100)
    ph = 2 * pi * np.cumsum(f) / S
    amp = amp * (1 + .0025 * depth * np.sin(vph + 1.1))
    if inst == 'reed':
        logf = np.log2(f)
        nmax = int(min(par['nmax'], floor(15000 / f.max())))
        tilt = par['tilt_soft'] - par['tilt_gain'] * np.clip(amp, 0, 1.2) * (.55 + .45 * vel)
        y = np.zeros(n)
        for h in range(1, nmax + 1):
            g = np.exp(-np.log(h) * tilt) * np.interp(logf + log2(h), LOGF, par['form'])
            if h % 2 == 0:
                g = g * par['even']
            y += g * np.sin(h * ph + r.uniform(0, 2 * pi))
        y = unit_rms(y) * amp
        y += unit_rms(bp(white(n, r), 700, 5200, 1)) * amp ** 1.5 * par['breath']
    else:
        y = np.sin(ph) + (.1 + .16 * amp) * np.sin(2 * ph + 1.) + .07 * amp * np.sin(3 * ph + 2.)
        y += .02 * np.sin(4 * ph) + .008 * np.sin(5 * ph + .5)
        y = y * amp * .7
        chiff = sum(np.exp(-np.clip(t - o, 0, 9) / .035) * (t >= o) for o in on_t[1:])
        air = unit_rms(bp(white(n, r), min(f.mean() * 1.3, 3000), 9000, 1))
        y += air * amp * par['breath'] * (.55 + 1.6 * chiff) * .7
    y = (y * par['level'] * vel).astype('f4')
    place(y, T0 - pre, mix or {'dry': 1., 'hall': .3}, pan, tag=inst)
    if reg and text:
        cue(ch, T0, T1, 'music: ' + text)


# ---- sustained voices: low strings and a soft flue pedal, read from single-cycle tables
TABLE_N = 2048


@lru_cache(None)
def table(kind, m, bright):
    """One cycle for MIDI note m. Random phases keep the wave flat and far from clipping."""
    r = np.random.default_rng(m * 131 + int(bright * 100) + (7 if kind == 'str' else 3))
    f0 = float(hz(m))
    a = np.arange(TABLE_N) / TABLE_N * 2 * pi
    y = np.zeros(TABLE_N)
    if kind == 'str':
        # A bowed-string section: sawtooth roll-off, two body bumps, top set by the era.
        fc = 500 + 5200 * bright ** 1.6
        for h in range(1, int(min(60, 14000 / f0)) + 1):
            fh = f0 * h
            g = h ** -1.05 / (1 + (fh / fc) ** 2)
            g *= 1 + .9 * np.exp(-.5 * ((fh - 290) / 90) ** 2) + .6 * np.exp(-.5 * ((fh - 980) / 300) ** 2)
            y += g * np.sin(h * a + r.uniform(0, 2 * pi))
    else:
        # A stopped wooden flue: fundamental, a little octave, a little twelfth.
        for h, g in enumerate([1, .16, .30, .05, .09, .02, .03], 1):
            y += g * np.sin(h * a + r.uniform(0, 2 * pi))
    y = unit_rms(y)
    return np.append(y, y[0])


TGRID = np.arange(TABLE_N + 1) / TABLE_N


def sustain(t0, t1, pitches, vel, bright=.5, kind='str', atk=1.3, rel=1.8, mix=None,
            width=.7, seed=0):
    d = t1 - t0 + rel
    n = int(d * S)
    t = np.arange(n) / S
    env = cosenv(t / atk) * cosenv((d - t) / rel)
    out = np.zeros((n, 2))
    r = np.random.default_rng(4000 + seed + int(t0 * 97))
    voices = 3 if kind == 'str' else 2
    for m in pitches:
        tb = table(kind, m, round(bright, 2))
        f0 = float(hz(m))
        for v in range(voices):
            det = r.normal(0, 5.) if kind == 'str' else r.normal(0, 1.5)
            drift = 1 + (det + 4 * (wander(n, .3, r) - .5)) / 1731.
            ph = np.cumsum(f0 * drift) / S + r.uniform()
            y = np.interp(ph % 1., TGRID, tb)
            if kind == 'str':
                y *= .75 + .5 * wander(n, .45, r)           # players never bow together
            p = r.uniform(-width, width)
            # the section leans on its middle, not its bass; the flue pedal is nearly flat
            g = (np.clip((f0 / 196.) ** .3, .55, 1.25) if kind == 'str' else (60. / max(f0, 60)) ** .12) / np.sqrt(voices)
            out[:, 0] += y * g * np.sqrt((1 - p) / 2)
            out[:, 1] += y * g * np.sqrt((1 + p) / 2)
    out *= (env * vel * .055)[:, None]
    place(out.astype('f4'), t0, mix or {'dry': 1., 'hall': .4}, tag='strings' if kind == 'str' else 'pedal')


# ---- plucked/struck double strings: the slow pulse and the flowing river figure
@lru_cache(None)
def pluck_wave(m, bright):
    """A hammered pair of strings over a small wooden box (cobza and tambal are the cousins)."""
    r = np.random.default_rng(m * 17 + int(bright * 50))
    f0 = float(hz(m))
    tau1 = 1.5 * (196. / f0) ** .35
    n = int(min(3.2, tau1 * 3.2) * S)
    t = np.arange(n) / S
    y = np.zeros(n)
    for course in (-.0011, .0013):
        for h in range(1, int(min(14, 12000 / f0)) + 1):
            fh = f0 * h * np.sqrt(1 + .00035 * h * h) * (1 + course)
            g = h ** -.85 * np.exp(-h / (2.5 + 9 * bright)) * abs(np.sin(h * pi * .19)) ** .6
            g *= 1 + .8 * np.exp(-.5 * ((fh - 260) / 90) ** 2)
            y += g * np.sin(2 * pi * fh * t + r.uniform(0, 2 * pi)) * np.exp(-t * (1 + .42 * (h - 1)) / tau1)
    y += unit_rms(bp(white(n, r), 500, 3000 + 4000 * bright, 1)) * np.exp(-t / .006) * rms(y[:2000]) * .8
    y *= cosenv(t / .0015) * cosenv((n / S - t) / .05)
    return unit_peak(y).astype('f4')


def pluck(t, m, vel, bright=.5, pan=0., mix=None, reverse=False, end_at=None):
    y = pluck_wave(int(m), round(bright, 1))
    if reverse:                        # used once: the rewind to 1917
        y = y[::-1][-int(1.9 * S):]
        y = y * edges(len(y), .6, .012)
        t = end_at - len(y) / S
    place(y * vel * .22, t, mix or {'dry': 1., 'hall': .25}, pan, tag='pluck')


# ---- harmony helpers
CHORD = {
    'Gm': 'G2 D3 Bb3 D4', 'Gm5': 'G2 D3 G3', 'A/G': 'G2 E3 A3 C#4', 'Bb': 'Bb2 F3 Bb3 D4',
    'C': 'C3 G3 C4 E4', 'Dm': 'D3 A3 D4 F4', 'Dm/F': 'F2 D3 A3 D4', 'A': 'A2 E3 A3 C#4',
    'A/E': 'E2 C#3 A3 E4', 'A/C#': 'C#3 A3 E4 A4', 'G': 'G2 D3 G3 B3 D4', 'G/B': 'B2 G3 D4 G4',
    'Em': 'E2 B2 G3 B3 E4', 'G5hi': 'G3 D4 G4', 'Bbhi': 'Bb3 D4 F4', 'Ahi': 'A3 C#4 E4', 'D': 'D3 A3 D4 F#4', 'D/F#': 'F#2 D3 A3 D4', 'Bb/D': 'D3 Bb3 D4 F4',
}


def spans(t0, t1, prog):
    items = [(c.split(':')[0], float((c.split(':') + ['1'])[1])) for c in prog.split()]
    u = (t1 - t0) / sum(w for _, w in items)
    out, a = [], t0
    for name, w in items:
        out.append((a, a + w * u, [midi(x) for x in CHORD[name].split()], name))
        a += w * u
    return out


def strings(ch, f0, f1, prog, vel, bright, mix, text, high=0., atk=1.3, rel=1.8, width=.7):
    """Low strings under a chord progression. high > 0 adds the upper octave (the bright years)."""
    for a, b, ps, _ in spans(ch.t(f0), ch.t(f1), prog):
        sustain(a, b, ps, vel, bright, 'str', atk, rel, mix, width)
        if high:
            sustain(a, b, [p + 12 for p in ps[-2:]] + [ps[1] + 24], vel * high, min(1, bright + .2),
                    'str', atk * 1.2, rel, mix, min(1, width + .25), seed=5)
    cue(ch, ch.t(f0), ch.t(f1), 'music: ' + text)


def pedal(ch, f0, f1, prog, vel, mix, text):
    for a, b, ps, _ in spans(ch.t(f0), ch.t(f1), prog):
        sustain(a, b, [ps[0]], vel, .5, 'flue', .35, .7, mix, .2)
        sustain(a, b, [ps[0] - 12], vel * .3, .5, 'flue', .35, .7, mix, .2, seed=2)
    cue(ch, ch.t(f0), ch.t(f1), 'music: ' + text)


def pulse(ch, f0, f1, prog, period, vel, bright, mix, text, lift=False):
    """The slow pulse. A whole number of beats is fitted to each chord, near the nominal period."""
    r = np.random.default_rng(int(ch.f0) + 77)
    for a, b, ps, _ in spans(ch.t(f0), ch.t(f1), prog):
        k = max(1, int(round((b - a) / period)))
        step = (b - a) / k
        for i in range(k):
            t = a + i * step + r.uniform(0, .012)
            pluck(t, ps[0] + 12 if i % 2 == 0 else ps[1], vel * (1. if i % 2 == 0 else .72), bright,
                  -.12 if i % 2 == 0 else .14, mix)
            if lift:                                  # an upbeat on the next chord tone
                pluck(t + step * .5, ps[2] + (0 if i % 2 else 12), vel * .45, bright, .3, mix)
    cue(ch, ch.t(f0), ch.t(f1), 'music: ' + text)


def flow(ch, f0, f1, prog, step, vel, bright, mix, text, swell=(0., 1., 1.)):
    """Running six-note figure for the river. Bars of six are fitted to every chord."""
    r = np.random.default_rng(int(ch.f0) + 99)
    T0, T1 = ch.t(f0), ch.t(f1)
    shapes = ([0, 2, 3, 5, 4, 2], [0, 3, 2, 4, 5, 3], [1, 2, 4, 3, 5, 4])
    bar = 0
    for a, b, ps, _ in spans(T0, T1, prog):
        tones = sorted(set(ps + [p + 12 for p in ps[1:]]))
        tones = [p + 12 for p in tones if 43 <= p + 12 <= 84][:6]
        while len(tones) < 6:
            tones.append(tones[-3] + 12)
        bars = max(1, int(round((b - a) / (6 * step))))
        st = (b - a) / (6 * bars)
        for j in range(bars):
            sh = shapes[bar % 3]
            bar += 1
            for i in range(6):
                t = a + (j * 6 + i) * st
                x = (t - T0) / (T1 - T0)
                g = np.interp(x, [0, .5, 1], swell) * (1. if i in (0, 3) else .68) * r.uniform(.85, 1.1)
                pluck(t + r.uniform(0, .01), tones[sh[i]], vel * g, bright, .5 * np.sin(i * 1.05 + bar), mix)
    cue(ch, T0, T1, 'music: ' + text)


# =========================================================================== rooms
def make_ir(rt, pre, seed, bands, early=(), top=9000):
    """Stereo impulse response: shaped noise per band plus a few discrete reflections.
    The tail is scaled so a steady sound between 200 Hz and 2 kHz comes back at its own level
    (send gains are then real wet/dry ratios), and left and right share part of the tail and
    the sign of every reflection, so the room still adds up in mono."""
    L = int(S * (pre + rt * 1.25))
    t = np.arange(L) / S
    out = np.zeros((L, 2))
    common = np.random.default_rng(seed + 7).standard_normal(L)
    signs = np.random.default_rng(seed + 8).choice([-1, 1], len(early))
    for c in (0, 1):
        r = np.random.default_rng(seed + c)
        nz = .8 * r.standard_normal(L) + .6 * common
        ir = np.zeros(L)
        for lo, hi, ratio, gain in bands:
            ir += bp(nz, lo, hi, 2) * np.exp(-6.91 * t / (rt * ratio)) * gain
        ir *= cosenv(t / .035)
        H = np.abs(np.fft.rfft(ir)) ** 2
        fr = np.fft.rfftfreq(L, 1 / S)
        ir = ir / np.sqrt(H[(fr > 200) & (fr < 2000)].mean())
        for (dt, g), sg in zip(early, signs):
            ir[int((dt * (1 + .06 * (c - .5)) + r.uniform(0, .002)) * S)] += g * sg
        ir = lp(ir, top)
        j = int(pre * S)
        out[j:, c] = ir[:L - j]
    return out


BANDS_WARM = [(70, 260, 1.1, .7), (260, 1100, 1., 1.), (1100, 4200, .72, .75), (4200, 12000, .42, .4)]
BANDS_THIN = [(250, 900, 1., .7), (900, 3600, .85, 1.), (3600, 9000, .5, .5)]
BANDS_HARD = [(80, 300, 1.25, 1.), (300, 1200, 1., 1.), (1200, 5000, .6, .6)]
ROOMS = {
    # the valley: the player is far off; one echo off the hill, then a long thin tail
    'far': dict(rt=3.4, pre=.07, seed=11, bands=BANDS_THIN, early=[(.31, .28), (.52, .16)], top=6500, gain=1.),
    # 1944: a small closed room, almost no air
    'booth': dict(rt=.4, pre=.004, seed=21, bands=BANDS_HARD, early=[(.011, .3), (.019, .2)], top=4200, gain=.8),
    # the concrete years: hard parallel walls, slap and a boxy tail
    'slab': dict(rt=1.35, pre=.012, seed=31, bands=BANDS_HARD, early=[(.023, .4), (.041, .3), (.067, .25), (.11, .15)], top=7000, gain=.9),
    # 2008 on: a wide bright hall
    'hall': dict(rt=2.9, pre=.028, seed=41, bands=BANDS_WARM, early=[(.019, .22), (.033, .18), (.057, .13), (.083, .1)], top=11500, gain=1.),
    # open air for the effects: a short slap off the terminal wall
    'air': dict(rt=.9, pre=.02, seed=51, bands=BANDS_WARM, early=[(.06, .3), (.14, .18), (.23, .1)], top=6000, gain=1.),
}


def wet(name):
    p = dict(ROOMS[name])
    gain = p.pop('gain')
    ir = make_ir(**p)
    x = BUS[name]
    out = np.zeros_like(x)
    for c in (0, 1):
        out[:, c] = signal.oaconvolve(.75 * x[:, c] + .25 * x[:, 1 - c], ir[:, c])[:N] * gain
    return out


# =========================================================================== effects
def pulses(f, cyl, rough, r, decay=6., ring=2.):
    """An engine as a train of exhaust pulses. Each cylinder has its own weight, so the
    wave has the lumpy sub-rhythm of a real engine instead of a clean buzz."""
    ph = np.cumsum(f) / S
    k = ph.astype(np.int64)
    fr = ph - k
    pat = r.uniform(1 - rough, 1 + rough, cyl)
    jit = r.uniform(1 - .5 * rough, 1 + .5 * rough, int(k[-1]) + 2)
    return pat[k % cyl] * jit[k] * np.exp(-fr * decay) * np.sin(2 * pi * fr * ring)


def grains(n, dens, r, lo=700, hi=5000, sizes=(.004, .02), kinds=6):
    """Many small stones: random impulses through a handful of short noisy kernels."""
    hit = (r.random(n) < dens / S) * r.uniform(.15, 1, n) ** 2
    pick = r.integers(0, kinds, n)
    out = np.zeros(n)
    for k in range(kinds):
        L = int(.05 * S)
        t = np.arange(L) / S
        a = r.uniform(lo, lo * 2.5)
        ker = bp(r.standard_normal(L), a, min(hi, a * r.uniform(2.5, 5)), 1) * np.exp(-t / r.uniform(*sizes))
        out += signal.oaconvolve(hit * (pick == k), ker)[:n]
    return out


def flyby(n, v, d0, at):
    """Geometry of a straight pass: distance, along-track position and Doppler factor."""
    tc = np.arange(n) / S - n / S * at
    x = v * tc
    rr = np.sqrt(d0 * d0 + x * x)
    return tc, x, rr, 1 / (1 + (v * x / rr) / 343.)


def wind(dur, r, grass=1.):
    """Wind over grass: a low body that gusts, and a dry hiss in the blades that follows it."""
    n = int(dur * S)
    out = np.zeros((n, 2))
    gust = wander(n, .28, r) ** 1.6
    for c in (0, 1):
        g = .35 + .65 * (.7 * gust + .3 * wander(n, .5, r))
        body = unit_rms(bp(white(n, r), 90, 430, 1)) * g
        mid = unit_rms(bp(white(n, r), 380, 1500, 1)) * g ** 1.5 * .32
        blades = unit_rms(bp(white(n, r), 2600, 8200, 1)) * g ** 2 * (.45 + .55 * wander(n, 2.3, r)) * .2 * grass
        out[:, c] = body + mid + blades
    return out * edges(n, min(2.5, dur * .25), min(3., dur * .3))[:, None]


def radial_pass(dur, r, rpm=1650, cyl=7, v=42., d0=55., blades=2, at=.5, direction=1):
    """A radial-engined aeroplane flying past: uneven exhaust bark, a two-blade propeller,
    the pitch dropping as it goes by."""
    n = int(dur * S)
    tc, x, rr, dop = flyby(n, v, d0, at)
    wob = 1 + .012 * (wander(n, .6, r) - .5)
    eng = pulses(rpm / 60 * cyl / 2 * dop * wob, cyl, .4, r, 5., 1.5)
    eng = bp(eng, 70, 1900, 1) + 1.4 * bp(eng, 150, 270, 1)
    pp = 2 * pi * np.cumsum(rpm / 60 * blades * dop * wob) / S
    prop = np.sin(pp) + .5 * np.sin(2 * pp + .4) + .28 * np.sin(3 * pp + 1.3)
    wash = unit_rms(bp(white(n, r), 260, 2600, 1)) * (.6 + .4 * np.sin(pp))
    sig = unit_rms(eng) + .45 * unit_rms(prop) + .22 * wash
    near = (d0 / rr) ** 1.5
    sig = lp(sig, 650) * (1 - near) + sig * near          # the air takes the top off at a distance
    sig *= (d0 / rr) * edges(n, dur * .22, dur * .3)
    return pan_curve(sig, np.tanh(x / (3 * d0)) * .85 * direction)


def bombers(dur, r):
    """A formation very far away: several unsynchronised engines beating against each other."""
    n = int(dur * S)
    out = np.zeros((n, 2))
    for e in range(7):
        f = r.uniform(74, 99) * (1 + .006 * (wander(n, .2, r) - .5))
        ph = 2 * pi * np.cumsum(f) / S
        y = sum(np.sin(h * ph + r.uniform(0, 6)) / h ** 1.3 for h in range(1, 6)) * (.6 + .4 * wander(n, .35, r))
        p = r.uniform(-.7, .7)
        out[:, 0] += y * np.sqrt((1 - p) / 2)
        out[:, 1] += y * np.sqrt((1 + p) / 2)
    out = lp(out.T, 270).T
    return out * (cosenv(np.arange(n) / S / (dur * .4)) * cosenv((dur - np.arange(n) / S) / (dur * .45)))[:, None]


def detonation(dur, r):
    """A detonation heard through distance and ground: a soft thud, a slower rumble, an echo."""
    n = int(dur * S)
    t = np.arange(n) / S
    y = unit_rms(bp(white(n, r), 30, 95, 2)) * np.exp(-t / .5)
    y += .55 * unit_rms(bp(white(n, r), 90, 330, 1)) * np.exp(-t / .24)
    y += .3 * unit_rms(bp(white(n, r), 25, 70, 2)) * np.exp(-t / 1.2)
    y *= cosenv(t / .03)
    j = int(.43 * S)
    y[j:] += .33 * lp(y, 160)[:n - j]
    return lp(y, 300, 4) * edges(n, .002, .5)


def mixer(dur, r):
    """A drum concrete mixer: a one-cylinder motor putting away, wet aggregate turning over."""
    n = int(dur * S)
    t = np.arange(n) / S
    turn = np.abs(np.sin(2 * pi * .23 * t + .4))
    stones = grains(n, 260 * (.2 + .8 * turn ** 2), r, 320, 2600, (.006, .03))
    drum = unit_rms(bp(white(n, r), 45, 150, 1)) * (.7 + .3 * turn)
    motor = lp(pulses(np.full(n, 11.6) * (1 + .02 * (wander(n, 1., r) - .5)), 1, .25, r, 9., 3.), 520)
    return (unit_rms(stones) * .8 + drum * .5 + unit_rms(motor) * .75) * edges(n, 1.2, 1.5)


def shovel(dur, r):
    """A shovel pushed into wet concrete and the load slapped down."""
    n = int(dur * S)
    t = np.arange(n) / S
    push = .34
    y = unit_rms(bp(white(n, r), 900, 6500, 1)) * cosenv(t / push) ** 2 * (t < push + .03) * cosenv((push + .03 - t) / .03)
    y += .5 * unit_rms(grains(n, 900 * (t < push), r, 1200, 6000, (.002, .008)) + 1e-9) * .4
    slap = unit_rms(bp(white(n, r), 70, 420, 1)) * np.exp(-np.clip(t - .62, 0, 9) / .06) * (t > .62)
    return (y + 1.5 * slap) * edges(n, .003, .05)


def thud(dur, r):
    """A hand tamper coming down on a fresh slab."""
    n = int(dur * S)
    t = np.arange(n) / S
    y = unit_rms(bp(white(n, r), 50, 190, 2)) * np.exp(-t / .07) + .25 * unit_rms(bp(white(n, r), 500, 2500, 1)) * np.exp(-t / .012)
    return y * edges(n, .002, .05)


def roller(dur, r, vibro=False):
    """A road roller: slow diesel, steel drum crushing gravel. From 2010 the drum vibrates."""
    n = int(dur * S)
    t = np.arange(n) / S
    eng = lp(pulses(np.full(n, 31. if vibro else 15.5) * (1 + .03 * (wander(n, .7, r) - .5)), 3, .3, r, 5., 2.), 420)
    drum = unit_rms(bp(white(n, r), 30, 95, 1)) * (.6 + .4 * wander(n, 1.3, r))
    crunch = unit_rms(grains(n, 700 * (.5 + .5 * wander(n, 1.1, r)), r, 700, 4200, (.003, .012)))
    y = unit_rms(eng) * .9 + drum * .55 + crunch * .42
    if vibro:
        y += .5 * (np.sin(2 * pi * 43 * t) + .5 * np.sin(2 * pi * 86 * t + 1)) * (.7 + .3 * wander(n, 3., r))
    y *= edges(n, dur * .28, dur * .32)
    return pan_curve(y, np.linspace(-.55, .35, n))


def jet_pass(dur, r, old=True, at=.45, direction=1, fout=None):
    """A jet going over: whine first, then the roar arriving late and rolling away. The moving
    notch is the reflection off the ground. 1970s engines whine and crackle; modern ones hush."""
    n = int(dur * S)
    tc, x, rr, dop = flyby(n, 105., 260., at)
    scale = dur / 9.
    near = lambda shift, wide: 1 / (1 + ((tc - shift * scale) / (wide * scale)) ** 2)
    low = unit_rms(bp(white(n, r), 60, 700, 1)) * near(.9, 1.9) ** .7
    mid = unit_rms(bp(white(n, r), 450, 2600, 1)) * near(.35, 1.3) * .6
    top = unit_rms(bp(white(n, r), 2200, 8000, 1)) * near(0., .8) ** 1.5 * (.3 if old else .16)
    y = low + mid + top
    if old:
        y *= 1 + .5 * unit_rms(lp(white(n, r), 55)) * near(.9, 1.6)      # crackle in the exhaust
    wp = 2 * pi * np.cumsum(dop * (1 + .004 * (wander(n, 2., r) - .5))) / S
    whine = sum(g * np.sin(fq * wp + i) for i, (fq, g) in enumerate([(2150, 1.), (2890, .6), (4300, .35)]))
    y += whine * near(-.6, 1.1) ** 1.3 * (.05 if old else .016)
    delay = (.35 + 3. * np.abs(tc) / (np.abs(tc) + 2.2)) * 1e-3 * S
    idx = np.arange(n) - delay
    y = y + .4 * np.interp(idx, np.arange(n), y)
    y *= edges(n, dur * .18, fout or dur * .3)
    return pan_curve(y, np.tanh(tc / (2.6 * scale)) * .8 * direction)


def jet_departure(dur, r, rot=.3):
    """A soft take-off seen from the terminal: engines spool up, the roll, lift-off at the
    fraction rot, then the climb away while the air filters out everything but the low roar."""
    n = int(dur * S)
    t = np.arange(n) / S
    x = t / dur
    power = cosenv(x / (rot * .8))
    away = np.clip((x - rot) / (1 - rot), 0, 1)
    nz = white(n, r)
    full = unit_rms(lp(bp(nz, 70, 2400, 1), 1500))
    far = unit_rms(bp(nz, 55, 520, 1))
    roar = full * (1 - away) ** 2 + far * (1 - (1 - away) ** 2)
    roar *= power * (1 - .86 * away ** .7)
    sp = 2 * pi * np.cumsum(1500 + 1500 * power * (1 - .12 * away)) / S
    whine = (np.sin(sp) + .5 * np.sin(1.34 * sp + 1)) * power * (1 - away) ** 3 * .012
    y = (roar + whine) * edges(n, .4, dur * .3)
    return pan_curve(y, -.35 + 1.15 * x ** 1.5)


def excavator(dur, r):
    """An excavator through one dig: idle, revs under load with the hydraulics singing,
    the bucket scraping through gravel, swing, idle."""
    n = int(dur * S)
    x = np.arange(n) / n
    load = np.interp(x, [0, .12, .2, .52, .6, .7, .78, .9, 1], [0, 0, 1, .9, .25, .3, .8, .1, 0])
    load = lp(load, 3.)
    eng = pulses(24 + 15 * load + .6 * (wander(n, 2., r) - .5), 4, .32, r, 5., 2.)
    body = bp(eng, 40, 750, 1)
    clatter = unit_rms(bp(white(n, r), 900, 3300, 1)) * np.abs(eng) ** 1.5
    hp_ = 2 * pi * np.cumsum(520 + 380 * load) / S + 2.2 * lp(white(n, r), 30) * 8
    hyd = (np.sin(hp_) + .4 * np.sin(2.02 * hp_)) * load ** 1.5
    dig = np.clip((x - .2) / .3, 0, 1) * (x < .52)
    scrape = unit_rms(bp(white(n, r), 260, 2300, 1)) * np.sin(pi * dig) ** 2 * (.6 + .4 * wander(n, 9., r))
    y = unit_rms(body) + .42 * unit_rms(clatter) + .17 * hyd + .55 * scrape
    return y * edges(n, dur * .1, dur * .14)


def gravel(dur, r):
    """A bucket of river gravel tipped out: a rush that thins to a few last stones."""
    n = int(dur * S)
    x = np.arange(n) / n
    dens = 2600 * np.interp(x, [0, .08, .35, .7, 1], [0, 1, .8, .2, 0]) ** 1.5
    y = grains(n, dens, r, 600, 5200, (.003, .016), 8) + .5 * grains(n, dens * .1, r, 180, 900, (.01, .04), 3)
    return y * edges(n, .01, .1)


def water(dur, r, start=.0, fin=.3, fout=None):
    """Running water finding a channel: single drops, then a trickle on one side, then a
    stream across the whole picture. Each bubble is a tiny sine that chirps upward."""
    n = int(dur * S)
    x = np.arange(n) / n
    out = np.zeros((n, 2))
    for c, lag in ((0, 0.), (1, .22)):
        grow = np.clip((x - lag * (1 - start)) / (1 - lag * (1 - start) + 1e-9), 0, 1) * (1 - start) + start
        dens = 4 + 190 * grow ** 2.2
        hit = (r.random(n) < dens / S) * r.uniform(.2, 1, n) ** 1.5
        pick = r.integers(0, 26, n)
        y = np.zeros(n)
        for k in range(26):
            f0 = 380 * 2 ** r.uniform(0, 3.1)
            tau = r.uniform(.4, 1.6) * 9. / f0
            tk = np.arange(int(min(.09, tau * 6) * S)) / S
            ker = np.sin(2 * pi * f0 * tk * (1 + .22 * tk / tau)) * np.exp(-tk / tau) * cosenv(tk / .0015)
            y += signal.oaconvolve(hit * (pick == k), ker)[:n]
        bed = unit_rms(bp(white(n, r), 520, 3900, 1)) * (.45 + .55 * wander(n, 6., r)) * grow ** 1.6
        bed += .5 * unit_rms(bp(white(n, r), 150, 620, 1)) * (.5 + .5 * wander(n, 1.5, r)) * grow ** 2
        out[:, c] = y / (rms(y) + 1e-9) * (.25 + .75 * grow) * (grow > 0) + bed * .5
    return out * edges(n, fin, fout or min(2.5, dur * .25))[:, None]


def clank(dur, r, f1=260., ring=1.):
    """A steel section landing on steel: the bending modes of a free bar, one bounce."""
    n = int(dur * S)
    t = np.arange(n) / S
    one = np.zeros(n)
    for i, ratio in enumerate([1, 1.51, 2.76, 3.87, 5.4, 8.93, 13.34, 18.64]):
        f = f1 * ratio * r.uniform(.97, 1.03)
        if f < 15000:
            one += r.uniform(.5, 1) / (1 + i) ** .55 * np.sin(2 * pi * f * t + r.uniform(0, 6)) * np.exp(-t * (1 + .55 * i) / (.55 * ring))
    one += 1.2 * unit_rms(bp(white(n, r), 800, 7500, 1)) * np.exp(-t / .004) * rms(one[:1000])
    one *= cosenv(t / .0008)
    y = one.copy()
    for dt, g in ((r.uniform(.07, .11), .42), (r.uniform(.16, .21), .17)):
        j = int(dt * S)
        y[j:] += g * one[:n - j]
    return y * edges(n, .0005, .15)


def crane(dur, r):
    """A tower-crane hoist: contactor clunk, gear whine running up, holding, running down, brake."""
    n = int(dur * S)
    t = np.arange(n) / S
    run = cosenv(t / .8) * cosenv((dur - .25 - t) / .6)
    wp = 2 * pi * np.cumsum(360 + 540 * run + 3 * np.sin(2 * pi * 23 * t)) / S
    whine = (np.sin(wp) + .4 * np.sin(2.01 * wp + 1) + .2 * np.sin(3.02 * wp + 2)) * run ** 1.5
    hum = (np.sin(2 * pi * 100 * t) + .5 * np.sin(2 * pi * 200 * t + 1) + .25 * np.sin(2 * pi * 300 * t)) * run
    air = unit_rms(bp(white(n, r), 300, 3000, 1)) * run * (.7 + .3 * wander(n, 5., r))
    y = whine * .5 + hum * .55 + air * .22
    for at, g in ((.02, .7), (dur - .22, 1.)):
        j = int(at * S)
        k = thud(.2, r)
        y[j:j + len(k)] += k[:max(0, n - j)] * g * .6
    return lp(y, 5200) * edges(n, .005, .05)


def bus_engine(dur, r, leaving=True):
    """An apron bus: six-cylinder diesel at idle, then pulling away (or rolling in to stop)."""
    n = int(dur * S)
    x = np.arange(n) / n
    if leaving:
        rev = np.interp(x, [0, .3, .52, .58, .8, 1], [0, 0, 1, .45, .9, .8])
        amp = np.interp(x, [0, .08, .3, .55, 1], [0, .75, .75, 1, 0])
        pan = np.interp(x, [0, .3, 1], [-.25, -.25, .8])
    else:
        rev = np.interp(x, [0, .35, .6, .8, 1], [.8, .6, .25, 0, 0])
        amp = np.interp(x, [0, .4, .7, .93, 1], [0, 1, .8, .7, 0])
        pan = np.interp(x, [0, .7, 1], [.8, -.2, -.25])
    rev = lp(rev, 2.5)
    eng = pulses(32 + 30 * rev + .8 * (wander(n, 3., r) - .5), 6, .22, r, 5., 2.)
    y = unit_rms(bp(eng, 45, 900, 1)) + .26 * unit_rms(bp(white(n, r), 1100, 3600, 1)) * (.5 + rev) * (.6 + .4 * np.abs(eng) / np.abs(eng).max())
    y += .3 * unit_rms(bp(white(n, r), 35, 110, 1))
    return pan_curve(lp(y, 2600) * amp, pan)


def bus_door(dur, r, opening=False):
    """Pneumatic bus doors: the hiss of the air valve and the leaves folding against the stop."""
    n = int(dur * S)
    t = np.arange(n) / S
    hiss = unit_rms(bp(white(n, r), 1900, 9000, 1)) * np.exp(-t / .17) * cosenv(t / .008)
    hiss += .45 * unit_rms(bp(white(n, r), 700, 3000, 1)) * np.exp(-t / .3) * cosenv(t / .03)
    at = .55 if not opening else .48
    late = np.clip(t - at, 0, 9)
    knock = (unit_rms(bp(white(n, r), 80, 320, 2)) * np.exp(-late / .05) * 2.2 + unit_rms(bp(white(n, r), 900, 3200, 1)) * np.exp(-late / .02) * .8) * (t > at)
    late2 = np.clip(t - at - .13, 0, 9)
    knock += unit_rms(bp(white(n, r), 150, 600, 2)) * np.exp(-late2 / .035) * (t > at + .13) * (.9 if opening else 1.4)
    return (hiss + knock) * edges(n, .003, .1)


FXSEED = [1917]


def fx(ch, frac, dur, gen, level, text, pan=0., air=.2, peak=False, **kw):
    """Place one effect. It starts at a fraction of its chapter and is cut to end inside it.
    level is the RMS of the whole cue in dBFS (or its peak, for single hits) as it lands in the
    master, give or take the final trim of a decibel or so."""
    t0 = ch.t(min(max(frac, .002), .97))
    dur = min(dur, ch.end - t0 - .03)
    FXSEED[0] += 1
    y = gen(dur, np.random.default_rng(FXSEED[0]), **kw)
    # engines put most of their energy under 120 Hz, where small speakers have none: halve it
    y = y - .5 * signal.sosfilt(sos('lowpass', 120, 2), y + 1e-9, axis=0)
    y = (unit_peak(y) if peak else y / rms(y)) * db(level)
    place(y.astype('f4'), t0, {'fx': 1., 'air': air}, pan)
    cue(ch, t0, t0 + dur, 'fx: ' + text)


def fxt(ch, t, *a, **kw):
    """The same, starting at a film time (a dated event from when(), plus or minus seconds)."""
    fx(ch, ch.frac(t), *a, **kw)


# =========================================================================== the film
def compose():
    c01, c02, c03, c04, c05, c06, c07, c08, c09, c10, c11 = CHAPTERS
    FAR = {'dry': .32, 'far': 1.}
    NEAR = {'dry': 1., 'booth': .35, 'hall': .22}
    SHUT = {'dry': 1., 'booth': .6}
    SLAB = {'dry': 1., 'slab': .5}
    HALL = {'dry': 1., 'hall': .42}
    WIDE = {'dry': .95, 'hall': .6}

    Q = 'G4:1.6 D5:2.6g E5:.55 C#5:1.5m D5:2.2 -:.35 Bb4:.9 A4:2.4u'        # the question
    ANS = 'G4:1.4 D5:2.2g E5:.5 C#5:1.2m D5:1.6 Bb4:.7t A4:.8 G4:3'          # a minor answer

    # ---- c01 Tonight. The question, alone, and a raised eyebrow on the raised fourth.
    rew = c01.frac(c01.end - REWIND_FRAMES / FPS)             # where the rewind begins
    strings(c01, .22, rew - .04, 'Gm5', .5, .45, HALL, 'low strings hold a bare fifth G-D', rel=1.2)
    line('reed', c01, .30, .76 * rew / .857, Q, .82, DOR4, -.05, NEAR, text='reed states the motif as a question: G4 D5 E5 C#5 D5, Bb4 A4 with a scoop up')
    for f, m, v in ((.795, 'G2', .7), (.83, 'C#3', .5)):
        t = c01.t(f * rew / .857)
        pluck(t, midi(m), v, .3, -.1, NEAR)
        cue(c01, t, t + .9, 'music: dry pluck %s (the wry reply: tonic, then the raised fourth)' % m)
    te = c01.end
    for i, (m, back) in enumerate((('D5', .0), ('G4', .0), ('D4', .0))):
        pluck(0, midi(m), (.5, .42, .36)[i], .6, (.3, -.2, 0)[i], HALL, reverse=True, end_at=te - .12 * i)
    cue(c01, c01.t(rew), te, 'music: reversed plucks swell into the cut: the clock rewinds to 1917')

    # ---- c02 A field by the Somes. Thin and far away: a shepherd's pipe across the valley.
    strings(c02, .02, .98, 'G5hi', .62, .3, FAR, 'far, thin drone on the open fifth', atk=2.5, rel=2., width=.3)
    line('pipe', c02, .09, .47, Q, .9, DOR4, .25, FAR, shift=12, text='distant pipe plays the motif an octave up, free rhythm, grace note and mordent')

    # ---- c03 Cluj gets an airport. The same valley, a first slow pulse, a second voice.
    strings(c03, 0., 1., 'G5hi:3 Bbhi:1.6 Ahi:1.4', .52, .34, FAR, 'far drone moves G to Bb to A (darkening before the war)', atk=2., rel=1.5, width=.35)
    pulse(c03, .05, .5, 'Gm5', 2.05, .5, .3, FAR, 'first slow pulse: a soft plucked G, far off')
    line('pipe', c03, .03, .37, 'D6:2.2g C#6:.5 D6:.5 E6:1.6m D6:.6 C#6:.7 Bb5:1.2t A5:.6 G5:2.6', .75, DOR4, .25, FAR, text='pipe answers itself and comes home to G5')
    line('reed', c03, .29, .52, 'G4:1.6 D5:2.4g E5:.55 C#5:2.6m', .62, DOR4, -.3, FAR, text='a reed far behind it starts the motif and stops on C#')
    line('pipe', c03, .86, .995, 'E6:.5 D6:.6 C#6:3f', .6, DOR4, .25, FAR, text='pipe: E6 D6 and a C#6 that sags flat')

    # ---- c04 War. Broken and near-silent. No pulse, no harmony: two fragments in a closed room,
    # one before the raid and one long after it.
    t_raid = t_year(RAID_YEAR)                                # September 1944 on the film clock
    assert c04.start < t_raid < c04.end, 'the raid is expected inside c04'
    f_raid = c04.frac(t_raid)
    line('reed', c04, .05 * f_raid / .31, .68 * f_raid, 'G4:1.6 D5:1.3f', .36, DOR4, 0., SHUT, text='reed, close and dull: G4 D5, and it breaks off before the raid')
    f_after = max(.7, c04.frac(t_raid + 5.8))
    line('reed', c04, f_after, .965, 'G4:1.3 D5:1.5g E5:.45 C#5:2.8f', .34, DOR4, 0., SHUT, text='reed, alone over the ruins: tries the motif again and loses it on C#')

    # ---- c05 Rebuilt in concrete. Sturdier: flue pedal, low strings, a square slow pulse.
    P5 = 'Gm:2 Dm/F:1 A/E:1 Gm:1.5 Dm/F:1 A:1 Gm:1.5'
    pedal(c05, .03, 1., P5, .34, SLAB, 'flue pedal enters: G2 with its low octave')
    strings(c05, .03, 1., P5, .55, .42, SLAB, 'low strings: Gm, Dm/F, A/E, Gm, Dm/F, A, Gm', width=.55)
    pulse(c05, .08, .985, P5, 1.5, .72, .35, SLAB, 'slow pulse on the bass notes, steady as formwork')
    line('reed', c05, .13, .5, 'G3:2 D4:2 E4:1 C#4:1 D4:2 -:.5 Bb3:1 A3:2', .8, DOR4, -.05, SLAB, text='reed an octave lower, squared off: G3 D4 E4 C#4 D4, Bb3 A3 (no ornaments)')
    line('reed', c05, .57, .95, 'G3:1.5 D4:2 E4:.5 C#4:1.5m D4:1.5 Bb3:1 A3:1 G3:3', .7, DOR4, -.05, SLAB, text='low reed answers and reaches the tonic G3 for the first time')

    # ---- c06 Two new terminals. Back up to the middle register; brightening from 2008.
    P6 = 'Gm:1 Bb:1 C:1 Dm:1 A/G:1 Gm:1'
    pedal(c06, 0., 1., P6, .3, HALL, 'flue pedal follows the bass')
    strings(c06, 0., 1., P6, .58, .52, {'dry': 1., 'slab': .2, 'hall': .35}, 'strings, warmer: Gm, Bb, C, Dm, A/G, Gm')
    pulse(c06, .02, .99, P6, 1.4, .66, .45, HALL, 'pulse with an upbeat', lift=True)
    line('reed', c06, .3, .46, 'G4:1.4 D5:2g E5:.5 C#5:1m D5:2.2', .8, DOR4, -.08, HALL, text='reed: head of the motif, mid register (after the jet)')
    line('reed', c06, .5, .76, 'D5:1.8g E5:.5 F5:1.5m E5:.5 D5:.5 C#5:1.2 D5:.6 Bb4:1t A4:2.2', .82, DOR4, -.08, HALL, text='reed: second strain, up to F5 and down through a turn to A4, as the halls go up')
    line('reed', c06, .8, .995, 'A4:.8 Bb4:.6 C#5:.7 D5:1.2 E5:.7 G5:2.6v', .9, DOR4, -.08, WIDE, text='reed climbs A4 Bb4 C#5 D5 E5 G5 as the second hall opens')
    line('pipe', c06, .84, .995, 'D6:1.5 E6:.7 G6:2.4', .4, DOR4, .35, WIDE, text='pipe returns above it')

    # ---- c07 A new runway. Wide and bright: upper strings, reed and pipe in octaves.
    P7 = 'Gm:1 C:1 Bb:1 A:1 Dm:1 C:1 A/G:1 Gm:1'
    pedal(c07, 0., 1., P7, .3, WIDE, 'flue pedal')
    strings(c07, 0., 1., P7, .6, .78, WIDE, 'full strings with the upper octave: Gm, C, Bb, A, Dm, C, A/G, Gm', high=.55, width=.95)
    pulse(c07, 0., .99, P7, 1.3, .68, .7, WIDE, 'brighter pulse with an upbeat', lift=True)
    line('reed', c07, .06, .42, Q, .95, DOR4, -.1, WIDE, text='reed: the full question, G4 D5 E5 C#5 D5, Bb4 A4')
    line('pipe', c07, .06, .42, Q, .4, DOR4, .3, WIDE, shift=12, seed=3, text='pipe doubles the question an octave above')
    line('reed', c07, .5, .86, ANS, .95, DOR4, -.1, WIDE, text='reed: the minor answer, down to G4')

    # ---- c08 Moving the river. Flowing: a running six-note figure under long reed phrases.
    P8 = 'Gm:1 A/G:1 Gm:1 Bb:1 C:1 Dm:1 Bb:1 A:1 Dm/F:1 Gm:1'
    pedal(c08, 0., 1., P8, .28, WIDE, 'flue pedal')
    strings(c08, 0., 1., P8, .52, .72, WIDE, 'strings sustain under the river figure', high=.4, width=.95)
    flow(c08, 0., .995, P8, .29, .8, .62, WIDE, 'running six-note river figure on plucked strings (the river itself, still in its old bed)', swell=(.75, .7, 1.1))
    line('reed', c08, .07, .29, 'D5:3g C#5:.5 D5:.5 E5:2m D5:.6 C#5:.6 Bb4:1.4t A4:2.6', .88, DOR4, -.1, WIDE, text='reed: long doina-style phrase from D5 down to A4')
    line('reed', c08, .4, .58, Q, .9, DOR4, -.1, WIDE, text='reed: the question again, over the river figure')
    line('reed', c08, .65, .95, 'G4:.8 A4:.6 Bb4:.8 C#5:.8 D5:2.2g E5:.6 F5:1.6m E5:.6 D5:1 C#5:.6 D5:3.2v', .8, DOR4, -.1, WIDE, text='reed rises: G4 up to F5, settling on D5')
    line('pipe', c08, .8, .95, 'D6:1.6 C#6:.6 D6:3.2', .3, DOR4, .35, WIDE, text='pipe joins on D6')

    # ---- c09 The yellow arcade. One note moves: Bb becomes B. Lighter, still a question.
    P9 = 'G:1 A/G:1 Em:1 A/C#:1 Dm:1 G/B:1 A/G:1 G:1'
    pedal(c09, 0., 1., P9, .26, WIDE, 'flue pedal')
    strings(c09, 0., 1., P9, .52, .8, WIDE, 'strings turn major: G, A/G, Em, A/C#, Dm, G/B, A/G, G', high=.5, width=.95)
    pulse(c09, 0., .99, P9, 1.25, .62, .75, WIDE, 'light pulse with an upbeat', lift=True)
    line('pipe', c09, .07, .26, 'D6:1 E6:.5 D6:.5 B5:1g A5:.5 B5:.5 D6:2.2', .42, ACOU, .3, WIDE, text='pipe, bright: D6 E6 D6 B5 A5 B5 D6 (B natural for the first time)')
    line('reed', c09, .31, .62, 'G4:1.4 D5:2.2g E5:.5 C#5:1.2m D5:2 -:.3 B4:.9 A4:2.2u', .9, ACOU, -.1, WIDE, text='reed: the question with B natural: G4 D5 E5 C#5 D5, B4 A4')
    line('reed', c09, .7, .96, 'A4:.6 B4:.6 C#5:.8 D5:1.6g E5:.6 F5:1.2m E5:.6 D5:2.4', .86, ACOU, -.1, WIDE, text='reed: half-close on D5')

    # ---- c10 The last bend. Flowing again; at the end F becomes F#.
    P10 = 'G:1 A/G:1 Em:1 A/C#:1 Dm:1 D:1.4'
    pedal(c10, 0., 1., P10, .28, WIDE, 'flue pedal')
    strings(c10, 0., 1., P10, .46, .85, WIDE, 'strings: G, A/G, Em, A/C#, Dm, then D major', high=.55, width=1.)
    flow(c10, 0., .995, P10, .28, .64, .72, WIDE, 'river figure returns, brighter', swell=(.8, .9, 1.15))
    line('reed', c10, .09, .46, 'B4:1g C#5:.5 D5:1.6 E5:.6 D5:.5 C#5:.5 B4:1t A4:1.8', .84, ACOU, -.1, WIDE, text='reed: B4 C#5 D5 E5 and back through a turn to A4')
    line('reed', c10, .54, .97, 'D5:1.5g E5:.6 G5:2m F5:.6 E5:.6 D5:1.2 E5:.8 F#5:2.8v', .84, ACOU, -.1, WIDE, text='reed: up to G5, down, then E5 to a held F#5 (the last note to move)')

    # ---- c11 Room for a longer runway. The answer, and a held G major over the last 8 seconds.
    hold = max(c11.t(.35), c11.end - HOLD_SECONDS)
    fh = c11.frac(hold)
    P11 = 'G:1.5 A/G:1.2 Em:1.2 D/F#:1 A/C#:.9 D:1'
    pedal(c11, 0., fh, P11, .3, WIDE, 'flue pedal')
    strings(c11, 0., fh, P11, .5, .9, WIDE, 'strings: G, A/G, Em, D/F#, A/C#, D', high=.6, width=1.)
    flow(c11, 0., fh * .97, P11, .29, .75, .75, WIDE, 'river figure, settling', swell=(1., .85, .45))
    lead_in = c11.t(.04)
    pre = 'G4:1.6 D5:2.6g E5:.6 C#5:1.4m D5:2.4 B4:.9t A4:1.1'
    units = sum(w for _, w, _ in parse(pre))
    last = units * (c11.end - 1.4 - hold) / (hold - lead_in)
    line('reed', c11, 0, 0, pre + ' G4:%.4f' % last, .9, LYDI, -.08, WIDE, t_abs=(lead_in, c11.end - 1.4), reg=False)
    cue(c11, lead_in, hold, 'music: reed gives the answer: G4 D5 E5 C#5 D5, then B4 A4 ...')
    cue(c11, hold, c11.end, 'music: ... G4. Held resolution: reed on G4, G major in strings and pedal, pipe on D6')
    line('pipe', c11, 0, 0, 'G5:1.6 D6:2.6g E6:.6 C#6:1.4m D6:2.4', .34, LYDI, .3, WIDE, t_abs=(lead_in, lead_in + (hold - lead_in) * 8.6 / units), reg=False, seed=5)
    line('pipe', c11, 0, 0, 'B5:.5 D6:6', .4, LYDI, .3, WIDE, t_abs=(hold - .5, c11.end - 1.6), reg=False, seed=6)
    final = [midi(x) for x in CHORD['G'].split()]
    sustain(hold, c11.end - 2.2, final, .62, .9, 'str', 1., 2.2, WIDE, 1.)
    sustain(hold, c11.end - 2.2, [midi('G4'), midi('B4'), midi('D5')], .4, 1., 'str', 1.6, 2.2, WIDE, 1., seed=8)
    sustain(hold, c11.end - 2., [midi('G2')], .34, .5, 'flue', .4, 2., WIDE, .2)
    sustain(hold, c11.end - 2., [midi('G1')], .12, .5, 'flue', .4, 2., WIDE, .2, seed=2)
    for i, m in enumerate(('G2', 'D3', 'G3', 'B3', 'D4', 'A4', 'D5')):
        pluck(hold + .085 * i, midi(m), .62 - .03 * i, .8, -.4 + .13 * i, WIDE)

    # ======================================================================= effects
    # Levels are dBFS RMS in the master (peak=True: dBFS peak). The music sits near -17.
    # Dated events come from the film's year counter through when(); the years are the ones
    # listed in ../screen_times.md. Offsets in seconds are from those events.
    # c01 Tonight: an apron bus closes its doors and pulls away; wind on the grass beyond.
    fx(c01, .0, c01.len * .84, wind, -39, 'light wind over the airfield grass', air=0, grass=.7)
    fx(c01, .02, 7.6, bus_engine, -28, 'apron bus diesel: idle, then pulling away to the right', leaving=True)
    fx(c01, .085, .9, bus_door, -13, 'apron bus doors close: air hiss and two knocks', pan=-.25, peak=True)
    # c02: the open field. Wind on its own; the biplane when the air service begins (1928).
    t_air = when(c02, 1928.6, .78)
    fx(c02, .0, t_air - 4.4 - c02.start, wind, -34, 'wind over long grass, gusting', air=0, grass=1.3)
    fxt(c02, t_air - 3.9, 7.8, radial_pass, -27, 'radial-engine biplane passes left to right, pitch dropping (air service begins)', rpm=1580, cyl=7, v=40., d0=50., direction=1)
    # c03: the civil airport. A heavier radial aircraft as the 1939 building opens.
    fx(c03, .0, c03.len * .3, wind, -40, 'light wind', air=0, grass=.9)
    t_39 = when(c03, 1939.46, .7)
    fxt(c03, t_39 - 3.7, 7.4, radial_pass, -27, 'radial-engine biplane airliner passes right to left, lower and heavier (the 1939 building opens)', rpm=1850, cyl=9, v=52., d0=70., direction=-1)
    # c04: war. Engines far off before the raid, four muffled detonations at the raid itself
    # (September 1944 as the timeline dates it), then almost nothing: ruins, and wind.
    t_in = c04.t(.02)
    fx(c04, .02, t_raid + 3.6 - t_in, bombers, -37, 'distant formation of aircraft, very low, engines beating; gone soon after the raid', air=0)
    for dt, lv, p, d in ((0., -15, -.25, 3.), (.85, -20, .2, 2.8), (2., -17, -.05, 2.8), (3.1, -23, .35, 2.4)):
        fxt(c04, t_raid + dt, d, detonation, lv, 'muffled detonation, far away (the raid of September 1944)', pan=p, air=.5, peak=True)
    f_wind = c04.frac(t_raid + 6.2)
    fx(c04, f_wind, c04.len * (.985 - f_wind), wind, -44, 'near-silence: a little wind over the ruins', air=0, grass=.5)
    # c05: wind over the cleared ground; concrete from the first runway works (1964);
    # tampers when the old terminal is started (1965); then a roller. Quiet before it opens.
    t_rwy, t_term = when(c05, 1964., .32), when(c05, 1965.5, .47)
    fx(c05, .01, t_rwy - .8 - c05.t(.01), wind, -42, 'wind over cleared ground', air=0, grass=.8)
    fxt(c05, t_rwy, 6., mixer, -28, 'drum concrete mixer: one-cylinder motor and wet gravel turning (first concrete runway works)', pan=-.35)
    for dt, p in ((1.6, .1), (2.9, .25), (4.4, .05)):
        fxt(c05, t_rwy + dt, 1.1, shovel, -15, 'shovel scrapes and slaps down wet concrete', pan=p, peak=True)
    for dt in (.2, 1., 1.8):
        fxt(c05, t_term + dt, .45, thud, -12, 'hand tamper thud on the slab (old terminal: work starts)', pan=.2, peak=True)
    fxt(c05, t_term + 3., 6.4, roller, -27, 'road roller, slow diesel, steel drum on gravel, left to centre')
    # c06: one jet, when international flights resume (1996), and room around it.
    t_intl = when(c06, 1996.7, .12)
    fxt(c06, t_intl - 2.9, 7.2, jet_pass, -27, 'older jet passes overhead left to right: whine, then crackling roar (international flights resume)', old=True, at=.4, direction=1)
    # c07: a vibrating roller when the runway works start (2011); a little water in the first
    # straight bed (2012); a modern jet arriving as the runway opens (2013), cut by the chapter.
    t_work, t_bed, t_open = when(c07, 2011.69, .15), when(c07, 2012.5, .47), when(c07, 2013.82, .97)
    fxt(c07, t_work, 5.8, roller, -26, 'vibrating roller compacts the new runway (work starts)', vibro=True)
    fxt(c07, t_work + 6.3, 1.1, shovel, -15, 'concrete screed scraped level', pan=.15, peak=True)
    fxt(c07, t_bed, 4.1, water, -31, 'a little water in the first new straight bed: drops, then a thin trickle', air=0, fout=1.5)
    t0 = max(t_bed + 4.6, t_open - 5.6)
    d = c07.end - .03 - t0
    fxt(c07, t0, d, jet_pass, -27, 'modern jet arrives right to left, quieter, as runway 07/25 opens', old=False, at=(t_open - .3 - t0) / d, direction=-1, fout=.7)
    # c08: digging until the works stall (2015); no machines, only wind, until they resume
    # (2019); then two more digs, the second further off.
    t_stall, t_go = when(c08, 2015.5, .28), when(c08, 2021.4, .72)
    fxt(c08, t_stall - 8.9, 6.6, excavator, -26, 'excavator digs: diesel under load, hydraulics, bucket through gravel', pan=-.4)
    fxt(c08, t_stall - 2.2, 2.1, gravel, -27, 'bucket of river gravel tipped out', pan=-.15)
    fxt(c08, t_stall + .3, t_go - t_stall - .6, wind, -38, 'the river works stall: no machines, wind over the idle site', air=0, grass=1.1)
    fxt(c08, t_go, 6.2, excavator, -27, 'the digging resumes on the eastern channel: excavator', pan=.4)
    fxt(c08, t_go + 6.4, 2.3, gravel, -28, 'gravel tipped', pan=.25)
    fxt(c08, t_go + 4.2, 5., excavator, -30, 'another excavator, further off', pan=-.3)
    fxt(c08, t_go + 17.5, 2.2, gravel, -29, 'gravel tipped, further off', pan=-.2)
    # c09: the crane when work starts (2023); steel when the first yellow columns go up;
    # an apron bus rolls in and opens its doors as the extension opens (2024).
    t_site, t_col, t_ext = when(c09, 2023.46, .06), when(c09, 2023.70, .27), when(c09, 2024.43, .93)
    fxt(c09, t_site, 4.4, crane, -29, 'tower crane hoist runs up, holds, brakes (north extension: work starts)', pan=.35)
    fxt(c09, t_col, 1.7, clank, -10, 'steel lands on steel, clank and bounce: the first yellow column', pan=.2, air=.45, peak=True, f1=240.)
    fxt(c09, t_col + 1.2, 3., crane, -30, 'crane hoist again, shorter', pan=.35)
    for dt, f1, lv, p in ((4.5, 330., -13, -.2), (6.4, 205., -11, .1), (9.1, 290., -12, -.1)):
        fxt(c09, t_col + dt, 1.7, clank, lv, 'steel section lands on steel: clank and bounce', pan=p, air=.45, peak=True, f1=f1)
    fxt(c09, t_ext - 5.3, 5., bus_engine, -27, 'apron bus rolls in from the right and stops', leaving=False)
    fxt(c09, t_ext, .9, bus_door, -12, 'apron bus doors open: air hiss and knock (the extension opens)', pan=-.25, peak=True, opening=True)
    # c10: no river work at first, only wind; the last dig when works resume (2026). The water
    # comes at the very end of the chapter, inside the forecast (after the year of "Tonight").
    t_res, t_fore = when(c10, 2026.3, .33), when(c10, c01.y0, .45)
    fx(c10, .015, t_res - .6 - c10.t(.015), wind, -40, 'no river work: wind', air=0, grass=1.)
    fxt(c10, t_res, 5.6, excavator, -26, 'river works resume: excavator on the last bend', pan=.35)
    fxt(c10, t_res + 5.8, 2.4, gravel, -27, 'gravel tipped', pan=.2)
    t_new = max(t_fore + .5, c10.end - 3.6)
    fxt(c10, t_new, c10.end - t_new, water, -29, 'forecast: water enters the new course, drops, a trickle on the left, then a stream', air=0, fout=.04)
    # c11: the river in its new bed from the first frame; a roller on the runway extension
    # (2028); and when the long runway is complete (2030), the last effect in the film.
    t_works, t_long = when(c11, 2028.2, .1), when(c11, 2030.5, .84)
    fx(c11, 0., c11.len * .42, water, -25.5, 'forecast: the river runs in its new bed, full width, and settles back', air=0, start=1., fin=.04, fout=c11.len * .25)
    fxt(c11, t_works, 5., roller, -31, 'forecast: roller on the runway extension, far off', vibro=True)
    t0 = max(t_works + 5.5, t_long - 3.2)
    d = c11.end - .03 - t0
    fxt(c11, t0, d, jet_departure, -27, 'forecast: a soft jet departure from the long runway: spool-up, roll, lift-off, climbing away', rot=min(.7, max(.25, (t_long - t0) / d)))


# =========================================================================== mix
def kweight(x):
    b1 = [1.53512485958697, -2.69169618940638, 1.19839281085285]
    a1 = [1., -1.69065929318241, .73248077421585]
    b2 = [1., -2., 1.]
    a2 = [1., -1.99004745483398, .99007225036621]
    return signal.lfilter(b2, a2, signal.lfilter(b1, a1, x.astype('f8'), axis=0), axis=0)


def lufs(x, lo=0, hi=None, gated=True):
    """ITU-R BS.1770 integrated loudness (48 kHz), for gain staging. ffmpeg has the last word."""
    p = np.sum(kweight(x[lo:hi]) ** 2, axis=1)
    if not gated:
        return -.691 + 10 * np.log10(p.mean() + 1e-12)
    c = np.concatenate([[0.], np.cumsum(p)])
    blk, hop = int(.4 * S), int(.1 * S)
    i = np.arange(0, len(p) - blk + 1, hop)
    e = (c[i + blk] - c[i]) / blk
    l = -.691 + 10 * np.log10(e + 1e-12)
    e = e[l > -70]
    rel = -.691 + 10 * np.log10(e.mean()) - 10
    return -.691 + 10 * np.log10(e[-.691 + 10 * np.log10(e + 1e-12) > rel].mean())


def true_peak_db(x):
    pk = 0.
    for a in range(0, len(x), 1 << 20):
        seg = x[max(0, a - 64):a + (1 << 20) + 64]
        pk = max(pk, float(np.max(np.abs(signal.resample_poly(seg, 4, 1, axis=0)))))
    return 20 * np.log10(pk + 1e-12)


def limiter_gain(x, ceiling):
    """Look-ahead peak limiter (linked stereo). Returns the gain curve so the stems can share it."""
    pk = np.max(np.abs(x), axis=1)
    look = int(.006 * S)
    g = np.minimum(1., ceiling / np.maximum(maximum_filter1d(pk, 2 * look + 1), 1e-9))
    g = -maximum_filter1d(-g, int(.06 * S), origin=-int(.03 * S) + 1)      # 60 ms release hold
    w = np.hanning(2 * look + 1)
    return (1 - signal.oaconvolve(1 - g, w / w.sum(), 'same')).clip(0, 1)


def write24(path, x):
    y = np.clip(np.round(x.astype('f8') * 8388607.), -8388608, 8388607).astype('<i4')
    raw = np.ascontiguousarray(y).view(np.uint8).reshape(-1, 4)[:, :3].tobytes()
    with wave.open(path, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(3); w.setframerate(S)
        w.writeframes(raw)


def era_curves():
    """How the music's band balance and stereo width change with the years.
    (chapter, fraction) -> low gain, top gain, width. Read off the timeline, not typed in seconds."""
    c = C
    rew = c['c01'].frac(c['c01'].end - REWIND_FRAMES / FPS)
    c06 = c['c06']
    t2008 = when(c06, 2008., .55)                 # the first new hall
    t2009 = max(t2008 + 2., when(c06, 2009.4, .88))  # the second: wide and bright from here
    pts = [
        (c['c01'].t(0), 1., .9, .85), (c['c01'].t(rew), 1., .9, .85),
        (c['c01'].end - .03, .9, .9, .85), (c['c02'].t(0) + .03, .2, .62, .45),   # thin and distant
        (c['c03'].t(0), .28, .66, .5), (c['c03'].t(.88), .32, .6, .5),
        (c['c04'].t(0), .5, .2, .25), (c['c04'].t(.97), .5, .2, .25),            # shut in
        (c['c05'].t(.05), 1., .58, .8), (c['c06'].t(0), 1., .78, 1.),            # sturdy
        (t2008, 1., .8, 1.), (t2009, 1., 1.15, 1.3),                             # wider and brighter
        (c['c11'].t(0), 1., 1.18, 1.38), (c['c11'].end, 1., 1.2, 1.4),
    ]
    pts.sort()
    tt = np.arange(N) / S
    x = [p[0] for p in pts]
    return [np.interp(tt, x, [p[k] for p in pts]).astype('f4') for k in (1, 2, 3)]


def master():
    log('rooms')
    music = BUS['dry'].copy()
    for name in ('far', 'booth', 'slab', 'hall'):
        music += wet(name)
        BUS[name] = None
    effects = BUS['fx'] + .9 * wet('air')
    log('era colour')
    low, top, width = era_curves()
    music += np.random.default_rng(6).standard_normal((N, 2)).astype('f4') * 1e-9
    zl = signal.sosfiltfilt(sos('lowpass', 240, 2), music, axis=0).astype('f4')
    zh = signal.sosfiltfilt(sos('highpass', 3000, 2), music, axis=0).astype('f4')
    music = (music - zl - zh) + zl * low[:, None] + zh * top[:, None]
    mid, side = music.mean(axis=1), (music[:, 0] - music[:, 1]) * .5
    music = np.stack([mid + side * width, mid - side * width], 1)
    hush = np.random.default_rng(5).standard_normal((N, 2)).astype('f4') * 1e-9   # -180 dB: keeps the
    for buf in (music, effects):                                                 # filters out of denormals
        buf[:] = signal.sosfilt(sos('highpass', 38, 2), buf + hush, axis=0)
    tt = np.arange(N) / S
    fade = (cosenv(tt / .05) * cosenv((DUR - tt) / 1.5)).astype('f4')[:, None]
    music, effects = music * fade, effects * fade
    # Music is set to a reference loudness first, so that effect levels typed in compose()
    # are real levels in the master. Then the music gives way a little under each effect.
    music *= db(MUSIC_REF_LUFS - lufs(music))
    w = np.hanning(int(.5 * S))
    env = np.sqrt(signal.oaconvolve(np.mean(effects.astype('f8') ** 2, axis=1), w / w.sum(), 'same').clip(1e-12))
    duck = np.clip((20 * np.log10(env) - DUCK_FROM_DB) / (DUCK_FULL_DB - DUCK_FROM_DB), 0, 1) * DUCK_DEPTH_DB
    w = np.hanning(int(.6 * S))
    duck = signal.oaconvolve(duck, w / w.sum(), 'same')
    music *= db(-duck)[:, None].astype('f4')
    log('loudness (music gives way by up to %.1f dB under effects)' % duck.max())
    gain, ceiling = 1., db(TRUE_PEAK_DB - .6)
    for _ in range(6):
        mixd = (music + effects) * gain
        g = limiter_gain(mixd, ceiling)
        out = mixd * g[:, None]
        L, tp = lufs(out), true_peak_db(out)
        log('  pass: gain %+.2f dB -> %.2f LUFS, true peak %.2f dBTP, limiter max %.1f dB, active %.2f%% of the time'
            % (20 * np.log10(gain), L, tp, 20 * np.log10(g.min()), 100 * np.mean(g < .99)))
        if abs(L - TARGET_LUFS) < .05 and tp <= TRUE_PEAK_DB - .05:
            break
        gain *= db(TARGET_LUFS - L)
        if tp > TRUE_PEAK_DB - .05:
            ceiling *= db(TRUE_PEAK_DB - .15 - tp)
    gsec = 20 * np.log10(g[:N // S * S].reshape(-1, S).min(axis=1))
    worst = np.argsort(gsec)[:10]
    log('  limiter, deepest seconds: ' + ', '.join('%ds %.1f' % (i, gsec[i]) for i in sorted(worst) if gsec[i] < -.3))
    out[-1] = 0
    return out, music * gain * g[:, None], effects * gain * g[:, None]


def report(out, mus, eff):
    tags = ('reed', 'pipe', 'strings', 'pedal', 'pluck')
    print('\ndry level of each voice, dB RMS over its chapter (before rooms and master gain)')
    print('chapter ' + ' '.join('%8s' % t for t in tags))
    for c in CHAPTERS:
        print('%s     ' % c.id + ' '.join('%8s' % ('%.1f' % (10 * np.log10(STAT[t, c.id] / (c.len * S))) if (t, c.id) in STAT else '-') for t in tags))
    print('\nchapter        start    end   mix LUFS  music  effects   peak dBFS')
    for c in CHAPTERS:
        a, b = int(c.start * S), int(c.end * S)
        print('%s %-9s %6.2f %6.2f   %7.1f %7.1f %7.1f   %7.1f' % (
            c.id, c.title[:9], c.start, c.end, lufs(out, a, b, False), lufs(mus, a, b, False),
            lufs(eff, a, b, False), 20 * np.log10(np.abs(out[a:b]).max() + 1e-9)))
    sec = np.sqrt(np.mean(out[:N // S * S].reshape(-1, S, 2) ** 2, axis=(1, 2)))
    d = 20 * np.log10(sec + 1e-9)
    print('\nRMS dBFS per second (rows of 10 s):')
    for i in range(0, len(d), 10):
        print('%3d ' % i + ' '.join('%6.1f' % v for v in d[i:i + 10]))
    print('quietest second %.1f dBFS at %d s; loudest %.1f dBFS at %d s; sample peak %.2f dBFS'
          % (d.min(), d.argmin(), d.max(), d.argmax(), 20 * np.log10(np.abs(out).max())))


def main():
    log('timeline: %d chapters, %.3f s, %d samples' % (len(CHAPTERS), DUR, N))
    if N != 11_520_000:
        log('WARNING: timeline gives %d samples per channel, the delivery spec is 11,520,000' % N)
    compose()
    log('composed: %d cues' % len(CUES))
    out, mus, eff = master()
    for name, buf in (('master.wav', out), ('music.wav', mus), ('effects.wav', eff)):
        write24(os.path.join(OUT, name), buf)
    with open(os.path.join(OUT, 'cues.csv'), 'w', newline='') as fh:
        w = csv.writer(fh)
        w.writerow(['start_s', 'end_s', 'chapter', 'heard'])
        for t0, t1, cid, text in sorted(CUES):
            w.writerow(['%.3f' % t0, '%.3f' % t1, cid, text])
    report(out, mus, eff)
    log('done')


if __name__ == '__main__':
    main()
