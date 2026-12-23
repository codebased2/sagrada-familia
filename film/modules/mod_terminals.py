"""Every airport building except the 2023-24 north extension: the hangar row of the military airfield, the first
station of 1932, the 1939 airport building, the loss of September 1944, the timber station of the post-war years,
the terminal of 1969 ("Aerogară veche") with its control tower, the 2000-01 additions, the 2008 arrivals and 2009
departures halls with their links, and the service buildings, car park and fire station around them.

Round 2 (22 Dec 2026): forms now follow photographs the researchers looked at (research/round2/buildings_history.md
and buildings_now.md; finding ids are quoted in the comments as P1..P12, B1.., C1.., D1.., E1). What is still an
ESTIMATE: every POSITION before 1969 (no map or plan was found), most sizes (scaled from people and vehicles in the
pictures), the build years of the hangars, the look of the ruins, and the facades of the 2008 and 2009 halls at eye
level. Footprints from 1969 on are the map's (site/airport_osm.json, (c) OpenStreetMap contributors). See NOTES_terminals.md.

The 2009 departures hall never reaches north of y = YN, 0.4 m behind lib.EXT_BACK: its north front (a facade line 6 m
behind a pointed central bay whose tip stands on YN) is hidden from mod_extension.Y_BOX on, and nothing of this module
stands between lib.Y_EDGE and lib.EXT_BACK along the arcade.
"""
from lib import *
import random as _rnd
R = _rnd.Random(1917)                 # own generator: lib's seeded global one feeds the extension and must stay untouched
INF = 1e9
Z = V((0, 0, 1))

# ---------------------------------------------------------------- dated constants (decimal years)
# S1 en.wikipedia.org/wiki/Cluj_International_Airport   S2 actualdecluj.ro "Fantoma de la Aeroport" (12 May 2014)
# S3 actualdecluj.ro "Cum arata aeroportul din Cluj acum 70 de ani" (2016 exhibition, panel captions)   S4 airportcluj.ro/despre-noi-2
# S5 OpenStreetMap tags   S6 research/facts.md   H = research/round2/buildings_history.md   N = research/round2/buildings_now.md
# "ESTIMATE" = no source for the date; chosen so the change reads on screen.
# The hangar row: seven hangars in one line were photographed in 1932 (H 1b, P1). When each was built is unknown.
# ESTIMATE: three stand by 1920, all seven by 1928, the buildings behind them by 1931.6.
ROW = [  # name, x0, x1, y0, y1, eaves, rise, roof kind, roof material, (start, complete)      doors face north, toward the field
    ('Double hangar', 320., 376., 45., 79., 6.0, 3.5, 'twin', 'tm_psheet', (1918.2, 1919.0)),      # two bays under twin shallow curved gables, pale roof (P1)
    ('Gabled hangar a', 384., 408., 45., 73., 5.5, 3.6, 'gable', 'tm_droof', (1922.4, 1923.0)),    # dark gabled hangar (P1)
    ('Small hangar shed', 415., 430., 55., 73., 4.0, 2.2, 'gable', 'tm_droof', (1927.4, 1927.9)),  # smaller dark shed, set back 10 m (P1)
    ('Curved hangar a', 475., 502., 45., 75., 5.5, 4.0, 'curve', 'tm_psheet', (1919.3, 1919.9)),   # two pale hangars with curved roofs (P1)
    ('Curved hangar b', 507., 534., 45., 75., 5.5, 4.0, 'curve', 'tm_psheet', (1925.6, 1926.2)),
    ('Gabled hangar b', 542., 567., 45., 73., 5.5, 3.6, 'gable', 'tm_droof', (1918.8, 1919.5)),    # two dark gabled hangars (P1)
    ('Gabled hangar c', 575., 600., 45., 73., 5.5, 3.6, 'gable', 'tm_droof', (1923.8, 1924.4)),
]
Y_TRACK = 1924.5                      # pale track joining the hangar doors (P1 shows it in 1932): ESTIMATE
Y_HUT = (1932.05, 1932.45)            # first station. Civil airport founded 1 Apr 1932 (S1, S2, S3); a white house with a porch (H 1c, P2)
Y_ELEC = 1938.0                       # no electricity on the field in Aug 1933 (S6 c03); when it came is unknown: ESTIMATE. Nothing is lit before this
Y39_A, Y39_WALL, Y39_RENDER, Y39_GLASS, Y39_OPEN = 1937.30, 1938.75, 1939.05, 1939.2, 1939.455   # work began 21 Apr 1937, opened 15 Jun 1939 (H 1c: one article, low confidence on the days; the exhibition gives 1937-39 and 1939)
Y_BOMB = 1944.70                      # destroyed by bombing, September 1944, the 1939 building completely (H 1d: read, no photograph; who destroyed what is unsettled)
Y_RUIN_END = 1946.6                   # ruins stand, then are cleared: ESTIMATE
Y_CLEAR_END = 1948.0                  # flying resumes 1948 (S2, S3)
Y_PROV = (1947.7, 1948.2)             # the timber station: one building served as terminal, offices and technical rooms 1948-59 (S3); the photograph's caption ends "1944-1960" (H 1e, P6)
Y_PROV_END = 1970.0                   # ESTIMATE: taken down once the new terminal is open. What the station was between 1960 and 1969 was not found
Y_TWR = (1964.5, 1968.0)              # the control tower was built 1964 to 1968 (airport annual report 2019, H 1e)
Y_OLD_A, Y_OLD_F0, Y_OLD_F1, Y_OLD_W1, Y_OLD_GL, Y_OLD_OPEN = 1965.8, 1966.1, 1967.3, 1968.5, 1968.9, 1969.70
#   terminal opened 13 Sep 1969 (S2) or 21 May 1970 (H 1e: unresolved; the film says "by 1970"). Stage dates ESTIMATE
Y_CAB2 = 1985.0                       # larger cab with leaning glass: rebuilt between the 1970s and the 1990s (H 1f, P8 against P9); the year is an ESTIMATE
Y_OLDX = (2000.3, 2001.0)             # enlargement: work begins 2000, finished 2001 (S4): west block, airside lounge, landside glazed front (H 1f, P10, P11)
Y_OLD_QUIET = 2009.37                 # passengers move out when the departures hall opens; afterwards offices and logistics (S2, N C4). The tower stays in use (N D1)
Y_NEW_A = 2007.48                     # construction of the new terminal begins 26 Jun 2007 (S1)
T_ARR = dict(found=Y_NEW_A, f0=2007.58, f1=2007.92, r0=2007.90, r1=2008.05, c0=2008.0, c1=2008.22, glass=2008.27, open=2008.39)   # arrivals hall opened 22 May 2008 (S1)
T_DEP = dict(found=2007.9, f0=2008.1, f1=2008.65, r0=2008.6, r1=2008.85, c0=2008.8, c1=2009.1, glass=2009.18, open=2009.37)      # departures hall opened 15 May 2009 (S1); start ESTIMATE
Y_LINK = (2009.45, 2009.85)           # connecting building between the halls inaugurated November 2009 (S1)
Y_PLANT = (2008.0, 2008.8)            # power and heating plant east of the halls: ESTIMATE (it serves the new terminals; a 2024 photograph shows it, N D5)
Y_ANNEX = (2021.0, 2021.5)            # shed north of arrivals: on a satellite image taken before June 2023 (N B2); the year is an ESTIMATE
Y_SOLAR = 2024.45                     # solar panels on the power plant roof, part of the 2023-24 project (N A11: about 270 with those on the terminal, which mod_extension draws); layout ESTIMATE
Y_PARK = (2023.7, 2025.0)             # city car park and bus terminal: works Sep 2023, opening announced for Jan 2025 (N D3, day not confirmed)
Y_FIRE_ST = (2024.6, 2025.33)         # fire station declared complete 30 Apr 2025 (N D2); start ESTIMATE
try: from mod_extension import Y_START as Y_EXT_A, Y_BOX as Y_EXT_BOX     # the director's dates for the handover of the north facade
except Exception: Y_EXT_A, Y_EXT_BOX = 2023.46, 2023.70
YN = EXT_BACK+.4                      # tip of the pointed bay of the 2009 north front; nothing of this module is ever north of it at the hall
D_FRONT = 6.0                         # ESTIMATE: the 2009 facade line lies this far south of the tip (N B1 shows the pointed bay, not its depth)
YF = YN+D_FRONT
BAY_N = (54., 74., 94.)               # ESTIMATE: east foot, tip and west foot of the pointed bay (x)
H_HALL = 11.0                         # eaves of both halls; the map gives 12.4 m including roof plant
BUILDING_FLOODS = True                # floodlight fixtures (glowing heads on brackets) on the hall fronts. mod_airfield.ROOF_FLOODS draws five of its own: keep one set
FLOOD_LAMPS = False                   # real spot lamps behind those fixtures. Off while mod_airfield.ROOF_FLOODS lights the same fronts; turn on if that table goes

PARTS, FLICK, LAMPS, CRANES = [], [], [], []
EMBER = [None]

# ---------------------------------------------------------------- materials (prefixed tm_ so they never collide with lib.M)
def _stone():
    """Pale stone in horizontal courses (P8): a brick pattern laid over the facade, whichever way it faces."""
    m = pbr('Pale coursed stone', (.47, .43, .35), .8, noise=.12, nscale=.9); n, l = m.node_tree.nodes, m.node_tree.links; b = n['Principled BSDF']
    g = n.new('ShaderNodeNewGeometry'); sp = n.new('ShaderNodeSeparateXYZ'); l.new(g.outputs['Position'], sp.inputs[0])
    ad = n.new('ShaderNodeMath'); ad.operation = 'ADD'; l.new(sp.outputs['X'], ad.inputs[0]); l.new(sp.outputs['Y'], ad.inputs[1])
    cb = n.new('ShaderNodeCombineXYZ'); l.new(ad.outputs[0], cb.inputs['X']); l.new(sp.outputs['Z'], cb.inputs['Y'])
    br = n.new('ShaderNodeTexBrick'); br.inputs['Scale'].default_value = 1; br.inputs['Brick Width'].default_value = 1.3; br.inputs['Row Height'].default_value = .42
    br.inputs['Mortar Size'].default_value = .022; br.inputs['Color1'].default_value = (1, 1, 1, 1); br.inputs['Color2'].default_value = (.84, .83, .8, 1); br.inputs['Mortar'].default_value = (.42, .41, .4, 1)
    l.new(cb.outputs[0], br.inputs['Vector']); src = b.inputs['Base Color'].links[0].from_socket
    mu = n.new('ShaderNodeVectorMath'); mu.operation = 'MULTIPLY'; l.new(src, mu.inputs[0]); l.new(br.outputs['Color'], mu.inputs[1]); l.new(mu.outputs[0], b.inputs['Base Color']); return m
