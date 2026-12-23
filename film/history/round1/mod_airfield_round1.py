"""The airfield: everything on the ground outside the buildings, 1917 to the forecast years after 2026.

Terrain and fields; the river Someșul Mic (natural bed, the straight west reach of 2012-14 with its oxbow, the new
east channel dug from 2019, the forecast moment water takes it, the old loop filled); the runways by era (grass
field, the 1964-65 concrete 08/26 lengthened in 2005-06, runway 07/25 of 2011-13, the forecast 1,360 m extension
over the old riverbed); taxiways and aprons from the map with their stand lines; aircraft, apron buses and
service vehicles; the 1944 craters; roads, railway and a scatter of neighbouring buildings; floodlight masts and
airfield lights.

Dates: research/facts.md (which gives the URLs). Map: site/airport_osm.json and site/airfield_site.json,
(c) OpenStreetMap contributors, ODbL 1.0; relief from the Cluj-Metropolitan pack. The second file is written by
af_work/make_site.py. Everything else is listed in modules/NOTES_airfield.md with what would settle it.
MAPPED: runway 07/25, taxiways, aprons, stands, the present river, the straight west reach, the oxbow, the corridor
"Albie nouă Someșul Mic" (OSM way 1192504281), roads, railway, footprints.
ESTIMATED: the bed of the west reach before 2012, the old Becaș, the exact line of the old runway, the grass field,
the first apron, most construction orders and months, building ages, every machine, vehicle and aircraft movement.
FORECAST: everything after 2026.95 (water in the new channel, the filled loop, the runway extension).
Owner's rule: stands 23, 6, 5 and 4 in front of the arcade stay empty. Aircraft use Apron 2 or the west apron and
passengers go by apron bus. No building is made inside x -60..330, y -5..180 (mod_terminals, mod_extension), and
the buildings mod_terminals takes from the map are skipped here.
"""
from lib import *

# ================================================================ dated constants (decimal years)
# Source of every date is research/facts.md (its chapter in brackets) unless a URL is given. ESTIMATE = this module's guess.
Y_LAND = 1917.96          # 15 Dec 1917: airfield at Szamosfalva / Someșeni (facts c02, medium)
Y_FIRST_SVC = 1928.59     # 2 Aug 1928: first passenger landing, a twin-engine Farman Goliath (facts c02, low on the day)
Y_CIVIL = 1932.25         # 1 Apr 1932: civil airport founded (facts c03, high)
Y_GOLIATH_END = 1933.4    # 1 May 1933: Junkers F 13 take over the Bucharest route (facts c03)
Y_TWINS = 1935.87         # 15 Nov 1935: twin-engine all-metal airliners (DC-2, Electra) on new routes (facts c03)
Y_BOMB = 1944.71          # Sept 1944: destroyed by bombing (facts c04, high; day and attacker unresolved)
Y_REPAIR = (1945.6, 1948.3)   # ESTIMATE: craters filled before flights resume in 1948 (facts c05)
Y_RESUME = 1948.3         # flights resumed in 1948 (facts c05, medium)
Y_OLD_EARTH = 1963.0      # ESTIMATE: earthworks inside the modernisation that began in 1960 (facts c05)
Y_OLD_RWY = (1964.0, 1965.9)  # 1964-65: first hard runway 08/26, 1,850 m, 30 m of concrete and two 7.5 m asphalt strips; apron 101 x 80 m (facts c05)
Y_OLD_LIGHTS = 1970.0     # "fully equipped" by 1970 (facts c05); no electricity on the field in 1933 (facts c03)
Y_APRON_2005 = (2005.0, 2005.8)   # 2005: apron enlarged from 8,000 to 20,000 square metres (facts c06, medium)
Y_OLD_EXT = (2005.2, 2006.6)  # 2005-06: old runway lengthened to 2,100 m, centre-line lights (facts c06, high)
Y_APRON1 = (2007.6, 2008.38)  # ESTIMATE: Apron 1 east part with the terminals begun 26 Jun 2007, arrivals open 22 May 2008 (facts c06)
Y_BUSES = 2008.39         # apron buses "from 2008 at the latest" (facts c06)
Y_MASTS = 2008.4          # brief: floodlight masts from 2008
Y_RWY = (2011.69, 2013.82)    # runway 07/25: works from 8 Sep 2011, inaugurated 26 Oct 2013 (facts c07, high)
Y_RIV_W = (2012.4, 2014.6)    # river works contracted 2012; Becaș and Murători moved and the Someș put in a straight bed beside the
                              # new runway in 2012-13, the 1.4 km "by 2014", 53 % of the EU-funded works on 20 Oct 2014 (facts c07,
                              # c08, medium). The months, and the day water took the straight bed, are ESTIMATES
Y_APRON2_W = (2013.79, 2014.25)   # "Apron 4" built Oct 2013 to Mar 2014, taxiway G in use 2014 (facts c07). ESTIMATE: that this is
                                  # today's Apron 2 west column (stands 10-18), which is on the Sept 2017 satellite image
Y_TWY_H = (2022.7, 2023.82)   # parallel taxiway H in use 27 Oct 2023 (facts c09, high); start of works is an ESTIMATE
Y_APRON2_E = (2023.5, 2024.16)    # stands 19-22 and taxiway B opened 29 Feb 2024 (facts c09, high)
Y_ARCADE = (2023.46, 2024.43)     # terminal extension works, as in mod_extension
Y_BYPASS = 2010.5         # ESTIMATE (illustrative): Apahida-Vâlcele ring road
Y_NE_ROAD = 2022.0        # ESTIMATE (illustrative): "Centura Cluj Nord Est" road north of the river
# The new channel east of the bend. Satellite: nothing in Sept 2017; 28 Aug 2025 about 1.05 km wide and lined, then 0.65 km of
# narrower cut as far as the ring road, about 100 m of ground left at the bend (facts c01, c10). No work in 2025; back on site in
# 2026, "about 80 %" on 24 Nov 2026 (facts c10). When each part was dug is unknown: the spread below is an ESTIMATE.
RIV_E_DIG = [(2019.9, 0.), (2023.45, .274), (2024.9, .554), (2026.2, .554), (2027.3, 1.)]   # share of the 3.3 km trench open
RIV_E_LINE = [(2021.0, 0.), (2024.9, .357), (2026.2, .357), (2027.5, 1.)]                   # share with lined banks and dikes
Y_BRIDGE = (2026.3, 2027.2)   # ESTIMATE: road bridge over the new bed at the ring road ("a road bridge is the county's job", facts c08)
Y_PLUG = (2027.3, 2027.6)     # FORECAST: the last plug of earth at the bend is dug out
Y_SWITCH = (2027.6, 2027.9)   # FORECAST: water takes the new channel; works "to finish at the end of 2027" (facts c10)
Y_DRAIN = (2027.85, 2028.2)   # FORECAST: old loop drains
Y_FILL = (2028.1, 2028.8)     # FORECAST: old loop filled across the runway line
Y_EXT = (2027.75, 2030.5)     # FORECAST: tender early 2027, about three years of works, may start at the Apahida end, "ready in 2030" (facts c11)
EXT_LEN = 3400.           # FORECAST: planned length in metres (facts c11; 3,420 m and 3,500 m are also quoted)
def W_DIG(y): return lin(y, Y_RIV_W[0], Y_RIV_W[0]+1.1)         # west reach: trench, lining, water (shares of its length)
def W_LINE(y): return lin(y, Y_RIV_W[0]+.6, Y_RIV_W[1]-.3)
def W_WATER(y): return lin(y, Y_RIV_W[1]-.3, Y_RIV_W[1])
RWY_LEN = 2040.           # declared length (AIP supplement 03/13, facts c07); the mapped way measures 2,027 m
THR_07 = 240.             # threshold 07 displaced 240 m (facts c01, high)
SHOW_LONG_HAUL = True      # FORECAST prop for the last second of the film (facts c11: "one wide-body aircraft, unmarked"); False removes it

# ================================================================ key places in the model frame (x west, y south)
RW_W, RW_E = (1453., -329.), (-539., -705.)        # runway 07/25 ends, OSM way 243437827 (west end first)
STOP_E = 140.                                      # mapped stopway beyond the east end (OSM way 1236142185)
# Old runway 08/26 lies under taxiways D and E (AIP 2013: "old runway becomes taxiway D"). Leg from its 2006 east end, running
# west. East end and length from the Landsat readings in facts c05/c06 (plus or minus 60 m): 1965 runway = 85..1935 m of it.
OLD_E, OLD_DIR, OLD_FULL, OLD_65 = (-690., -306.), (.99825, .05911), 2100., (85., 1935.)
OLD_KEEP = (1248., 1840.)                          # ESTIMATE: this stretch (model x 556..1147) was broken out when taxiway H was built
CH_W1 = [(1105., -724.), (801., -704.), (-410., -925.)]                         # west reach as mapped (river way nodes)
CH_E = [(-410., -925.), (-2537., -1320.), (-2676., -1370.), (-3530., -1840.)]   # centre line of the mapped corridor (OSM way 1192504281)
PLUG = 125.                                        # ground left at the bend in Aug 2025 (facts c10: "about 100 m")
BRIDGE = (-2215., -1260.)                          # where the ring road meets the corridor (facts: narrow cut ends at about (-2200, -1257))
# ESTIMATE: the bed of the west reach before 2012. It keeps the present bed to about x 840, runs through the mapped oxbow
# (OSM way 1337250262), then swings south into the bulge of the airport boundary (the 1985 Landsat reading has a bend at
# about (-176, -819)). The same reading puts a deeper loop to the north at x 60..470; that is not followed here.
OLD_WEST = [(1105, -724), (1057, -713), (937, -707), (841, -699), (765, -733), (665, -800), (560, -870), (480, -912), (420, -925), (393, -920),
            (352, -905), (313, -908), (283, -912), (246, -922), (213, -924), (185, -933), (133, -953), (102, -967), (68, -966),
            (12, -952), (-28, -938), (-48, -915), (-85, -878), (-135, -832), (-180, -806), (-235, -792), (-290, -805),
            (-335, -840), (-375, -882), (-410, -925)]
# ESTIMATE: the Becaș stream before 2012. "The new runway lies over the former Becaș valley" (facts c07); the line itself is a guess.
OLD_BECAS = [(1525, -567), (1330, -455), (1060, -440), (700, -500), (330, -585), (40, -660), (-120, -745), (-180, -806)]
# the grass flying field, 1917-1964 (ESTIMATE: the ground the later runway and aprons stand on)
FIELD = [(1230, -60), (880, -28), (610, -12), (440, 30), (-60, 6), (-480, 40), (-860, 10), (-880, -170), (-770, -300), (-760, -400),
         (-700, -455), (1250, -345), (1330, -200)]
# aprons. 1965: 101 x 80 m in front of the old terminal (facts c05; exact place is an ESTIMATE). Apron 1 (OSM way 175699280)
# is split by era, Apron 2 (way 596999728) into its two columns.
APRON_65 = [(335, -47), (234, -47), (234, 34), (335, 34)]
APRON_05 = [(419, -70), (297, -78), (258, -80), (255, 34), (267, 34), (307, 33), (316, 34), (411, 42), (415, -7), (416, -11)]
APRON_1E = [(297, -78), (302, -138), (249, -134), (117, -126), (100, -135), (89, -151), (49, -152), (33, -67), (25, -32), (17, 9), (145, 9),
            (140, 47), (153, 46), (165, 46), (235, 40), (235, 34), (248, 34), (255, 34), (258, -80)]
APRON_2W = [(-227, -407), (-320, -424), (-342, -306), (-348, -261), (-328, -256), (-331, -215), (-359, -67), (-294, -62), (-290, -87),
            (-180, -67), (-150, -231), (-206, -240), (-258, -248), (-245, -311)]
APRON_2E = [(-342, -306), (-479, -314), (-482, -272), (-472, -265), (-470, -254), (-509, -48), (-402, -28), (-401, -33), (-358, -256),
            (-355, -260), (-348, -261)]
