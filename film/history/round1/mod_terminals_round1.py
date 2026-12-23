"""Every airport building except the 2023-24 north extension: the hangars and sheds beside the grass field, the 1939
airport building, its loss in September 1944, the terminal of 1969 ("Aerogară veche") with its control tower, the 2001
addition, the 2008 arrivals and 2009 departures halls with their links, and the mapped service buildings around them.

Footprints of everything from 1948 onward come from the map (site/airport_osm.json, (c) OpenStreetMap contributors).
Positions and forms of everything before 1944 are ILLUSTRATIVE: no plan of the pre-war airport was found. Heights,
facade rhythm, roof shapes, the order of assembly, cranes, scaffolds and crews are estimates. See NOTES_terminals.md.

The 2009 departures hall is the mapped footprint clipped at y = YN, 0.4 m behind lib.EXT_BACK, so that nothing here
touches the extension's back wall (y 26.8 to 27.0). Nothing is modelled north of that line in front of the hall.
"""
from lib import *
import random as _rnd
R = _rnd.Random(1917)                 # own generator: lib's seeded global one feeds the extension and must stay untouched
INF = 1e9
Z = V((0, 0, 1))

# ---------------------------------------------------------------- dated constants (decimal years)
# S1 en.wikipedia.org/wiki/Cluj_International_Airport   S2 actualdecluj.ro "Fantoma de la Aeroport" (12 May 2014)
# S3 actualdecluj.ro "Cum arata aeroportul din Cluj acum 70 de ani" (2016 exhibition)   S4 airportcluj.ro/en/despre-noi
# S5 OpenStreetMap tags   S6 research/facts.md (the researcher's table; rows cited by chapter)   S7 zcj.ro article 219080
# "illustrative" = no source for the date; chosen so the change reads on screen.
Y_H1 = (1918.0, 1918.7)               # timber military hangar. Land granted 15 Dec 1917 (S1); the hangar is illustrative
Y_H2 = (1928.6, 1929.5)               # arched civil hangar. First passenger aircraft landed 2 Aug 1928 (S1); illustrative
Y_HUT = (1932.05, 1932.45)            # station hut. Civil airport founded 1 Apr 1932 (S1, S2, S3); at first "a simple building, more like a private house" (S7)
Y_HUT_LIT = 1936.0                    # no electricity on the field in Aug 1933 (S6 c03); when it came is unknown: illustrative
Y39_A, Y39_WALL, Y39_GLASS, Y39_OPEN = 1937.30, 1938.75, 1939.2, 1939.455   # work began 21 Apr 1937, opened 15 Jun 1939 (S6 c03: one article, low confidence on the days; S3 gives 1937-39 and 1939)
Y_BOMB = 1944.70                      # airport destroyed by bombing, September 1944 (S2, S3; S1 says "completely destroyed", uncited)
Y_RUIN_END = 1946.6                   # ruins stand, then are cleared: illustrative
Y_CLEAR_END = 1948.0                  # flying resumes 1948 (S2, S3)
Y_PROV = (1947.7, 1948.2)             # "a building served as the terminal" 1948-59 (S3): shown as three mapped sheds; which ones is illustrative
Y_OLD_A, Y_OLD_F0, Y_OLD_F1, Y_OLD_W1, Y_OLD_GL, Y_OLD_OPEN = 1965.5, 1966.1, 1967.3, 1968.4, 1968.9, 1969.70
#   modernisation from 1960, runway and apron 1964-65 (S3), terminal opened 13 Sep 1969 (S2; S1 gives 1969; S6 c05 also lists 1968 and 21 May 1970). Stage dates illustrative
Y_OLDX = (2000.2, 2001.5)             # old terminal enlarged: work begins 2000, finished 2001 (S4, S1)
Y_OLD_QUIET = 2009.37                 # passengers move out when the departures hall opens; afterwards offices and logistics (S2)
Y_NEW_A = 2007.48                     # construction of the new terminal begins 26 Jun 2007 (S1)
T_ARR = dict(found=Y_NEW_A, f0=2007.58, f1=2007.92, r0=2007.90, r1=2008.05, c0=2008.0, c1=2008.22, glass=2008.27, open=2008.39)   # arrivals hall opened 22 May 2008 (S1)
T_DEP = dict(found=2007.9, f0=2008.1, f1=2008.65, r0=2008.6, r1=2008.85, c0=2008.8, c1=2009.1, glass=2009.18, open=2009.37)      # departures hall opened 15 May 2009 (S1); start illustrative
Y_LINK = (2009.45, 2009.85)           # connecting building between the halls inaugurated November 2009 (S1)
Y_FIRE_ST = (2025.0, 2025.8)          # new fire station: start_date=2025 on the map (S5)
try: from mod_extension import Y_START as Y_EXT_A, Y_BOX as Y_EXT_BOX     # the director's dates for the handover of the north facade
except Exception: Y_EXT_A, Y_EXT_BOX = 2023.46, 2023.70
YN = EXT_BACK+.4                      # plane of the 2009 north facade in this module
H_HALL = 11.0                         # eaves of both halls; the map gives 12.4 m including roof plant

PARTS, FLICK, LAMPS, CRANES = [], [], [], []
EMBER = [None]

# ---------------------------------------------------------------- materials (prefixed tm_ so they never collide with lib.M)
def _mats():
    M['tm_render'] = pbr('Lime render 1930s', (.50, .45, .36), .85, noise=.12, nscale=.5)
    M['tm_timber'] = pbr('Weathered timber', (.15, .105, .065), .85, noise=.22, nscale=1.4)
    M['tm_tin'] = pbr('Tin roof', (.20, .21, .22), .5, .5, noise=.18, nscale=.8)
    M['tm_tile'] = pbr('Clay tile', (.27, .09, .055), .75, noise=.2, nscale=1.2)
    M['tm_conc'] = pbr('Concrete', (.36, .35, .33), .78, noise=.12, nscale=.5, bump=.08, bscale=30)
    M['tm_white'] = pbr('White render 1969', (.58, .57, .53), .72, noise=.08, nscale=.4)
    M['tm_panel'] = pbr('Grey metal panel', (.34, .36, .38), .42, .55, noise=.06, nscale=.3)
    M['tm_stl'] = pbr('Primed steel', (.30, .16, .12), .6, .2)
    M['tm_brick'] = pbr('Industrial brick', (.30, .17, .12), .85, noise=.15, nscale=1.0)
    M['tm_char'] = pbr('Charred masonry', (.05, .043, .038), .95, noise=.35, nscale=1.2)
    M['tm_rubble'] = pbr('Rubble', (.19, .165, .14), .95, noise=.3, nscale=1.5, bump=.3, bscale=12)
    M['tm_earth'] = pbr('Dug earth', (.105, .078, .05), .95, noise=.25, nscale=.4)
    M['tm_shirt'] = pbr('Work shirt', (.34, .32, .28), .85)
    M['tm_coat'] = pbr('Coat', (.11, .075, .06), .85)
    M['tm_tung'] = emit('Tungsten window', (1, .56, .22), 2.0)
    M['tm_warm'] = emit('Warm window', (1, .78, .52), 2.2)
    M['tm_fluo'] = emit('Cool window', (.80, .92, 1), 2.0)
    M['tm_lamp'] = emit('Hall ceiling panel', (1, .93, .82), 20)
    M['tm_sky'] = emit('Rooflight glow', (1, .90, .74), .55)
    M['tm_sign'] = emit('Sign glyph', (.72, .86, 1), 2.6)
    M['tm_ember'] = emit('Embers', (1, .22, .02), 26)
    EMBER[0] = M['tm_ember'].node_tree.nodes['Emission'].inputs[1]
    m, n, l = mat('Smoke'); b = n['Principled BSDF']; b.inputs['Base Color'].default_value = (.045, .04, .04, 1); b.inputs['Roughness'].default_value = 1
    g = n.new('ShaderNodeNewGeometry'); t = n.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = .09; t.inputs['Detail'].default_value = 2
    l.new(g.outputs['Position'], t.inputs['Vector'])
    r = n.new('ShaderNodeMapRange'); r.inputs['From Min'].default_value = .3; r.inputs['From Max'].default_value = .7; r.inputs['To Min'].default_value = .22; r.inputs['To Max'].default_value = .6
    l.new(t.outputs['Fac'], r.inputs['Value'])
    lw = n.new('ShaderNodeLayerWeight'); lw.inputs['Blend'].default_value = .3
    iv = n.new('ShaderNodeMath'); iv.operation = 'SUBTRACT'; iv.inputs[0].default_value = 1; l.new(lw.outputs['Facing'], iv.inputs[1])
    sp = n.new('ShaderNodeSeparateXYZ'); l.new(g.outputs['Position'], sp.inputs[0])                      # thin out with height
    hz = n.new('ShaderNodeMapRange'); hz.inputs['From Min'].default_value = 5; hz.inputs['From Max'].default_value = 36; hz.inputs['To Min'].default_value = 1; hz.inputs['To Max'].default_value = .12
    l.new(sp.outputs['Z'], hz.inputs['Value'])
    m1 = n.new('ShaderNodeMath'); m1.operation = 'MULTIPLY'; l.new(r.outputs['Result'], m1.inputs[0]); l.new(iv.outputs[0], m1.inputs[1])
    m2 = n.new('ShaderNodeMath'); m2.operation = 'MULTIPLY'; l.new(m1.outputs[0], m2.inputs[0]); l.new(hz.outputs['Result'], m2.inputs[1]); l.new(m2.outputs[0], b.inputs['Alpha'])
    M['tm_smoke'] = m