def _mats():
    M['tm_render'] = pbr('White render 1939', (.60, .58, .52), .8, noise=.08, nscale=.5)
    M['tm_shell'] = pbr('Bare masonry shell', (.27, .19, .15), .9, noise=.2, nscale=1.2)
    M['tm_wash'] = pbr('Whitewashed wall', (.58, .56, .50), .85, noise=.12, nscale=.6)
    M['tm_pale'] = pbr('Pale hangar wall', (.40, .38, .33), .85, noise=.16, nscale=.7)
    M['tm_psheet'] = pbr('Pale sheet roof', (.40, .41, .40), .5, .35, noise=.14, nscale=.5)
    M['tm_droof'] = pbr('Dark felt roof', (.055, .05, .045), .8, noise=.2, nscale=.8)
    M['tm_boards'] = pbr('Dark boarded timber', (.075, .052, .034), .85, noise=.25, nscale=1.6)
    M['tm_timber'] = pbr('Weathered timber', (.15, .105, .065), .85, noise=.22, nscale=1.4)
    M['tm_trim'] = pbr('White paint', (.66, .65, .62), .6)
    M['tm_tin'] = pbr('Tin roof', (.20, .21, .22), .5, .5, noise=.18, nscale=.8)
    M['tm_tile'] = pbr('Clay tile', (.27, .09, .055), .75, noise=.2, nscale=1.2)
    M['tm_conc'] = pbr('Concrete', (.36, .35, .33), .78, noise=.12, nscale=.5, bump=.08, bscale=30)
    M['tm_stone'] = _stone()
    M['tm_white'] = pbr('White render', (.58, .57, .53), .72, noise=.08, nscale=.4)
    M['tm_cream'] = pbr('Cream pier and cornice', (.58, .53, .38), .7, noise=.06, nscale=.4)
    M['tm_gold'] = pbr('Bronze mirror glass', (.20, .13, .05), .1, .9)
    M['tm_goldgrid'] = pbr('Gold grid', (.50, .35, .11), .3, .8)
    M['tm_panel'] = pbr('Grey metal panel', (.34, .36, .38), .42, .55, noise=.06, nscale=.3)
    M['tm_ribw'] = pbr('White ribbed sheet', (.56, .57, .56), .5, .3, noise=.08, nscale=.3)
    M['tm_ribp'] = pbr('Pale grey ribbed canopy', (.44, .45, .46), .5, .4, noise=.08, nscale=.3)
    M['tm_anth'] = pbr('Anthracite ribbed cladding', (.033, .05, .058), .5, .5, noise=.1, nscale=.4)
    M['tm_cream_roof'] = pbr('Pale cream roof', (.46, .43, .35), .75, noise=.1, nscale=.2)
    M['tm_solar'] = pbr('Solar panel', (.008, .012, .035), .15, .2)
    M['tm_asph'] = pbr('Car park asphalt', (.04, .04, .045), .8, noise=.15, nscale=.2)
    M['tm_car'] = pbr('Parked cars', (.12, .12, .13), .35, .5, noise=.5, nscale=.35)
    M['tm_tree'] = pbr('Tree', (.035, .075, .03), .9, noise=.3, nscale=.5)
    M['tm_flag'] = pbr('Flag cloth', (.36, .36, .38), .8)
    M['tm_skyoff'] = pbr('Skylight glass, unlit', (.04, .05, .06), .12, .3)
    M['tm_stl'] = pbr('Primed steel', (.30, .16, .12), .6, .2)
    M['tm_brick'] = pbr('Industrial brick', (.30, .17, .12), .85, noise=.15, nscale=1.0)
    M['tm_char'] = pbr('Charred masonry', (.05, .043, .038), .95, noise=.35, nscale=1.2)
    M['tm_rubble'] = pbr('Rubble', (.19, .165, .14), .95, noise=.3, nscale=1.5, bump=.3, bscale=12)
    M['tm_earth'] = pbr('Dug earth', (.105, .078, .05), .95, noise=.25, nscale=.4)
    M['tm_shirt'] = pbr('Work shirt', (.34, .32, .28), .85)
    M['tm_coat'] = pbr('Coat', (.11, .075, .06), .85)
    M['tm_tung'] = emit('Tungsten window', (1, .54, .20), 1.05)
    M['tm_warm'] = emit('Warm window', (1, .78, .52), 1.5)
    M['tm_fluo'] = emit('Cool window', (.80, .92, 1), 1.4)
    M['tm_hall69'] = emit('Lit hall behind dark glass', (1, .66, .34), .5)
    M['tm_cab'] = emit('Dimmed control cab', (.6, .8, 1), .45)
    M['tm_goldlit'] = emit('Lit pane behind bronze glass', (1, .62, .22), .6)
    M['tm_lamp'] = emit('Hall ceiling panel', (1, .93, .82), 20)
    M['tm_sky'] = emit('Rooflight glow', (1, .90, .74), .55)
    M['tm_blue'] = emit('Blank blue band', (.16, .42, 1), .9)
    M['tm_flood'] = emit('Building floodlight', (1, .95, .88), 45)
    M['tm_plamp'] = emit('Car park lamp', (1, .93, .82), 30)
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
def _lamp(name, kind, loc, energy, on, off=INF, mode='steady', col=(1, .86, .66), size=3., size_y=None, rot=0., spot=120, tilt=0.):
    d = bpy.data.lights.new(name, kind); d.color = col; d.energy = energy
    if kind == 'AREA':
        d.shape = 'RECTANGLE' if size_y else 'SQUARE'; d.size = size
        if size_y: d.size_y = size_y
    elif kind == 'SPOT': d.spot_size = math.radians(spot); d.spot_blend = .5; d.shadow_soft_size = .4
    else: d.shadow_soft_size = size
    o = bpy.data.objects.new(name, d); S.collection.objects.link(o); o.location = loc; o.rotation_euler = (tilt, 0, rot)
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
def _roof(rb, wb, x0, y0, x1, y1, z, rise, kind='gable', axis='y', over=.5, k=8):
    """A gabled, curved (segmental) or hipped roof on a rectangle; the ridge runs along axis. Gable ends go to wb."""
    if axis == 'y': P = lambda a, b, zz: (b, a, zz); u0, u1, v0, v1 = y0, y1, x0, x1
    else: P = lambda a, b, zz: (a, b, zz); u0, u1, v0, v1 = x0, x1, y0, y1
    vm = (v0+v1)/2; hw = (v1-v0)/2
    if kind == 'gable':
        for vv, s in ((v1, 1), (v0, -1)):
            ze = z-over*rise/hw; rb.quad(P(u0-over, vm, z+rise), P(u1+over, vm, z+rise), P(u1+over, vv+s*over, ze), P(u0-over, vv+s*over, ze))
        for uu in (u0, u1): wb.ngon([P(uu, v0, z), P(uu, v1, z), P(uu, vm, z+rise)])
    elif kind == 'curve':
        rr = (hw*hw+rise*rise)/(2*rise); t0 = math.asin(min(1., hw/rr)); arc = [(vm+rr*math.sin(t), z+rise-rr*(1-math.cos(t))) for t in (-t0+2*t0*i/k for i in range(k+1))]
        for (va, za), (vb, zb) in zip(arc, arc[1:]): rb.quad(P(u0-over, va, za), P(u1+over, va, za), P(u1+over, vb, zb), P(u0-over, vb, zb))
        for uu in (u0, u1): wb.ngon([P(uu, va, za) for va, za in arc])
    else:
        d = min(hw, (u1-u0)/2-.01); ze = z-over*rise/hw; E = [P(u0-over, v0-over, ze), P(u1+over, v0-over, ze), P(u1+over, v1+over, ze), P(u0-over, v1+over, ze)]; Ra, Rb = P(u0+d, vm, z+rise), P(u1-d, vm, z+rise)
        rb.quad(E[0], E[1], Rb, Ra); rb.quad(E[2], E[3], Ra, Rb); rb.ngon([E[3], E[0], Ra]); rb.ngon([E[1], E[2], Rb])
def _slab(b, P, s0, s1, o0, z0, o1, z1, t=.25):
    """A thin sloping slab between two lines: (o0, z0) at the wall and (o1, z1) outboard, from s0 to s1 along the front."""
    b.add([P(s0, o0, z0), P(s1, o0, z0), P(s1, o1, z1), P(s0, o1, z1), P(s0, o0, z0+t), P(s1, o0, z0+t), P(s1, o1, z1+t), P(s0, o1, z1+t)],
          [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)])
def _cham(cx, cy, hx, hy, c): return [(cx-hx+c, cy-hy), (cx+hx-c, cy-hy), (cx+hx, cy-hy+c), (cx+hx, cy+hy-c), (cx+hx-c, cy+hy), (cx-hx+c, cy+hy), (cx-hx, cy+hy-c), (cx-hx, cy-hy+c)]
def _pole(b, x, y, h, r=.07, flag=None):
    b.beam((x, y, 0), (x, y, h), r*2)
    if flag: flag.quad((x+.08, y, h-1.1), (x+1.6, y+.15, h-1.2), (x+1.6, y+.15, h-.25), (x+.08, y, h-.15))
def _tree(b, x, y, h, r, g, cone=False):
    ring = lambda rr, z: [(x+rr*math.cos(t)*g.uniform(.85, 1.1), y+rr*math.sin(t)*g.uniform(.85, 1.1), z) for t in (2*math.pi*i/6 for i in range(6))]
    if cone:                                                                                             # a spruce: four drooping tiers
        for i in range(4): b.loft([ring(r*(1-.2*i), h*(.1+.2*i)), ring(r*(.62-.13*i), h*(.24+.2*i)), ring(r*.06, h*(.46+.18*i))])
    else: b.loft([ring(r*.5, h*.3), ring(r, h*.55), ring(r*.8, h*.8), ring(r*.2, h)])