PAD_E = [(-693, -325), (-697, -253), (-659, -249), (-611, -268), (-561, -266), (-561, -274), (-482, -272), (-479, -314)]
# stands: taxilane end -> stop end (nose). 'a' and 'b' are ESTIMATED places on the 1965 apron; the rest are mapped.
# 23, 6, 5 and 4 are deliberately absent: the owner's rule is that they stay empty.
STAND = {'a': ((262, -40), (262, 6)), 'b': ((310, -40), (310, 6)),
         '1': ((407, -62), (403, -14)), '2': ((366, -65), (364, -16)), '3': ((315, -68), (313, -19)), '8': ((355, -16), (354, 19)),
         '10': ((-210, -379), (-283, -392)), '11': ((-218, -334), (-291, -348)), '13': ((-239, -221), (-312, -235)),
         '14': ((-239, -221), (-164, -207)), '15': ((-248, -172), (-319, -186)), '16': ((-248, -172), (-176, -158)),
         '17': ((-257, -123), (-330, -137)), '18': ((-257, -123), (-186, -109)), '19': ((-454, -235), (-383, -222)),
         '20': ((-463, -186), (-393, -174)), '21': ((-472, -137), (-403, -123)), '22': ((-480, -88), (-411, -75))}
EMPTY_STANDS = ('23', '6', '5', '4')
# early aircraft stand on the grass north of the pre-war buildings (x, y, heading); positions are ESTIMATES
SPOTS_BIP = [(300, -140, 1.7), (262, -168, 2.0), (236, -150, 1.5)]
SPOTS_TWIN = [(345, -92, 2.2), (410, -118, 2.9), (455, -70, 2.5)]
SPOTS_GOL = [(380, -172, 2.4), (330, -196, 2.1)]
# apron bus route (mapped service road, OSM ways 1420810207, 1192305007): arcade doors -> Apron 2
BUS_DOORS = [(32., -7.6), (76., -7.6), (119., -7.6)]
BUS_ROAD = [(10., -11.), (-36., -13.), (-68., 2.), (-138., -3.), (-252., -8.), (-290., -19.), (-300., -43.), (-299., -76.)]
BUS_WEST = [(150., -12.), (240., -24.), (290., -48.)]      # to the west apron before Apron 2 existed
BUS_SPINE = [(-257., -123.), (-248., -172.), (-239., -221.), (-231., -263.)]   # taxilane C down the middle of Apron 2
BUS_EAST = [(-275., -12.), (-401., -33.)]                  # mapped road to the east column (OSM way 1336779805)
MASTS = [((100, -160), (110, -70), Y_MASTS), ((262, -146), (250, -60), Y_MASTS), ((10, -62), (70, -70), Y_MASTS), ((428, -40), (370, -30), Y_MASTS),
         ((-140, -150), (-215, -160), Y_APRON2_W[1]), ((-380, -150), (-290, -170), Y_APRON2_W[1]), ((-330, -432), (-255, -370), Y_APRON2_W[1]),
         ((-380, -100), (-440, -150), Y_APRON2_E[1]), ((-522, -150), (-440, -160), Y_APRON2_E[1])]
NO_BUILD = (-60., 330., -5., 180.)                  # box owned by the terminal modules
# buildings mod_terminals models from the same map (its NOTES_terminals.md); they are skipped in the scatter here
THEIRS = set('w1192304992 w1192304993 w1192305005 w1192332054 w1192332055 w1420692229 w1420810208 w1513977235 w175699273 w175699274 w175699275 '
             'w277371955 w277372114 w277372247 w277372322 w325884941 w975804443 w975804444 w975804445 w975804446 w975804447 w975804448 w975804449 '
             'w975804450 w975804451 w975804452'.split())

SITE = json.load(open(os.path.join(HERE, 'site', 'airfield_site.json'), encoding='utf-8'))
Z_LAND, Z_GRASS, Z_BANK, Z_BED, Z_WATER, Z_EARTH, Z_BASE, Z_RWY, Z_TAXI, Z_ROAD, Z_MARK = -.12, -.07, -.058, -.05, -.04, -.055, -.045, -.03, -.02, -.028, .004

# ================================================================ helpers
MAT = {}                                             # this module's own materials (lib.M is left alone)
GROW, SHOWS, LIGHTS = [], [], []                     # the clock's registries, filled by build()
ST = {}                                              # named objects and groups used by apply()

class B(Batch):
    """lib.Batch that also accepts this module's materials."""
    def done(s, bevel=0, pivot=None):
        if not s.v: return None
        if pivot: s.v = [(a-pivot[0], b-pivot[1], c-pivot[2]) for a, b, c in s.v]
        me = bpy.data.meshes.new(s.n); me.from_pydata(s.v, [], s.f); me.materials.append(MAT.get(s.m) or M[s.m])
        o = bpy.data.objects.new(s.n, me); S.collection.objects.link(o)
        if s.sm:
            me.polygons.foreach_set('use_smooth', [True]*len(me.polygons)); me.set_sharp_from_angle(angle=math.radians(40))
        if pivot: o.location = pivot
        return o

class Leg:
    """A straight stretch with its own frame: x along from a to b, y to the left. Objects built in that frame and
    placed with put() can be grown from a by scaling x."""
    def __init__(s, a, b):
        s.a = (float(a[0]), float(a[1])); dx, dy = b[0]-a[0], b[1]-a[1]; s.L = math.hypot(dx, dy); s.ang = math.atan2(dy, dx); s.u = (dx/s.L, dy/s.L)
    def w(s, x, y=0.): return (s.a[0]+s.u[0]*x-s.u[1]*y, s.a[1]+s.u[1]*x+s.u[0]*y)
    def put(s, o):
        if o: o.location = (s.a[0], s.a[1], 0); o.rotation_euler = (0, 0, s.ang)
        return o

def rect(b, x0, x1, y0, y1, z): b.quad((x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z))
def lin(x, a, b): return min(1., max(0., (x-a)/(b-a))) if b != a else float(x >= a)
def pw(x, pts):
    """Piecewise-linear progress through [(year, value), ...]."""
    if x <= pts[0][0]: return pts[0][1]
    for (a, va), (b_, vb) in zip(pts, pts[1:]):
        if x <= b_: return va+(vb-va)*(x-a)/(b_-a)
    return pts[-1][1]
def hsh(*k):
    """Deterministic 0..1 from any key (Python's own hash is salted per process)."""
    h = 2166136261
    for c in repr(k).encode(): h = ((h ^ c)*16777619) & 0xffffffff
    h ^= h >> 15; h = (h*2246822519) & 0xffffffff; h ^= h >> 13
    return (h & 0xffffff)/float(0x1000000)
def smooth_line(pts, step=25.):
    """Catmull-Rom resample of a polyline at about step metres."""
    P = [V((p[0], p[1])) for p in pts]; out = []
    for i in range(len(P)-1):
        p0, p1, p2, p3 = P[max(i-1, 0)], P[i], P[i+1], P[min(i+2, len(P)-1)]; n = max(1, int((p2-p1).length/step))
        for k in range(n):
            t = k/n; out.append(.5*((2*p1)+(-p0+p2)*t+(2*p0-5*p1+4*p2-p3)*t*t+(-p0+3*p1-3*p2+p3)*t**3))
    out.append(P[-1]); return [(q.x, q.y) for q in out]
def offsets(pts, w):
    n = len(pts); L, R = [], []
    for i, (x, y) in enumerate(pts):
        a, b_ = pts[max(i-1, 0)], pts[min(i+1, n-1)]; dx, dy = b_[0]-a[0], b_[1]-a[1]; d = math.hypot(dx, dy) or 1.; nx, ny = -dy/d, dx/d
        L.append((x+nx*w/2, y+ny*w/2)); R.append((x-nx*w/2, y-ny*w/2))
    return L, R
def ribbon(b, pts, w, z, zf=None):
    """A strip of width w along a polyline; zf(x, y) drapes it on the relief."""
    L, R = offsets(pts, w); zz = [z+(zf(*p) if zf else 0.) for p in pts]
    for i in range(len(pts)-1):
        b.quad((R[i][0], R[i][1], zz[i]), (R[i+1][0], R[i+1][1], zz[i+1]), (L[i+1][0], L[i+1][1], zz[i+1]), (L[i][0], L[i][1], zz[i]))
def poly(b, pts, z): b.ngon([(x, y, z) for x, y in pts])
def seg_len(pts): return sum(math.dist(a, b_) for a, b_ in zip(pts, pts[1:]))
def cut(pts, n):
    """Split a polyline into n runs of about equal length (neighbours share a point)."""
    tot = seg_len(pts); out = [[pts[0]]]; acc = 0.
    for a, b_ in zip(pts, pts[1:]):
        acc += math.dist(a, b_); out[-1].append(b_)
        if acc >= tot*len(out)/n and len(out) < n: out.append([b_])
    return [r for r in out if len(r) > 1]
def grow(o, t0, t1, ax=0, off=None, fn=None):
    if o: GROW.append((o, t0, t1, ax, off, fn))
    return o
def shown(objs, t0, t1=None, fn=None):
    objs = [o for o in (objs if isinstance(objs, (list, tuple)) else [objs]) if o]
    if objs: SHOWS.append((objs, t0, t1, fn))
    return objs
def instances(objs, name, n):
    """n movable copies of a model built at the origin (meshes shared): a list of empties."""
    out = []
    for i in range(n):
        e = group('%s %d' % (name, i))
        for o in objs:
            if not o: continue
            c = o if i == 0 else bpy.data.objects.new('%s %s %d' % (o.name, name, i), o.data)
            if i: S.collection.objects.link(c)
            c.parent = e
        out.append(e)
    return out
def place(e, x=0., y=0., ang=0., on=True):
    if on: e.location = (x, y, 0); e.rotation_euler = (0, 0, ang)
    for c in e.children: c.hide_render = c.hide_viewport = not on
def heading(a, b_): return math.atan2(-(b_[0]-a[0]), b_[1]-a[1])        # rotation that turns local +y (the nose) along a -> b