# ---------------------------------------------------------------- registry: what is visible when
def _reg(objs, on, full=None, off=INF, mode='z'):
    """Show objs for on <= year < off. With full, grow along mode ('z', 'x' or 'y') between on and full."""
    objs = [o for o in (objs if isinstance(objs, (list, tuple)) else [objs]) if o]
    if objs: PARTS.append((objs, on, full, off, mode))
    return objs
def _done(*bs, **kw): return [o for o in (b.done(**kw) for b in bs) if o]
def _lamp(name, kind, loc, energy, on, off=INF, mode='steady', col=(1, .86, .66), size=3., size_y=None, rot=0., spot=120):
    d = bpy.data.lights.new(name, kind); d.color = col; d.energy = energy
    if kind == 'AREA':
        d.shape = 'RECTANGLE' if size_y else 'SQUARE'; d.size = size
        if size_y: d.size_y = size_y
    elif kind == 'SPOT': d.spot_size = math.radians(spot); d.spot_blend = .5; d.shadow_soft_size = .4
    else: d.shadow_soft_size = size
    o = bpy.data.objects.new(name, d); S.collection.objects.link(o); o.location = loc; o.rotation_euler = (0, 0, rot)
    o.visible_camera = False; LAMPS.append((o, d, energy, on, off, mode)); return o

# ---------------------------------------------------------------- plan geometry
def _area(p): return .5*sum(a[0]*b[1]-b[0]*a[1] for a, b in zip(p, p[1:]+p[:1]))
def _ccw(p):
    p = [(float(q[0]), float(q[1])) for q in p]
    if p[0] == p[-1]: p = p[:-1]
    return p if _area(p) > 0 else p[::-1]
def _way(wid): return _ccw([MP(p) for p in next(o for o in OSM if o['id'] == wid)['rings'][0]])
def _rect(x0, y0, x1, y1): return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
def _edges(p): return list(zip(p, p[1:]+p[:1]))
def _nrm(a, c):
    """Outward normal, direction and length of a counter-clockwise footprint edge."""
    d = V((c[0]-a[0], c[1]-a[1])); L = max(d.length, 1e-6); d = d/L; return V((d.y, -d.x)), d, L
def _off(p, dist):
    """Offset a counter-clockwise polygon outward by dist (inward when negative)."""
    out = []; k = len(p)
    for i in range(k):
        n1 = _nrm(p[i-1], p[i])[0]; n2 = _nrm(p[i], p[(i+1) % k])[0]; m = n1+n2
        if m.length < 1e-5: out.append((p[i][0]+n1.x*dist, p[i][1]+n1.y*dist)); continue
        m.normalize(); q = dist/max(.35, m.dot(n1)); out.append((p[i][0]+m.x*q, p[i][1]+m.y*q))
    return out
def _clip(p, ax, v, ge=True):
    out = []; ins = lambda q: (q[ax] >= v) == ge
    for a, b in _edges(p):
        if ins(a): out.append(a)
        if ins(a) != ins(b): t = (v-a[ax])/(b[ax]-a[ax]); out.append((a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t))
    return out
def _inside(p, x, y):
    c = False
    for a, b in _edges(p):
        if (a[1] > y) != (b[1] > y) and x < a[0]+(b[0]-a[0])*(y-a[1])/(b[1]-a[1]): c = not c
    return c
def _bbox(p): return min(q[0] for q in p), min(q[1] for q in p), max(q[0] for q in p), max(q[1] for q in p)
def _obb(p):
    e = max(_edges(p), key=lambda e: (V(e[1])-V(e[0])).length); u = (V(e[1])-V(e[0])).normalized(); v = V((-u.y, u.x))
    us = [V(q).dot(u) for q in p]; vs = [V(q).dot(v) for q in p]; return u, v, min(us), max(us), min(vs), max(vs)
def _oct(cx, cy, r, k=8): return [(cx+r*math.cos(2*math.pi*(i+.5)/k), cy+r*math.sin(2*math.pi*(i+.5)/k)) for i in range(k)]

# ---------------------------------------------------------------- building pieces
def _prism(b, p, z0, z1, top=True, bottom=False):
    k = len(p); fs = [(i, (i+1) % k, k+(i+1) % k, k+i) for i in range(k)]
    if top: fs.append(tuple(range(k, 2*k)))
    if bottom: fs.append(tuple(range(k-1, -1, -1)))
    b.add([(x, y, z0) for x, y in p]+[(x, y, z1) for x, y in p], fs)
def _wall(b, a, c, z0, z1, t=.3, ext=None):
    """A wall of thickness t whose outer face lies on the footprint edge a -> c."""
    if z1-z0 < .02: return
    n, d, L = _nrm(a, c); e = t/2 if ext is None else ext
    p = V((a[0], a[1]))-d*e-n*t/2; q = V((c[0], c[1]))+d*e-n*t/2
    b.beam((p.x, p.y, (z0+z1)/2), (q.x, q.y, (z0+z1)/2), t, z1-z0, Z)
def _face(B, a, c, z0, z1, bands=(), t=.3):
    """One facade from a to c. bands = [(sill, head, module, pier, lit fraction)]: a row of openings per band.
    Walls go to B['w'], piers to B['m'] when present, one sheet of glass per band to B['g'], lit panes to B['l'] (and a sparse subset to B['l2'])."""
    n, d, L = _nrm(a, c)
    if L < .35: return
    P = lambda s, o, z: (a[0]+d.x*s-n.x*o, a[1]+d.y*s-n.y*o, z); zc = z0; pw = B.get('m') or B['w']
    for za, zb, mod, pier, lf in sorted(bands):
        if L < pier*2+.6: continue
        _wall(B['w'], a, c, zc, za, t); k = max(1, round(L/mod))
        for i in range(k+1):
            s0, s1 = max(0., i*L/k-pier/2), min(L, i*L/k+pier/2)
            if s1-s0 > .02: pw.beam(P(s0, t/2, (za+zb)/2), P(s1, t/2, (za+zb)/2), t, zb-za, Z)
        B['g'].quad(P(0, .1, za), P(L, .1, za), P(L, .1, zb), P(0, .1, zb))
        for i in range(k):
            r = R.random(); s0, s1 = i*L/k+pier/2, (i+1)*L/k-pier/2
            if r < lf: B['l'].quad(P(s0, .5, za+.05), P(s1, .5, za+.05), P(s1, .5, zb-.05), P(s0, .5, zb-.05))
            if r < lf*.28 and 'l2' in B: B['l2'].quad(P(s0, .52, za+.05), P(s1, .52, za+.05), P(s1, .52, zb-.05), P(s0, .52, zb-.05))
        zc = zb
    _wall(B['w'], a, c, zc, z1, t)