def _ruin(tag, p, h, seed, RB, embers=0, tall=1., seg=1.9, smoke=0, glow=0.):
    """The loss on screen, kept modest: broken walls and rubble into the shared batches RB, a few embers, at most one
    column of smoke and a low glow from Y_BOMB; then cleared footings until Y_CLEAR_END. What was destroyed, and by whom, is unsettled."""
    g = _rnd.Random(seed); p = _ccw(p); x0, y0, x1, y1 = _bbox(p)
    for a, c in _edges(p):
        n, d, L = _nrm(a, c); k = max(1, round(L/seg))
        for i in range(k):
            hh = h*tall*g.choice((.08, .12, .2, .3, .3, .45, .6, .8, 1.))
            _wall(RB['ch'], (a[0]+d.x*i*L/k, a[1]+d.y*i*L/k), (a[0]+d.x*(i+1)*L/k, a[1]+d.y*(i+1)*L/k), 0, hh, .45, 0)
        _wall(RB['cl'], a, c, 0, .28, .5)
    for i in range(min(14, int((x1-x0)*(y1-y0)/110)+2)): _mound(RB['rb'], g.uniform(x0+1, x1-1), g.uniform(y0+1, y1-1), g.uniform(1.6, 3.4), g.uniform(.5, 1.5), g)
    for i in range(3 if tall > .5 else 1):
        x, y = g.uniform(x0+1, x1-1), g.uniform(y0+1, y1-1); RB['ch'].beam((x, y, .3), (x+g.uniform(-5, 5), y+g.uniform(-4, 4), g.uniform(1.2, 4.2)), .24)
    for i in range(embers):
        x, y, s, z = g.uniform(x0+1.5, x1-1.5), g.uniform(y0+1.5, y1-1.5), g.uniform(.5, 1.1), g.uniform(.5, 1.4); RB['em'].quad((x-s, y-s, z), (x+s, y-s, z), (x+s, y+s, z), (x-s, y+s, z))
    for i in range(2): _mound(RB['cm'], g.uniform(x0+1, x1-1), g.uniform(y0+1, y1-1), g.uniform(1.5, 2.6), g.uniform(.4, .8), g)
    cx, cy = (x0+x1)/2, (y0+y1)/2
    if smoke: FLICK.append(([[_smoke('%s %d' % (tag, i), cx+g.uniform(-3, 3), cy+g.uniform(-2, 2), seed*7+i, smoke)] for i in range(3)], Y_BOMB, Y_BOMB+.42, 2))
    if glow: _lamp('Fire glow '+tag, 'POINT', (cx, cy-4, 2.2), glow, Y_BOMB, Y_BOMB+.6, 'fire', (1, .36, .08), 1.6)
def _ruin_batches(tag): return dict(ch=Batch('Ruin walls '+tag, 'tm_char'), rb=Batch('Ruin rubble '+tag, 'tm_rubble', True), em=Batch('Embers '+tag, 'tm_ember'), cl=Batch('Cleared footings '+tag, 'tm_rubble'), cm=Batch('Cleared heaps '+tag, 'tm_rubble', True))
def _ruin_done(RB):
    _reg(_done(RB['ch'], RB['rb']), Y_BOMB, None, Y_RUIN_END); _reg(_done(RB['em']), Y_BOMB, None, Y_BOMB+.5); _reg(_done(RB['cl'], RB['cm']), Y_RUIN_END, None, Y_CLEAR_END)
def _simple(tag, p, h, on, grow=.8, off=INF, wall='tm_white', roofm='roof', roof='flat', rise=1.6, floors=1, lit=.4, litm='tm_warm', win=(3., 1.3), over=.35, lit_off=INF, lit_on=None):
    """An honest plain volume on a footprint: walls with a row of openings per floor, a dark core, a roof, some lit windows.
    roof: flat, gable or barrel (ridge along the long side), hip (rectangles only) or none."""
    p = _ccw(p); B = {'w': Batch(tag+' walls', wall), 'g': Batch(tag+' glass', 'glass'), 'l': Batch(tag+' lit windows', litm)}; kb = Batch(tag+' core', 'joint'); rb = Batch(tag+' roof', roofm)
    fh = h/floors; bands = [(i*fh+min(1., fh*.28), i*fh+fh-min(.75, fh*.2), win[0], win[1], lit) for i in range(floors)]
    for a, c in _edges(p): _face(B, a, c, 0, h, bands)
    u, v, u0, u1, v0, v1 = _obb(p); _prism(kb, _off(p, -min(1., (v1-v0)*.22)), .02, h-.05)
    if roof == 'flat': _prism(rb, _off(p, over), h, h+.3, bottom=True)
    elif roof == 'gable': _gable(rb, B['w'], p, h, rise, over)
    elif roof == 'barrel': _barrel(rb, B['w'], p, h, rise, over)
    elif roof == 'hip': x0, y0, x1, y1 = _bbox(p); _roof(rb, B['w'], x0, y0, x1, y1, h, rise, 'hip', 'x' if x1-x0 >= y1-y0 else 'y', over)
    w, g, l = (B[k].done() for k in 'wgl'); k, r = kb.done(), rb.done()
    _reg([w, k], on, on+grow*.8, off); _reg([r, g], on+grow*.8, None, off); _reg([l], lit_on or on+grow, None, min(off, lit_off)); return dict(w=w, g=g, l=l, k=k, r=r)

# ================================================================ 1917-1944: the hangar row, the first station, the 1939 building
# POSITIONS ARE ESTIMATES (no plan or map from before 1985 was found): the row runs west of the 1939 building along the south edge
# of the field, which fits the 1944 intelligence summary's order west to east: hangars, control building (H 1c). Count, order and
# roof forms were SEEN in the 1932 air photograph (P1); sizes are scaled by eye from it.
def _hangar(name, x0, x1, y0, y1, eave, rise, kind, roofm, T, RB, seed):
    wb = Batch(name+' walls', 'tm_pale'); rb = Batch(name+' roof', roofm); db = Batch(name+' doors', 'joint'); hb = Batch(name+' hardstanding', 'tm_conc')
    for a, c in _edges(_rect(x0, y0, x1, y1)): _wall(wb, a, c, 0, eave, .25)
    for a, b in ([(x0, (x0+x1)/2), ((x0+x1)/2, x1)] if kind == 'twin' else [(x0, x1)]):
        _roof(rb, wb, a, y0, b, y1, eave, rise, 'gable' if kind == 'gable' else 'curve', 'y', .5)
        cx = (a+b)/2; w = (b-a)*.8; dh = eave-.3; r = min(14., w*.62)
        db.quad((cx-w/2, y0-.06, 0), (cx+w/2, y0-.06, 0), (cx+w/2, y0-.06, dh), (cx-w/2, y0-.06, dh))
        hb.ngon([(cx+r*math.cos(t), y0-r*math.sin(t), .03) for t in (math.pi*i/10 for i in range(11))])     # half-round hardstanding at each door (P1)
    on, full = T; _reg(_done(wb), on, on+(full-on)*.8, Y_BOMB); _reg(_done(rb, db), on+(full-on)*.8, None, Y_BOMB); _reg(_done(hb), full, None, Y_CLEAR_END)
    _ruin(name, _rect(x0, y0, x1, y1), eave, seed, RB, embers=4 if kind == 'twin' else 0, tall=.4, seg=3.4, smoke=9 if kind == 'twin' else 0)
def _row():
    RB = _ruin_batches('hangar row')
    for i, (name, x0, x1, y0, y1, eave, rise, kind, roofm, T) in enumerate(ROW): _hangar(name, x0, x1, y0, y1, eave, rise, kind, roofm, T, RB, 21+i)
    tr = Batch('Hangar track', 'tm_conc'); tr.quad((322., 31., .012), (600., 31., .012), (600., 35.5, .012), (322., 35.5, .012)); _reg(_done(tr), Y_TRACK, None, Y_CLEAR_END)
    # lean-to with factory windows on the east flank of the double hangar, seen behind the first station (P2)
    _simple('Hangar lean-to', _rect(316.6, 50., 319.9, 76.), 3.6, 1919.0, .4, Y_BOMB, 'tm_pale', 'tm_psheet', 'flat', 0, 1, 0., 'tm_tung', (2.6, .4), .2)
    # low sheds in the gap between the two groups (P1)
    for j, (xa, xb, yr) in enumerate(((437., 449., 1921.0), (455., 468., 1926.4))):
        _simple('Low shed %d' % j, _rect(xa, 58., xb, 66.), 2.8, yr, .4, Y_BOMB, 'tm_pale', 'tm_droof', 'gable', 1.1, 1, 0., 'tm_tung', (4., 2.6)); _ruin('low shed %d' % j, _rect(xa, 58., xb, 66.), 2.8, 40+j, RB, tall=.4, seg=4.)
    # two white two-storey buildings at the west end, one barrel-roofed (P1)
    _simple('White block a', _rect(606., 50., 618., 70.), 6.5, 1929.0, .6, Y_BOMB, 'tm_wash', 'tm_psheet', 'barrel', 2.4, 2, .3, 'tm_tung', (3.2, 1.8), lit_on=Y_ELEC)
    _simple('White block b', _rect(620., 50., 632., 70.), 6.5, 1930.2, .6, Y_BOMB, 'tm_wash', 'tm_tile', 'hip', 2.2, 2, .3, 'tm_tung', (3.2, 1.8), lit_on=Y_ELEC)
    for j, xa in enumerate((606., 620.)): _ruin('white block %d' % j, _rect(xa, 50., xa+12., 70.), 6.5, 44+j, RB, tall=.5, seg=3.)
    # behind the row, away from the field: three long barrack sheds and a white three-storey hip-roofed block (P1), then the railway
    for j, (xa, yr) in enumerate(((400., 1920.4), (455., 1924.8), (510., 1928.6))):
        _simple('Barrack shed %d' % j, _rect(xa, 98., xa+45., 106.), 3.2, yr, .5, Y_BOMB, 'tm_pale', 'tm_droof', 'gable', 1.8, 1, .25, 'tm_tung', (3.6, 2.2), lit_on=Y_ELEC); _ruin('barrack %d' % j, _rect(xa, 98., xa+45., 106.), 3.2, 50+j, RB, tall=.45, seg=4.5)
    _simple('Three-storey block', _rect(350., 96., 372., 110.), 11.0, 1930.6, 1.0, Y_BOMB, 'tm_wash', 'tm_tile', 'hip', 3.0, 3, .3, 'tm_tung', (2.8, 1.5), lit_on=Y_ELEC); _ruin('three-storey block', _rect(350., 96., 372., 110.), 11., 55, RB, tall=.55, seg=2.6)
    _ruin_done(RB)
    _crowd('Hangar row crew', 6, [(318, 38, 378, 44, 0), (540, 38, 570, 44, 0), (474, 38, 504, 44, 0)], 1918.2, 1920.0, 'old')
def _hut():
    # the first station (P2): a small white single-storey house, hipped tile roof, two chimneys, a porch on two square columns.
    # ESTIMATE: its place just east of the double hangar (the picture shows a pale-roofed hangar and a lean-to behind it) and the side the porch is on
    hp = _rect(303., 63., 315., 71.); a, b = Y_HUT
    _simple('First station 1932', hp, 3.2, a, b-a, Y_BOMB, 'tm_wash', 'tm_tile', 'hip', 2.3, 1, .5, 'tm_tung', (3.0, 1.7), .45, lit_on=Y_ELEC)
    ex = Batch('First station porch and chimneys', 'tm_wash'); ex.box((306.6, 60.9, 2.55), (311.4, 63., 2.75))
    for x in (307., 311.): ex.beam((x, 61.2, 0), (x, 61.2, 2.55), .3)
    for x in (306., 312.): ex.box((x-.3, 66.7, 4.3), (x+.3, 67.3, 6.2))
    _reg(_done(ex), a+(b-a)*.8, None, Y_BOMB)
    RB = _ruin_batches('first station'); _ruin('first station', hp, 3.2, 13, RB, tall=.6); _ruin_done(RB)