# ---------------------------------------------------------------- materials
def _materials():
    P = lambda k, name, col, rough=.85, **kw: MAT.__setitem__(k, pbr(name, col, rough, **kw))
    P('rwy', 'Runway concrete 2013', (.20, .205, .21), .7, noise=.12, nscale=.03)
    P('rwy_old', 'Runway concrete 1960s', (.15, .145, .135), .75, noise=.2, nscale=.04)
    P('asph', 'Asphalt', (.045, .046, .05), .7, noise=.15, nscale=.05)
    P('road', 'Road asphalt', (.07, .07, .072), .75)
    P('road_old', 'Road gravel', (.20, .17, .12), .9, noise=.2, nscale=.05)
    P('rail', 'Railway ballast', (.11, .095, .085), .9)
    P('earth', 'Bare earth', (.22, .15, .09), .95, noise=.3, nscale=.03)
    P('gravel', 'Compacted base', (.31, .28, .24), .95, noise=.2, nscale=.08)
    P('fill', 'Fresh fill', (.25, .175, .10), .95, noise=.35, nscale=.02)
    P('mud', 'River mud', (.05, .042, .032), .45, noise=.3, nscale=.05)
    P('lining', 'Bank lining', (.30, .30, .285), .8, noise=.12, nscale=.2)
    P('dike', 'Grassed dike', (.055, .085, .03), .95, noise=.3, nscale=.05)
    P('bank', 'River bank', (.035, .055, .022), .95, noise=.35, nscale=.04)
    P('tree', 'Riverside trees', (.016, .036, .014), .95, noise=.4, nscale=.08)
    P('strip', 'Worn grass strip', (.115, .125, .055), .95, noise=.3, nscale=.02)
    P('crater', 'Crater earth', (.045, .035, .025), .95, noise=.3, nscale=.15)
    P('rim', 'Crater rim', (.16, .12, .075), .95, noise=.3, nscale=.2)
    P('house', 'Plaster', (.24, .215, .18), .9, noise=.15, nscale=.02)
    P('tile', 'Roof tile', (.13, .05, .032), .85, noise=.25, nscale=.03)
    P('shed', 'Industrial sheet', (.20, .21, .22), .6, metal=.3, noise=.15, nscale=.02)
    P('fabric', 'Doped fabric', (.42, .38, .25), .6)
    P('olive', 'Olive drab', (.09, .10, .045), .7)
    P('alu', 'Bare aluminium', (.52, .53, .55), .32, metal=.85)
    P('machine', 'Machine yellow', (.75, .42, .02), .5)
    P('bus', 'Bus white', (.72, .73, .74), .35, coat=.4)
    P('truck', 'Truck grey', (.30, .31, .33), .5)
    P('wsock', 'Windsock', (.85, .25, .03), .7)
    for k, col, s in (('l_white', (1, .9, .68), 70), ('l_glow', (1, .88, .62), 8), ('l_blue', (.03, .16, 1), 9), ('l_green', (.03, 1, .2), 10),
                      ('l_red', (1, .03, .01), 12), ('l_amber', (1, .5, .12), 9), ('l_head', (1, .93, .8), 60), ('l_win', (1, .8, .5), 6), ('bus_win', (1, .86, .64), 1.6)):
        MAT[k] = emit('Airfield light '+k, col, s)
    # river water: dark, mirror-like, a little lighter than the ground under a dusk sky
    m, n, l = mat('River water'); out = n['Material Output']; g = n.new('ShaderNodeNewGeometry')
    t = n.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = .09; t.inputs['Detail'].default_value = 2; l.new(g.outputs['Position'], t.inputs['Vector'])
    bp = n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = .03; bp.inputs['Distance'].default_value = .4; l.new(t.outputs['Fac'], bp.inputs['Height'])
    gl = n.new('ShaderNodeBsdfGlossy'); gl.inputs['Roughness'].default_value = .07; gl.inputs['Color'].default_value = (.15, .20, .29, 1); l.new(bp.outputs['Normal'], gl.inputs['Normal'])
    df = n.new('ShaderNodeBsdfDiffuse'); df.inputs['Color'].default_value = (.012, .022, .036, 1)
    fr = n.new('ShaderNodeFresnel'); fr.inputs[0].default_value = 1.33
    a = n.new('ShaderNodeMath'); a.operation = 'ADD'; a.inputs[1].default_value = .30; a.use_clamp = True; l.new(fr.outputs[0], a.inputs[0])
    mx = n.new('ShaderNodeMixShader'); l.new(a.outputs[0], mx.inputs[0]); l.new(df.outputs[0], mx.inputs[1]); l.new(gl.outputs[0], mx.inputs[2]); l.new(mx.outputs[0], out.inputs[0])
    MAT['water'] = m
    # farmland in long parcels on the valley floor, woods on the slopes, blue haze with distance
    m, n, l = mat('Fields and slopes'); b = n['Principled BSDF']; b.inputs['Roughness'].default_value = .95; g = n.new('ShaderNodeNewGeometry')
    def bricks(rot, w, h):
        mp = n.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value[2] = rot; mp.inputs['Scale'].default_value = (.02, .02, .02); l.new(g.outputs['Position'], mp.inputs[0])
        br = n.new('ShaderNodeTexBrick'); br.offset = .5; br.inputs['Scale'].default_value = 1; br.inputs['Brick Width'].default_value = w/50; br.inputs['Row Height'].default_value = h/50
        br.inputs['Mortar Size'].default_value = .02; br.inputs['Mortar Smooth'].default_value = .3; br.inputs['Bias'].default_value = 0
        br.inputs['Color1'].default_value = (.030, .062, .022, 1); br.inputs['Color2'].default_value = (.15, .13, .062, 1); br.inputs['Mortar'].default_value = (.026, .046, .02, 1)
        l.new(mp.outputs[0], br.inputs[0]); return br.outputs['Color']
    def mixc(fac, a_, b_):
        k = n.new('ShaderNodeMix'); k.data_type = 'RGBA'
        if isinstance(fac, float): k.inputs[0].default_value = fac
        else: l.new(fac, k.inputs[0])
        for i, q in ((6, a_), (7, b_)):
            if isinstance(q, tuple): k.inputs[i].default_value = q
            else: l.new(q, k.inputs[i])
        return k.outputs[2]
    def noise(scale, lo, hi):
        t = n.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = scale; t.inputs['Detail'].default_value = 4; l.new(g.outputs['Position'], t.inputs['Vector'])
        r = n.new('ShaderNodeMapRange'); r.inputs['From Min'].default_value = lo; r.inputs['From Max'].default_value = hi; l.new(t.outputs['Fac'], r.inputs['Value']); return r.outputs['Result']
    parcels = mixc(noise(.0016, .45, .55), bricks(.33, 240., 34.), bricks(1.82, 170., 28.))
    sp = n.new('ShaderNodeSeparateXYZ'); l.new(g.outputs['Position'], sp.inputs[0])
    up = n.new('ShaderNodeMapRange'); up.inputs['From Min'].default_value = 6; up.inputs['From Max'].default_value = 45; l.new(sp.outputs['Z'], up.inputs['Value'])
    wood = n.new('ShaderNodeMath'); wood.operation = 'MULTIPLY'; l.new(up.outputs['Result'], wood.inputs[0]); l.new(noise(.004, .35, .6), wood.inputs[1])
    land = mixc(wood.outputs[0], parcels, mixc(noise(.02, .3, .7), (.014, .032, .014, 1), (.03, .05, .02, 1)))
    cam = n.new('ShaderNodeCameraData'); far = n.new('ShaderNodeMapRange'); far.inputs['From Min'].default_value = 1500; far.inputs['From Max'].default_value = 9000; far.inputs['To Max'].default_value = .55
    l.new(cam.outputs['View Distance'], far.inputs['Value']); l.new(mixc(far.outputs['Result'], land, (.030, .045, .085, 1)), b.inputs['Base Color'])
    MAT['land'] = m

# ---------------------------------------------------------------- relief
def _relief():
    """Hills from the pack's elevation grid, pressed flat across the valley floor the airfield stands on."""
    R = SITE['relief']; nx, ny, st, x0, y0 = R['nx'], R['ny'], R['step'], R['x0'], R['y0']
    H = np.array(R['h'], 'f').reshape(ny, nx); xs = x0+st*np.arange(nx); ys = y0+st*np.arange(ny); X, Y = np.meshgrid(xs, ys)
    keep = []                                                            # everything this module lays flat on the ground
    for a, b_ in ((RW_W, RW_E), (CH_E[0], CH_E[1]), (CH_E[2], CH_E[3]), ((1700, -280), (RW_W)), (RW_E, (-3600, -1280)), ((-1000, 250), (1200, 130))):
        n = int(math.dist(a, b_)/120)+2; keep += [(a[0]+(b_[0]-a[0])*i/(n-1), a[1]+(b_[1]-a[1])*i/(n-1)) for i in range(n)]
    for k in ('river_upstream', 'river_east_old', 'river_downstream'): keep += [tuple(p) for p in SITE[k][::2]]
    K = np.array(keep); D = np.full(X.shape, 1e9)
    for kx, ky in K: D = np.minimum(D, np.hypot(X-kx, Y-ky))
    d = np.maximum(0, H-8.); Z = d*d/(d+12.); m = np.clip((D-380.)/800., 0, 1); Z *= m*m*(3-2*m)
    edge = np.minimum(np.minimum(X-xs[0], xs[-1]-X), np.minimum(Y-ys[0], ys[-1]-Y)); Z = np.maximum(Z, 60.*np.clip(1-edge/700., 0, 1)*(D > 1500))
    def gz(x, y):
        a = min(max((x-x0)/st, 0), nx-1.001); b_ = min(max((y-y0)/st, 0), ny-1.001); i, j = int(a), int(b_); fa, fb = a-i, b_-j
        return float((Z[j, i]*(1-fa)+Z[j, i+1]*fa)*(1-fb)+(Z[j+1, i]*(1-fa)+Z[j+1, i+1]*fa)*fb)
    t = B('Terrain', 'land', True)
    t.add([(float(X[j, i]), float(Y[j, i]), float(Z[j, i])+Z_LAND) for j in range(ny) for i in range(nx)],
          [(j*nx+i, j*nx+i+1, (j+1)*nx+i+1, (j+1)*nx+i) for j in range(ny-1) for i in range(nx-1)])
    t.done()
    s = B('Far land', 'land'); s.quad((-40000, -40000, -6), (40000, -40000, -6), (40000, 40000, -6), (-40000, 40000, -6)); s.done()
    return gz

# ---------------------------------------------------------------- river
def _trees(b, pts, rng, width, dens=.5, step=28.):
    """Low riverside trees on both banks of a polyline."""
    acc = 0.
    for p, q in zip(pts, pts[1:]):
        d = math.dist(p, q); ux, uy = (q[0]-p[0])/(d or 1), (q[1]-p[1])/(d or 1); s = step-acc
        while s < d:
            for side in (-1, 1):
                if rng.random() < dens:
                    o = side*(width/2+rng.uniform(3, 14)); x, y = p[0]+ux*s-uy*o, p[1]+uy*s+ux*o; r = rng.uniform(3.5, 6.5); h = rng.uniform(7, 13)
                    a0 = rng.uniform(0, 1.2); rings = [[(x+r*k*math.cos(a0+a), y+r*k*math.sin(a0+a), h*z) for a in np.linspace(0, 2*math.pi, 7)[:-1]] for k, z in ((.35, .12), (.95, .36), (1., .6), (.62, .86), (.12, 1.))]
                    b.loft(rings); b.tube((x, y, 0), (x, y, h*.14), .28, n=4, caps=False)       # a rounded crown on a short trunk
            s += step
        acc = d-(s-step)
def _channel(name, pts, t_dig, t_line, t_water, t_green, plug=0., water_w=30.):
    """A regularised channel along straight legs: stripped corridor, trench between raw dikes, lined banks, water.
    t_dig, t_line, t_water are functions year -> 0..1 share of the whole length. Returns [(leg, from, to)], length;
    the first leg starts where the plug of unexcavated ground ends."""
    legs = [Leg(a, b_) for a, b_ in zip(pts, pts[1:])]; tot = sum(g.L for g in legs); acc = 0.; out = []
    hw, sl, cr, ou, hd = water_w/2, 6., 4., 5., 1.8
    for i, g in enumerate(legs):
        x0 = plug if i == 0 else 0.; lo, hi = (acc+x0)/tot, (acc+g.L)/tot; h = Leg(g.w(x0), g.w(g.L)); L = h.L
        st = B('%s corridor %d' % (name, i), 'earth'); rect(st, 0, L, -hw-sl-cr-ou-9, hw+sl+cr+ou+9, Z_EARTH)
        bd = B('%s trench %d' % (name, i), 'mud'); rect(bd, 0, L, -hw, hw, Z_BED)
        dk, dg, ln, wa = (B('%s %s %d' % (name, k, i), m) for k, m in (('raw dikes', 'fill'), ('grassed dikes', 'dike'), ('lining', 'lining'), ('water', 'water')))
        for s_ in (-1, 1):
            a0, a1, a2, a3 = s_*hw, s_*(hw+sl), s_*(hw+sl+cr), s_*(hw+sl+cr+ou)
            for bb in (dk, dg):
                q = [(0, a1, hd), (L, a1, hd), (L, a2, hd), (0, a2, hd)]; bb.quad(*(q if s_ > 0 else q[::-1]))
                q = [(0, a2, hd), (L, a2, hd), (L, a3, Z_GRASS), (0, a3, Z_GRASS)]; bb.quad(*(q if s_ > 0 else q[::-1]))
            q = [(0, a0, Z_BED), (L, a0, Z_BED), (L, a1, hd), (0, a1, hd)]; dk.quad(*(q if s_ > 0 else q[::-1]))
            q = [(0, a0, Z_BED+.03), (L, a0, Z_BED+.03), (L, a1, hd+.03), (0, a1, hd+.03)]; ln.quad(*(q if s_ > 0 else q[::-1]))
            q = [(0, a1-s_*.3, hd+.03), (L, a1-s_*.3, hd+.03), (L, a1+s_*2.2, hd+.03), (0, a1+s_*2.2, hd+.03)]; ln.quad(*(q if s_ > 0 else q[::-1]))
        rg = random.Random(int(L)+i); x = 25.                               # spoil heaps beside the raw trench, carted away as the banks are grassed
        while x < L-10:
            s_ = rg.choice((-1, 1)); yy = s_*(hw+sl+cr+ou+rg.uniform(5, 8)); r = rg.uniform(4, 6.5); hh = rg.uniform(2.2, 3.8)
            ring = [(x+r*math.cos(a), yy+r*.8*math.sin(a), Z_GRASS) for a in np.linspace(0, 2*math.pi, 7)[:-1]]
            dk.add(ring+[(x+rg.uniform(-1, 1), yy, hh)], [(k, (k+1) % 6, 6) for k in range(6)]); x += rg.uniform(30, 60)
        rect(wa, 0, g.L, -hw-.6, hw+.6, .22)                                # the lined channel runs fuller than the natural bed
        sub = lambda fn, lo=lo, hi=hi: (lambda y: lin(fn(y), lo, hi))
        o_st, o_bd, o_dk, o_dg, o_ln = (h.put(bb.done()) for bb in (st, bd, dk, dg, ln)); o_wa = g.put(wa.done())
        grow(o_st, 0, 1, fn=sub(lambda y: min(1., t_dig(y)*1.04)), off=t_green)
        grow(o_bd, 0, 1, fn=sub(t_dig)); grow(o_dk, 0, 1, fn=sub(t_dig), off=t_green); grow(o_dg, 0, 1, fn=lambda y: float(y >= t_green))
        grow(o_ln, 0, 1, fn=sub(t_line)); grow(o_wa, 0, 1, fn=lambda y, a=acc/tot, b_=(acc+g.L)/tot: lin(t_water(y), a, b_))
        out.append((h, lo, hi)); acc += g.L
    return out, tot
