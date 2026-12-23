p='/home/claude/film/modules/mod_airfield.py'; s=open(p,encoding='utf-8').read()
a=s.index("def lamp(b, x, y, r=2., z=.02, core=None, h=.55):"); b=s.index("# ---------------------------------------------------------------- taxiways, aprons, stands")
new = r'''def lamp(b, x, y, r=2., z=.02, core=None, h=.55, cs=.45):
    """One fixture: a flat glowing pool on the ground and, with core, a small bright body above it."""
    b.ngon([(x+r*math.cos(a), y+r*math.sin(a), z) for a in np.linspace(0, 2*math.pi, 7)[:-1]])
    if core: core.add([(x-cs, y, h), (x, y-cs, h), (x+cs, y, h), (x, y+cs, h), (x, y, h+cs), (x, y, h-cs)], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4), (1, 0, 5), (2, 1, 5), (3, 2, 5), (0, 3, 5)])
def edge_lamps(b, core, x0, x1, half, step=60.):
    x = x0
    while x <= x1+.1:
        for s_ in (-1, 1): lamp(b, x, s_*(half+1.5), core=core)
        x += step
def bar(b, core, x, half, n=7, r=1.3):
    for i in range(n*2): lamp(b, x, -half+(i+.5)*half/n, min(r, half/n*.48), core=core)
def approach(b, core, x, d, n=10, step=30.):
    """A simple centre-line approach row with one crossbar, running out from the threshold at x in direction d."""
    for i in range(1, n+1):
        lamp(b, x+d*i*step, 0, 2., core=core)
        if i == n//2:
            for j in (-3, -2, -1, 1, 2, 3): lamp(b, x+d*i*step, j*4.5, 1.6, core=core)
C_W, C_R, C_A, C_G, C_B, C_Y = (1., .9, .68), (1., .03, .01), (1., .5, .12), (.03, 1., .2), (.03, .16, 1.), (1., .72, .08)
C_OFF = (0., 0., 0.)
def dim(c, k=.07): return tuple(v*k for v in c)
def lamp_mat(ce, cw, strength, axis):
    """Emissive material for a small light. With an axis and two colours it is two-way: ce toward a viewer on the axis side
    (east of the lamp for the runway), cw toward the other, as real runway lamps are colour-coded by direction."""
    two = axis is not None and cw is not None and cw != ce
    k = 'L %s %s %g %s' % (ce, cw if two else '', strength, tuple(round(v, 3) for v in axis) if two else '')
    if k in MAT: return k
    if not two: MAT[k] = emit('Airfield lamp %d' % len(MAT), ce, strength); return k
    m, n, l = mat('Airfield lamp %d two-way' % len(MAT)); g = n.new('ShaderNodeNewGeometry')
    d = n.new('ShaderNodeVectorMath'); d.operation = 'DOT_PRODUCT'; l.new(g.outputs['Incoming'], d.inputs[0]); d.inputs[1].default_value = (axis[0], axis[1], 0.)
    gt = n.new('ShaderNodeMath'); gt.operation = 'GREATER_THAN'; l.new(d.outputs['Value'], gt.inputs[0]); gt.inputs[1].default_value = 0.
    mx = n.new('ShaderNodeMix'); mx.data_type = 'RGBA'; l.new(gt.outputs[0], mx.inputs[0]); mx.inputs[6].default_value = (*cw, 1); mx.inputs[7].default_value = (*ce, 1)
    e = n.new('ShaderNodeEmission'); l.new(mx.outputs[2], e.inputs[0]); e.inputs[1].default_value = strength
    l.new(e.outputs[0], n['Material Output'].inputs[0]); MAT[k] = m; return k
class Lamps:
    """Many small lights kept cheap: per colour, ONE mesh of glow pools on the ground and ONE mesh of lamp bodies.
    Coordinates are in whatever frame the caller later puts the objects in."""
    def __init__(s, name, axis=None, pool=8., core=60.): s.name, s.axis, s.ps, s.cs, s.b, s.n = name, axis, pool, core, {}, 0
    def _get(s, ce, cw):
        k = (ce, cw if (cw is not None and cw != ce and s.axis is not None) else None)
        if k not in s.b:
            i = len(s.b); s.b[k] = (B('%s glow %d' % (s.name, i), lamp_mat(ce, k[1], s.ps, s.axis)), B('%s lamps %d' % (s.name, i), lamp_mat(ce, k[1], s.cs, s.axis)))
        return s.b[k]
    def add(s, x, y, ce, cw=None, r=1.6, z=.02, h=.55, cs=.45):
        pl, co = s._get(ce, cw); lamp(pl, x, y, r, z, co, h, cs); s.n += 1
    def row(s, x, y0, y1, ce, cw=None, depth=2.4, z=.02, h=.5, n=5):
        """A barrette: n lamps in a row across (along y) drawn as one glow and n small bodies."""
        pl, co = s._get(ce, cw); rect(pl, x-depth/2, x+depth/2, min(y0, y1)-.8, max(y0, y1)+.8, z)
        for i in range(n): yy = y0+(y1-y0)*(i+.5)/n; co.box((x-.25, yy-.25, h-.25), (x+.25, yy+.25, h+.25))
        s.n += n
    def done(s, leg=None):
        out = []
        for pl, co in s.b.values():
            for o in (pl.done(), co.done()):
                if o: out.append(leg.put(o) if leg else o)
        return out
def _rwy_lights(rw, tag, Ltot):
    """Lights of runway 07/25 for a runway Ltot long, in the leg's frame (x = s from the west pavement end, y north).
    AIP AD 2.14 (airfield items 3, 4, 8): edges every 60 m, centre line every 15 m, each colour-coded toward the end it faces;
    green threshold bars with wing bars; the red end bar of runway 07 on the line of threshold 25; PAPI on the pilot's left."""
    LS = Lamps('Runway %s' % tag, axis=rw.u); W, R, A, G = C_W, C_R, C_A, C_G
    for i in range(int(Ltot/60)+1):
        s_ = i*60.; ce = A if s_ < 600 else W; cw = R if s_ < THR_07 else A if s_ > Ltot-600 else W
        for side in (-1, 1): LS.add(s_, side*24., ce, cw, r=1.7, z=LZ['edge'])
    for i in range(int(Ltot/15)+1):
        s_ = i*15.; alt = i % 2 == 0
        ce = R if s_ < 300 else (R if alt else W) if s_ < 900 else W
        cw = R if s_ < THR_07 else W if s_ < Ltot-900 else (R if alt else W) if s_ < Ltot-300 else R
        LS.add(s_, 0., ce, cw, r=1.0, z=LZ['cl'], h=.2, cs=.22)
    for j in range(15):
        LS.add(Ltot+2., -21+j*3., G, R, r=1.2, z=LZ['bar'])                 # threshold 25 (green from the east) = end of runway 07 (red from the west)
        LS.add(THR_07-2., -21+j*3., dim(G), G, r=1.2, z=LZ['bar'])          # displaced threshold 07
    for side in (-1, 1):
        for j in range(5): LS.add(Ltot+2., side*(26.2+j*2.), G, dim(G), r=.95, z=LZ['bar']); LS.add(THR_07-2., side*(26.2+j*2.), dim(G), G, r=.95, z=LZ['bar'])
    for j in range(11): LS.add(-2., -20+j*4., R, R, r=1.1, z=LZ['bar'])      # west pavement end
    for j in range(4):                                                      # PAPI: four units from 15 m outside the edge, 9 m apart (distance from threshold: ESTIMATE)
        c = R if j < 2 else W
        LS.add(540., 37.5+j*9, C_OFF, c, r=1.5, z=LZ['bar']); LS.add(Ltot-300., -(37.5+j*9), c, C_OFF, r=1.5, z=LZ['bar'])
    return LS.done(rw)
def _runways(gz):
    # ---- grass field and its landing strip, 1917-1964
    f = B('Flying field', 'grass'); poly(f, FIELD, Z_GRASS+.005); shown(f.done(), Y_LAND)
    old = Leg(OLD_E, (OLD_E[0]+OLD_DIR[0]*OLD_FULL, OLD_E[1]+OLD_DIR[1]*OLD_FULL)); ST['old'] = old; a65, b65 = OLD_65
    s = B('Grass landing strip', 'strip'); rect(s, 520, 1500, -32, 32, Z_GRASS+.012)
    for x in (520, 1010, 1500):                                              # whitewashed corner and mid markers
        for y in (-34, 34): rect(s, x-3, x+3, y-1, y+1, Z_GRASS+.02)
    shown(old.put(s.done()), Y_LAND+.6, Y_OLD_EARTH+.8)
    mk = B('Field markers', 'line_w'); ws = B('Windsock', 'wsock')
    for (x, y) in FIELD[::2]: mk.box((x-2.5, y-.6, 0), (x+2.5, y+.6, .5)); mk.box((x-.6, y-2.5, 0), (x+.6, y+2.5, .5))
    ws.tube((470, -55, 0), (470, -55, 7), .09, n=6); ws.tube((470, -55, 6.8), (474.5, -56.5, 6.5), .5, .2, 8)
    shown([mk.done(), ws.done()], Y_LAND+.3, Y_OLD_RWY[1])
    # ---- old runway 08/26 (1964-65, lengthened 2005-06), taxiway D-E after October 2013. Leg x runs east -> west.
    t0, t1 = Y_OLD_RWY; L = OLD_FULL
    def part(name, x0, x1, m, hw, z, ta, tb, off=None, rev=False):
        """A slab of the old runway between x0 and x1 that grows from x0 (or from x1 with rev)."""
        b = B(name, m); rect(b, 0, x1-x0, -hw, hw, z); o = b.done(); o.location = (*old.w(x1 if rev else x0), 0); o.rotation_euler = (0, 0, old.ang+(math.pi if rev else 0)); return grow(o, ta, tb, off=off)
    part('Old runway earthworks', a65-20, b65+20, 'earth', 42, Z_EARTH, Y_OLD_EARTH, t0+.3, off=t1+1.2)
    part('Old runway base', a65, b65, 'gravel', 25, Z_BASE, Y_OLD_EARTH+.7, t0+.9, off=t1+.2)
    k0, k1 = OLD_KEEP; ts = lambda x: t0+.5+(t1-.5-t0-.5)*(x-a65)/(b65-a65)      # the paving train passes x at ts(x)
    for name, x0, x1, off in (('east', a65, k0, None), ('middle', k0, k1, Y_TWY_H[0]+.5), ('west', k1, b65, None)):
        part('Old runway shoulders, '+name, x0, x1, 'asph', 22.5, Z_RWY, ts(x0)-.05, ts(x1)-.05, off); part('Old runway concrete, '+name, x0, x1, 'rwy_old', 15, Z_RWY+.004, ts(x0), ts(x1), off)
    rub = B('Old runway middle, broken out', 'earth'); rect(rub, k0, k1, -24, 24, Z_RWY+.0075); shown(old.put(rub.done()), Y_TWY_H[0]+.1, Y_TWY_H[1]+1.2)
    for name, x0, x1, rev in (('east', 0, a65, True), ('west', b65, L, False)):  # the 2005-06 lengthening: 85 m east, 165 m west, 30 m of concrete (airfield item 11)
        part('Old runway 2006 earthworks, '+name, x0-(30 if rev else 0), x1+(0 if rev else 30), 'earth', 45, Z_EARTH, Y_OLD_EXT[0], Y_OLD_EXT[0]+.6, Y_OLD_EXT[1]+1., rev)
        part('Old runway 2006 shoulders, '+name, x0, x1, 'asph', 22.5, Z_RWY, Y_OLD_EXT[0]+.45, Y_OLD_EXT[1]-.25, None, rev)
        part('Old runway 2006 extension, '+name, x0, x1, 'rwy_old', 15, Z_RWY+.004, Y_OLD_EXT[0]+.5, Y_OLD_EXT[1]-.2, None, rev)
    # markings and lights: the landing thresholds stay at the 1965 ends when the runway is lengthened (displaced 85 m and 165 m)
    for era, x0, x1, ta, tb, cl in ((1965, a65, b65, t1-.15, Y_OLD_EXT[0]+.4, False), (2006, 0, L, Y_OLD_EXT[1]-.1, Y_RWY[1], True)):
        m = B('Old runway markings %d' % era, 'line_w'); centre_marks(m, a65+60, b65-60, .6); end_marks(m, a65, 1, '26', 15); end_marks(m, b65, -1, '08', 15)
        for s_ in (-1, 1): rect(m, x0, x1, s_*14.2-.25, s_*14.2+.25, Z_MARK)
        if cl:
            for xa, d in ((12., 1), (48., 1), (L-12., -1), (L-62., -1), (L-112., -1)):   # centre-line arrows on the two added blocks
                rect(m, min(xa, xa+d*22), max(xa, xa+d*22), -.3, .3, Z_MARK); m.add([(xa+d*18, -3.2, Z_MARK), (xa+d*30, 0, Z_MARK), (xa+d*18, 3.2, Z_MARK)], [(0, 1, 2) if d > 0 else (2, 1, 0)])
            rect(m, a65-1.2, a65, -14, 14, Z_MARK); rect(m, b65, b65+1.2, -14, 14, Z_MARK)
        shown(old.put(m.done()), ta, tb)
        lw, lc, lg, lr = (B('Old runway %s %d' % (k, era), mm) for k, mm in (('edge lights', 'l_glow'), ('edge lamps', 'l_white'), ('threshold lights', 'l_green'), ('end lights', 'l_red')))
        edge_lamps(lw, lc, x0, x1, 22.5); bar(lg, lg, a65-3, 15, 5); bar(lg, lg, b65+3, 15, 5); bar(lr, lr, x0-7, 15, 4, 1.); bar(lr, lr, x1+7, 15, 4, 1.); approach(lw, lc, x1, 1, 8); approach(lw, lc, x0, -1, 3)
        if cl:
            x = x0+30.
            while x < x1: lamp(lw, x, 0, 1.1, z=LZ['cl']); x += 30.          # centre-line lights came with the 2006 lengthening
        shown([old.put(b_.done()) for b_ in (lw, lc, lg, lr)], Y_OLD_LIGHTS if era == 1965 else ta, tb)
    # taxiways D and E on the old runway from October 2013 (AIP: green centre line; blue edges, D 18 m wide, E 23 m: airfield item 6).
    # Until taxiway H (2023) D ran the whole way west to F.
    for name, x0, x1, half, tb in (('E', 60, 440, 13., None), ('D east', 490, k0+10, 10.5, None), ('D middle', k0+10, k1, 10.5, Y_TWY_H[0]+.1), ('D west', k1, L-40, 10.5, Y_TWY_H[0]+.1)):
        ty = B('Taxiway D-E centre line, '+name, 'line_y'); rect(ty, x0-(30 if name == 'E' else 50 if name == 'D east' else 0), x1, -.2, .2, Z_MARK); shown(old.put(ty.done()), Y_RWY[1]+.1, tb)
        LS = Lamps('Taxiway '+name, pool=9., core=30.); x = x0
        while x <= x1:
            LS.add(x, 0, C_G, r=.9, z=LZ['taxi'], h=.2, cs=.22)
            if int(round((x-x0)/30)) % 2 == 0:
                for s_ in (-1, 1): LS.add(x, s_*half, C_B, r=1.25, z=LZ['tedge'], h=.5, cs=.4)
            x += 30.
        shown(LS.done(old), Y_RWY[1]+.1, tb)
    # ---- runway 07/25, 2011-2013; laid here from the west end (order of works is an ESTIMATE). Leg x = s, west -> east; y north.
    rw = Leg(RW_W, RW_E); ST['rw'] = rw; L = RWY_LEN; t0, t1 = Y_RWY
    e = B('Runway 07/25 earthworks', 'earth'); rect(e, -60, PAVED_END+30, -75, 75, Z_EARTH); grow(rw.put(e.done()), t0, t0+.95, off=t1+1.4)
    g_ = B('Runway 07/25 base', 'gravel'); rect(g_, -5, PAVED_END, -32, 32, Z_BASE); grow(rw.put(g_.done()), t0+.5, t0+1.45, off=t1+.3)
    c = B('Runway 07/25', 'rwy'); rect(c, 0, L, -22.5, 22.5, Z_RWY2); sh = B('Runway 07/25 shoulders and paved end', 'asph')
    rect(sh, 0, L, -30, -22.5, Z_RWY2-.002); rect(sh, 0, L, 22.5, 30, Z_RWY2-.002); rect(sh, L, PAVED_END, -30, 30, Z_RWY2-.002)
    grow(rw.put(c.done()), t0+1.0, t1-.3); grow(rw.put(sh.done()), t0+1.05, t1-.22)
    m = B('Runway 07/25 markings', 'line_w'); centre_marks(m, THR_07+75, L-75); end_marks(m, THR_07, 1, '07')
    for s_ in (-1, 1): rect(m, 0, L, s_*21.2-.45, s_*21.2+.45, Z_MARK)
    for x in (40, 105, 170):                                                 # arrows of the displaced threshold
        rect(m, x, x+38, -.45, .45, Z_MARK); m.add([(x+30, -4.5, Z_MARK), (x+52, 0, Z_MARK), (x+30, 4.5, Z_MARK)], [(0, 1, 2)])
    rect(m, THR_07-1.8, THR_07, -21, 21, Z_MARK); grow(rw.put(m.done()), t1-.28, t1-.1)
    m = B('Runway 07/25 east end markings', 'line_w'); end_marks(m, L, -1, '25'); shown(rw.put(m.done()), t1-.1, Y_EXT[1]-.3)
    ch = B('Paved end chevrons', 'line_y')                                   # yellow, apex toward the threshold: a pre-threshold area, not a stopway
    for k in range(4):
        x = L+12+k*27
        for s_ in (-1, 1): q = [(x, 0, Z_MARK), (x+2, 0, Z_MARK), (x+20, s_*18, Z_MARK), (x+18, s_*18, Z_MARK)]; ch.quad(*(q if s_ > 0 else q[::-1]))
    shown(rw.put(ch.done()), t1-.1, Y_EXT[0]+2.25)
    shown(_rwy_lights(rw, 'today', L), Y_RWY_LIGHTS, Y_EXT[1])
    # touchdown-zone lights, runway 25 only: 900 m of white barrettes, three lamps each side (AIP; 60 m spacing is an ESTIMATE; airfield item 5)
    TZ = Lamps('Touchdown zone 25', axis=rw.u)
    for k in range(15):
        for side in (-1, 1): TZ.row(L-30-60*k, side*8.2, side*12.8, C_W, dim(C_W, .12), depth=2., z=LZ['tdz'], h=.15, n=3)
    shown(TZ.done(rw), Y_ALSF2, Y_EXT[1]-.3)
    # approach lights (AIP AD 2.14; airfield items 1, 2). Shown from every side here, though real ones shine toward the landing pilot.
    # Runway 07: 810 m from the displaced threshold, so seven stations are set in the pavement; crossbar 300 m out.
    zf = lambda s_: max(0., gz(*rw.w(s_, 0.)))
    AP = Lamps('Approach 07', pool=9., core=70.)
    for i in range(27):
        s_ = 210.-30*i
        if s_ == -60.: AP.row(s_, -15, 15, C_W, depth=2.6, z=LZ['app']+zf(s_), h=.6+zf(s_), n=15)
        else: AP.row(s_, -2.2, 2.2, C_W, z=LZ['app']+zf(s_), h=(.15 if s_ > 0 else .6)+zf(s_))
    shown(AP.done(rw), Y_RWY_LIGHTS)
    # Runway 25: 900 m, 30 stations, crossbars at 150 and 300 m, out over the paved end, the river and into the fields. Red side rows on the
    # inner 270 m from about 2025. The two stations at the river stand on frames (form is an ESTIMATE). Taken down as the forecast extension arrives.
    fr = B('Approach light frames', 'chrome')
    for g_i, (i0, i1, toff) in enumerate(((1, 10, Y_EXT[0]+1.1), (11, 20, Y_EXT[0]+.85), (21, 30, Y_EXT[0]+.6))):
        AP = Lamps('Approach 25 part %d' % g_i, pool=9., core=70.)
        for i in range(i0, i1+1):
            s_ = L+30.*i; paved = s_ < PAVED_END-5; river = 2182 < s_ < 2226; hh = .15 if paved else 3.2 if river else .7+zf(s_); wide = i in (5, 10)
            AP.row(s_, -15 if wide else -2.2, 15 if wide else 2.2, C_W, depth=2.6 if wide else 2.4, z=LZ['app']+(0 if paved or river else zf(s_)), h=hh, n=15 if wide else 5)
            if river:
                for yy in ((-14, -5, 5, 14) if wide else (-2, 2)): fr.tube((s_, yy, -.5), (s_, yy, hh-.2), .12, n=6, caps=False)
                fr.beam((s_, -15.5 if wide else -2.8, hh-.35), (s_, 15.5 if wide else 2.8, hh-.35), .22, .22, V((0, 0, 1)))
        shown(AP.done(rw), Y_RWY_LIGHTS, toff)
    shown(rw.put(fr.done()), Y_RWY_LIGHTS, Y_EXT[0]+1.1)
    SR = Lamps('Approach 25 red side rows', pool=9., core=50.)
    for i in range(1, 10):
        s_ = L+30.*i; hh = .15 if s_ < PAVED_END-5 else 3.2 if 2182 < s_ < 2226 else .7
        if i != 5:
            for side in (-1, 1): SR.row(s_, side*8.2, side*12.8, C_R, depth=2., z=LZ['tdz'], h=hh, n=3)
    shown(SR.done(rw), Y_ALSF2, Y_EXT[0]+1.1)
    # ---- navigation aids as small lit objects (airfield item 10; the localiser's form is the usual one, not seen)
    na = B('Navigation aids', 'cone'); nm = B('Navigation aid masts', 'chrome'); nr = Lamps('Navigation aid lights', pool=6., core=40.)
    for j in range(12): yy = -15+j*30/11.; na.box((-249.6, yy-.25, 1.4), (-248.4, yy+.25, 2.6)); nm.tube((-249, yy, 0), (-249, yy, 1.4), .08, n=5, caps=False)
    for yy in (-15.6, 15.6): nr.add(-249., yy, C_R, r=1.2, z=LZ['bar'], h=2.9, cs=.3)
    nm.tube((L-316, -121, 0), (L-316, -121, 7.6), .22, .14, 6); na.box((L-316.5, -122, 3.), (L-315.5, -120, 6.5)); nr.add(L-316., -121., C_R, r=1.4, z=LZ['bar'], h=7.9, cs=.3)   # glide path, 7.6 m
    for sx, sy in ((L-350., -112.), (330., -95.)):                           # lit wind cones by the two touchdown zones
        nm.tube((sx, sy, 0), (sx, sy, 6), .1, n=5, caps=False); na.tube((sx, sy, 5.9), (sx+3.4, sy+1.1, 5.6), .45, .18, 8); nr.add(sx, sy, C_W, r=1.6, z=LZ['bar'], h=6.5, cs=.25)
    shown([rw.put(na.done()), rw.put(nm.done())]+nr.done(rw), Y_RWY_LIGHTS)
    # ---- FORECAST: 1,360 m more to the east, over the filled riverbed. Built from the far (Apahida) end, which the
    # county says may start before the river is finished. Leg x runs from the new east end back to today's.
    X = EXT_LEN-RWY_LEN; ex = Leg(rw.w(EXT_LEN), rw.w(L)); ST['ex'] = ex; t0, t1 = Y_EXT
    def at(o, x): o.location = (*ex.w(x), 0); o.rotation_euler = (0, 0, ex.ang); return o
    e = B('Extension earthworks', 'earth'); rect(e, 0, X+300, -85, 85, -.038); grow(at(e.done(), -300), t0, t0+1.35)
    g_ = B('Extension base', 'gravel'); rect(g_, 0, X+60, -32, 32, -.034); grow(at(g_.done(), -60), t0+.95, t0+1.95)
    c = B('Runway extension', 'rwy'); rect(c, 0, X, -22.5, 22.5, Z_RWY2+.0012); grow(at(c.done(), 0), t0+1.55, t0+2.45)
    sh = B('Extension shoulders', 'asph'); rect(sh, 0, X+60, -30, 30, Z_RWY2-.0008); grow(at(sh.done(), -60), t0+1.5, t0+2.4)
    m = B('Extension markings', 'line_w'); centre_marks(m, 75, X+45); end_marks(m, 0, 1, '25')
    for s_ in (-1, 1): rect(m, 0, X, s_*21.2-.45, s_*21.2+.45, Z_MARK)
    grow(ex.put(m.done()), t0+2.45, t0+2.65)
    objs = _rwy_lights(rw, 'forecast', EXT_LEN)                             # FORECAST: the same colour coding moved to a 3,400 m runway
    AP = Lamps('Approach 25 forecast', pool=9., core=70.)                    # illustrative: nine stations, stopping short of the ring road; no design is published
    for i in range(1, 10): s_ = EXT_LEN+30.*i; AP.row(s_, -2.2, 2.2, C_W, z=LZ['app']+zf(s_), h=.7+zf(s_))
    shown(objs+AP.done(rw), t1)

'''
s=s[:a]+new+s[b:]
open(p,'w',encoding='utf-8').write(s)