def _b39():
    # the 1939 airport building (P3, P4, seen): a long two-storey white flat-roofed block, a semicircular glazed bay toward the field with a
    # roof terrace and a small drum lantern, the long wing WEST of the bay, a shorter and lower wing east of it. Sizes medium confidence.
    XA, XB, XC, XD, Y0, Y1 = 254., 268., 278., 302., 62., 74.; cx, rr = 273., 5.; HL, HB, HE = 8.0, 8.6, 7.2
    arc = [(cx+rr*math.cos(t), Y0-rr*math.sin(t)) for t in (math.pi*i/12 for i in range(13))]            # from x = 278 round the north to x = 268
    out = _ccw([(XA, Y0), (XA, Y1), (XB, Y1), (XC, Y1), (XD, Y1), (XD, Y0)]+arc)
    lw_n = [(.9, 3.2, 3.0, .45, .7), (4.9, 6.6, 3.0, .9, .5)]; side = [(1.0, 3.0, 3.0, 1.2, .45), (4.9, 6.5, 3.0, 1.2, .4)]; ew = [(1.0, 3.0, 2.8, 1.0, .5), (4.5, 5.9, 2.8, 1.0, .4)]
    def walls(name, m):
        B = {'w': Batch(name, m), 'g': Batch('Airport building 1939 glass', 'glass'), 'l': Batch('Airport building 1939 lit windows', 'tm_tung')}
        for a, c in _edges(out):
            n = _nrm(a, c)[0]; xm = (a[0]+c[0])/2; onarc = min(a[1], c[1]) < Y0-.01
            if onarc: _face(B, a, c, 0, HB, [(1.0, 3.3, 99., .16, .85), (4.9, 7.2, 99., .16, .6)], .25)
            elif xm > XC: _face(B, a, c, 0, HL, lw_n if n.y < -.7 else side if n.y > .7 else [(1.0, 3.0, 4.0, 2.2, .4), (4.9, 6.5, 4.0, 2.2, .4)])
            elif xm < XB: _face(B, a, c, 0, HE, ew if abs(n.y) > .7 else [(1.0, 3.0, 4.0, 2.2, .4), (4.5, 5.9, 4.0, 2.2, .4)])
            else: _face(B, a, c, 0, HB, [(.3, 3.1, 2.5, .5, .8), (4.9, 7.0, 2.5, .9, .5)])
        _wall(B['w'], (XB, Y1), (XB, Y0), HE-.3, HB, .3); _wall(B['w'], (XC, Y0), (XC, Y1), HL-.3, HB, .3)       # the taller middle shows above both wings
        return B
    st = R.getstate(); S0 = walls('Airport building 1939 shell', 'tm_shell'); R.setstate(st); B = walls('Airport building 1939 walls', 'tm_render')
    kb = Batch('Airport building 1939 core', 'joint'); _prism(kb, _rect(XC+.6, Y0+1., XD-1., Y1-1.), .02, HL-.9); _prism(kb, _rect(XA+1., Y0+1., XB-.6, Y1-1.), .02, HE-.9); _prism(kb, _rect(XB+1.2, Y0-2.4, XC-1.2, Y1-1.), .02, HB-1.)
    rf = Batch('Airport building 1939 roofs', 'roof'); _prism(rf, _rect(XC+.3, Y0+.3, XD-.3, Y1-.3), HL-.5, HL-.3); _prism(rf, _rect(XA+.3, Y0+.3, XB-.3, Y1-.3), HE-.5, HE-.3)
    _prism(rf, _ccw([(XB+.3, Y0), (XB+.3, Y1-.3), (XC-.3, Y1-.3), (XC-.3, Y0)]+[(cx+(rr-.3)*math.cos(t), Y0-(rr-.3)*math.sin(t)) for t in (math.pi*i/12 for i in range(1, 12))]), HB-.6, HB-.4)   # the terrace behind its solid parapet
    tp = Batch('Airport building 1939 lantern and trim', 'tm_render', True); tp.tube((cx, Y0-1.2, HB-.4), (cx, Y0-1.2, 11.5), 1.4, n=16); tp.tube((cx, Y0-1.2, 11.5), (cx, Y0-1.2, 11.8), 1.65, n=16)   # drum lantern, top about 11.8 m (P4)
    tp.beam((cx, Y0-1.2, 11.8), (cx, Y0-1.2, 16.), .09); tp.box((286., 66., HL-.3), (292., 70., HL+1.9)); tp.beam((296.5, 68., HL-.3), (296.5, 68., HL+4.7), .28)                                 # flagpole, roof block, thin flue
    tp.box((XC+.2, Y0-.9, 3.42), (XD, Y0, 3.58))                                                                                                                                               # thin slab over the ground-floor windows of the long wing
    for i in range(3): tp.box((XC+.2, Y0-1.5+i*.4, 0), (XC+2.4, Y0, .45-i*.15))                                                                                                                # three steps to the door where bay meets wing
    dr = Batch('Airport building 1939 door', 'joint'); dr.quad((XC+.6, Y0-.07, .45), (XC+2.0, Y0-.07, .45), (XC+2.0, Y0-.07, 2.8), (XC+.6, Y0-.07, 2.8))
    ea = Batch('Airport building 1939 ground', 'tm_earth'); _prism(ea, _off(_rect(XA, Y0-5., XD, Y1), 2.5), 0, .08)
    for i, (x, y) in enumerate(((262., 52.), (283., 50.), (296., 53.), (248., 66.))): _mound(ea, x, y, 3.2, 1.3, _rnd.Random(60+i))                                                           # spoil heaps in front (P3)
    ft = Batch('Airport building 1939 footings', 'tm_conc')
    for a, c in _edges(_off(_rect(XA, Y0, XD, Y1), .25)): _wall(ft, a, c, 0, .5, .8)
    sc = Batch('Timber scaffold 1939', 'tm_timber')                                                       # timber pole scaffold on both wings, one site stair to the first floor (P3). No crane
    for a, c in (((XC+3., Y0), (XD, Y0)), ((XA, Y0), (XB, Y0)), ((XD, Y1), (XA, Y1)), ((XD, Y0), (XD, Y1))): _scaf(sc, a, c, 8.4, 1.4, 3.0, 2.2, .075)
    sc.beam((291., Y0-7.5, .1), (291., Y0-1.5, 3.9), 1.3, .16, Z); sc.beam((290.4, Y0-4.5, 0), (290.4, Y0-4.5, 2.), .14); sc.beam((291.6, Y0-4.5, 0), (291.6, Y0-4.5, 2.), .14)
    _reg(_done(ea), Y39_A, None, Y39_OPEN); _reg(_done(ft), Y39_A+.12, None, Y_BOMB)
    _reg(_done(S0['w']), Y39_A+.3, Y39_WALL, Y39_RENDER); _reg(_done(B['w']), Y39_RENDER, None, Y_BOMB); _reg(_done(kb), Y39_A+.3, Y39_WALL, Y_BOMB)
    _reg(_done(rf), Y39_WALL, None, Y_BOMB); _reg(_done(tp), Y39_WALL+.1, Y39_RENDER, Y_BOMB); _reg(_done(B['g'], dr), Y39_GLASS, None, Y_BOMB); _reg(_done(B['l']), Y39_OPEN, None, Y_BOMB)
    _reg(_done(sc), Y39_A+.35, None, Y39_GLASS)
    _crowd('Building 1939 crew', 8, [(250, 54, 306, 60, 0), (250, 75, 306, 80, 0)], Y39_A, Y39_OPEN, 'old')
    _crowd('Building 1939 public', 7, [(262, 50, 296, 56, 0), (266, 75, 290, 80, 0)], Y39_OPEN, Y_BOMB, 'public')        # people stood on the grass in front (P4)
    _lamp('Door lamp 1939', 'AREA', (cx, Y0-6., 3.3), 160, Y39_OPEN, Y_BOMB, 'steady', (1, .66, .34), 5.)
    RB = _ruin_batches('airport building 1939'); _ruin('airport building 1939', _ccw([(XA, Y0), (XA, Y1), (XD, Y1), (XD, Y0), (XC, Y0), (cx+3.5, Y0-3.5), (cx, Y0-rr), (cx-3.5, Y0-3.5), (XB, Y0)]), 8.0, 14, RB, embers=7, tall=.8, smoke=14, glow=1800); _ruin_done(RB)
def _era1(): _row(); _hut(); _b39()