def _river(gz):
    rng = random.Random(21); up = [tuple(p) for p in SITE['river_upstream']]; dn = [tuple(p) for p in SITE['river_downstream']]
    east = [tuple(p) for p in SITE['river_east_old']]; west = smooth_line(OLD_WEST, 22.)
    # the parts that never move
    wa, bk, tr = B('River, fixed reaches', 'water'), B('River banks, fixed', 'bank'), B('Riverside trees, fixed', 'tree', True)
    for pts in (up, dn): ribbon(wa, pts, 27, Z_WATER); ribbon(bk, pts, 46, Z_BANK); _trees(tr, pts, rng, 30)
    nb = B('Becaș stream, moved', 'water')
    for s_ in SITE['streams']:
        s_ = [tuple(p) for p in s_]; moved = {round(s_[0][0], -2), round(s_[-1][0], -2)} == {1500., 1000.}      # the reach laid round the runway's west end
        ribbon(nb if moved else wa, s_, 5, Z_WATER-.004, gz)
    shown(nb.done(), Y_RIV_W[0]+.1)
    for b_ in (wa, bk, tr): b_.done()
    # old west bed: river until the straight reach takes the water, then the mapped oxbow is all that is left
    wa, bk, tr = B('Old west bed water', 'water'), B('Old west bed banks', 'bank'), B('Old west bed trees', 'tree', True)
    ribbon(wa, west, 26, Z_WATER); ribbon(bk, west, 44, Z_BANK); _trees(tr, west, rng, 30)
    shown(wa.done(), None, Y_RIV_W[1]); bk.done(); tr.done()
    bc = B('Old Becaș stream', 'water'); ribbon(bc, smooth_line(OLD_BECAS, 30.), 6, Z_WATER-.004); shown(bc.done(), None, Y_RIV_W[0]+.15)
    md = B('Old west bed, dry', 'mud'); ribbon(md, west, 22, Z_BED); shown(md.done(), Y_RIV_W[1]-.3, Y_RIV_W[1]+3.)
    ox = B('Oxbow', 'water')
    for o in OSM:
        if tagv(o, 'water') == 'oxbow': r = [MP(p) for p in o['rings'][0]]; poly(ox, r[:-1] if r[0] == r[-1] else r, Z_WATER+.004)
        elif tagv(o, 'water') == 'wastewater' and o['type'] in ('Polygon', 'LineString'):
            r = [MP(p) for p in o['rings'][0]]; ST.setdefault('basins', B('Treatment basins', 'water')).ngon([(x, y, Z_WATER) for x, y in (r[:-1] if r[0] == r[-1] else r)])
    shown(ox.done(), Y_RIV_W[1]-.1)
    if 'basins' in ST: shown(ST.pop('basins').done(), 1976.)          # ESTIMATE (illustrative): the treatment works north of the river
    # the two regularised reaches
    ST['ch_w'] = _channel('West reach', CH_W1, W_DIG, W_LINE, W_WATER, Y_RIV_W[1]+1.5, plug=60., water_w=34.)
    ST['ch_e'] = _channel('New channel', CH_E, lambda y: pw(y, RIV_E_DIG), lambda y: pw(y, RIV_E_LINE), lambda y: lin(y, *Y_SWITCH), Y_SWITCH[1]+1.6, plug=PLUG, water_w=32.)
    for name, a, b_, pl_, t0, t1 in (('West plug', CH_W1[0], CH_W1[1], 60., Y_RIV_W[1]-.5, Y_RIV_W[1]-.22), ('Upstream plug', CH_E[0], CH_E[1], PLUG, Y_PLUG[0], Y_PLUG[1])):
        g = Leg(a, b_); pl = B(name+' trench', 'mud'); rect(pl, 0, pl_, -16, 16, Z_BED); ln = B(name+' lining', 'lining')
        for s_ in (-1, 1): q = [(0, s_*16, Z_BED+.03), (pl_, s_*16, Z_BED+.03), (pl_, s_*22, 1.83), (0, s_*22, 1.83)]; ln.quad(*(q if s_ > 0 else q[::-1]))
        o = g.put(pl.done()); o.location = (*g.w(pl_), 0); o.rotation_euler = (0, 0, g.ang+math.pi); grow(o, t0, t1)
        o = g.put(ln.done()); o.location = (*g.w(pl_), 0); o.rotation_euler = (0, 0, g.ang+math.pi); grow(o, t0+.05, t1)
    # old east bed round the runway end: water, then mud, then (across the runway line) fill; elsewhere a dead arm
    chunks = cut(east, 26); ST['east_chunks'] = []; rw = Leg(RW_W, RW_E)
    for i, c in enumerate(chunks):
        mid = c[len(c)//2]; dx, dy = mid[0]-RW_E[0], mid[1]-RW_E[1]; s_ = dx*rw.u[0]+dy*rw.u[1]; t_ = -dx*rw.u[1]+dy*rw.u[0]
        fillz = -60 < s_ < EXT_LEN-RWY_LEN+330 and abs(t_) < 235            # inside the future runway strip (facts c11: about E 8300 to 8500)
        wa, bk, tr, da = B('Old bed water %02d' % i, 'water'), B('Old bed banks %02d' % i, 'bank'), B('Old bed trees %02d' % i, 'tree', True), B('Dead arm %02d' % i, 'water')
        ribbon(wa, c, 27, Z_WATER); ribbon(bk, c, 46, Z_BANK); _trees(tr, c, rng, 30); ribbon(da, c, 9, Z_WATER)
        md = B('Old bed mud %02d' % i, 'mud'); ribbon(md, c, 29, Z_BED-.002)
        fl = B('Old bed fill %02d' % i, 'fill'); ribbon(fl, c, 58, Z_BED+.008)
        k = i/(len(chunks)-1); td = Y_DRAIN[0]+(Y_DRAIN[1]-Y_DRAIN[0])*k
        shown(wa.done(), None, td); o = bk.done(); om = md.done()
        if fillz:
            tf = Y_FILL[0]+(Y_FILL[1]-Y_FILL[0])*lin(i, 0, 9); shown([o, om], None, tf); shown(tr.done(), None, tf-.05); shown(fl.done(), tf); ST['east_chunks'].append((c, tf))
        else:
            tr.done(); shown(da.done(), td); shown(om, None, td+4.)
    # closing dam across the old bed at the bend, and the ring-road bridge over the new channel
    g = Leg(east[0], east[2]); dm = B('Closing dam', 'fill')
    for a0, a1, z0, z1 in ((-26, -9, Z_GRASS, 2.), (-9, 9, 2., 2.), (9, 26, 2., Z_GRASS)): dm.quad((75+a0, -28, z0), (75+a1, -28, z1), (75+a1, 28, z1), (75+a0, 28, z0))
    o = g.put(dm.done()); grow(o, Y_SWITCH[0]+.1, Y_SWITCH[1]+.05, ax=2)
    br = B('Ring-road bridge', 'road'); pr = B('Bridge parapets', 'lining'); g = Leg((BRIDGE[0]+9, BRIDGE[1]+115), (BRIDGE[0]-9, BRIDGE[1]-115))
    for x0, x1, z0, z1 in ((0, 75, Z_ROAD, 3.2), (75, 155, 3.2, 3.2), (155, 230, 3.2, Z_ROAD)):
        br.quad((x0, -7, z0), (x1, -7, z1), (x1, 7, z1), (x0, 7, z0)); br.quad((x0, -7, Z_ROAD), (x1, -7, Z_ROAD), (x1, -7, z1), (x0, -7, z0)); br.quad((x1, 7, Z_ROAD), (x0, 7, Z_ROAD), (x0, 7, z0), (x1, 7, z1))
    for s_ in (-7.2, 6.8): pr.box((75, s_, 3.2), (155, s_+.4, 4.2))
    for o in (g.put(br.done()), g.put(pr.done())): grow(o, *Y_BRIDGE, ax=2)

# ---------------------------------------------------------------- runways
def digits(b, text, x, d, z=Z_MARK, h=9., w=3., th=.75, gap=2.2):
    """Seven-segment runway numerals read by a pilot moving in direction d (+1 or -1) along the leg's x."""
    SEG = {'0': 'abcdef', '2': 'abged', '5': 'afgcd', '6': 'afgecd', '7': 'abc', '8': 'abcdefg'}
    tot = len(text)*w+(len(text)-1)*gap
    for i, ch in enumerate(text):
        u0 = -tot/2+i*(w+gap)
        R = {'a': (u0, u0+w, h-th, h), 'd': (u0, u0+w, 0, th), 'g': (u0, u0+w, h/2-th/2, h/2+th/2), 'f': (u0, u0+th, h/2, h), 'e': (u0, u0+th, 0, h/2),
             'b': (u0+w-th, u0+w, h/2, h), 'c': (u0+w-th, u0+w, 0, h/2)}
        for s_ in SEG[ch]:
            ua, ub, va, vb = R[s_]; xa, xb = x+va*d, x+vb*d; ya, yb = -ua*d, -ub*d
            rect(b, min(xa, xb), max(xa, xb), min(ya, yb), max(ya, yb), z)
def end_marks(b, x, d, num, half=22.5):
    """Threshold bars, number, touchdown-zone and aiming-point marks for the end at x, reading in direction d."""
    n = 6 if half > 20 else 4
    for i in range(n):
        for s_ in (-1, 1): y0 = s_*(1.8+i*3.6); rect(b, *sorted((x+6*d, x+36*d)), min(y0, y0+s_*1.8), max(y0, y0+s_*1.8), Z_MARK)
    digits(b, num, x+48*d, d)
    for xx, k in ((150, 3), (450, 2), (600, 1)):
        for j in range(k):
            for s_ in (-1, 1): y0 = s_*(half*.4+j*3.0); rect(b, *sorted((x+xx*d, x+(xx+22.5)*d)), min(y0, y0+s_*1.8), max(y0, y0+s_*1.8), Z_MARK)
    for s_ in (-1, 1): y0 = s_*half*.4; rect(b, *sorted((x+300*d, x+345*d)), min(y0, y0+s_*half*.27), max(y0, y0+s_*half*.27), Z_MARK)
def centre_marks(b, x0, x1, w=.9):
    x = x0
    while x+30 <= x1: rect(b, x, x+30, -w/2, w/2, Z_MARK); x += 50
def lamp(b, x, y, r=2., z=.02, core=None, h=.55):
    """One fixture: a flat glowing pool on the ground and, with core, a small bright body above it."""
    b.ngon([(x+r*math.cos(a), y+r*math.sin(a), z) for a in np.linspace(0, 2*math.pi, 7)[:-1]])
    if core: core.add([(x-.45, y, h), (x, y-.45, h), (x+.45, y, h), (x, y+.45, h), (x, y, h+.45), (x, y, h-.45)], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4), (1, 0, 5), (2, 1, 5), (3, 2, 5), (0, 3, 5)])
def edge_lamps(b, core, x0, x1, half, step=60.):
    x = x0
    while x <= x1+.1:
        for s_ in (-1, 1): lamp(b, x, s_*(half+1.5), core=core)
        x += step
def bar(b, core, x, half, n=7, r=1.3):
    for i in range(n*2): lamp(b, x, -half+(i+.5)*half/n, r, core=core)
def approach(b, core, x, d, n=10, step=30.):
    """A simple centre-line approach row with one crossbar, running out from the threshold at x in direction d."""
    for i in range(1, n+1):
        lamp(b, x+d*i*step, 0, 2., core=core)
        if i == n//2:
            for j in (-3, -2, -1, 1, 2, 3): lamp(b, x+d*i*step, j*4.5, 1.6, core=core)