def _gable(rb, wb, p, z, rise, over=.5):
    u, v, u0, u1, v0, v1 = _obb(p); vm = (v0+v1)/2; hw = (v1-v0)/2; P = lambda a, b, zz: (u.x*a+v.x*b, u.y*a+v.y*b, zz)
    for vv, s in ((v1, 1), (v0, -1)):
        ze = z-over*rise/hw; rb.quad(P(u0-over, vm, z+rise), P(u1+over, vm, z+rise), P(u1+over, vv+s*over, ze), P(u0-over, vv+s*over, ze))
    for uu in (u0, u1): wb.ngon([P(uu, v0, z), P(uu, v1, z), P(uu, vm, z+rise)])
def _barrel(rb, wb, p, z, rise, over=.4, k=10):
    u, v, u0, u1, v0, v1 = _obb(p); vm = (v0+v1)/2; hw = (v1-v0)/2; P = lambda a, b, zz: (u.x*a+v.x*b, u.y*a+v.y*b, zz)
    arc = [(vm-hw*math.cos(math.pi*i/k), z+rise*math.sin(math.pi*i/k)) for i in range(k+1)]
    for (va, za), (vb, zb) in zip(arc, arc[1:]): rb.quad(P(u0-over, va, za), P(u1+over, va, za), P(u1+over, vb, zb), P(u0-over, vb, zb))
    for uu in (u0, u1): wb.ngon([P(uu, va, za) for va, za in arc])
def _scaf(b, a, c, h, out=1.3, bay=2.6, lift=2.0, r=.055, z0=0.):
    n, d, L = _nrm(a, c)
    if L < 2: return
    k = max(1, round(L/bay)); P = lambda s, o, z: (a[0]+d.x*s+n.x*o, a[1]+d.y*s+n.y*o, z)
    for i in range(k+1):
        for o in (.25, out): b.beam(P(i*L/k, o, z0), P(i*L/k, o, z0+h), r)
    z = z0+lift
    while z <= z0+h+.01:
        for o in (.25, out): b.beam(P(0, o, z), P(L, o, z), r)
        b.beam(P(0, (out+.25)/2, z-.04), P(L, (out+.25)/2, z-.04), out-.3, .04, Z); z += lift
    for i in range(0, k, 2): b.beam(P(i*L/k, out, z0), P((i+1)*L/k, out, z0+min(h, 2*lift)), r*.8)
def _mound(b, x, y, r, h, g):
    ring = lambda rr, z: [(x+rr*math.cos(t)*g.uniform(.75, 1.15), y+rr*math.sin(t)*g.uniform(.75, 1.15), z) for t in (2*math.pi*i/7 for i in range(7))]
    b.loft([ring(r, 0), ring(r*.6, h*.7), ring(r*.18, h)])
def _fig(pp, sh, sk, x, y, z=0., a=0., h=1.72, stride=.1):
    """A light figure (about 130 triangles): legs to pp, torso and arms to sh, head to sk."""
    c, s = math.cos(a), math.sin(a); k = h/1.72; W = lambda lx, ly, lz: (x+(c*lx-s*ly)*k, y+(s*lx+c*ly)*k, z+lz*k)
    for q in (-1, 1):
        pp.beam(W(q*.09, q*stride, 0), W(q*.085, 0, .9), .13*k, .15*k); sh.beam(W(q*.24, 0, 1.43), W(q*.27, -q*stride*.8, .9), .085*k, .085*k)
    ring = lambda zz, rx, ry: [W(rx*math.cos(t), ry*math.sin(t), zz) for t in (i*math.pi/3 for i in range(6))]
    sh.loft([ring(.86, .17, .11), ring(1.16, .19, .125), ring(1.44, .21, .12), ring(1.5, .08, .07)])
    sk.loft([ring(1.5, .05, .05), ring(1.57, .085, .09), ring(1.67, .09, .1), ring(1.75, .05, .06)])
def _crowd(tag, n, boxes, on, off, kind='public', per=3, groups=3):
    """groups alternative arrangements of n figures in boxes [(x0, y0, x1, y1, z)]; one is shown at a time, so people jump and never glide."""
    gs = []; tm = {'public': ('person', 'tm_coat'), 'old': ('person', 'tm_shirt'), 'crew': ('person', 'hiviz')}[kind]
    for gi in range(groups):
        pp, sh, sk = Batch('%s legs %d' % (tag, gi), tm[0], True), Batch('%s torsos %d' % (tag, gi), tm[1], True), Batch('%s heads %d' % (tag, gi), 'skin', True)
        for i in range(n):
            x0, y0, x1, y1, z = R.choice(boxes); _fig(pp, sh, sk, R.uniform(x0, x1), R.uniform(y0, y1), z, R.uniform(0, 6.28), R.uniform(1.6, 1.86), R.choice((.04, .1, .16)))
        gs.append(_done(pp, sh, sk))
    FLICK.append((gs, on, off, per)); return gs
def _crane(tag, H=30., J=30., CJ=9., sched=()):
    """A tower crane (illustrative). The jib turns in jumps. sched = [(on, off, (x, y), base angle)]."""
    e = group('Tower crane '+tag); ma = Batch('Crane mast '+tag, 'crane'); jb = Batch('Crane jib '+tag, 'boom'); bl = Batch('Crane ballast '+tag, 'tm_conc'); s = .8
    for sx in (-s, s):
        for sy in (-s, s): ma.beam((sx, sy, 0), (sx, sy, H), .14)
    z = 0.
    while z < H-.1:
        z1 = min(H, z+3.)
        for x0, y0, x1, y1 in ((-s, -s, s, -s), (s, -s, s, s), (s, s, -s, s), (-s, s, -s, -s)):
            ma.beam((x0, y0, z1), (x1, y1, z1), .08); ma.beam((x0, y0, z), (x1, y1, z1), .07)
        z = z1
    bl.box((-2.4, -2.4, 0), (2.4, 2.4, .6)); ma.box((-1, -1, H), (1, 1, H+1.3))
    jb.box((.9, -1.9, H-.3), (2.5, -.7, H+1.7)); zb, zt = H+1.5, H+2.9
    for sy in (-.55, .55): jb.beam((-CJ, sy, zb), (J, sy, zb), .14)
    jb.beam((0, 0, zt), (J-2, 0, zt), .14); x = 0.
    while x < J-2.1:
        for sy in (-.55, .55): jb.beam((x, sy, zb), (x+2, 0, zt), .07); jb.beam((x+2, 0, zt), (x+4, sy, zb), .07)
        jb.beam((x, -.55, zb), (x, .55, zb), .07); x += 4
    jb.beam((0, 0, H+1.3), (0, 0, H+7.5), .3); jb.beam((0, 0, H+7.5), (J*.62, 0, zt), .05); jb.beam((0, 0, H+7.5), (-CJ+1, 0, zb), .05)
    bl.box((-CJ, -.9, zb-1.9), (-CJ+2.8, .9, zb-.1)); jb.beam((J*.55, 0, zb), (J*.55, 0, H-11), .03); jb.box((J*.55-.3, -.3, H-11.6), (J*.55+.3, .3, H-11))
    mo, bo = ma.done(), bl.done(); jo = jb.done(); attach(e, mo, bo, jo); CRANES.append((e, [mo, bo, jo], jo, list(sched))); return e
def _smoke(tag, x, y, seed, k=15):
    """A leaning column of overlapping soft lumps; three versions alternate so it boils in jumps like a real timelapse."""
    b = Batch('Smoke '+tag, 'tm_smoke', True); g = _rnd.Random(seed)
    for i in range(k):
        z = 2.+i*2.3+g.uniform(-.5, .5); r = 1.7+i*.42+g.uniform(-.25, .35); cx = x-.42*i**1.4+g.uniform(-.7, .7); cy = y+.16*i**1.4+g.uniform(-.7, .7)
        b.loft([[(cx+r*math.sin(p)*math.cos(t), cy+r*math.sin(p)*math.sin(t), z-r*.9*math.cos(p)) for t in (j*math.pi/4 for j in range(8))] for p in (.25, .9, 1.57, 2.25, 2.9)])
    return b.done()