# ================================================================ 1948-1969: the timber station (P6, seen; its position is unknown: ESTIMATE)
def _provisional():
    a_, b_ = Y_PROV; off = Y_PROV_END; out = _ccw([(320., 56.), (330., 56.), (330., 55.), (342., 55.), (342., 56.), (352., 56.), (352., 64.), (342., 64.), (342., 65.), (330., 65.), (330., 64.), (320., 64.)])
    B = {'w': Batch('Timber station walls', 'tm_boards'), 'g': Batch('Timber station glass', 'glass'), 'l': Batch('Timber station lit windows', 'tm_tung')}; fr = Batch('Timber station white frames', 'tm_trim'); rb = Batch('Timber station roofs', 'tm_droof')
    for a, c in _edges(out):
        _face(B, a, c, 0, 3.0, [(1.0, 2.3, 2.6, 1.4, .4)], .22); n, d, L = _nrm(a, c)
        if L < 3.4: continue
        k = max(1, round(L/2.6)); P = lambda s, z: (a[0]+d.x*s+n.x*.05, a[1]+d.y*s+n.y*.05, z)
        for i in range(k):
            s0, s1 = i*L/k+.7, (i+1)*L/k-.7
            for z in (1.0, 2.3): fr.beam(P(s0-.06, z), P(s1+.06, z), .1, .1, Z)
            for s in (s0, s1): fr.beam(P(s, 1.0), P(s, 2.3), .1)
    _roof(rb, B['w'], 320., 56., 330., 64., 3.0, 1.6, 'gable', 'x', .4); _roof(rb, B['w'], 342., 56., 352., 64., 3.0, 1.6, 'gable', 'x', .4); _roof(rb, B['w'], 330., 55., 342., 65., 3.0, 2.0, 'gable', 'y', .5)
    kb = Batch('Timber station core', 'joint'); _prism(kb, _rect(321., 57., 351., 63.), .02, 2.9)
    ch = Batch('Timber station chimneys', 'tm_brick'); ch.box((325.6, 59.6, 3.2), (326.4, 60.4, 6.0)); ch.box((345.6, 59.6, 3.2), (346.4, 60.4, 6.0))
    # the look-out cab on a timber trestle (floor about 5 m, top about 9 m), a radio mast and a wind mast (P6)
    tx, ty = 314.5, 58.5; cb = Batch('Look-out cab trestle', 'tm_timber'); cg = Batch('Look-out cab glass', 'glass'); cl = Batch('Look-out cab light', 'tm_tung'); cr = Batch('Look-out cab roof', 'tm_droof')
    for sx in (-1, 1):
        for sy in (-1, 1): cb.beam((tx+sx*1.9, ty+sy*1.9, 0), (tx+sx*1.4, ty+sy*1.4, 5.), .2); cb.beam((tx+sx*1.5, ty+sy*1.5, 5.), (tx+sx*1.5, ty+sy*1.5, 7.3), .14)
    for (x0, y0, x1, y1) in ((-1, -1, 1, -1), (1, -1, 1, 1), (1, 1, -1, 1), (-1, 1, -1, -1)):
        cb.beam((tx+x0*1.8, ty+y0*1.8, .6), (tx+x1*1.5, ty+y1*1.5, 4.4), .1); cb.beam((tx+x0*1.5, ty+y0*1.5, 5.45), (tx+x1*1.5, ty+y1*1.5, 5.45), .12, .9, Z)
        cg.quad((tx+x0*1.5, ty+y0*1.5, 5.9), (tx+x1*1.5, ty+y1*1.5, 5.9), (tx+x1*1.5, ty+y1*1.5, 7.3), (tx+x0*1.5, ty+y0*1.5, 7.3))
    cb.box((tx-1.9, ty-1.9, 4.9), (tx+1.9, ty+1.9, 5.05)); cb.beam((tx+2.1, ty, 0), (tx+1.95, ty, 5.), .12, .5, V((1, 0, 0)))
    e = [(tx-2., ty-2., 7.3), (tx+2., ty-2., 7.3), (tx+2., ty+2., 7.3), (tx-2., ty+2., 7.3)]
    for p, q in zip(e, e[1:]+e[:1]): cr.ngon([p, q, (tx, ty, 8.9)])
    cl.quad((tx-1., ty-1., 7.25), (tx-1., ty+1., 7.25), (tx+1., ty+1., 7.25), (tx+1., ty-1., 7.25))
    ms = Batch('Radio and wind masts', 'tm_timber'); mx, my = 357.5, 61.
    ms.beam((mx, my, 0), (mx, my, 18.), .16)
    for t in (0, 2.1, 4.2): ms.beam((mx, my, 17.), (mx+9*math.cos(t), my+9*math.sin(t), 0), .04)
    ms.beam((310., 50., 0), (310., 50., 9.5), .12); ms.beam((309.2, 50., 9.2), (310.8, 50., 9.2), .06)
    _reg(_done(B['w'], kb), a_, b_, off); _reg(_done(rb, B['g'], fr, ch), b_, None, off); _reg(_done(cb), b_, b_+.3, off); _reg(_done(cg, cr, ms), b_+.3, None, off); _reg(_done(B['l'], cl), b_+.3, None, off)
    _crowd('Timber station public', 5, [(322, 49, 350, 54.5, 0)], Y_PROV[1], Y_OLD_OPEN, 'public')