def _runways():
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
    rub = B('Old runway middle, broken out', 'earth'); rect(rub, k0, k1, -24, 24, Z_RWY+.009); shown(old.put(rub.done()), Y_TWY_H[0]+.1, Y_TWY_H[1]+1.2)
    for name, x0, x1, rev in (('east', 0, a65, True), ('west', b65, L, False)):  # the 2005-06 lengthening, both ends
        part('Old runway 2006 earthworks, '+name, x0-(30 if rev else 0), x1+(0 if rev else 30), 'earth', 45, Z_EARTH, Y_OLD_EXT[0], Y_OLD_EXT[0]+.6, Y_OLD_EXT[1]+1., rev)
        part('Old runway 2006 extension, '+name, x0, x1, 'rwy_old', 22.5, Z_RWY+.004, Y_OLD_EXT[0]+.5, Y_OLD_EXT[1]-.2, None, rev)
    for era, x0, x1, ta, tb, cl in ((1965, a65, b65, t1-.15, Y_OLD_EXT[0]+.4, False), (2006, 0, L, Y_OLD_EXT[1]-.1, Y_RWY[1], True)):
        m = B('Old runway markings %d' % era, 'line_w'); centre_marks(m, x0+60, x1-60, .6); end_marks(m, x0, 1, '26', 15); end_marks(m, x1, -1, '08', 15)
        for s_ in (-1, 1): rect(m, x0, x1, s_*14.2-.25, s_*14.2+.25, Z_MARK)
        shown(old.put(m.done()), ta, tb)
        lw, lc, lg, lr = (B('Old runway %s %d' % (k, era), mm) for k, mm in (('edge lights', 'l_glow'), ('edge lamps', 'l_white'), ('threshold lights', 'l_green'), ('end lights', 'l_red')))
        edge_lamps(lw, lc, x0, x1, 22.5); bar(lg, lg, x0-3, 15, 5); bar(lg, lg, x1+3, 15, 5); bar(lr, lr, x0-7, 15, 4, 1.); bar(lr, lr, x1+7, 15, 4, 1.); approach(lw, lc, x1, 1, 8); approach(lw, lc, x0, -1, 3)
        if cl:
            x = x0+30.
            while x < x1: lamp(lw, x, 0, 1.1); x += 30.                      # centre-line lights came with the 2006 lengthening
        shown([old.put(b_.done()) for b_ in (lw, lc, lg, lr)], Y_OLD_LIGHTS if era == 1965 else ta, tb)
    for name, x0, x1, tb in (('east', 30, k0+10, None), ('middle', k0+10, k1, Y_TWY_H[0]+.1), ('west', k1, L-40, None)):
        ty = B('Taxiway D-E centre line, '+name, 'line_y'); rect(ty, x0, x1, -.2, .2, Z_MARK); shown(old.put(ty.done()), Y_RWY[1]+.1, tb)
        tb_, tc = B('Taxiway D-E edge lights, '+name, 'l_blue'), B('Taxiway D-E edge lamps, '+name, 'l_blue'); edge_lamps(tb_, tc, x0, x1, 15, 60); shown([old.put(tb_.done()), old.put(tc.done())], Y_RWY[1]+.1, tb)
    # ---- runway 07/25, 2011-2013; laid here from the west end (order of works is an ESTIMATE). Leg x runs west -> east.
    rw = Leg(RW_W, RW_E); ST['rw'] = rw; L = rw.L; t0, t1 = Y_RWY
    e = B('Runway 07/25 earthworks', 'earth'); rect(e, -60, L+STOP_E+30, -75, 75, Z_EARTH); grow(rw.put(e.done()), t0, t0+.95, off=t1+1.4)
    g_ = B('Runway 07/25 base', 'gravel'); rect(g_, -5, L+STOP_E, -32, 32, Z_BASE); grow(rw.put(g_.done()), t0+.5, t0+1.45, off=t1+.3)
    c = B('Runway 07/25', 'rwy'); rect(c, 0, L, -22.5, 22.5, Z_RWY); sh = B('Runway 07/25 shoulders and stopway', 'asph')
    rect(sh, 0, L, -30, -22.5, Z_RWY-.004); rect(sh, 0, L, 22.5, 30, Z_RWY-.004); rect(sh, L, L+STOP_E, -30, 30, Z_RWY-.004)
    grow(rw.put(c.done()), t0+1.0, t1-.3); grow(rw.put(sh.done()), t0+1.05, t1-.22)
    m = B('Runway 07/25 markings', 'line_w'); centre_marks(m, THR_07+75, L-75); end_marks(m, THR_07, 1, '07')
    for s_ in (-1, 1): rect(m, 0, L, s_*21.2-.45, s_*21.2+.45, Z_MARK)
    for x in (40, 105, 170):                                                 # arrows of the displaced threshold
        rect(m, x, x+38, -.45, .45, Z_MARK); m.add([(x+30, -4.5, Z_MARK), (x+52, 0, Z_MARK), (x+30, 4.5, Z_MARK)], [(0, 1, 2)])
    rect(m, THR_07-1.8, THR_07, -21, 21, Z_MARK); grow(rw.put(m.done()), t1-.28, t1-.1)
    m = B('Runway 07/25 east end markings', 'line_w'); end_marks(m, L, -1, '25'); shown(rw.put(m.done()), t1-.1, Y_EXT[1]-.3)
    ch = B('Stopway chevrons', 'line_y')
    for k in range(4):
        x = L+18+k*30
        for s_ in (-1, 1): q = [(x, 0, Z_MARK), (x+2, 0, Z_MARK), (x+20, s_*18, Z_MARK), (x+18, s_*18, Z_MARK)]; ch.quad(*(q if s_ > 0 else q[::-1]))
    shown(rw.put(ch.done()), t1-.1, Y_EXT[0]+2.25)
    lw, lc, lg, lr = B('Runway edge lights', 'l_glow'), B('Runway edge lamps', 'l_white'), B('Runway 07 threshold lights', 'l_green'), B('Runway 07 end lights', 'l_red')
    edge_lamps(lw, lc, 0, L, 22.5); bar(lg, lg, THR_07-3, 22.5); bar(lr, lr, -5, 22.5, 5, 1.); approach(lw, lc, 0, -1, 14)
    x = THR_07+30.
    while x < L: lamp(lw, x, 0, 1.1); x += 30.                              # centre-line lights
    pw_, pr_ = B('PAPI white', 'l_white'), B('PAPI red', 'l_red')
    for xx, d in ((THR_07+320, 1), (L-320, -1)):
        for j in range(4): lamp(pr_ if j < 2 else pw_, xx, d*(34+j*4.5), 1.6, core=pr_ if j < 2 else pw_)
    shown([rw.put(b_.done()) for b_ in (lw, lc, lg, lr, pw_, pr_)], t1-.08)
    lg, lr, la, lac = B('Runway 25 threshold lights', 'l_green'), B('Runway 25 end lights', 'l_red'), B('Runway 25 approach lights', 'l_glow'), B('Runway 25 approach lamps', 'l_white')
    bar(lg, lg, L+3, 22.5); bar(lr, lr, L+STOP_E+3, 22.5, 5, 1.); approach(la, lac, L+STOP_E, 1, 1)   # the river leaves no room for more
    shown([rw.put(b_.done()) for b_ in (lg, lr, la, lac)], t1-.08, Y_EXT[1]-.3)
    # ---- FORECAST: 1,360 m more to the east, over the filled riverbed. Built from the far (Apahida) end, which the
    # county says may start before the river is finished. Leg x runs from the new east end back to today's.
    X = EXT_LEN-RWY_LEN; ex = Leg(rw.w(L+X), RW_E); ST['ex'] = ex; t0, t1 = Y_EXT
    def at(o, x): o.location = (*ex.w(x), 0); o.rotation_euler = (0, 0, ex.ang); return o
    e = B('Extension earthworks', 'earth'); rect(e, 0, X+300, -85, 85, -.038); grow(at(e.done(), -300), t0, t0+1.35)
    g_ = B('Extension base', 'gravel'); rect(g_, 0, X+60, -32, 32, -.034); grow(at(g_.done(), -60), t0+.95, t0+1.95)
    c = B('Runway extension', 'rwy'); rect(c, 0, X, -22.5, 22.5, -.028); grow(at(c.done(), 0), t0+1.55, t0+2.45)
    sh = B('Extension shoulders', 'asph'); rect(sh, 0, X+60, -30, 30, -.031); grow(at(sh.done(), -60), t0+1.5, t0+2.4)
    m = B('Extension markings', 'line_w'); centre_marks(m, 75, X+45); end_marks(m, 0, 1, '25')
    for s_ in (-1, 1): rect(m, 0, X, s_*21.2-.45, s_*21.2+.45, Z_MARK)
    grow(ex.put(m.done()), t0+2.45, t0+2.65)
    lw, lc, lg, lr = B('Extension edge lights', 'l_glow'), B('Extension edge lamps', 'l_white'), B('Extension threshold lights', 'l_green'), B('Extension end lights', 'l_red')
    edge_lamps(lw, lc, 0, X-60, 22.5); bar(lg, lg, -3, 22.5); bar(lr, lr, -8, 22.5, 5, 1.); approach(lw, lc, 0, -1, 9)
    x = 30.
    while x < X: lamp(lw, x, 0, 1.1); x += 30.
    shown([ex.put(b_.done()) for b_ in (lw, lc, lg, lr)], t1)

# ---------------------------------------------------------------- taxiways, aprons, stands
# taxiway eras: 0 = 1965 stub to the first apron, 1 = 2008 with Apron 1, 2 = 2013 with the new runway, 3 = 2014 with Apron 2 west
# and taxiway G, 4 = 2024 taxiway B, 5 = 2023 parallel taxiway H, 6 = 2005 with the enlarged west apron. Which mapped way belongs
# to which year is an ESTIMATE except for G (2014), H (2023) and B (2024), which facts.md dates.
ERA_TAXI = {'w35534847': 0, 'w941234197': 0, 'w600177435': 0, 'w600177438': 0, 'w426874509': 1, 'w600177431': 2, 'w941266337': 2,
            'w426874524': 3, 'w600177441': 3, 'w600177443': 3, 'w600177446': 3, 'w597010958': 3, 'w941266341': 3, 'w941266345': 3, 'w941266346': 3,
            'w993594017': 3, 'w993594018': 3, 'w993594019': 3, 'w993594020': 3, 'w1336779799': 4, 'w1420810844': 4,
            'w1121690487': 5, 'w1420810845': 5, 'w1420810846': 5, 'w1420810847': 5, 'w1420810848': 5, 'w426874515': 6, 'w426874519': 6}