def _ruin(tag, p, h, seed, fire=True, tall=1.):
    """The loss on screen: broken walls, rubble, embers, smoke and a low glow from Y_BOMB; then cleared footings until Y_CLEAR_END."""
    g = _rnd.Random(seed); ch = Batch('Ruin walls '+tag, 'tm_char'); rb = Batch('Ruin rubble '+tag, 'tm_rubble', True); em = Batch('Embers '+tag, 'tm_ember'); x0, y0, x1, y1 = _bbox(p)
    for a, c in _edges(p):
        n, d, L = _nrm(a, c); k = max(1, round(L/1.9))
        for i in range(k):
            hh = h*tall*g.choice((.08, .12, .2, .3, .3, .45, .6, .8, 1.))
            _wall(ch, (a[0]+d.x*i*L/k, a[1]+d.y*i*L/k), (a[0]+d.x*(i+1)*L/k, a[1]+d.y*(i+1)*L/k), 0, hh, .45, 0)
    for i in range(int((x1-x0)*(y1-y0)/70)+3): _mound(rb, g.uniform(x0+1, x1-1), g.uniform(y0+1, y1-1), g.uniform(1.6, 3.4), g.uniform(.5, 1.5), g)
    for i in range(6):
        x, y = g.uniform(x0+1, x1-1), g.uniform(y0+1, y1-1); ch.beam((x, y, .3), (x+g.uniform(-5, 5), y+g.uniform(-4, 4), g.uniform(1.2, 4.2)), .24)
    for i in range(9 if fire else 0):
        x, y, s, z = g.uniform(x0+1.5, x1-1.5), g.uniform(y0+1.5, y1-1.5), g.uniform(.5, 1.2), g.uniform(.5, 1.5); em.quad((x-s, y-s, z), (x+s, y-s, z), (x+s, y+s, z), (x-s, y+s, z))
    _reg(_done(ch, rb), Y_BOMB, None, Y_RUIN_END); _reg(_done(em), Y_BOMB, None, Y_BOMB+.5)
    cl = Batch('Cleared footings '+tag, 'tm_rubble'); cm = Batch('Cleared heaps '+tag, 'tm_rubble', True)
    for a, c in _edges(p): _wall(cl, a, c, 0, .28, .5)
    for i in range(3): _mound(cm, g.uniform(x0+1, x1-1), g.uniform(y0+1, y1-1), g.uniform(1.5, 2.6), g.uniform(.4, .8), g)
    _reg(_done(cl, cm), Y_RUIN_END, None, Y_CLEAR_END)
    if fire:
        cx, cy = (x0+x1)/2, (y0+y1)/2
        FLICK.append(([[_smoke('%s %d' % (tag, i), cx+g.uniform(-3, 3), cy+g.uniform(-2, 2), seed*7+i)] for i in range(3)], Y_BOMB, Y_BOMB+.42, 2))
        _lamp('Fire glow '+tag, 'POINT', (cx, cy, 2.2), 2600, Y_BOMB, Y_BOMB+.6, 'fire', (1, .36, .08), 1.6)
def _simple(tag, p, h, on, grow=.8, off=INF, wall='tm_white', roofm='roof', roof='flat', rise=1.6, floors=1, lit=.4, litm='tm_warm', win=(3., 1.3), over=.35, lit_off=INF, lit_on=None):
    """An honest plain volume on a mapped footprint: walls with a row of openings per floor, a dark core, a roof, some lit windows."""
    p = _ccw(p); B = {'w': Batch(tag+' walls', wall), 'g': Batch(tag+' glass', 'glass'), 'l': Batch(tag+' lit windows', litm)}; kb = Batch(tag+' core', 'joint'); rb = Batch(tag+' roof', roofm)
    fh = h/floors; bands = [(i*fh+min(1., fh*.28), i*fh+fh-min(.75, fh*.2), win[0], win[1], lit) for i in range(floors)]
    for a, c in _edges(p): _face(B, a, c, 0, h, bands)
    u, v, u0, u1, v0, v1 = _obb(p); _prism(kb, _off(p, -min(1., (v1-v0)*.22)), .02, h-.05)
    if roof == 'flat': _prism(rb, _off(p, over), h, h+.3, bottom=True)
    elif roof == 'gable': _gable(rb, B['w'], p, h, rise, over)
    else: _barrel(rb, B['w'], p, h, rise, over)
    w, g, l = (B[k].done() for k in 'wgl'); k, r = kb.done(), rb.done()
    _reg([w, k], on, on+grow*.8, off); _reg([r, g], on+grow*.8, None, off); _reg([l], lit_on or on+grow, None, min(off, lit_off)); return dict(w=w, g=g, l=l, k=k, r=r)

# ================================================================ 1917-1944: hangars, hut, the 1939 building (positions illustrative)
R39 = _rect(262., 62., 298., 76.)     # the 1939 building sits inside the footprint the 1969 terminal later takes
def _shed(tag, x0, y0, x1, y1, h, rise, kind, wall, roofm, T, door_w, door_h, light):
    """A hangar whose ridge runs north-south with its doors in the north gable, toward the field."""
    p = _rect(x0, y0, x1, y1); wb = Batch(tag+' walls', wall); rb = Batch(tag+' roof', roofm); db = Batch(tag+' doors', 'joint'); lb = Batch(tag+' door light', 'tm_tung'); fr = Batch(tag+' frame', 'tm_timber' if kind == 'gable' else 'tm_stl')
    for a, c in _edges(p): _wall(wb, a, c, 0, h, .25)
    (_gable if kind == 'gable' else _barrel)(rb, wb, p, h, rise, .5)
    cx = (x0+x1)/2; db.quad((cx-door_w/2, y0-.04, 0), (cx+door_w/2, y0-.04, 0), (cx+door_w/2, y0-.04, door_h), (cx-door_w/2, y0-.04, door_h))
    lb.quad((cx-1.6, y0-.08, 0), (cx+1.6, y0-.08, 0), (cx+1.6, y0-.08, door_h-.4), (cx-1.6, y0-.08, door_h-.4))
    k = max(2, round((y1-y0)/4.5))
    for i in range(k+1):                                              # the frame goes up first
        y = y0+.3+(y1-y0-.6)*i/k
        for x in (x0+.3, x1-.3): fr.beam((x, y, 0), (x, y, h), .22)
        fr.beam((x0+.3, y, h), (cx, y, h+rise*.96), .18); fr.beam((x1-.3, y, h), (cx, y, h+rise*.96), .18)
    a, b = T; _reg(_done(fr), a, a+(b-a)*.45, Y_BOMB); _reg(_done(wb), a+(b-a)*.4, a+(b-a)*.85, Y_BOMB); _reg(_done(rb, db), a+(b-a)*.85, None, Y_BOMB)
    if light: _reg(_done(lb), b, None, Y_BOMB)
    return p