# ================================================================ 1964-1969: the terminal now called "Aerogară veche" and its tower; the 2000-01 additions
def _old_terminal():
    full = _way('w175699275'); A = _ccw(_clip(full, 0, 296.5, False)); X = _ccw(_clip(full, 0, 296.5, True))
    tip = max(A, key=lambda q: q[1]); i = A.index(tip); E_, W_ = sorted((A[i-1], A[(i+1) % len(A)]))               # feet of the pointed south bay: east (261.8, 101.4), west (287.2, 100.7)
    FW = (296.5, 100.0)                                                                                                # west end of the 1969 landside front
    A = [q for q in A if not (q[1] > 99. and 262.5 < q[0] < 296.6)]; iE = A.index(E_); A.insert(iE+1 if A[(iE+1) % len(A)][0] > 290 else iE, FW)                  # one straight front from E_ to FW
    A = _ccw(A); LN = _ccw(_clip(A, 1, 62., False)); A = _ccw(_clip(A, 1, 62., True))                                 # the strip north of y = 62 is read as the 2001 airside lounge (ESTIMATE)
    H = 8.6; Ai = _off(A, -.55); x0, y0, x1, y1 = _bbox(A)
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
    rf = Batch('Old terminal roof', 'roof'); _prism(rf, _off(A, .4), H, H+.3, bottom=True)
    B = {'w': Batch('Old terminal walls', 'tm_white'), 'g': Batch('Old terminal glass', 'glass'), 'l': Batch('Old terminal lit windows', 'tm_warm'), 'l2': Batch('Old terminal late windows', 'tm_fluo')}
    st = Batch('Old terminal stone front', 'tm_stone'); tr = Batch('Old terminal white bands', 'tm_trim'); hl = Batch('Old terminal hall light', 'tm_hall69'); mu = Batch('Old terminal bay mullions', 'frame'); pl = Batch('Old terminal planting', 'tm_tree')
    rib = (5.3, 7.4, 1.8, .24, .7)
    for a, c in _edges(A):
        n = _nrm(a, c)[0]
        if n.y > .7 and min(a[0], c[0]) < 270 and max(a[0], c[0]) > 290: continue                                    # the landside front is built by hand below
        _face(B, a, c, 0, H, [(.9, 3.3, 3.0, 1.0, .6), rib] if n.y < -.7 else [(1.0, 3.2, 3.2, 1.6, .5), rib])
    # --- the landside front as photographed in the 1970s (P8): from the west, tower bay, stone wall, THREE full-height dark glazed bays
    #     between two slender piers with a white band at each head, stone wall, a recessed strip of small stacked windows, stone end wall
    d = (V(E_)-V(FW)).normalized(); n = V((-d.y, d.x)); n = n if n.y > 0 else -n; L = (V(E_)-V(FW)).length; P = lambda s, o, z: (FW[0]+d.x*s+n.x*o, FW[1]+d.y*s+n.y*o, z)
    def stone(s0, s1, o=0., z0=0., z1=H): st.beam(P(s0, o-.2, (z0+z1)/2), P(s1, o-.2, (z0+z1)/2), .4, z1-z0, Z)
    BW, PW = 4.6, .55; b0 = 10.5; b1 = b0+3*BW+2*PW; stone(0, b0); stone(b1, b1+3.); stone(b1+3., b1+4.6, -.5); stone(b1+4.6, L); stone(b0, b1, -.1, 8.1, H)
    for j in range(3):
        s = b0+j*(BW+PW)
        if j: stone(s-PW, s, .12, 0, 8.1)                                                                               # slender pier
        B['g'].quad(P(s, -.3, .15), P(s+BW, -.3, .15), P(s+BW, -.3, 7.6), P(s, -.3, 7.6)); hl.quad(P(s+.1, -1.6, .2), P(s+BW-.1, -1.6, .2), P(s+BW-.1, -1.6, 7.5), P(s+.1, -1.6, 7.5))
        tr.beam(P(s, -.12, 7.85), P(s+BW, -.12, 7.85), .3, .5, Z); stone(s, s+BW, -.3, 0, .15)
        for q in (1, 2): mu.beam(P(s+q*BW/3, -.28, .15), P(s+q*BW/3, -.28, 7.6), .07)
        mu.beam(P(s, -.28, 2.9), P(s+BW, -.28, 2.9), .07, .09, Z)
    for j in range(4):                                                                                                  # small stacked windows in the recessed strip
        z = 1.2+j*1.75; B['g'].quad(P(b1+3.4, -.48, z), P(b1+4.2, -.48, z), P(b1+4.2, -.48, z+.9), P(b1+3.4, -.48, z+.9))
        if j in (1, 2): B['l'].quad(P(b1+3.42, -.46, z+.02), P(b1+4.18, -.46, z+.02), P(b1+4.18, -.46, z+.88), P(b1+3.42, -.46, z+.88))
    pl.box(*[tuple(f(v) for v in zip(P(b0-2., .5, 0), P(b0-.4, 1.6, .55))) for f in (min, max)]); pl.box(*[tuple(f(v) for v in zip(P(b1+.4, .5, 0), P(b1+2.6, 1.6, .55))) for f in (min, max)])   # low planting either side of the doors
    kb = Batch('Old terminal core', 'joint'); _prism(kb, _off(A, -2.0), .02, H-.05)
    # --- control tower (P8, seen): a rectangular stone-clad shaft at the landside-west corner, flush with the front, with a small
    #     rectangular cab under a thin overhanging slab, top about 16.5 m, and a balcony on the hall side. Built 1964-68 (annual report 2019)
    TX0, TX1, TY0, TY1 = 289.6, 296.7, 94.3, 100.6; tcx, tcy = (TX0+TX1)/2, (TY0+TY1)/2
    sh = Batch('Control tower shaft', 'tm_stone'); _prism(sh, _rect(TX0, TY0, TX1, TY1), 0, 13.0); sh.box((TX0-1.6, TY0+.6, 12.8), (TX0, TY1-.6, 13.0))
    for y in (TY0+.6, TY1-.6): sh.beam((TX0-1.55, y, 13.0), (TX0-1.55, y, 14.0), .08)
    sh.beam((TX0-1.55, TY0+.6, 14.0), (TX0-1.55, TY1-.6, 14.0), .08)
    c1 = {'w': Batch('Control cab 1968 frame', 'tm_white'), 'g': Batch('Control cab 1968 glass', 'glass'), 'l': Batch('Control cab 1968 light', 'tm_cab')}
    cp = _rect(tcx-2.5, tcy-2.5, tcx+2.5, tcy+2.5); _prism(c1['w'], cp, 13.0, 13.9, top=False); _prism(c1['w'], _off(cp, .8), 16.15, 16.5, bottom=True)
    for a, c in _edges(cp): c1['g'].quad((*a, 13.9), (*c, 13.9), (*c, 16.15), (*a, 16.15)); c1['w'].beam((*a, 13.9), (*a, 16.15), .14)
    c1['l'].ngon([(x, y, 16.1) for x, y in _off(cp, -.5)][::-1]); c1['w'].beam((tcx, tcy, 16.5), (tcx, tcy, 20.), .09)
    # the larger cab seen from the 1990s on (P9, P10, P11, N C2/C3): chamfered corners, outward-leaning dark glass, a railed walkway, a red and white lattice mast
    c2 = {'w': Batch('Control cab 1985 frame', 'tm_white'), 'g': Batch('Control cab 1985 glass', 'glass'), 'l': Batch('Control cab 1985 light', 'tm_cab'), 'r': Batch('Control cab 1985 mast red', 'boom'), 'x': Batch('Tower beacon', 'red')}
    lo, hi = _cham(tcx, tcy, 2.9, 2.9, 1.1), _cham(tcx, tcy, 3.6, 3.6, 1.35); wk = _cham(tcx, tcy, 4.3, 4.3, 1.5)
    _prism(c2['w'], wk, 13.0, 13.2, bottom=True); _prism(c2['w'], lo, 13.2, 14.0, top=False); _prism(c2['w'], _cham(tcx, tcy, 4.0, 4.0, 1.4), 16.4, 16.75, bottom=True)
    for j in range(8):
        a, b_, c, d_ = lo[j], lo[(j+1) % 8], hi[(j+1) % 8], hi[j]; c2['g'].quad((*a, 14.0), (*b_, 14.0), (*c, 16.4), (*d_, 16.4)); c2['w'].beam((*a, 14.0), (*d_, 16.4), .12)
        p, q = wk[j], wk[(j+1) % 8]; c2['w'].beam((*p, 14.2), (*q, 14.2), .06); c2['w'].beam((*p, 13.2), (*p, 14.2), .06)
    c2['l'].ngon([(x, y, 16.35) for x, y in _cham(tcx, tcy, 2.6, 2.6, 1.)][::-1])
    for j in range(7): (c2['r'] if j % 2 == 0 else c2['w']).tube((tcx+1.2, tcy, 16.75+j), (tcx+1.2, tcy, 17.75+j), .16-.012*j, n=6)
    c2['x'].tube((tcx+1.2, tcy, 23.75), (tcx+1.2, tcy, 24.), .16, n=8)
    sc = Batch('Old terminal scaffold', 'scaf')
    for a, c in _edges(A):
        if _nrm(a, c)[2] > 7: _scaf(sc, a, c, 9.4)
    _reg(_done(sh), Y_TWR[0], Y_TWR[1]); _reg(_done(c1['w'], c1['g']), Y_TWR[1], Y_TWR[1]+.3, Y_CAB2); _reg(_done(c1['l']), Y_OLD_OPEN, None, Y_CAB2)
    _reg(_done(c2['w'], c2['g'], c2['r']), Y_CAB2, None); _reg(_done(c2['l'], c2['x']), Y_CAB2, None)
    _reg(_done(ea), Y_OLD_A, None, Y_OLD_OPEN); _reg(_done(ft), Y_OLD_A+.2, None)
    _reg(_done(fr), Y_OLD_F0, Y_OLD_F1); _reg(_done(s1), (Y_OLD_F0+Y_OLD_F1)/2, None); _reg(_done(rf), Y_OLD_F1+.05, None)
    _reg(_done(B['w'], st, kb), Y_OLD_F1, Y_OLD_W1); _reg(_done(B['g'], tr, mu), Y_OLD_GL, None); _reg(_done(pl), Y_OLD_OPEN, None, Y_OLDX[0])
    _reg(_done(B['l'], hl), Y_OLD_OPEN, None, Y_OLD_QUIET); _reg(_done(B['l2']), Y_OLD_QUIET, None)
    _reg(_done(sc), Y_OLD_F0+.1, None, Y_OLD_GL+.2)
    _crowd('Old terminal crew', 9, [(x0-5, y0-5, x1+5, y0-1, 0), (x0-5, y1+1, x1+5, y1+8, 0), (x0+2, y0+3, x1-3, y1-12, .1)], Y_OLD_A, Y_OLD_OPEN, 'old')
    _crowd('Old terminal public', 8, [(266, 103, 288, 112, 0)], Y_OLD_OPEN, Y_OLDX[0], 'public')
    _lamp('Site lamp old terminal', 'SPOT', ((x0+x1)/2, (y0+y1)/2, 26), 12000, Y_OLD_A, Y_OLD_OPEN, 'steady', (1, .82, .6))
    _lamp('Old terminal entrance light', 'AREA', (276., 106., 3.6), 380, Y_OLD_OPEN, Y_OLDX[0], 'steady', (1, .8, .55), 7.)
    _lamp('Control cab glow', 'POINT', (tcx, tcy, 15.4), 70, Y_OLD_OPEN, INF, 'steady', (.75, .9, 1), .5)
    # --- 2000-01 (P10, P11): a two-storey block west of the tower, a one-storey airside lounge with a canopy, and a bronze-gold glazed
    #     front on the landside. ESTIMATE: which mapped parts are which; whether the gold glass is of 2001 or a later re-cladding is not established
    a_, b_ = Y_OLDX; HX = 7.6
    E = {'w': Batch('Old terminal west block walls', 'tm_white'), 'g': Batch('Old terminal west block glass', 'glass'), 'l': Batch('Old terminal west block lit windows', 'tm_warm'), 'l2': Batch('Old terminal west block late windows', 'tm_fluo')}
    for a, c in _edges(X): _face(E, a, c, 0, HX, [(.5, 3.3, 2.4, .28, .7), (4.5, 6.9, 2.4, .28, .55)])
    ek = Batch('Old terminal west block core', 'joint'); _prism(ek, _off(X, -1.1), .02, HX-.05); er = Batch('Old terminal west block roof', 'roof'); _prism(er, _off(X, .4), HX, HX+.3, bottom=True)
    es = Batch('Old terminal 2001 scaffold', 'scaf')
    for a, c in _edges(X):
        if _nrm(a, c)[2] > 7 and abs(a[0]-296.5) > .1: _scaf(es, a, c, 8.4)
    G = {'w': Batch('Old terminal lounge walls', 'tm_white'), 'g': Batch('Old terminal lounge glass', 'glass'), 'l': Batch('Old terminal lounge lit windows', 'tm_warm'), 'l2': Batch('Old terminal lounge late windows', 'tm_fluo')}
    cn = Batch('Old terminal airside canopy', 'tm_white')
    for a, c in _edges(LN):
        nn, dd, LL = _nrm(a, c)
        if nn.y > .7: continue                                                                                          # the side against the 1969 block
        _face(G, a, c, 0, 4.2, [(.6, 3.2, 2.4, .25, .7)], .25)
        if nn.y < -.9 and LL > 15:                                                                                      # the canopy along the apron side (it carried the airport's name: no lettering here)
            Q = lambda s, o, z: (a[0]+dd.x*s+nn.x*o, a[1]+dd.y*s+nn.y*o, z); cn.beam(Q(1., 1.7, 3.75), Q(LL-1., 1.7, 3.75), 3.4, .3, Z)
            for j in range(5): cn.beam(Q(1.5+j*(LL-3.)/4, 3.1, 0), Q(1.5+j*(LL-3.)/4, 3.1, 3.6), .16)
    gr = Batch('Old terminal lounge roof', 'roof'); _prism(gr, _off(LN, .3), 4.2, 4.45, bottom=True); gk = Batch('Old terminal lounge core', 'joint'); _prism(gk, _off(LN, -.8), .02, 4.1)
    # the pointed landside bay: two glazed wings meeting at a shallow angle, bronze reflective glass in a gold grid seven panes high, cream piers and cornice (P11, N C3)
    gd = Batch('Old terminal bronze glass', 'tm_gold'); gg = Batch('Old terminal gold grid', 'tm_goldgrid'); gc = Batch('Old terminal cream piers', 'tm_cream'); gl = Batch('Old terminal bronze front lit panes', 'tm_goldlit'); gl2 = Batch('Old terminal bronze front late panes', 'tm_goldlit')
    HG = 8.0
    for a, c in ((E_, tip), (tip, W_)):
        dd = (V(c)-V(a)).normalized(); nn = V((-dd.y, dd.x)); nn = nn if nn.y > 0 else -nn; LL = (V(c)-V(a)).length; Q = lambda s, o, z: (a[0]+dd.x*s+nn.x*o, a[1]+dd.y*s+nn.y*o, z)
        gd.quad(Q(0, 0, .3), Q(LL, 0, .3), Q(LL, 0, HG), Q(0, 0, HG)); gc.beam(Q(0, -.2, .15), Q(LL, -.2, .15), .5, .3, Z); gc.beam(Q(-.3, -.1, HG+.4), Q(LL+.3, -.1, HG+.4), .8, .8, Z)
        k = max(2, round(LL/1.5))
        for j in range(k+1): (gc if j in (0, k) else gg).beam(Q(j*LL/k, .05, .3), Q(j*LL/k, .05, HG), .5 if j in (0, k) else .07, .5 if j in (0, k) else .07)
        for q in range(1, 7): gg.beam(Q(0, .05, .3+q*(HG-.3)/7), Q(LL, .05, .3+q*(HG-.3)/7), .06, .06, Z)
        for j in range(k):
            for q in range(7):
                r_ = R.random()
                if r_ < .09: (gl2 if r_ < .03 else gl).quad(Q(j*LL/k+.08, .03, .34+q*(HG-.3)/7), Q((j+1)*LL/k-.08, .03, .34+q*(HG-.3)/7), Q((j+1)*LL/k-.08, .03, .26+(q+1)*(HG-.3)/7), Q(j*LL/k+.08, .03, .26+(q+1)*(HG-.3)/7))
    tri = [E_, tip, W_]; _prism(gc, tri, HG+.8, HG+.95); gcore = Batch('Old terminal bronze front core', 'joint'); _prism(gcore, _off(_ccw(tri), -.6), .02, HG)
    # lawns: flagpoles between the building and the apron (P10, 2005); a stone slab sign (blank), a tall conifer and flagpoles on the landside (P11, N C3)
    lw = Batch('Old terminal lawns', 'grass'); lw.quad((263., 41., .012), (291., 41., .012), (291., 52., .012), (263., 52., .012))
    fp = Batch('Old terminal flagpoles', 'chrome'); fg = Batch('Old terminal flags', 'tm_flag'); sg = Batch('Old terminal stone sign', 'tm_stone'); tb = Batch('Old terminal conifer', 'tm_tree', True)
    for j in range(5): _pole(fp, 267.+j*5., 46.5, 9., .06, fg)
    for j in range(3): _pole(fp, 283.+j*3., 122., 9., .06, fg)
    sg.box((270., 119.6, 0), (278., 120.1, 2.)); _tree(tb, 265.5, 123., 11., 2.7, _rnd.Random(5), cone=True); tb.tube((265.5, 123., 0), (265.5, 123., 2.), .22, n=6)
    _reg(_done(E['w'], ek, G['w'], gk), a_+.1, a_+.6); _reg(_done(er, E['g'], gr, G['g'], cn), a_+.6, None); _reg(_done(gc, gcore), a_+.2, a_+.65); _reg(_done(gd, gg), a_+.65, None)
    _reg(_done(E['l'], G['l'], gl), b_, None, Y_OLD_QUIET); _reg(_done(E['l2'], G['l2'], gl2), b_, None); _reg(_done(es), a_+.1, None, b_-.1); _reg(_done(lw, fp, fg, sg, tb), b_, None)
    bx = _bbox(X); _crowd('Old terminal 2001 crew', 7, [(bx[0], bx[3]+1, bx[2]+4, bx[3]+7, 0), (262, 104, 288, 112, 0)], a_, b_, 'crew')
    _crowd('Old terminal public 2001', 7, [(262, 111, 290, 117, 0)], b_, Y_OLD_QUIET, 'public')
    _lamp('Old terminal entrance light 2001', 'AREA', (276., 113., 4.5), 380, b_, Y_OLD_QUIET, 'steady', (1, .8, .55), 7.)
    return (x0, y0, x1, y1)

