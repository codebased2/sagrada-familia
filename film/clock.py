"""The film's one clock, free of Blender so the finishing tools can use it too."""
import csv, os
HERE = os.path.dirname(os.path.abspath(__file__))
def ease(v): v = min(1., max(0., v)); return v*v*(3-2*v)
def ramp(x, a, b): return ease((x-a)/(b-a)) if b != a else float(x >= a)
class Ctx:
    """The one clock. Chapters come from timeline.csv; year(f) is a decimal year; chapter(f) is the row.
    An optional via column holds fraction:year points (0.3:1964;0.9:1970) so a chapter can dwell on its busy years."""
    def __init__(s, path=None):
        s.rows = []
        for r in csv.DictReader(open(path or os.path.join(HERE, 'timeline.csv'), encoding='utf-8')):
            via = [(0., float(r['year_from']))]+[tuple(float(v) for v in p.split(':')) for p in (r.get('via') or '').split(';') if p.strip()]+[(1., float(r['year_to']))]
            assert all(p[0] < q[0] and p[1] <= q[1] for p, q in zip(via, via[1:])), ('via points must rise', r['id'])
            s.rows.append(dict(id=r['id'], title=r['title'], a=int(r['first_frame']), b=int(r['exclusive']), y0=float(r['year_from']), y1=float(r['year_to']), via=via))
        s.N = s.rows[-1]['b']; s.frame = 0; s.REWIND = 48
        for p, q in zip(s.rows, s.rows[1:]): assert p['b'] == q['a'], 'timeline.csv has a gap'
    def chapter(s, f):
        for r in s.rows:
            if r['a'] <= f < r['b']: return r
        return s.rows[-1]
    def ch(s, cid): return next(r for r in s.rows if r['id'] == cid)
    def year(s, f=None):
        f = s.frame if f is None else f; r = s.chapter(f)
        if r is s.rows[0]:                                           # cold open, then a labelled rewind to the first year
            k = (f-(r['b']-s.REWIND))/s.REWIND
            return r['y0'] if k <= 0 else r['y0']+(s.rows[1]['y0']-r['y0'])*ease(k)
        k = (f-r['a'])/(r['b']-r['a'])                                   # piecewise-linear through the chapter's via points (fraction:year)
        for (k0, v0), (k1, v1) in zip(r['via'], r['via'][1:]):
            if k <= k1: return v0+(v1-v0)*(k-k0)/(k1-k0)
        return r['y1']
    def local(s, cid, f=None):
        """Progress 0..1 through chapter cid at frame f (clamped)."""
        f = s.frame if f is None else f; r = s.ch(cid); return min(1., max(0., (f-r['a'])/(r['b']-r['a'])))