def _era1():
    # --- timber military hangar (illustrative form: gabled, boarded, about 18 x 22 m)
    h1 = _shed('Hangar 1918', 351., 56., 369., 78., 5.2, 3.0, 'gable', 'tm_timber', 'tm_tin', Y_H1, 13., 4.4, False)
    _ruin('hangar 1918', h1, 5.2, 11, fire=True, tall=.45)
    _crowd('Hangar 1918 crew', 6, [(347, 50, 373, 56, 0), (349, 57, 371, 77, 0)], Y_H1[0], Y_H1[1], 'old')
    # --- arched civil hangar (illustrative form: steel ribs, sheet roof, rendered gables, about 26 x 32 m)
    h2 = _shed('Hangar 1929', 400., 52., 426., 84., 5.5, 5.2, 'barrel', 'tm_render', 'tm_tin', Y_H2, 19., 5.6, False)       # no light: the field had no electricity in 1933 (S6)
    _ruin('hangar 1929', h2, 6.5, 12, fire=True, tall=.6)
    _crowd('Hangar 1929 crew', 7, [(396, 45, 430, 52, 0), (401, 53, 425, 83, 0)], Y_H2[0], Y_H2[1], 'old')
    # --- station hut of the first civil years
    hut = _simple('Station hut 1932', _rect(304., 64., 314., 71.), 3.3, Y_HUT[0], Y_HUT[1]-Y_HUT[0], Y_BOMB, 'tm_render', 'tm_tile', 'gable', 1.9, 1, .6, 'tm_tung', (2.5, 1.3), lit_on=Y_HUT_LIT)
    _ruin('station hut', _rect(304., 64., 314., 71.), 3.3, 13, fire=False)
    # --- the 1939 airport building (illustrative form: rendered masonry, two-storey wings, a taller centre with a lookout room)
    B = {'w': Batch('Airport building 1939 walls', 'tm_render'), 'g': Batch('Airport building 1939 glass', 'glass'), 'l': Batch('Airport building 1939 lit windows', 'tm_tung')}
    C = {'w': Batch('Airport building 1939 centre walls', 'tm_render'), 'g': B['g'], 'l': B['l']}
    wing = [(1.0, 3.0, 2.4, 1.1, .55), (5.0, 7.0, 2.4, 1.1, .45)]; centre = [(.5, 3.4, 2.0, .55, .85), (5.0, 7.2, 2.0, .7, .6), (8.7, 10.5, 2.0, .9, .5)]
    for x0, x1 in ((262., 274.), (286., 298.)):
        for a, c in _edges(_rect(x0, 62., x1, 76.)): _face(B, a, c, 0, 8.0, wing)
    cp = _rect(273.9, 61., 286.1, 77.)
    for a, c in _edges(cp): _face(C, a, c, 0, 11.4, centre)
    kb = Batch('Airport building 1939 core', 'joint'); _prism(kb, _rect(263., 63., 297., 75.), .02, 7.9); _prism(kb, _rect(275., 62., 285., 76.), .02, 11.3)
    rf = Batch('Airport building 1939 roofs', 'roof'); _prism(rf, _off(_rect(262., 62., 274., 76.), .3), 8.0, 8.3, bottom=True); _prism(rf, _off(_rect(286., 62., 298., 76.), .3), 8.0, 8.3, bottom=True); _prism(rf, _off(cp, .35), 11.4, 11.75, bottom=True)
    lk = {'w': Batch('Lookout room 1939 frame', 'tm_render'), 'g': Batch('Lookout room 1939 glass', 'glass'), 'l': Batch('Lookout room 1939 light', 'tm_tung')}
    for a, c in _edges(_rect(277., 64., 283., 70.)): _face(lk, a, c, 11.75, 14.3, [(12.5, 14.0, 1.5, .18, 1.)], .2)
    _prism(lk['w'], _off(_rect(277., 64., 283., 70.), .5), 14.3, 14.55, bottom=True); lk['w'].beam((280., 67., 14.55), (280., 67., 19.), .09)
    te = Batch('Field terrace 1939', 'tm_render'); te.box((264., 58.4, 3.5), (296., 62., 3.75))
    for i in range(9): te.beam((264.3+i*3.92, 58.7, 0), (264.3+i*3.92, 58.7, 3.5), .32)
    te.box((276., 77., 3.3), (284., 80.2, 3.5)); te.beam((276.4, 79.9, 0), (276.4, 79.9, 3.3), .25); te.beam((283.6, 79.9, 0), (283.6, 79.9, 3.3), .25)
    ea = Batch('Airport building 1939 ground', 'tm_earth'); _prism(ea, _off(R39, 2.5), 0, .08)
    ft = Batch('Airport building 1939 footings', 'tm_conc')
    for a, c in _edges(_off(R39, .25)): _wall(ft, a, c, 0, .5, .8)
    sc = Batch('Timber scaffold 1939', 'tm_timber')
    for a, c in _edges(_rect(261.5, 60.5, 298.5, 77.5)): _scaf(sc, a, c, 9.5, 1.4, 3.0, 2.2, .075)
    _reg(_done(ea), Y39_A, None, Y39_OPEN); _reg(_done(ft), Y39_A+.12, None, Y_BOMB)
    _reg(_done(B['w']), Y39_A+.3, Y39_WALL-.15, Y_BOMB); _reg(_done(C['w'], kb), Y39_A+.3, Y39_WALL+.1, Y_BOMB)
    _reg(_done(rf), Y39_WALL+.1, None, Y_BOMB); _reg(_done(lk['w'], lk['g']), Y39_WALL+.15, Y39_GLASS, Y_BOMB)
    _reg(_done(B['g'], te), Y39_GLASS, None, Y_BOMB); _reg(_done(B['l'], lk['l']), Y39_OPEN, None, Y_BOMB)
    _reg(_done(sc), Y39_A+.35, None, Y39_GLASS+.1)
    _crowd('Building 1939 crew', 9, [(258, 56, 302, 61, 0), (258, 77, 302, 82, 0), (263, 63, 297, 75, .1)], Y39_A, Y39_OPEN, 'old')
    _crowd('Building 1939 public', 8, [(268, 77.5, 292, 84, 0), (266, 55, 294, 58, 0)], Y39_OPEN, Y_BOMB, 'public')
    _lamp('Site lamp 1939', 'SPOT', (280, 69, 20), 5000, Y39_A, Y39_OPEN, 'steady', (1, .8, .55))
    _lamp('Door lamp 1939', 'AREA', (280, 79, 3.2), 260, Y39_OPEN, Y_BOMB, 'steady', (1, .66, .34), 5.)
    _ruin('airport building 1939', _rect(262., 61., 298., 77.), 8.0, 14, fire=True, tall=1.1)

# ================================================================ 1948: the provisional station (three mapped sheds; the choice is illustrative)
def _provisional():
    for wid, h, lit in (('w975804443', 3.8, .7), ('w975804444', 3.8, .5), ('w975804446', 3.2, .4)):
        _simple('Provisional station '+wid, _way(wid), h, Y_PROV[0], Y_PROV[1]-Y_PROV[0], INF, 'tm_render', 'tm_tile', 'gable', 1.5, 1, lit, 'tm_tung', (2.6, 1.3))
    _crowd('Provisional station public', 5, [(322, 61.5, 350, 66, 0)], Y_PROV[1], Y_OLD_OPEN, 'public')