# ================================================================ 2007-2009: the arrivals and departures halls
def _dep_poly():
    """The 2009 departures hall before the extension: the mapped outline south of the old front line, with a chamfered north-east
    corner and a pointed central bay whose tip stands on y = YN (N B1: seen on a satellite image; its depth and width are ESTIMATES)."""
    w = _way('w175699273'); p = _ccw(_clip(w, 1, YF, True)); k = len(p); on = lambda q: abs(q[1]-YF) < 1e-6
    ie = min(range(k), key=lambda i: (not on(p[i]), p[i][0])); iw = max(range(k), key=lambda i: (on(p[i]), p[i][0])); step = 1 if (ie+1) % k == iw else -1
    pe, pw = V(p[ie]), V(p[iw]); dv = (V(p[(ie-step) % k])-pe).normalized(); e2 = pe+dv*4.; e1 = (pe.x+4., YF)
    rest = [p[(iw+step*m) % k] for m in range(1, k-1)]; hall = _ccw([tuple(e2), e1, (BAY_N[0], YF), (BAY_N[1], YN), (BAY_N[2], YF), tuple(pw)]+rest)
    q = _clip(w, 1, YN, True); xs = sorted(v[0] for v in q if abs(v[1]-YN) < 1e-6)
    fill = [_ccw([(xs[0], YN), (BAY_N[1], YN), (BAY_N[0], YF), e1, tuple(e2)]), _ccw([(BAY_N[1], YN), (xs[-1], YN), tuple(pw), (BAY_N[2], YF)])]
    return hall, fill
def _flood(arm, head, x, y, z, n):
    """A floodlight on a bracket at a roof edge, aimed out and down (N E1: the chart shows them on the building fronts, not on poles)."""
    arm.beam((x, y, z-.3), (x+n.x*1.1, y+n.y*1.1, z+.5), .09); s = V((-n.y, n.x, 0))*.4; c = V((x+n.x*1.2, y+n.y*1.2, z+.5)); o = V((n.x*.18, n.y*.18, -.18))
    head.quad(c-s-o, c+s-o, c+s+o, c-s+o)
def _hall(tag, p, T, core, crane_at, kind):
    """A two-level steel and glass hall on a mapped footprint, built in order: ground, frame, roof, cladding, glazing, lights.
    Roofs follow a satellite image (N B1, B2); the facades at eye level were not seen and stay ESTIMATES."""
    h = H_HALL; x0, y0, x1, y1 = _bbox(p); north = kind == 'dep'
    B = {'w': Batch(tag+' cladding', 'tm_panel'), 'm': Batch(tag+' mullions', 'frame'), 'g': Batch(tag+' glass', 'glass'), 'l': Batch(tag+' unused', 'tm_fluo')}
    N = {'w': Batch(tag+' north cladding', 'tm_panel'), 'm': Batch(tag+' north mullions', 'frame'), 'g': Batch(tag+' north glass', 'glass'), 'l': B['l']}
    front = []
    for a, c in _edges(p):
        n, d, L = _nrm(a, c); isn = north and n.y < -.3 and min(a[1], c[1]) < YF+.02
        if n.y > .85 and L > 5: bands = [(.25, 4.7, 2.4, .1, 0), (5.9, h-.7, 2.4, .1, 0)]; front.append((a, c))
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
    fa = Batch(tag+' roof edge', 'tm_panel'); _prism(fa, rp, h, h+.5, top=False, bottom=True); rt = Batch(tag+' roof', 'roof' if north else 'tm_cream_roof'); rt.ngon([(x, y, h+.5) for x, y in rp])
    pb = Batch(tag+' roof plant', 'grey'); sk = Batch(tag+' skylights', 'tm_sky'); sk0 = Batch(tag+' skylights unlit', 'tm_skyoff'); pi = _off(p, -6.)
    def pyramid(x, y, r, hh):
        e = [(x-r, y-r, h+.82), (x+r, y-r, h+.82), (x+r, y+r, h+.82), (x-r, y+r, h+.82)]; pb.box((x-r-.15, y-r-.15, h+.5), (x+r+.15, y+r+.15, h+.8))
        for b_ in (sk, sk0):
            for u, v in zip(e, e[1:]+e[:1]): b_.ngon([u, v, (x, y, h+.82+hh)])
    if north:   # flat dark roof with raised parapet lines and a row of 8 square pyramid skylights (N B1)
        for i in range(8): pyramid(20.+i*15.5, 66., 2.5, 1.5)
        for x in (27.75, 58.75, 89.75, 120.75): pb.box((x-.2, 49., h+.5), (x+.2, 77., h+.85))
        for x, y in ((40., 53.), (100., 53.), (122., 80.)): pb.box((x-3.4, y-1.7, h+.5), (x+3.4, y+1.7, h+2.4))
    else:       # flat pale cream roof with a few small pyramid skylights (N B2)
        for x, y in ((186., 62.), (203., 74.), (220., 62.)): pyramid(x, y, 1.6, 1.0)
        for x, y in ((178., 90.), (226., 88.)): pb.box((x-3.4, y-1.7, h+.5), (x+3.4, y+1.7, h+2.4))
    # landside canopy and entrances. Departures: a pale ribbed lean-to about 70 x 12 m (N B1). Arrivals: a plane rising outward on slim posts,
    # warm light, a blank blue band on the wall (N B3: thumbnails only, low confidence). No lettering, no sign.
    cn = Batch(tag+' landside canopy', 'tm_ribp' if north else 'tm_panel'); cc = Batch(tag+' canopy posts', 'chrome' if north else 'steel'); cs = Batch(tag+' canopy lights', 'tm_warm'); bl = Batch(tag+' blue band', 'tm_blue'); dg = Batch(tag+' entrance glass', 'glass'); df = Batch(tag+' entrance frames', 'frame')
    sc = Batch(tag+' scaffold', 'scaf'); fl = sum(_nrm(a, c)[2] for a, c in front); run = 0.; mid = None
    DC, Z0, Z1 = (12., 6.0, 4.7) if north else (9., 5.0, 6.8)
    for a, c in front:
        n, d, L = _nrm(a, c); P = lambda s, o, z: (a[0]+d.x*s+n.x*o, a[1]+d.y*s+n.y*o, z)
        _slab(cn, P, 0, L, 0, Z0, DC, Z1, .3); zl = Z0+(Z1-Z0)*.3-.04; cs.beam(P(.6, DC*.3, zl), P(L-.6, DC*.3, zl), .3, .03, Z); k = max(1, round(L/8.)); zp = Z0+(Z1-Z0)*(DC-.8)/DC
        for i in range(k+1): cc.beam(P(i*L/k, DC-.8, 0), P(i*L/k, DC-.8, zp), .24)
        for fq in (.3, .7):                                                  # two glazed entrance lobbies along the whole front
            s = fl*fq-run
            if 4 < s < L-4:
                for o in (0., 3.2): dg.quad(P(s-3.4, o, .1), P(s+3.4, o, .1), P(s+3.4, o, 3.3), P(s-3.4, o, 3.3))
                for ss in (s-3.4, s+3.4): dg.quad(P(ss, 0, .1), P(ss, 3.2, .1), P(ss, 3.2, 3.3), P(ss, 0, 3.3)); df.beam(P(ss, 3.2, 0), P(ss, 3.2, 3.4), .12)
                df.beam(P(s-3.5, 1.6, 3.4), P(s+3.5, 1.6, 3.4), 3.4, .14, Z); df.beam(P(s, 3.2, 0), P(s, 3.2, 3.4), .1)
        if not north:
            sa, sb = max(0., fl*.32-run), min(L, fl*.68-run)
            if sb-sa > 1: bl.quad(P(sa, .06, 4.0), P(sb, .06, 4.0), P(sb, .06, 4.55), P(sa, .06, 4.55))
        if run <= fl/2 <= run+L: mid = P(fl/2-run, DC*.45, min(Z0, Z1)-.5), math.atan2(d.y, d.x)
        _scaf(sc, a, c, h+.6, 1.4, 3.0)
        run += L
    for a, c in _edges(p):
        n, d, L = _nrm(a, c)
        if abs(n.x) > .8 and L > 12: _scaf(sc, a, c, h+.6, 1.4, 3.0)
    _reg(_done(ea), T['found'], None, T['open']); _reg(_done(gs), T['found']+.05, None)
    _reg(_done(fr), T['f0'], T['f1']); _reg(_done(s1), (T['f0']+T['f1'])/2, None)
    _reg(_done(fa, rt, pivot=(x0-1.5, 0, 0)), T['r0'], T['r1'], INF, 'x')
    _reg(_done(B['w'], B['m'], ck), T['c0'], T['c1']); _reg(_done(B['g'], pb, cn, cc, dg, df), T['glass'], None); _reg(_done(sk0), T['glass'], None, T['open']); _reg(_done(sk), T['open'], None)
    if north: _reg(_done(N['w'], N['m']), T['c0'], T['c1'], Y_EXT_BOX); _reg(_done(N['g']), T['glass'], None, Y_EXT_BOX)   # the extension's own back wall takes over
    _reg(_done(la, cs, bl), T['open'], None); _reg(_done(sc), T['f0'], None, T['glass'])
    fy = max(q[1] for a, c in front for q in (a, c)); main = [q for a, c in front if max(a[1], c[1]) > fy-6 for q in (a, c)]; fx0 = min(q[0] for q in main); fx1 = max(q[0] for q in main)
    _crowd(tag+' crew', 10, [(x0+3, y0+8, x1-3, y1-6, .12), (fx0, fy+1, fx1, fy+9, 0)], T['found'], T['open'], 'crew')
    _crowd(tag+' public', 12, [(fx0+4, fy-2.5, fx1-4, fy+6.5, 0)], T['open'], INF, 'public')
    _lamp(tag+' site lamp', 'SPOT', ((x0+x1)/2, (y0+y1)/2+8, 22), 9000, T['found'], T['open'], 'steady', (.95, .93, 1))
    if mid: _lamp(tag+' canopy light', 'AREA', mid[0], 1100, T['open'], INF, 'steady', (1, .84, .62), min(60., fl*.85), 3., mid[1])
    CR_SCHED.append((T['f0'], T['glass'], crane_at))