ERA_T = [(Y_OLD_RWY[0]+.8, Y_OLD_RWY[1]), Y_APRON1, (Y_RWY[0]+1.3, Y_RWY[1]-.05), Y_APRON2_W, Y_APRON2_E, Y_TWY_H, Y_APRON_2005]
def _pavements():
    ne = len(ERA_T); tx = [B('Taxiways era %d' % i, 'taxi') for i in range(ne)]; te = [B('Taxiway earthworks era %d' % i, 'earth') for i in range(ne)]
    ly = [B('Taxi lines era %d' % i, 'line_y') for i in range(ne)]; lb = [B('Taxiway edge lights era %d' % i, 'l_blue') for i in range(ne)]
    def way(e, r, w=23.):
        way.n = getattr(way, 'n', -1)+1; dz = (way.n % 24)*.0006      # each way on its own level: coincident pavements of two eras rendered as black shards
        for p, q in zip(r, r[1:]): stripe(tx[e], p, q, w, Z_TAXI+dz); stripe(te[e], p, q, w+26, Z_EARTH+.004+dz*.2); stripe(ly[e], p, q, .3)
        for p in r: tx[e].ngon([(p[0]+w/2*math.cos(t), p[1]+w/2*math.sin(t), Z_TAXI-.0003+dz) for t in np.linspace(0, 2*math.pi, 13)[:-1]])
        acc = 0.
        for p, q in zip(r, r[1:]):                                          # blue edge lights every 60 m
            d = math.dist(p, q); ux, uy = (q[0]-p[0])/(d or 1), (q[1]-p[1])/(d or 1); s_ = 60-acc
            while s_ < d:
                for k in (-1, 1): lamp(lb[e], p[0]+ux*s_-uy*k*(w/2+1), p[1]+uy*s_+ux*k*(w/2+1), 1.3, core=lb[e], h=.5)
                s_ += 60
            acc = d-(s_-60)
    way(0, [(284., -81.), (284., -47.)])                                    # the 1965 stub reaches the 1965 apron (ESTIMATE)
    for o in OSM:
        if tagv(o, 'aeroway') != 'taxiway': continue
        r = [MP(p) for p in o['rings'][0]]
        if not near(r, 1800): continue
        if tagv(o, 'ref') in ('D', 'E'):                                    # the old runway itself; only E's turning loop is extra pavement
            if tagv(o, 'ref') == 'E': way(6, r[3:], 18.)
            continue
        if tagv(o, 'ref') == 'I': way(5, r[:2]); way(1, r[1:]); continue
        if all(250 < p[0] < 425 and -70 < p[1] < 45 for p in r):            # lead-in curves on the west apron: lines only
            for p, q in zip(r, r[1:]): stripe(ly[6], p, q, .3)
            continue
        way(ERA_TAXI.get(o['id'], 2), r)
    for e in range(ne):
        t0, t1 = ERA_T[e]
        shown(te[e].done(), t0, t1+.8); shown(tx[e].done(), t0+(t1-t0)*.55); shown(ly[e].done(), t1-.05); shown(lb[e].done(), max(t1, Y_OLD_LIGHTS))
    # aprons: earth, then base, then the slab growing from the side it joins
    for name, pts, (t0, t1), ax, piv, z in (('Apron of 1965', APRON_65, (Y_OLD_RWY[0]+.3, Y_OLD_RWY[1]-.1), 1, (284, -47), -.002), ('West apron 2005', APRON_05, Y_APRON_2005, 0, (300, -20), 0.),
                                         ('East pad', PAD_E, (Y_OLD_EXT[0]+.1, Y_OLD_EXT[1]-.3), 0, (-479, -290), 0.), ('Apron 1', APRON_1E, Y_APRON1, 0, (302, -40), 0.),
                                         ('Apron 2 west', APRON_2W, Y_APRON2_W, 1, (-250, -62), 0.), ('Apron 2 east', APRON_2E, Y_APRON2_E, 0, (-342, -180), 0.)):
        e = B(name+' earthworks', 'earth'); poly(e, pts, Z_EARTH+.008); shown(e.done(), t0, t1+.1)
        g_ = B(name+' base', 'gravel'); poly(g_, pts, Z_BASE+.01); shown(g_.done(), t0+(t1-t0)*.3, t1+.1)
        a = B(name, 'apron'); poly(a, pts, z)
        if name == 'Apron 1': rect(a, 17, 145, 9, EXT_BACK, -.003)             # the strip the 2023-24 extension was later built on
        grow(a.done(pivot=(piv[0], piv[1], 0)), t0+(t1-t0)*.5, t1-.08, ax=ax)
    lp = B('Landside paving 1969', 'road'); rect(lp, 235, 430, 50, 150, -.036); shown(lp.done(), 1968.3)   # forecourts, kept simple (ESTIMATE)
    lp = B('Landside paving 2008', 'road'); rect(lp, -90, 235, 9, 172, -.037); shown(lp.done(), Y_APRON1[1]-.3)
    sr = B('Apron service road', 'taxi'); ribbon(sr, [BUS_DOORS[2], (20., -9.)]+BUS_ROAD, 8., Z_TAXI-.004); sr.quad((-88, -26, Z_TAXI-.006), (150, -26, Z_TAXI-.006), (150, -5, Z_TAXI-.006), (-88, -5, Z_TAXI-.006))
    ribbon(sr, [(-275., -12.), (-401., -33.)], 8., Z_TAXI-.004); shown(sr.done(), Y_APRON1[1]-.2)
    sl = B('Service road lines', 'line_w'); stripe(sl, (-85, -9.4), (150, -9.4), .14); stripe(sl, (-85, -17.4), (150, -17.4), .14)
    for k in range(39): stripe(sl, (-84+k*6, -13.4), (-81+k*6, -13.4), .12)
    shown(sl.done(), Y_APRON1[1])
    # stand lines from the map, by apron. Lead-in lines and red safety outlines are drawn for every mapped stand,
    # including 23, 6, 5 and 4, which are painted but never occupied here.
    sy = {k: B('Stand lines '+k, 'line_y') for k in ('old', '1', '2w', '2e')}; sr_ = {k: B('Stand outlines '+k, 'line_r') for k in sy}
    def which(r):
        cx = sum(p[0] for p in r)/len(r)
        return 'old' if cx > 262 else '1' if cx > 0 else '2w' if cx < -550 or cx > -365 else '2e'
    for o in OSM:
        if tagv(o, 'aeroway') != 'parking_position': continue
        r = [MP(p) for p in o['rings'][0]]
        if not near(r, 800): continue
        k = which(r)
        if len(r) <= 3:
            for p, q in zip(r, r[1:]): stripe(sy[k], p, q, .3)
            st = STAND.get(tagv(o, 'ref')) if min(math.dist(r[0], s_[i]) for s_ in STAND.values() for i in (0, 1)) < 3 else None
            p, q = (V((*st[0], 0)), V((*st[1], 0))) if st else (V((*r[-2], 0)), V((*r[-1], 0)))
            d = (q-p).normalized(); s_ = V((-d.y, d.x, 0)); stripe(sy[k], q-s_*2.2, q+s_*2.2, .45)
        elif len(r) >= 5:
            for p, q in zip(r, r[1:]): stripe(sr_[k], p, q, .18)
    for k, t in (('old', Y_APRON_2005[1]), ('1', Y_APRON1[1]), ('2w', Y_APRON2_W[1]), ('2e', Y_APRON2_E[1])): shown([sy[k].done(), sr_[k].done()], t-.03)

# ---------------------------------------------------------------- 1944
def _craters():
    """Bomb craters on the grass field and its landing strip (positions imagined), filled in over the next years."""
    rng = random.Random(1944); old = ST['old']; groups = [(B('Craters %d' % i, 'crater'), B('Crater rims %d' % i, 'rim', True)) for i in range(4)]; spots = []
    for i in range(46):
        if i < 20: x, y = old.w(rng.uniform(540, 1480), rng.gauss(0, 22))
        else:
            x, y = rng.uniform(-400, 1150), rng.uniform(-420, -40)
        r = rng.uniform(4.5, 10.5); c, rm = groups[i % 4]; n = 10; spots.append((x, y, r))
        inner = [(x+r*.72*math.cos(a), y+r*.72*math.sin(a), .5) for a in np.linspace(0, 2*math.pi, n+1)[:-1]]
        crest = [(x+r*math.cos(a)*rng.uniform(.9, 1.1), y+r*math.sin(a)*rng.uniform(.9, 1.1), .8) for a in np.linspace(0, 2*math.pi, n+1)[:-1]]
        outer = [(x+r*1.9*math.cos(a)*rng.uniform(.85, 1.2), y+r*1.9*math.sin(a)*rng.uniform(.85, 1.2), Z_GRASS+.03) for a in np.linspace(0, 2*math.pi, n+1)[:-1]]
        c.ngon([(px, py, .08) for px, py, _ in inner]); rm.loft([[(px, py, .08) for px, py, _ in inner], crest, outer], False)
    for i, (c, rm) in enumerate(groups):
        t1 = Y_REPAIR[0]+(Y_REPAIR[1]-Y_REPAIR[0])*(i+1)/4; shown([c.done(), rm.done()], Y_BOMB, t1)
    sc = B('Scorched ground', 'crater')
    for x, y, r in spots[::3]: sc.ngon([(x+r*3.2*math.cos(a), y+r*2.6*math.sin(a), Z_GRASS+.022) for a in np.linspace(0, 2*math.pi, 9)[:-1]])
    shown(sc.done(), Y_BOMB, Y_REPAIR[1]+1.5)

# ---------------------------------------------------------------- context: roads, railway, neighbours
def _context(gz):
    zr = lambda x, y: (gz(x, y)+.5 if gz(x, y) > .3 else 0.)
    def dense(r, step=70.):
        out = [r[0]]
        for p, q in zip(r, r[1:]):
            n = max(1, int(math.dist(p, q)/step)); out += [(p[0]+(q[0]-p[0])*i/n, p[1]+(q[1]-p[1])*i/n) for i in range(1, n+1)]
        return out
    rd = {k: B('Roads '+k, m) for k, m in (('old gravel', 'road_old'), ('old asphalt', 'road'), ('ring', 'road'), ('ne', 'road'))}
    sl = B('Street lights', 'l_amber')
    for o in OSM:
        h = tagv(o, 'highway')
        if h not in ('trunk', 'trunk_link', 'primary', 'primary_link', 'secondary', 'tertiary'): continue
        r = dense([MP(p) for p in o['rings'][0]]); nm = tagv(o, 'name') or ''; w = {'trunk': 13., 'primary': 9.5, 'secondary': 7.5}.get(h, 6.)
        if 'Nord Est' in nm: ribbon(rd['ne'], r, w, Z_ROAD, zr)
        elif h.startswith('trunk'): ribbon(rd['ring'], r, w, Z_ROAD, zr)
        else:
            ribbon(rd['old gravel'], r, w*.8, Z_ROAD, zr); ribbon(rd['old asphalt'], r, w, Z_ROAD+.003, zr)
            if h == 'primary':
                for i, p in enumerate(r[::1]):
                    if hsh(o['id'], i) < .55 and gz(*p) < .3: lamp(sl, p[0]+5, p[1]+3, 1.8, 8.5)
    shown(rd['old gravel'].done(), None, 1962.); shown(rd['old asphalt'].done(), 1960.); shown(rd['ring'].done(), Y_BYPASS); shown(rd['ne'].done(), Y_NE_ROAD); shown(sl.done(), 1966.)
    rl = B('Railway', 'rail')
    for r in SITE['rails']: ribbon(rl, dense([tuple(p) for p in r]), 6.5, Z_ROAD+.002, zr)
    rl.done()                                                               # the Cluj-Apahida line predates the airfield
    # neighbours from mapped footprints; ages and heights are ILLUSTRATIVE (deterministic scatter by decade)
    eras = list(range(1900, 2030, 10)); bb = {(e, k): B('Neighbours %d %s' % (e, k), m) for e in eras for k, m in (('walls', 'house'), ('roofs', 'tile'), ('sheds', 'shed'), ('shed roofs', 'roof'), ('lights', 'l_win'))}
    for o in OSM:
        t = o['tags']
        if 'building' not in t or o['id'] in THEIRS: continue
        r = [MP(p) for p in o['rings'][0]]
        if r[0] == r[-1]: r = r[:-1]
        if len(r) < 3: continue
        cx, cy = sum(p[0] for p in r)/len(r), sum(p[1] for p in r)/len(r); ar = abs(sum(a[0]*b_[1]-b_[0]*a[1] for a, b_ in zip(r, r[1:]+r[:1])))/2
        xs, ys = [p[0] for p in r], [p[1] for p in r]
        if ar < 22 or (max(xs) > NO_BUILD[0] and min(xs) < NO_BUILD[1] and max(ys) > NO_BUILD[2] and min(ys) < NO_BUILD[3]): continue
        u = hsh(o['id']); big = ar > 1500 or t['building'] in ('industrial', 'commercial', 'retail', 'hangar')
        if t.get('start_date', '')[:4].isdigit(): yr = int(t['start_date'][:4])
        elif big: yr = 1962+u*52
        elif ar > 300: yr = 1950+u*65
        else: yr = 1900 if u < .28 else 1921+(u-.28)/.72*96
        if -900 < cx < 1500 and -880 < cy < 60 and not t.get('start_date'): yr = max(yr, 2008.)       # airside sheds: recent, exact years unknown
        e = min(eras[-1], int(yr)//10*10); h = (float(t['building:levels'])*3.2 if t.get('building:levels', '').replace('.', '').isdigit() else (7+hsh(o['id'], 'h')*6 if big else 3.6+hsh(o['id'], 'h')*3.6))
        z0 = gz(cx, cy); z0 = z0-1.5 if z0 > .3 else Z_GRASS; wl, rf = (bb[(e, 'sheds')], bb[(e, 'shed roofs')]) if big else (bb[(e, 'walls')], bb[(e, 'roofs')])
        for p, q in zip(r, r[1:]+r[:1]): wl.quad((p[0], p[1], z0), (q[0], q[1], z0), (q[0], q[1], z0+h), (p[0], p[1], z0+h))
        rf.ngon([(x, y, z0+h) for x, y in r])
        if hsh(o['id'], 'l') < .3 and yr > 1935: lamp(bb[(e, 'lights')], cx+max(xs)-min(xs), cy, 1.5, z0+3.2)
    for (e, k), b_ in bb.items(): shown(b_.done(), None if e == 1900 else e+5.)

# ---------------------------------------------------------------- aircraft, vehicles, machines
def _wing(b, root, tip, cr, ct, th):
    """A tapered slab from root to tip (leading-edge points), chords cr and ct running back toward -y."""
    (x0, y0, z0), (x1, y1, z1) = root, tip
    b.add([(x0, y0, z0-th/2), (x0, y0-cr, z0-th/2), (x1, y1-ct, z1-th*.3), (x1, y1, z1-th*.3), (x0, y0, z0+th/2), (x0, y0-cr, z0+th/2), (x1, y1-ct, z1+th*.3), (x1, y1, z1+th*.3)],
          [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)])
