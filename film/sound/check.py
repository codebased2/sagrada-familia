#!/usr/bin/env python3
"""Independent check of the delivered files (does not import score.py).
  python3 check.py            summary, exits 1 on any failure
  python3 check.py --cues     also prints the level of every cue against the other stem
  python3 check.py --cues other.csv /some/folder     check a trial render made from another clock
"""
import os
os.environ['OPENBLAS_NUM_THREADS'] = '1'
import csv, sys, wave
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ARGS = [a for a in sys.argv[1:] if not a.startswith('--')]
TIMELINE = ARGS[0] if ARGS else os.path.join(HERE, '..', 'timeline.csv')
if len(ARGS) > 1:
    HERE = ARGS[1]
FPS, S = 24, 48000


def read24(name):
    with wave.open(os.path.join(HERE, name), 'rb') as w:
        assert (w.getnchannels(), w.getsampwidth(), w.getframerate()) == (2, 3, S), name
        raw = np.frombuffer(w.readframes(w.getnframes()), np.uint8).reshape(-1, 3)
    x = (raw[:, 0].astype(np.int32) | (raw[:, 1].astype(np.int32) << 8) | (raw[:, 2].astype(np.int8).astype(np.int32) << 16))
    return (x.reshape(-1, 2) / 8388608.).astype('f4')


def dbr(x):
    return 20 * np.log10(np.sqrt(np.mean(np.square(x, dtype='f8'))) + 1e-12)


chapters = list(csv.DictReader(open(TIMELINE)))
span = {c['id']: (int(c['first_frame']) / FPS, int(c['exclusive']) / FPS) for c in chapters}
total = max(b for _, b in span.values())
fail = []
mix, mus, eff = read24('master.wav'), read24('music.wav'), read24('effects.wav')
for name, x in (('master', mix), ('music', mus), ('effects', eff)):
    ok = len(x) == round(total * S)
    print('%-8s %d samples per channel = %.3f s  peak %.2f dBFS  %s' % (name, len(x), len(x) / S, 20 * np.log10(np.abs(x).max()), 'ok' if ok else 'WRONG LENGTH'))
    if not ok:
        fail.append(name + ' length')
    if np.abs(x).max() >= .9999:
        fail.append(name + ' clips')
err = np.abs(mix - (mus + eff)).max()
print('stems sum to master within %.1f dBFS' % (20 * np.log10(err + 1e-12)))

print('\nchapter  music dB  effects dB  quietest 1 s of mix')
for cid, (a, b) in span.items():
    i, j = int(a * S), int(b * S)
    m, e = dbr(mus[i:j]), dbr(eff[i:j])
    sec = [dbr(mix[k:k + S]) for k in range(i, j - S + 1, S)]
    print('%s    %7.1f   %7.1f     %7.1f' % (cid, m, e, min(sec)))
    if m < -65:
        fail.append(cid + ' has no music')
    if e < -65:
        fail.append(cid + ' has no effects')

cues = list(csv.DictReader(open(os.path.join(HERE, 'cues.csv'))))
bad = 0
for c in cues:
    a, b = float(c['start_s']), float(c['end_s'])
    lo, hi = span[c['chapter']]
    if not (lo - 1e-3 <= a < b <= hi + 1e-3):
        bad += 1
        fail.append('cue outside chapter: ' + str(c))
print('\n%d cues, %d outside their chapter' % (len(cues), bad))
if '--cues' in sys.argv:
    print('\n start    end  ch   own dB  other dB  heard')
    for c in cues:
        a, b = float(c['start_s']), float(c['end_s'])
        i, j = int(a * S), int(b * S)
        own, other = (eff, mus) if c['heard'].startswith('fx') else (mus, eff)
        print('%6.2f %6.2f %s  %6.1f   %6.1f   %s' % (a, b, c['chapter'], dbr(own[i:j]), dbr(other[i:j]), c['heard'][:70]))
print('\nFAILED: ' + '; '.join(fail) if fail else '\nall checks passed')
sys.exit(1 if fail else 0)