CR_SCHED = []
def _halls():
    arr = _way('w175699274'); dep, fill = _dep_poly(); h = H_HALL
    _hall('Arrivals hall 2008', arr, T_ARR, (184., 58., 221., 88.), (204., 120.), 'arr')
    _hall('Departures hall 2009', dep, T_DEP, (30., 53., 117., 82.), (76., 108.), 'dep')
    # once the extension's box stands, the strip between the old facade line and the extension's back wall is part of the building
    fw = Batch('Departures hall 2009 infill behind extension', 'tm_panel'); ft = Batch('Departures hall 2009 infill roof', 'roof')
    for q in fill: _prism(fw, q, 0, h+.42, top=False); ft.ngon([(x, y, h+.44) for x, y in q])
    _reg(_done(fw, ft), Y_EXT_BOX, None)
    # the links between the halls: a two-storey landside building and a low glazed, ribbed corridor on the apron side (N B2; heights ESTIMATE)
    a_, b_ = Y_LINK
    _simple('Landside link 2009', _way('w325884941'), 9.5, a_, b_-a_, INF, 'tm_panel', 'roof', 'flat', 0, 2, .5, 'tm_warm', (2.4, .3), .5)
    _simple('Airside link corridor 2009', _way('w1192305005'), 4.8, a_, b_-a_, INF, 'tm_panel', 'tm_ribw', 'flat', 0, 1, .35, 'tm_warm', (2.0, .22), .3)
    # floodlights on the building fronts (N E1: 2 on the west part of the departures front, 5 along the link and the arrivals front).
    # ESTIMATE: that they were there from the opening. The two on the 2009 departures front leave with that front (Y_EXT_A).
    for name, pts, on, off, lamp in () if not BUILDING_FLOODS else (('Departures front floodlights', [(105., YF, h+.5, V((0, -1))), (128., YF, h+.5, V((0, -1)))], T_DEP['open'], Y_EXT_A, (116.5, YF-.6)),
                                     ('Arrivals front floodlights', [(x, 45.6+(x-165.3)*(40.4-45.6)/(234.7-165.3), h+.5, V((-.075, -1))) for x in (176., 193., 210., 227.)], T_ARR['open'], INF, (201., 42.2)),
                                     ('Link corridor floodlight', [(153., 46.35, 5.1, V((-.07, -1)))], Y_LINK[1], INF, None)):
        arm = Batch(name+' brackets', 'chrome'); hd = Batch(name, 'tm_flood')
        for x, y, z, n in pts: _flood(arm, hd, x, y, z, n.normalized())
        _reg(_done(arm, hd), on, None, off)
        if lamp and FLOOD_LAMPS: _lamp(name+' beam', 'SPOT', (lamp[0], lamp[1], h+1.), 9000, on, off, 'steady', (1, .95, .88), spot=125, tilt=math.radians(-38))
    return arr, dep

# ================================================================ service buildings on mapped footprints (dates ESTIMATES unless noted)
OTHERS = [  # way, name, height, start, grow, wall, roof material, roof, rise, floors, lit fraction, lit material, (module, pier)
    ('w277372322', 'Power and heating plant', 7.5, Y_PLANT[0], Y_PLANT[1]-Y_PLANT[0], 'tm_anth', 'roof', 'flat', 0, 1, .12, 'tm_warm', (4.5, 3.4)),   # anthracite ribbed cladding (N D5)
    ('w975804443', 'Service shed a', 3.8, 1971.0, .5, 'tm_white', 'tm_tin', 'gable', 1.5, 1, .4, 'tm_warm', (2.6, 1.3)),
    ('w975804444', 'Service shed b', 3.8, 1971.2, .5, 'tm_white', 'tm_tin', 'gable', 1.5, 1, .3, 'tm_warm', (2.6, 1.3)),
    ('w975804446', 'Service shed c', 3.2, 1971.4, .5, 'tm_white', 'tm_tin', 'gable', 1.5, 1, .3, 'tm_warm', (2.6, 1.3)),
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
    ('w1513977235', 'Annex north of arrivals', 5.0, Y_ANNEX[0], Y_ANNEX[1]-Y_ANNEX[0], 'tm_ribw', 'tm_ribw', 'gable', .9, 1, .15, 'tm_fluo', (4., 2.9)),   # a white ribbed shed (N B2)
    ('w1420692229', 'Fire station', 8.0, Y_FIRE_ST[0], Y_FIRE_ST[1]-Y_FIRE_ST[0], 'tm_panel', 'roof', 'flat', 0, 1, .55, 'tm_warm', (5.5, 1.2)),
]
def _others():
    for wid, name, h, on, grow, wall, roofm, roof, rise, floors, lit, litm, win in OTHERS:
        _simple(name, _way(wid), h, on, grow, INF, wall, roofm, roof, rise, floors, lit, litm, win)
    # power plant: a cluster of four slim silver flues ending about 4 m above the roof, no tall chimney (N D5); solar panels from 2024 (N A11)
    pp = _way('w277372322'); u, v, u0, u1, v0, v1 = _obb(pp); vm = (v0+v1)/2
    st = Batch('Power plant flues', 'chrome', True); so = Batch('Power plant solar panels', 'tm_solar')
    if u.y > 0: u, u0, u1 = -u, -u1, -u0                                                              # u now points north, toward the apron
    for du, dv in ((4., -1.2), (4., 1.2), (6.2, -1.2), (6.2, 1.2)): c = u*(u1-du)+v*(vm+dv); st.tube((c.x, c.y, 7.5), (c.x, c.y, 11.6), .28, n=8)
    for i in range(14):
        a = u*(u0+3.+i*3.3); p0, p1 = a+v*(v0+1.5), a+v*(v1-1.5); so.quad((p0.x, p0.y, 7.95), (p1.x, p1.y, 7.95), (p1.x+u.x*1.1, p1.y+u.y*1.1, 8.4), (p0.x+u.x*1.1, p0.y+u.y*1.1, 8.4))
    _reg(_done(st), Y_PLANT[1], Y_PLANT[1]+.2); _reg(_done(so), Y_SOLAR, None)
    # tanks: drawn round where the map draws them round
    tk = Batch('Water tanks', 'tm_panel', True); t1 = _way('w1192332054'); t2 = _way('w1192332055'); bx = _bbox(t1)
    tk.tube((bx[0]+4.4, (bx[1]+bx[3])/2, 0), (bx[0]+4.4, (bx[1]+bx[3])/2, 6.), 4.3, n=22); tk.box((bx[2]-7.4, bx[1]+1.3, 0), (bx[2], bx[1]+6.2, 3.2))
    b2 = _bbox(t2); tk.tube(((b2[0]+b2[2])/2, (b2[1]+b2[3])/2, 0), ((b2[0]+b2[2])/2, (b2[1]+b2[3])/2, 4.5), 2.6, n=18)
    _reg(_done(tk), 2008.0, 2008.4)
    ft = Batch('Fuel tank', 'white', True); fb = _bbox(_way('w1420810208')); ft.tube(((fb[0]+fb[2])/2, (fb[1]+fb[3])/2, 0), ((fb[0]+fb[2])/2, (fb[1]+fb[3])/2, 7.), (fb[2]-fb[0])/2, n=24)
    _reg(_done(ft), 1996.0, 1996.5)

# ================================================================ 2023-2025: the city's car park and bus terminal west of the airport (N D3 read, D4 mapped; low to medium)
def _carpark():
    a_, b_ = Y_PARK; g = _rnd.Random(2025)
    # three recently mapped ways are read as the terminal building and its two roofs (inference, N D4). Drawn 0.25 m outside the mapped lines so
    # that a copy of the same footprints in another module can never lie in the same plane.
    _simple('Bus terminal building', _off(_way('w1336779798'), .25), 12., a_+.5, .6, INF, 'tm_panel', 'roof', 'flat', 0, 2, .5, 'tm_warm', (2.4, .4), lit_on=b_)
    rf = Batch('Bus terminal canopies', 'tm_ribp'); po = Batch('Bus terminal canopy posts', 'chrome'); li = Batch('Bus terminal canopy lights', 'tm_warm')
    for wid, z in (('w1495460400', 6.5), ('w1495460401', 12.)):
        q = _off(_way(wid), .25); _prism(rf, q, z-.35, z, bottom=True); x0, y0, x1, y1 = _bbox(q); qi = _off(q, -1.2)
        for x in np.arange(x0+1.5, x1, 9.):
            for y in (y0+1.5, y1-1.5):
                if _inside(qi, x, y): po.beam((x, y, 0), (x, y, z-.35), .3)
        for x in np.arange(x0+5., x1-3., 9.):
            if _inside(qi, x, (y0+y1)/2): li.quad((x-2., (y0+y1)/2-.3, z-.38), (x-2., (y0+y1)/2+.3, z-.38), (x+2., (y0+y1)/2+.3, z-.38), (x+2., (y0+y1)/2-.3, z-.38))
    # a surface car park for about 870 cars with young trees (READ); the layout is an ESTIMATE between the mapped service roads
    X0, X1, YA, YB = 622., 864., 4., 144.; er = Batch('Car park earthworks', 'tm_earth'); er.quad((X0, YA, .008), (X1, YA, .008), (X1, YB, .008), (X0, YB, .008))
    ap = Batch('Car park asphalt', 'tm_asph'); ap.quad((X0, YA, .016), (X1, YA, .016), (X1, YB, .016), (X0, YB, .016))
    cars = Batch('Car park cars', 'tm_car'); tr = Batch('Car park trees', 'tm_tree', True); lp = Batch('Car park lamp posts', 'chrome'); lh = Batch('Car park lamps', 'tm_plamp')
    for y in np.arange(YA+8., YB-4., 17.):
        for x in np.arange(X0+4., X1-4., 2.7):
            if 700 < x < 796 and 52 < y < 140: continue                                                 # the terminal, its roofs and plaza
            if g.random() < .45:
                for s in (-1, 1):
                    if g.random() < .7: cars.box((x-.85, y+min(s*.4, s*4.6), .05), (x+.85, y+max(s*.4, s*4.6), g.uniform(1.35, 1.6)))
        for x in np.arange(X0+10., X1-6., 21.):
            if 700 < x < 796 and 52 < y < 140: continue
            _tree(tr, x, y+8.5, g.uniform(4., 5.5), 1.6, g)
            if int((x-X0)/21.) % 2 == 0: lp.beam((x+8., y+8.5, 0), (x+8., y+8.5, 9.), .16); lh.box((x+7.3, y+8.2, 8.9), (x+8.7, y+8.8, 9.05))
    _reg(_done(er), a_, None, a_+.9); _reg(_done(ap), a_+.9, None); _reg(_done(rf, po), a_+.8, None); _reg(_done(tr, lp), b_-.15, None); _reg(_done(cars, li, lh), b_, None)

def build(ctx):
    _mats(); _era1(); _provisional(); ob = _old_terminal(); _halls(); _others(); _carpark()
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
        else: e.location = (sched[0][2][0], sched[0][2][1], 0); jib.rotation_euler = (0, 0, 0)                 # parked and hidden: the state never depends on the frames before