def _body(b, prof, n=8, sq=1.):
    """Fuselage loft: prof is [(y back from the nose, radius, centre height)]."""
    b.loft([[(r*math.sin(t)*sq, -y, zc+r*math.cos(t)) for t in np.linspace(0, 2*math.pi, n+1)[:-1]] for y, r, zc in prof])
def _biplane(k=1., twin=False, skin='fabric'):
    """A generic 1920s biplane (tail-dragger). k scales it; twin puts two engines on the lower wing."""
    f, d = B('Biplane skin', skin, True), B('Biplane struts and wheels', 'dark'); span, ch = 9.6*k, 1.7*k
    _body(f, [(0, .25*k, 1.75*k), (.5*k, .55*k, 1.75*k), (2.6*k, .62*k, 1.7*k), (5.2*k, .38*k, 1.45*k), (7.4*k, .12*k, 1.2*k)], 6, .8)
    for z in (1.2*k, 2.95*k):
        for s_ in (-1, 1): _wing(f, (0, -1.3*k-(.25*k if z < 2*k else 0), z), (s_*span/2, -1.3*k-(.25*k if z < 2*k else 0), z+.05*k), ch, ch*.9, .16*k)
    for s_ in (-1, 1):
        for x in (span*.2, span*.42):
            for y in (-1.6*k, -2.7*k): d.beam((s_*x, y, 1.25*k), (s_*x, y+.2*k, 2.95*k), .07*k)
        _wing(f, (0, -6.5*k, 1.3*k), (s_*1.7*k, -6.6*k, 1.3*k), 1.1*k, .8*k, .08*k)
        d.tube((s_*.95*k-.08*k, -1.5*k, .42*k), (s_*.95*k+.08*k, -1.5*k, .42*k), .42*k, n=10); d.beam((s_*.95*k, -1.5*k, .5*k), (s_*.4*k, -1.6*k, 1.3*k), .08*k)
        if twin:
            f.tube((s_*span*.2, -.6*k, 1.55*k), (s_*span*.2, -2.6*k, 1.5*k), .3*k, .22*k, 8); d.tube((s_*span*.2, -.52*k, 1.55*k), (s_*span*.2, -.56*k, 1.55*k), .95*k, n=10)
    _wing(f, (0, -6.3*k, 1.3*k), (0, -6.9*k, 2.6*k), 1.2*k, .7*k, .08*k)
    if not twin: d.tube((0, .06*k, 1.75*k), (0, .02*k, 1.75*k), 1.15*k, n=10)
    return [f.done(), d.done()]
def _twin(high=False, k=1.):
    """A generic twin-engined propeller airliner: low wing and tail wheel (1930s-50s) or high wing on three wheels (1960s-80s)."""
    f, w, d = B('Prop airliner fuselage', 'alu' if not high else 'white', True), B('Prop airliner wings', 'alu' if not high else 'belly', True), B('Prop airliner wheels and props', 'dark')
    L = 19.5*k if not high else 23.5*k; r = 1.25*k if not high else 1.4*k; zc = 2.75*k if not high else 2.15*k; zt = 1.75*k if not high else 2.5*k
    _body(f, [(0, .12*r, zc-.15), (.7*k, .6*r, zc-.08), (2.2*k, .95*r, zc), (3.8*k, r, zc), (L*.55, r, zc+(zt-zc)*.35), (L*.82, .55*r, zc+(zt-zc)*.8), (L, .12*r, zt+.1)], 10)
    span = 29.*k; zw = zc-.75*r if not high else zc+.9*r; yw = -5.2*k if not high else -8.4*k
    for s_ in (-1, 1):
        _wing(w, (0, yw, zw), (s_*span/2, yw-1.2*k, zw+(.9*k if not high else -.2)), 4.4*k, 1.7*k, .5*k)
        ex = s_*3.5*k; ez = zw+(.15 if not high else -.55*k)
        w.tube((ex, yw+2.0*k, ez), (ex, yw-2.6*k, ez-.1), .62*k, .4*k, 10); d.tube((ex, yw+2.06*k, ez), (ex, yw+2.1*k, ez), 1.75*k, n=12)
        d.tube((ex-.2*k, yw-.9*k, .6*k), (ex+.2*k, yw-.9*k, .6*k), .6*k, n=10); d.beam((ex, yw-.9*k, .6*k), (ex, yw-.9*k, ez), .12*k)
        _wing(w, (0, -L+2.9*k, zt+.2), (s_*4.3*k, -L+2.2*k, zt+.3), 2.4*k, 1.2*k, .2*k)
    _wing(w, (0, -L+3.6*k, zt+.3), (0, -L+1.0*k, zt+4.3*k), 3.4*k, 1.5*k, .22*k)
    if high: d.tube((-.15*k, -2.4*k, .4*k), (.15*k, -2.4*k, .4*k), .4*k, n=10); d.beam((0, -2.4*k, .4*k), (0, -2.4*k, zc-r), .1*k)
    else: d.tube((-.1*k, -L+1.6*k, .28*k), (.1*k, -L+1.6*k, .28*k), .28*k, n=8)
    return [f.done(), w.done(), d.done()]
def _box(b, x0, x1, y0, y1, z0, z1): b.box((x0, y0, z0), (x1, y1, z1))
def _bus():
    """A generic low-floor apron bus, 13 m, nose toward local +y."""
    w, g, d, l, t = B('Bus body', 'bus'), B('Bus windows', 'bus_win'), B('Bus tyres', 'dark'), B('Bus lamps', 'l_head'), B('Bus tail lamps', 'l_red')
    _box(w, -1.35, 1.35, -6.5, 6.5, .35, 1.25); _box(w, -1.35, 1.35, -6.5, 6.5, 2.55, 3.05); _box(g, -1.33, 1.33, -6.45, 6.45, 1.25, 2.55)
    for y in (-6.5, -2.2, 2.2, 6.4): _box(w, -1.37, 1.37, y-.12, y+.12, 1.25, 2.55)
    for y in (-4.2, 4.3):
        for x in (-1.38, 1.14): d.tube((x, y, .48), (x+.24, y, .48), .48, n=10)
    for x in (-1.0, 1.0): l.quad((x-.2, 6.52, .7), (x+.2, 6.52, .7), (x+.2, 6.52, .95), (x-.2, 6.52, .95)); t.quad((x-.15, -6.52, .9), (x+.15, -6.52, .9), (x+.15, -6.52, 1.1), (x-.15, -6.52, 1.1))
    return [b_.done() for b_ in (w, g, d, l, t)]
def _service():
    """What stands round a parked jet (jet frame: nose at 0, tail toward -y): steps, baggage carts, fuel truck, cones."""
    w, g, d, c = B('Service white', 'bus'), B('Service grey', 'truck'), B('Service tyres', 'dark'), B('Service cones', 'cone')
    _box(g, -5.6, -3.0, -7.2, -4.6, .5, 1.3)                                 # passenger steps at the forward door
    for i in range(6): w.box((-5.4+i*.42, -6.6, 1.3+i*.4), (-4.9+i*.42, -5.2, 1.4+i*.4))
    for i in range(4): _box(g, 4.0+i*3.3, 6.8+i*3.3, -24.5, -22.9, .45, 1.9 if i else 1.5)   # tug and three carts at the aft hold
    _box(w, 7.5, 10.0, -17.5, -10.0, .9, 2.9); _box(g, 7.6, 9.9, -9.9, -8.0, .6, 2.5)        # fuel truck under the right wing
    for x, y in ((0, 3.5), (18.5, -17), (-18.5, -17), (7, -38), (-7, -38)): c.tube((x, y, 0), (x, y, .7), .16, .03, 6)
    for x, y in ((-5.4, -6.9), (-3.4, -6.9), (7.7, -16), (7.7, -11), (9.6, -16), (9.6, -11)): d.tube((x, y, .4), (x+.25, y, .4), .4, n=8)
    return [b_.done() for b_ in (w, g, d, c)]
def _works(name, seed, n_exc=2, n_truck=2, n_roll=0, spread=(70., 22.)):
    """A work front: three sets of machines in different places, shown in turn so they jump as a timelapse does.
    Local frame of its empty: x along the work, y across."""
    e = group(name); poses = []
    for k in range(3):
        rg = random.Random(seed*10+k); y_, dk, gr, hv = (B('%s %s %d' % (name, q, k), m) for q, m in (('machines', 'machine'), ('tracks', 'dark'), ('trucks', 'truck'), ('crew', 'hiviz')))
        def tf(cx, cy, a): c, s_ = math.cos(a), math.sin(a); return lambda x, y, z: (cx+c*x-s_*y, cy+s_*x+c*y, z)
        def bx(b_, T, x0, x1, y0, y1, z0, z1):
            b_.add([T(x, y, z) for z in (z0, z1) for x, y in ((x0, y0), (x1, y0), (x1, y1), (x0, y1))], [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)])
        for i in range(n_exc):                                              # excavators
            T = tf(rg.uniform(-spread[0], spread[0]*.2), rg.choice((-1, 1))*rg.uniform(4, spread[1]), rg.uniform(0, 6.28))
            for s_ in (-1.3, .8): bx(dk, T, -2.2, 2.2, s_, s_+.55, 0, .9)
            bx(y_, T, -1.9, 1.7, -1.25, 1.25, .95, 2.3); bx(y_, T, -.2, 1.5, -1.2, -.1, 2.3, 3.2); el = rg.uniform(4.2, 6.5)
            y_.beam(T(1.2, .5, 2.0), T(4.6, .5, el), .5, .6, V((0, 1, 0))); y_.beam(T(4.6, .5, el), T(7.6, .5, rg.uniform(.6, 2.2)), .4, .45, V((0, 1, 0)))
        for i in range(n_truck):                                            # tipper trucks
            T = tf(rg.uniform(-spread[0], spread[0]), rg.choice((-1, 1))*rg.uniform(spread[1]*.6, spread[1]*1.6), rg.uniform(-.3, .3)+rg.choice((0, math.pi)))
            bx(gr, T, -3.6, 1.2, -1.25, 1.25, 1.1, 2.6); bx(y_, T, 1.5, 3.6, -1.2, 1.2, .9, 2.9); bx(dk, T, -3.3, 3.3, -1.3, 1.3, .1, .95)
        for i in range(n_roll):                                             # rollers and a paver
            T = tf(rg.uniform(-spread[0]*.6, spread[0]*.3), rg.uniform(-spread[1]*.7, spread[1]*.7), rg.uniform(-.1, .1))
            bx(y_, T, -1.6, 1.4, -1.0, 1.0, .9, 2.2); dk.tube(T(2.0, -1.05, .75), T(2.0, 1.05, .75), .75, n=10); dk.tube(T(-2.0, -1.05, .75), T(-2.0, 1.05, .75), .75, n=10)
        for i in range(6):                                                  # crew in high-visibility jackets
            T = tf(rg.uniform(-spread[0]*.5, spread[0]*.3), rg.uniform(-spread[1], spread[1]), 0); bx(hv, T, -.25, .25, -.18, .18, .75, 1.5); bx(dk, T, -.2, .2, -.15, .15, 0, .75)
        objs = [b_.done() for b_ in (y_, dk, gr, hv)]; attach(e, *objs); poses.append([o for o in objs if o])
    return e, poses
def _fleet():
    ST['bip'] = instances(_biplane(1.), 'Biplane', 2); ST['gol'] = instances(_biplane(2.5, True), 'Twin biplane', 1)
    ST['twin'] = instances(_twin(False), 'Piston twin', 2); ST['tprop'] = instances(_twin(True), 'Turboprop', 2)
    ST['jets'] = instances(jet(0., 0., 0.), 'Jet', 5); ST['svc'] = instances(_service(), 'Stand service', 5)
    ST['bus'] = instances(_bus(), 'Apron bus', 3); ST['car'] = instances(_followme(), 'Follow-me car', 2)
    ST['wide'] = instances([bpy.data.objects.new(o.name+' long-haul', o.data) for o in ST['jets'][0].children], 'Long-haul twin', 1)
    for o in ST['wide'][0].children: S.collection.objects.link(o)
    ST['wide'][0].scale = (1.6, 1.6, 1.6)                                     # FORECAST prop: a 60 m twin, no markings
    ST['twy_h'] = next([MP(p) for p in o['rings'][0]][::-1] for o in OSM if o['id'] == 'w1121690487')
    ST['works'] = {k: _works(n, i+3, *a) for i, (k, n, a) in enumerate((('riv_w', 'River works west', (2, 2)), ('riv_e', 'River works east', (3, 3)), ('riv_line', 'Lining crew', (1, 2, 1)),
                   ('plug', 'Plug works', (2, 2, 0, (38., 18.))), ('fill', 'Riverbed fill', (1, 3, 2, (60., 30.))), ('rwy_old', 'Runway works 1960s', (1, 2, 2)),
                   ('rwy', 'Runway works 2011-13', (2, 3, 3, (90., 30.))), ('ext', 'Extension works', (2, 3, 3, (90., 30.))), ('apron', 'Apron works', (1, 2, 2, (45., 30.)))))}