# ================================================================ 1965-1969: the terminal now called "Aerogară veche", its tower, and the 2001 addition
def _old_terminal():
    full = _way('w175699275'); A = _ccw(_clip(full, 0, 296.5, False)); X = _ccw(_clip(full, 0, 296.5, True))
    tip = max(A, key=lambda q: q[1]); i = A.index(tip); porch = [A[i-1], tip, A[(i+1) % len(A)]]; A = [q for q in A if q != tip]      # the pointed south bay is read as an entrance canopy
    H = 8.4; Ai = _off(A, -.55); x0, y0, x1, y1 = _bbox(A)
    ea = Batch('Old terminal ground', 'tm_earth'); _prism(ea, _off(A, 2.2), 0, .08)
    ft = Batch('Old terminal footings', 'tm_conc')
    for a, c in _edges(_off(A, .25)): _wall(ft, a, c, 0, .5, .8)
    fr = Batch('Old terminal concrete frame', 'tm_conc')
    for a, c in _edges(Ai):
        n, d, L = _nrm(a, c); k = max(1, round(L/5.4))
        for j in range(k): fr.beam((a[0]+d.x*j*L/k, a[1]+d.y*j*L/k, 0), (a[0]+d.x*j*L/k, a[1]+d.y*j*L/k, H), .4)
        for z in (4.0, H-.2): _wall(fr, a, c, z-.45, z, .35)
    for x in np.arange(x0+5, x1-2, 6.):
        for y in np.arange(y0+6, y1-2, 6.):
            if _inside(_off(A, -3.), x, y): fr.beam((x, y, 0), (x, y, H), .4)
    s1 = Batch('Old terminal first floor', 'tm_conc'); _prism(s1, _off(A, -.45), 3.95, 4.2, bottom=True)
    rf = Batch('Old terminal roof', 'roof'); _prism(rf, _off(A, .5), H, H+.35, bottom=True)
    B = {'w': Batch('Old terminal walls', 'tm_white'), 'g': Batch('Old terminal glass', 'glass'), 'l': Batch('Old terminal lit windows', 'tm_warm'), 'l2': Batch('Old terminal late windows', 'tm_fluo')}
    rib = (5.2, 7.3, 1.8, .24, .7)
    for a, c in _edges(A):
        n = _nrm(a, c)[0]
        _face(B, a, c, 0, H, [(.4, 3.5, 2.4, .36, .85), rib] if n.y > .7 else [(.9, 3.3, 3.0, 1.0, .6), rib] if n.y < -.7 else [(1.0, 3.2, 3.2, 1.6, .5), rib])
    kb = Batch('Old terminal core', 'joint'); _prism(kb, _off(A, -1.1), .02, H-.05)
    # control tower on the small north-west projection of the footprint (position and height estimated)
    tw = [q for q in A if 288.5 < q[0] < 296.4 and 72 < q[1] < 83]; tcx = sum(q[0] for q in tw)/len(tw); tcy = sum(q[1] for q in tw)/len(tw)
    sh = Batch('Control tower shaft', 'tm_white'); _prism(sh, _rect(tcx-2.9, tcy-3.6, tcx+2.9, tcy+3.6), H+.35, 14.0)
    cab = {'w': Batch('Control cab frame', 'tm_white'), 'g': Batch('Control cab glass', 'glass'), 'l': Batch('Control cab light', 'tm_fluo'), 'r': Batch('Control cab roof', 'roof'), 'x': Batch('Tower beacon', 'red')}
    _prism(cab['w'], _oct(tcx, tcy, 4.4), 14.0, 14.3, bottom=True); _prism(cab['w'], _oct(tcx, tcy, 3.7), 14.3, 15.1, top=False)
    lo, hi = _oct(tcx, tcy, 3.7), _oct(tcx, tcy, 4.25)
    for j in range(8):
        a, b_, c, d = lo[j], lo[(j+1) % 8], hi[(j+1) % 8], hi[j]; cab['g'].quad((*a, 15.1), (*b_, 15.1), (*c, 17.1), (*d, 17.1)); cab['w'].beam((*a, 15.1), (*d, 17.1), .12)
    _prism(cab['r'], _oct(tcx, tcy, 4.8), 17.1, 17.45, bottom=True); cab['l'].ngon([(x, y, 17.05) for x, y in _oct(tcx, tcy, 3.0)][::-1])
    cab['w'].beam((tcx, tcy, 17.45), (tcx, tcy, 22.5), .1); cab['x'].tube((tcx, tcy, 22.5), (tcx, tcy, 22.8), .16, n=8)
    pc = Batch('Old terminal entrance canopy', 'tm_white'); _prism(pc, porch, 3.7, 4.05, bottom=True)
    pm = ((porch[0][0]+porch[2][0])/2, (porch[0][1]+porch[2][1])/2)
    for q in (porch[1], ((porch[0][0]+porch[1][0])/2, (porch[0][1]+porch[1][1])/2), ((porch[2][0]+porch[1][0])/2, (porch[2][1]+porch[1][1])/2)):
        pc.beam((q[0]+(pm[0]-q[0])*.12, q[1]+(pm[1]-q[1])*.12, 0), (q[0]+(pm[0]-q[0])*.12, q[1]+(pm[1]-q[1])*.12, 3.7), .3)
    sc = Batch('Old terminal scaffold', 'scaf')
    for a, c in _edges(A):
        if _nrm(a, c)[2] > 7: _scaf(sc, a, c, 9.4)
    _reg(_done(ea), Y_OLD_A, None, Y_OLD_OPEN); _reg(_done(ft), Y_OLD_A+.2, None)
    _reg(_done(fr), Y_OLD_F0, Y_OLD_F1); _reg(_done(s1), (Y_OLD_F0+Y_OLD_F1)/2, None); _reg(_done(rf), Y_OLD_F1+.05, None)
    _reg(_done(B['w'], kb), Y_OLD_F1, Y_OLD_W1); _reg(_done(sh), Y_OLD_F1+.3, Y_OLD_W1+.2)
    _reg(_done(cab['w'], cab['g'], cab['r']), Y_OLD_W1+.3, None); _reg(_done(B['g']), Y_OLD_GL, None); _reg(_done(pc), Y_OLD_GL+.35, None)
    _reg(_done(B['l']), Y_OLD_OPEN, None, Y_OLD_QUIET); _reg(_done(B['l2']), Y_OLD_QUIET, None); _reg(_done(cab['l'], cab['x']), Y_OLD_OPEN, None)
    _reg(_done(sc), Y_OLD_F0+.1, None, Y_OLD_GL+.2)
    _crowd('Old terminal crew', 10, [(x0-5, y0-5, x1+5, y0-1, 0), (x0-5, y1+1, x1+5, y1+8, 0), (x0+2, y0+3, x1-3, y1-12, .1)], Y_OLD_A, Y_OLD_OPEN, 'old')
    px0, px1 = sorted((porch[0][0], porch[2][0]))
    _crowd('Old terminal public', 9, [(px0+3, porch[1][1]-6.5, px1-3, porch[1][1]+3, 0)], Y_OLD_OPEN, Y_OLD_QUIET, 'public')
    _lamp('Site lamp old terminal', 'SPOT', ((x0+x1)/2, (y0+y1)/2, 26), 14000, Y_OLD_A, Y_OLD_OPEN, 'steady', (1, .82, .6))
    _lamp('Old terminal entrance light', 'AREA', (porch[1][0], porch[1][1]-5, 3.6), 420, Y_OLD_OPEN, Y_OLD_QUIET, 'steady', (1, .8, .55), 7.)
    _lamp('Control cab glow', 'POINT', (tcx, tcy, 16.4), 90, Y_OLD_OPEN, INF, 'steady', (.75, .9, 1), .5)
    # --- the 2000-01 addition: the western block of the mapped footprint (which part is the addition is an estimate)
    HX = 7.6; E = {'w': Batch('Old terminal addition walls', 'tm_white'), 'g': Batch('Old terminal addition glass', 'glass'), 'l': Batch('Old terminal addition lit windows', 'tm_warm'), 'l2': Batch('Old terminal addition late windows', 'tm_fluo')}
    for a, c in _edges(X): _face(E, a, c, 0, HX, [(.5, 3.3, 2.4, .32, .75), (4.7, 6.8, 2.4, .32, .6)])
    ek = Batch('Old terminal addition core', 'joint'); _prism(ek, _off(X, -1.1), .02, HX-.05); er = Batch('Old terminal addition roof', 'roof'); _prism(er, _off(X, .4), HX, HX+.3, bottom=True)
    es = Batch('Old terminal addition scaffold', 'scaf')
    for a, c in _edges(X):
        if _nrm(a, c)[2] > 7 and abs(a[0]-296.5) > .1: _scaf(es, a, c, 8.4)
    a_, b_ = Y_OLDX; _reg(_done(E['w'], ek), a_+.1, a_+.8); _reg(_done(er, E['g']), a_+.85, None); _reg(_done(E['l']), b_, None, Y_OLD_QUIET); _reg(_done(E['l2']), Y_OLD_QUIET, None); _reg(_done(es), a_+.1, None, b_-.1)
    bx = _bbox(X); _crowd('Old terminal addition crew', 7, [(bx[0], bx[3]+1, bx[2]+4, bx[3]+7, 0), (bx[2]+1, bx[1], bx[2]+6, bx[3], 0)], a_, b_, 'crew')
    return (x0, y0, x1, y1)