def _followme():
    w, d, l = B('Car body', 'machine'), B('Car tyres', 'dark'), B('Car beacon', 'l_amber')
    _box(w, -.9, .9, -2.2, 2.2, .35, 1.0); _box(w, -.85, .85, -1.6, .6, 1.0, 1.6); _box(l, -.3, .3, -.6, -.3, 1.6, 1.78)
    for y in (-1.4, 1.4):
        for x in (-.95, .75): d.tube((x, y, .33), (x+.2, y, .33), .33, n=8)
    return [b_.done() for b_ in (w, d, l)]
def _masts():
    by = {}
    for (x, y), (tx, ty), t in MASTS:
        by.setdefault(t, [B('Apron masts %.1f' % t, 'chrome', True), B('Mast lamp heads %.1f' % t, 'mast'), B('Mast obstruction lights %.1f' % t, 'red')])
        mast, hd, rd = by[t]; d = V((tx-x, ty-y, 0)).normalized(); s_ = V((-d.y, d.x, 0)); top = V((x, y, 25.))
        mast.tube((x, y, 0), (x, y, 25), .3, .14, 10); mast.beam(top-s_*1.8, top+s_*1.8, .25)
        for k in (-1.35, -.45, .45, 1.35):
            c = top+s_*k+d*.2; hd.quad(*[tuple(c+s_*i*.32+V((0, 0, j*.22))-d*abs(j)*.05) for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))])
        rd.tube((x, y, 25.2), (x, y, 25.45), .09, n=6)
        li = bpy.data.lights.new('Apron flood', 'SPOT'); li.energy = 0; li.spot_size = math.radians(118); li.spot_blend = .55; li.color = (1, .93, .82); li.shadow_soft_size = .6
        o = bpy.data.objects.new('Apron flood', li); S.collection.objects.link(o); o.location = (x+d.x*1.5, y+d.y*1.5, 24.4)
        o.rotation_euler = (V((tx, ty, 0))-V(o.location)).to_track_quat('-Z', 'Y').to_euler(); LIGHTS.append((li, t, 52000.))
    for t, bs in by.items(): shown([b_.done() for b_ in bs], t-.25)

# ================================================================ build
def build(ctx):
    assert not set(EMPTY_STANDS) & set(STAND), 'stands in front of the arcade must stay empty'
    _materials(); gz = _relief(); ST['gz'] = gz
    g = B('Airport grass', 'grass')
    for o in OSM:
        if o['id'] == 'w84575461': r = [MP(p) for p in o['rings'][0]]; poly(g, r[:-1], Z_GRASS)
    shown(g.done(), Y_RWY[0]-.2)                                            # the land north of the old runway was fields until the new runway
    _river(gz); _runways(); _pavements(); _craters(); _context(gz); _masts(); _fleet()

# ================================================================ the clock
def _occupied(refs, f, p, L=84):
    """Stands taken at frame f: each stand holds or misses an aircraft for blocks of L frames (a few seconds)."""
    return [r for r in refs if hsh('occ', r, (f+int(hsh('off', r)*L))//L) < p]
def _front(key, on, f, x=0., y=0., ang=0.):
    e, poses = ST['works'][key]
    if on: e.location = (x, y, 0); e.rotation_euler = (0, 0, ang)
    for k, objs in enumerate(poses): show(objs, bool(on) and (f//3) % 3 == k)
def _along(pts, s):
    """Point and direction at distance s along a polyline."""
    for a, b_ in zip(pts, pts[1:]):
        d = math.dist(a, b_)
        if s <= d or b_ is pts[-1]: k = min(1., s/d) if d else 0.; return (a[0]+(b_[0]-a[0])*k, a[1]+(b_[1]-a[1])*k), math.atan2(b_[1]-a[1], b_[0]-a[0])
        s -= d
def _moving(fn, y): return abs(fn(y+.03)-fn(y-.03)) > 1e-6
def apply(ctx, f):
    y = ctx.year(f)
    for o, t0, t1, ax, off, fn in GROW:
        k = fn(y) if fn else lin(y, t0, t1); hide = k <= 0 or (off is not None and y >= off)
        o.hide_render = o.hide_viewport = hide
        if not hide: sc = [1., 1., 1.]; sc[ax] = max(.002, k); o.scale = sc
    for objs, t0, t1, fn in SHOWS: show(objs, (t0 is None or y >= t0) and (t1 is None or y < t1))
    for li, t, e in LIGHTS: li.energy = e if y >= t else 0.
    # ---- work fronts: machines stand at the head of whatever is being built and jump every three frames
    rw, ex, old = ST['rw'], ST['ex'], ST['old']
    k = lin(y, Y_OLD_EARTH, Y_OLD_RWY[1]-.5); kh = lin(y, *Y_TWY_H)
    if 0 < k < 1: _front('rwy_old', True, f, *old.w(OLD_65[0]+k*(OLD_65[1]-OLD_65[0])), old.ang)
    elif 0 < kh < 1: p, a = _along(ST['twy_h'], kh*seg_len(ST['twy_h'])); _front('rwy_old', True, f, p[0], p[1], a)
    else: _front('rwy_old', False, f)
    k = lin(y, Y_RWY[0], Y_RWY[1]-.3); _front('rwy', 0 < k < 1, f, *rw.w(k*rw.L), rw.ang)
    k = lin(y, Y_EXT[0], Y_EXT[0]+2.45); _front('ext', 0 < k < 1, f, *ex.w(-300+k*(ex.L+300)), ex.ang)
    e_dig = lambda yy: pw(yy, RIV_E_DIG); e_line = lambda yy: pw(yy, RIV_E_LINE)
    for key, ch, fn, side in (('riv_w', ST['ch_w'], W_DIG, 0.), ('riv_e', ST['ch_e'], e_dig, 0.), ('riv_line', ST['ch_e'], e_line, 24.)):
        kk = fn(y)
        if 0 < kk < 1 and _moving(fn, y):                                    # no machines while the site stands still (all of 2025)
            g, lo, hi = next((q for q in ch[0] if kk <= q[2]), ch[0][-1]); _front(key, True, f, *g.w(g.L*lin(kk, lo, hi), side), g.ang)
        else: _front(key, False, f)
    g = ST['ch_e'][0][0][0]; _front('plug', Y_PLUG[0]-.05 <= y < Y_SWITCH[1], f, *g.w(-PLUG*.5), g.ang)
    kf = lin(y, Y_FILL[0]-.1, Y_FILL[1]); ec = ST['east_chunks']
    if 0 < kf < 1 and ec: c = ec[min(len(ec)-1, int(kf*len(ec)))][0]; _front('fill', True, f, *c[len(c)//2], 0.)
    else: _front('fill', False, f)
    ap = next((piv for piv, (t0, t1) in (((284, -10), (Y_OLD_RWY[0]+.3, Y_OLD_RWY[1])), ((350, -30), Y_APRON_2005), ((150, -70), Y_APRON1), ((-250, -200), Y_APRON2_W), ((-440, -160), Y_APRON2_E)) if t0 < y < t1), None)
    _front('apron', ap, f, *(ap or (0, 0)), .2)
    # ---- aircraft in blocks of a few seconds. Stands 23, 6, 5 and 4 are never in any list here.
    def park(pool, refs, p, L=84):
        occ = _occupied(refs, f, p, L)[:len(pool)]
        for i, e in enumerate(pool):
            if i < len(occ): a, b_ = STAND[occ[i]]; place(e, b_[0], b_[1], heading(a, b_))
            else: place(e, on=False)
        return occ
    def grass(pool, spots, on, p, L=96, key=''):
        j0 = int(hsh(key, f//L)*len(spots))
        for i, e in enumerate(pool):
            x_, y_, a = spots[(j0+i) % len(spots)]; place(e, x_, y_, a+hsh(key, i, f//L, 'a')*.8, on and hsh(key, i, f//L, 'p') < p)
    hard = y >= Y_OLD_RWY[1]                                                  # the 1965 apron
    grass(ST['bip'], SPOTS_BIP, Y_LAND+1.2 <= y < Y_BOMB, .75, key='bip'); grass(ST['gol'], SPOTS_GOL, Y_FIRST_SVC <= y < Y_GOLIATH_END, .6, key='gol')
    tw = (Y_TWINS <= y < Y_BOMB) or (Y_RESUME <= y < 1972.0)
    if hard and tw: park(ST['twin'], ['a', 'b'] if y < 1966. else ['b'], .7)
    else: grass(ST['twin'], SPOTS_TWIN, tw, .65, key='twin')
    if 1966.0 <= y < 2001.0: park(ST['tprop'], ['a', 'b'] if y >= 1972. and y < 1996.7 else ['a'], .7, 90)
    else:
        for e in ST['tprop']: place(e, on=False)
    refs = [] if y < 1996.7 else ['b'] if y < Y_APRON_2005[1] else ['1', '2', '3'] if y < Y_APRON2_W[1] else ['18', '16', '14', '17', '15', '13', '11', '10']+(['22', '21', '20', '19'] if y >= Y_APRON2_E[1] else [])
    occ = park(ST['jets'], refs, .65)
    for i, e in enumerate(ST['svc']):
        if i < len(occ) and hsh('svc', occ[i], f//28) < .8: a, b_ = STAND[occ[i]]; place(e, b_[0], b_[1], heading(a, b_))
        else: place(e, on=False)
    wide = ST['wide'][0]; on = SHOW_LONG_HAUL and y >= Y_EXT[1]+.2             # FORECAST: one long-haul twin lined up on the new threshold
    place(wide, *ex.w(70), ex.ang-math.pi/2, on)
    # ---- apron buses: terminal doors <-> aircraft, jumping every five frames
    buses = y >= Y_BUSES and bool(occ); dy = 0. if y >= Y_ARCADE[1] else -8. if y >= Y_ARCADE[0] else EXT_BACK-9.-BUS_DOORS[0][1]
    for i, e in enumerate(ST['bus']):
        if not buses or i > len(occ): place(e, on=False); continue          # one stand served: two buses are enough
        ref = occ[(i+f//240) % len(occ)]; a, b_ = STAND[ref]; h = heading(a, b_); c, s_ = math.cos(h), math.sin(h)
        stop = (b_[0]+c*(-11)-s_*(-8), b_[1]+s_*(-11)+c*(-8)); door = (BUS_DOORS[i % 3][0], BUS_DOORS[i % 3][1]+dy)
        if ref in ('1', '2', '3', 'b'): road = BUS_WEST+[a]
        elif ref in ('19', '20', '21', '22'): road = BUS_ROAD[:5]+BUS_EAST+[a]
        else: road = BUS_ROAD+BUS_SPINE[:{'17': 1, '18': 1, '15': 2, '16': 2, '13': 3, '14': 3}.get(ref, 4)]+([(-223., -305.), a] if ref in ('10', '11') else [])
        # Buses wait at the doors for two thirds of a 25-second cycle, then run out to the aircraft and back, jumping every five frames.
        # The three are a third of a cycle apart, and the phase puts one at the west door for the opening shot and for the arcade's opening.
        ph = (f//5*5+(306, 506, 106)[i % 3]) % 600
        if ph < 400: p, ang = door, math.pi/2
        else:
            path = [(door[0], -11.)]+road+[stop]*3; n = len(path); u = 1-abs(2*(ph-400)/200-1); j = min(n-1, int(u*n))
            p = path[j]; q = path[min(j+1, n-1)] if path[min(j+1, n-1)] != p else path[max(j-1, 0)]
            ang = h if j >= n-3 else heading(p, q) if p != q else 0.
        place(e, p[0], p[1], ang)
    for i, e in enumerate(ST['car']):
        on = y >= 1997. and hsh('car', i, f//9) < .7; k = hsh('carp', i, f//9)
        if on and y >= Y_APRON2_W[1] and i == 0: p, a = _along(BUS_ROAD, k*seg_len(BUS_ROAD)); place(e, p[0]+3, p[1]+3, a-math.pi/2)
        elif on: place(e, 270+k*130, -84-hsh('cy', i, f//9)*40, 1.5)
        else: place(e, on=False)