# ================================================================ 2007-2009: the arrivals and departures halls
def _hall(tag, p, T, core, crane_at, north=False, front_y=.85):
    """A two-level steel and glass hall on a mapped footprint, built in order: ground, frame, roof, cladding, glazing, lights."""
    h = H_HALL; x0, y0, x1, y1 = _bbox(p)
    B = {'w': Batch(tag+' cladding', 'tm_panel'), 'm': Batch(tag+' mullions', 'frame'), 'g': Batch(tag+' glass', 'glass'), 'l': Batch(tag+' unused', 'tm_fluo')}
    N = {'w': Batch(tag+' north cladding', 'tm_panel'), 'm': Batch(tag+' north mullions', 'frame'), 'g': Batch(tag+' north glass', 'glass'), 'l': B['l']}
    front = []
    for a, c in _edges(p):
        n, d, L = _nrm(a, c); isn = north and a[1] < YN+.02 and c[1] < YN+.02
        if n.y > front_y and L > 5: bands = [(.25, 4.7, 2.4, .1, 0), (5.9, h-.7, 2.4, .1, 0)]; front.append((a, c))
        elif isn: bands = [(.25, 4.3, 2.4, .12, 0), (6.3, h-.9, 2.4, .12, 0)]
        elif n.y < -.8: bands = [(6.3, h-.9, 2.4, .12, 0)]
        else: bands = [(6.6, h-1.2, 3.6, .5, 0)]
        _face(N if isn else B, a, c, 0, h, bands, .25)
    ea = Batch(tag+' ground', 'tm_earth'); ep = _off(p, 2.5); _prism(ea, [(x, max(y, YN)) for x, y in ep] if north else ep, 0, .08)
    gs = Batch(tag+' ground slab', 'floor'); _prism(gs, _off(p, -.3), 0, .12)
    fr = Batch(tag+' steel frame', 'tm_stl'); pin = _off(p, -1.0); xs = list(np.arange(x0+1.6, x1-.5, 9.)); ys = list(np.arange(y0+1.6, y1-.5, 9.))
    for y in ys:
        row = [x for x in xs if _inside(pin, x, y)]
        for x in row: fr.beam((x, y, 0), (x, y, h-.1), .45)
        if len(row) > 1: fr.beam((min(row), y, h-.4), (max(row), y, h-.4), .6, .3)
    for x in xs:
        col = [y for y in ys if _inside(pin, x, y)]
        if len(col) > 1: fr.beam((x, min(col), h-.4), (x, max(col), h-.4), .3, .6, Z)
    s1 = Batch(tag+' first floor', 'floor'); _prism(s1, _off(p, -.45), 5.3, 5.6, bottom=True)
    ck = Batch(tag+' inner rooms', 'int_w'); ck.box((core[0], core[1], .12), (core[2], core[3], h-.4))
    la = Batch(tag+' ceiling lights', 'tm_lamp'); pl = _off(p, -2.5)
    for x in np.arange(x0+3, x1, 7.6):
        for y in np.arange(y0+3, y1, 7.6):
            if _inside(pl, x, y) and not (core[0]-1 < x < core[2]+1 and core[1]-1 < y < core[3]+1):
                for z in (h-.5, 5.25): la.quad((x-1.3, y-.4, z), (x-1.3, y+.4, z), (x+1.3, y+.4, z), (x+1.3, y-.4, z))
    rp = _off(p, 1.0)
    if north: rp = [(x, max(y, YN)) for x, y in rp]
    fa = Batch(tag+' roof edge', 'tm_panel'); _prism(fa, rp, h, h+.5, top=False, bottom=True); rt = Batch(tag+' roof', 'roof'); rt.ngon([(x, y, h+.5) for x, y in rp])
    pb = Batch(tag+' roof plant', 'grey'); rl = Batch(tag+' rooflights', 'tm_sky'); pi = _off(p, -6.)
    for fx, fy in ((.18, .3), (.5, .22), (.82, .3), (.3, .72), (.7, .72)):
        x, y = x0+(x1-x0)*fx, y0+(y1-y0)*fy
        if _inside(pi, x, y): pb.box((x-3.4, y-1.7, h+.5), (x+3.4, y+1.7, h+2.6))
    for fx in (.2, .35, .5, .65, .8):
        x, y = x0+(x1-x0)*fx, y0+(y1-y0)*.5
        if _inside(pi, x, y-7) and _inside(pi, x, y+7): pb.box((x-1.5, y-7, h+.5), (x+1.5, y+7, h+.95)); rl.quad((x-1.3, y-6.8, h+.97), (x+1.3, y-6.8, h+.97), (x+1.3, y+6.8, h+.97), (x-1.3, y+6.8, h+.97))
    # landside canopy, entrances and a band of plain sign blocks (no name, no brand)
    cn = Batch(tag+' landside canopy', 'tm_panel'); cc = Batch(tag+' canopy posts', 'chrome'); cs = Batch(tag+' canopy lights', 'tm_warm'); sg = Batch(tag+' sign blocks', 'tm_sign'); dg = Batch(tag+' entrance glass', 'glass'); df = Batch(tag+' entrance frames', 'frame')
    sc = Batch(tag+' scaffold', 'scaf'); fl = sum(_nrm(a, c)[2] for a, c in front); run = 0.; mid = None
    for a, c in front:
        n, d, L = _nrm(a, c); P = lambda s, o, z: (a[0]+d.x*s+n.x*o, a[1]+d.y*s+n.y*o, z)
        cn.beam(P(0, 3.7, 5.2), P(L, 3.7, 5.2), 7.4, .42, Z); cs.beam(P(.6, 3.4, 4.97), P(L-.6, 3.4, 4.97), .3, .03, Z); k = max(1, round(L/8.))
        for i in range(k+1): cc.beam(P(i*L/k, 6.9, 0), P(i*L/k, 6.9, 5.), .24)
        for fq in (.3, .7):                                                  # two glazed entrance lobbies along the whole front
            s = fl*fq-run
            if 4 < s < L-4:
                for o in (0., 3.2): dg.quad(P(s-3.4, o, .1), P(s+3.4, o, .1), P(s+3.4, o, 3.3), P(s-3.4, o, 3.3))
                for ss in (s-3.4, s+3.4): dg.quad(P(ss, 0, .1), P(ss, 3.2, .1), P(ss, 3.2, 3.3), P(ss, 0, 3.3)); df.beam(P(ss, 3.2, 0), P(ss, 3.2, 3.4), .12)
                df.beam(P(s-3.5, 1.6, 3.4), P(s+3.5, 1.6, 3.4), 3.4, .14, Z); df.beam(P(s, 3.2, 0), P(s, 3.2, 3.4), .1)
        if run <= fl/2 <= run+L: mid = P(fl/2-run, 3.7, 4.75), math.atan2(d.y, d.x)
        s = max(2., fl*.3-run); g = _rnd.Random(len(tag))
        while s < min(L-2., fl*.7-run):
            w = g.choice((.55, .7, .7, .85))
            if g.random() < .15: s += 1.; continue
            sg.quad(P(s, 1.06, h+.75), P(s+w, 1.06, h+.75), P(s+w, 1.06, h+1.85), P(s, 1.06, h+1.85)); s += w+.24
        _scaf(sc, a, c, h+.6, 1.4, 3.0)
        run += L
    for a, c in _edges(p):
        n, d, L = _nrm(a, c)
        if abs(n.x) > .8 and L > 12: _scaf(sc, a, c, h+.6, 1.4, 3.0)
    _reg(_done(ea), T['found'], None, T['open']); _reg(_done(gs), T['found']+.05, None)
    _reg(_done(fr), T['f0'], T['f1']); _reg(_done(s1), (T['f0']+T['f1'])/2, None)
    _reg(_done(fa, rt, pivot=(x0-1.5, 0, 0)), T['r0'], T['r1'], INF, 'x')
    _reg(_done(B['w'], B['m'], ck), T['c0'], T['c1']); _reg(_done(B['g'], pb, cn, cc, dg, df), T['glass'], None)
    if north: _reg(_done(N['w'], N['m']), T['c0'], T['c1'], Y_EXT_BOX); _reg(_done(N['g']), T['glass'], None, Y_EXT_BOX)   # the extension's own back wall takes over
    _reg(_done(la, rl, cs, sg), T['open'], None); _reg(_done(sc), T['f0'], None, T['glass'])
    fy = max(q[1] for a, c in front for q in (a, c)); main = [q for a, c in front if max(a[1], c[1]) > fy-6 for q in (a, c)]; fx0 = min(q[0] for q in main); fx1 = max(q[0] for q in main)
    _crowd(tag+' crew', 10, [(x0+3, y0+3, x1-3, y1-6, .12), (fx0, fy+1, fx1, fy+9, 0)], T['found'], T['open'], 'crew')
    _crowd(tag+' public', 12, [(fx0+4, fy-2.5, fx1-4, fy+6.5, 0)], T['open'], INF, 'public')
    _lamp(tag+' site lamp', 'SPOT', ((x0+x1)/2, (y0+y1)/2+8, 22), 9000, T['found'], T['open'], 'steady', (.95, .93, 1))
    if mid: _lamp(tag+' canopy light', 'AREA', mid[0], 1500, T['open'], INF, 'steady', (1, .84, .62), min(60., fl*.85), 3., mid[1])
    CR_SCHED.append((T['f0'], T['glass'], crane_at))

CR_SCHED = []
def _halls():
    arr = _way('w175699274'); dep = _ccw(_clip(_way('w175699273'), 1, YN, True))
    _hall('Arrivals hall 2008', arr, T_ARR, (184., 58., 221., 88.), (204., 120.))
    _hall('Departures hall 2009', dep, T_DEP, (30., 44., 117., 80.), (76., 108.), north=True)
    # the links between the halls: a two-storey landside building and a low airside corridor (heights estimated)
    a_, b_ = Y_LINK
    _simple('Landside link 2009', _way('w325884941'), 9.5, a_, b_-a_, INF, 'tm_panel', 'roof', 'flat', 0, 2, .5, 'tm_warm', (2.4, .3), .5)
    _simple('Airside link corridor 2009', _way('w1192305005'), 4.8, a_, b_-a_, INF, 'tm_panel', 'roof', 'flat', 0, 1, .6, 'tm_warm', (2.4, .3), .3)
    return arr, dep

# ================================================================ service buildings on mapped footprints (dates illustrative unless noted)
OTHERS = [  # way, name, height, start, grow, wall, roof material, roof, rise, floors, lit fraction, lit material, (module, pier)
    ('w277372322', 'Power and heating plant', 7.5, 1968.0, 1.0, 'tm_brick', 'roof', 'flat', 0, 1, .35, 'tm_warm', (4.5, 2.6)),
    ('w975804445', 'Service garage a', 4.6, 1972.0, .6, 'tm_white', 'tm_tin', 'gable', 1.2, 1, .25, 'tm_warm', (3.2, 2.0)),
    ('w975804447', 'Service garage b', 4.6, 1972.2, .6, 'tm_white', 'tm_tin', 'gable', 1.2, 1, .25, 'tm_warm', (3.2, 2.0)),
    ('w975804448', 'Service garage c', 4.6, 1972.4, .6, 'tm_white', 'tm_tin', 'gable', 1.2, 1, .25, 'tm_warm', (3.2, 2.0)),
    ('w975804449', 'Depot shed a', 3.6, 1970.0, .5, 'tm_white', 'tm_tin', 'gable', 1.0, 1, .3, 'tm_warm', (3., 1.8)),
    ('w975804450', 'Depot kiosk', 2.8, 1970.0, .4, 'tm_white', 'roof', 'flat', 0, 1, .5, 'tm_warm', (2., 1.2)),
    ('w975804451', 'Depot shed b', 3.2, 1970.2, .4, 'tm_white', 'roof', 'flat', 0, 1, .4, 'tm_warm', (2.5, 1.4)),
    ('w975804452', 'Depot shed c', 3.0, 1970.2, .4, 'tm_white', 'roof', 'flat', 0, 1, .4, 'tm_warm', (2., 1.2)),
    ('w277372114', 'Depot store', 5.0, 1970.4, .6, 'tm_white', 'tm_tin', 'gable', 1.4, 1, .3, 'tm_warm', (3., 1.8)),
    ('w1192304992', 'Depot workshop', 4.2, 1971.0, .6, 'tm_white', 'roof', 'flat', 0, 1, .4, 'tm_warm', (3., 1.6)),
    ('w1192304993', 'Depot office', 4.2, 1971.2, .6, 'tm_white', 'roof', 'flat', 0, 1, .5, 'tm_warm', (2.6, 1.4)),
    ('w277371955', 'East hangar', 9.0, 1978.0, 1.0, 'tm_panel', 'tm_tin', 'gable', 2.6, 1, .12, 'tm_fluo', (7., 5.5)),
    ('w277372247', 'West cargo and service shed', 10.0, 2004.0, 1.0, 'tm_panel', 'tm_tin', 'gable', 2.4, 1, .12, 'tm_fluo', (8., 6.)),
    ('w1513977235', 'Annex north of arrivals', 5.0, 2025.5, .5, 'tm_panel', 'roof', 'flat', 0, 1, .7, 'tm_warm', (2.4, .4)),
    ('w1420692229', 'Fire station', 8.0, Y_FIRE_ST[0], Y_FIRE_ST[1]-Y_FIRE_ST[0], 'tm_panel', 'roof', 'flat', 0, 1, .55, 'tm_warm', (5.5, 1.2)),
]
def _others():
    for wid, name, h, on, grow, wall, roofm, roof, rise, floors, lit, litm, win in OTHERS:
        _simple(name, _way(wid), h, on, grow, INF, wall, roofm, roof, rise, floors, lit, litm, win)
    # flue of the heating plant (estimated; a plant of this kind has one) and its beacon
    pp = _way('w277372322'); u, v, u0, u1, v0, v1 = _obb(pp); c = u*(u1-3.)+v*((v0+v1)/2)
    st = Batch('Heating plant flue', 'tm_conc', True); st.tube((c.x, c.y, 7.5), (c.x, c.y, 19.), .75, .6, 14); be = Batch('Flue beacon', 'red'); be.tube((c.x, c.y, 19.), (c.x, c.y, 19.25), .2, n=8)
    _reg(_done(st), 1968.8, 1969.2); _reg(_done(be), 1969.2, None)
    # tanks: drawn round where the map draws them round
    tk = Batch('Water tanks', 'tm_panel', True); t1 = _way('w1192332054'); t2 = _way('w1192332055'); bx = _bbox(t1)
    tk.tube((bx[0]+4.4, (bx[1]+bx[3])/2, 0), (bx[0]+4.4, (bx[1]+bx[3])/2, 6.), 4.3, n=22); tk.box((bx[2]-7.4, bx[1]+1.3, 0), (bx[2], bx[1]+6.2, 3.2))
    b2 = _bbox(t2); tk.tube(((b2[0]+b2[2])/2, (b2[1]+b2[3])/2, 0), ((b2[0]+b2[2])/2, (b2[1]+b2[3])/2, 4.5), 2.6, n=18)
    _reg(_done(tk), 2008.0, 2008.4)
    ft = Batch('Fuel tank', 'white', True); fb = _bbox(_way('w1420810208')); ft.tube(((fb[0]+fb[2])/2, (fb[1]+fb[3])/2, 0), ((fb[0]+fb[2])/2, (fb[1]+fb[3])/2, 7.), (fb[2]-fb[0])/2, n=24)
    _reg(_done(ft), 1996.0, 1996.5)

def build(ctx):
    _mats(); _era1(); _provisional(); ob = _old_terminal(); _halls(); _others()
    a = [(Y_OLD_F0, Y_OLD_GL, (ob[0]+16., ob[3]+14.))]+[s for s in CR_SCHED if s[2][0] > 150]; b = [s for s in CR_SCHED if s[2][0] <= 150]
    _crane('A', 30., 30., 9., a); _crane('B', 32., 34., 10., b)

def _h(f, k=1): return ((int(f)*2654435761+k*40503) >> 5 & 1023)/1023.
def apply(ctx, f):
    y = ctx.year(f)
    for objs, on, full, off, mode in PARTS:
        vis = (on < y < off) if full else (on <= y < off)
        if vis and full:
            k = max(.002, ramp(y, on, full)); sc = (1, 1, k) if mode == 'z' else (k, 1, 1) if mode == 'x' else (1, k, 1)
        for o in objs:
            o.hide_render = o.hide_viewport = not vis
            if vis and full: o.scale = sc
    for groups, on, off, per in FLICK:
        act = on <= y < off; g = (f//per) % len(groups)
        for i, objs in enumerate(groups): show(objs, act and i == g)
    fire = 0. if not (Y_BOMB <= y < Y_BOMB+.6) else (1-.8*ramp(y, Y_BOMB+.02, Y_BOMB+.32))*(1-ramp(y, Y_BOMB+.4, Y_BOMB+.6))
    EMBER[0].default_value = 26*max(.15, fire)*(.75+.25*_h(f//2))
    for i, (o, d, e, on, off, mode) in enumerate(LAMPS):
        act = on <= y < off; o.hide_render = o.hide_viewport = not act
        d.energy = 0 if not act else e*fire*(.7+.3*_h(f//2, i)) if mode == 'fire' else e
    for e, objs, jib, sched in CRANES:
        now = [s for s in sched if s[0] <= y < s[1]]; show(objs, bool(now))
        if now: e.location = (now[0][2][0], now[0][2][1], 0); jib.rotation_euler = (0, 0, -1.2+2.4*_h(f//4, 7+len(sched)))
