"""The 2023-24 north extension of the departures terminal: a glazed two-storey volume, then the arcade of yellow
columns with trussed fins rising bay by bay, the canopy, its lights, and the work front that builds it.

Round 2 (22 December 2026). Every dimension comes from the arcade constants at the top of lib.py; nothing here is a
literal height or offset of the old 15 m arcade. Finding ids (A1 to A14) are those of research/round2/buildings_now.md.
  SEEN in photographs: fin form and the 0.34 H touching point (A1, A2), expanded-metal infill on trusses with ringed
    columns (A5), wall layout (A6), yellow flat soffit and plain pale fascia (A7), one white fixture per column (A8),
    pointed east roof, leaning pale wall, dark recess in the narrow bay (A9), the yellow (change 14).
  READ: roof outline (OSM way w175699273, A13), fibre-cement and curtain wall (A10), solar panels on the roof (A11),
    works start 20 June 2023, opening early June 2024.
  ESTIMATE: absolute scale and the count of 23 columns (A3, A4), the west end, the roof top, the interior, door size,
    the order of assembly, the crane, scaffold and crew (imagined).
Occupies x from X_TIP to X_ROOF_W, y from the fascia Y_EDGE to its back wall EXT_BACK (+0.2).
"""
from lib import *
Y_START, Y_BOX, Y_WAVE0, Y_WAVE1, Y_OPEN = 2023.46, 2023.70, 2023.68, 2024.40, 2024.43   # works start 20 Jun 2023 (READ); opening early Jun 2024 (READ); box and wave dates illustrative
# ---------------------------------------------------------------- derived dimensions (all from lib)
Y_BACK = EXT_BACK+.2
FASCIA = .07*H_COL                 # fascia depth 0.07 H (A2, SEEN)
ROOF_T = FASCIA-.11                # roof surface above the soffit; the coping stands 0.11 m above it
Y_LAMP = Y_EDGE+(Y_COL-Y_EDGE)/3   # soffit fixtures one third of the way back from fascia to column, about 1.4 m (A8, SEEN)
HTOP = H_COL-.45                   # top of the fins
E0 = .045                          # fin width at the soffit as a fraction of the half bay: narrow (A1)
LEVELS = [H_NODE/3, 2*H_NODE/3, H_NODE-.05]+[H_NODE+(HTOP-H_NODE)*k/6 for k in range(1, 6)]   # 8 truss horizontals (A5: 7 to 8)
NARROW = 2                         # the narrow finless bay is between cols[2] and cols[3] (A2)
Z_F1 = Z_SILL-.3                   # first floor level (ESTIMATE: sill 0.3 m above the floor)
Z_MID = (Z_SILL+Z_HEAD)/2          # upper glazing is two panes high (A6)
MULL = .19*BAY                     # mullions every 0.19 bay, not aligned with the columns (A6)
DOOR_W, DOOR_H = 2.3, 2.6          # gate door pair, about 0.88 as wide as tall (A3); metres are an ESTIMATE
RX0, RX1, RDEPTH = cols[NARROW]+.45, cols[NARROW+1]-.45, 5.0   # the open recess in the narrow bay (A9); depth ESTIMATE
XI0, XI1 = ROOF_E[0]+.7, roof_xw(EXT_BACK)-.7                  # x range where the interior runs the full depth
T0, STEP = .6, .27
NB = len(cols)
def tb_(i): return T0+i*STEP
T_DONE = tb_(NB-1)+2.3
E_SPOT, E_FILL = 1600., 260.       # W: the real downlight per column, and a hidden stand-in for light bounced off the apron
ANIM, BOX, PEOPLE, LAMPS, UPS, CREW, SOLAR = [], [], [], [], [], [], []
CR = None
_BOXF = [(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]

def wall_xe(y):
    """x of the foot of the east wall at y: it leans out to the roof edge at the glass line and is upright from ROOF_E south."""
    if y <= ROOF_E[1]: return X0+(ROOF_E[0]+.1-X0)*(y-Y_WALL)/(ROOF_E[1]-Y_WALL)
    return roof_xe(y)+.1
def wall_xw(y): return roof_xw(y)-.3
def u_out(z):
    """Fin width at height z as a fraction of the half bay (A1): narrow at the soffit, a hollow flare down to the
    widest point where neighbours touch (H_NODE), then a domed return to the column foot, so the opening below is a pointed arch."""
    if z >= HTOP: return E0
    if z >= H_NODE: return E0+(1-E0)*(1-(z-H_NODE)/(HTOP-H_NODE))**2.0
    return max(.03, (z/H_NODE)**2.4)                                # the two arcs meet at about 120 degrees, as in an equilateral pointed arch
def slab(b, p, q, z0, z1, t=.06, inside=None, off=0.):
    """A vertical slab of thickness t between plan points p and q. With inside (a plan point), off moves it toward that side."""
    p, q = V((p[0], p[1], 0)), V((q[0], q[1], 0)); d = (q-p).normalized(); n = V((-d.y, d.x, 0))
    if inside is not None and n.dot(V((inside[0], inside[1], 0))-p) < 0: n = -n
    c = [p+n*(off-t/2), q+n*(off-t/2), q+n*(off+t/2), p+n*(off+t/2)]
    b.add([(k.x, k.y, z0) for k in c]+[(k.x, k.y, z1) for k in c], _BOXF)
def prism(b, pts, z0, z1): b.loft([[(px, py, z0) for px, py in pts], [(px, py, z1) for px, py in pts]])

def build(ctx):
    global CR
    rng = random.Random(11)                                            # own stream: the geometry does not depend on which modules were built first
    IN = (70., 25.)                                                    # a point inside the roof, to orient edge slabs
    # ---------------------------------------------------------------- 1. columns and trussed fins, one object set per column
    def wing(st, ms, cx, side, half):
        P = lambda z, u: V((cx+side*u*half, Y_COL+u*RECESS, z))        # fins fold back toward the glass in plan (A1)
        zs = list(np.linspace(.15, H_NODE, 15))+list(np.linspace(H_NODE, HTOP, 17))[1:]
        L = math.hypot(half, RECESS); nrm = V((-side*RECESS, half, 0)).normalized()
        edge = [P(z, u_out(z)) for z in zs]
        for a, b in zip(edge, edge[1:]): st.beam(a, b, .13, .17, nrm)                       # edge chord, rectangular hollow section
        off = nrm*.09                                                                       # expanded metal on the glass side of the truss
        for z0, z1 in zip(zs, zs[1:]):
            w0, w1 = u_out(z0), u_out(z1)
            ms.quad(P(z0, .03)+off, P(z0, w0)+off, P(z1, w1)+off, P(z1, .03)+off, [(0, z0), (w0*L, z0), (w1*L, z1), (0, z1)])
        for z in LEVELS: st.beam(P(z, .02), P(z, u_out(z)), .11, .11, nrm)                  # horizontals
        for i, (a, b) in enumerate(zip(LEVELS, LEVELS[1:])):                                # single diagonals (A5)
            if i % 2 == 0: st.beam(P(a, u_out(a)), P(b, .02), .09, .09, nrm)
            else: st.beam(P(a, .02), P(b, u_out(b)), .09, .09, nrm)
    def seg(i):
        """East and west limits of canopy segment i as functions of y; the end segments follow the mapped diagonal roof edges."""
        a, b = edges[i], edges[i+1]
        return ((lambda y: roof_xe(y)+.1) if i == 0 else (lambda y, a=a: a+.004)), ((lambda y: roof_xw(y)-.1) if i == NB-1 else (lambda y, b=b: b-.004))
    edges = [X_TIP]+[(a+b)/2 for a, b in zip(cols, cols[1:])]+[X_ROOF_W]
    for i, cx in enumerate(cols):
        tb = Batch('Column %02d' % i, 'steel', True); st = Batch('Arch steel %02d' % i, 'steel'); ms = Batch('Arch mesh %02d' % i, 'mesh')
        tb.tube((cx, Y_COL, 0), (cx, Y_COL, H_COL+.02), .2, n=24); tb.tube((cx, Y_COL, 0), (cx, Y_COL, .05), .42, n=24)
        for z in LEVELS: tb.tube((cx, Y_COL, z-.05), (cx, Y_COL, z+.05), .265, n=20)        # bolted ring at every truss level (A5)
        tb.tube((cx, Y_COL, H_COL-.12), (cx, Y_COL, H_COL+.02), .36, n=24)
        if i > 0 and i != NARROW+1: wing(st, ms, cx, -1, BAY/2)                            # no fins in the narrow bay (A2); none outside the end columns (not established)
        if i < NB-1 and i != NARROW: wing(st, ms, cx, 1, BAY/2)
        ANIM.append((tb.done(), 'col', i)); ANIM.append((st.done(), 'wing', i)); ANIM.append((ms.done(), 'mesh', i))
        if i % 4 == 1:                                                                      # a small camera on some columns at about 0.87 H (A5)
            cm = Batch('Column camera %02d' % i, 'dark'); z = .87*H_COL
            cm.box((cx-.03, Y_COL-.42, z), (cx+.03, Y_COL-.18, z+.04)); cm.box((cx-.07, Y_COL-.52, z-.16), (cx+.07, Y_COL-.3, z)); ANIM.append((cm.done(), 'lamp', i))
        # canopy segment carried by this column: slides out from the wall line once the fins stand
        ea, eb = seg(i); so = Batch('Soffit %02d' % i, 'soffit'); fa = Batch('Fascia %02d' % i, 'fascia'); core = Batch('Canopy core %02d' % i, 'joint'); rt = Batch('Canopy roof %02d' % i, 'roof'); lm = Batch('Downlight %02d' % i, 'spot')
        nx, ny = max(2, round((edges[i+1]-edges[i])/3.2)), 8                                # rectangular yellow panels, long side parallel to the front (A7)
        for p in range(nx):
            for q in range(ny):
                t = rng.uniform(-.0025, .0025); pts = []
                for k, (s_, t_) in enumerate(((p/nx, q/ny), (p/nx, (q+1)/ny), ((p+1)/nx, (q+1)/ny), ((p+1)/nx, q/ny))):
                    yy = Y_EDGE+.04+(Y_WALL-Y_EDGE-.04)*t_+(.011 if k in (0, 3) else -.011); x0, x1 = ea(yy), eb(yy)
                    pts.append((x0+(x1-x0)*s_+(.011 if k < 2 else -.011), yy, H_COL+(t if k % 2 == 0 else -t)))
                so.add(pts, [(0, 1, 2, 3)])
        y0 = Y_EDGE+.05; ring = [(ea(y0), y0), (eb(y0), y0), (eb(Y_WALL), Y_WALL), (ea(Y_WALL), Y_WALL)]
        prism(core, ring, H_COL+.03, H_COL+ROOF_T-.02); rt.ngon([(px, py, H_COL+ROOF_T) for px, py in ring])
        a0, b0 = (X_TIP if i == 0 else edges[i]), (X_ROOF_W if i == NB-1 else edges[i+1]); k = max(1, round((b0-a0)/3.2))
        for j in range(k):                                                                  # plain pale band with a thin coping, square edge (A7)
            p, q = a0+(b0-a0)*j/k, a0+(b0-a0)*(j+1)/k
            fa.box((p+.008, Y_EDGE-.03, H_COL-.02), (q-.008, Y_EDGE+.03, H_COL+FASCIA-.08)); fa.box((p+.008, Y_EDGE-.06, H_COL+FASCIA-.08), (q-.008, Y_EDGE+.25, H_COL+FASCIA))
        for ok, fx_ in ((i == 0, roof_xe), (i == NB-1, roof_xw)):                           # the diagonal roof edges of the two end segments
            if ok:
                p, q = (fx_(Y_EDGE), Y_EDGE), (fx_(Y_WALL), Y_WALL)
                slab(fa, p, q, H_COL-.02, H_COL+FASCIA-.08, .06, IN); slab(fa, p, q, H_COL+FASCIA-.08, H_COL+FASCIA, .3, IN, .12)
        core.tube((cx, Y_LAMP, H_COL-.14), (cx, Y_LAMP, H_COL+.02), .1, n=16); lm.tube((cx, Y_LAMP, H_COL-.19), (cx, Y_LAMP, H_COL-.141), .085, n=16)   # one small fixture per column (A8)
        pv = (0, Y_WALL, 0)
        for bt in (so, fa, core, rt): ANIM.append((bt.done(pivot=pv), 'canopy', i))
        ANIM.append((lm.done(), 'lamp', i))

    # ---------------------------------------------------------------- 2. roof over the building (the top is not seen in any photograph: kept plain)
    rf = Batch('Roof', 'roof'); fa = Batch('Roof edge', 'fascia'); jt0 = Batch('Roof core', 'joint'); pvb = Batch('Solar panels', 'pv')
    E1, E2, W1, W2 = (roof_xe(Y_WALL), Y_WALL), (roof_xe(Y_BACK), Y_BACK), (roof_xw(Y_WALL), Y_WALL), (roof_xw(Y_BACK), Y_BACK)
    prism(jt0, [(E1[0]+.1, Y_WALL), (W1[0]-.1, Y_WALL), (W2[0]-.1, Y_BACK), (E2[0]+.1, Y_BACK), (ROOF_E[0]+.1, ROOF_E[1])], H_COL+.03, H_COL+ROOF_T-.02)
    rf.ngon([(px, py, H_COL+ROOF_T) for px, py in (E1, W1, W2, E2, ROOF_E)])
    for p, q in ((E1, ROOF_E), (ROOF_E, E2), (W1, W2), (E2, W2)):
        slab(fa, p, q, H_COL-.02, H_COL+FASCIA-.08, .06, IN); slab(fa, p, q, H_COL+FASCIA-.08, H_COL+FASCIA, .3, IN, .12)
    zp = H_COL+ROOF_T+.12                                                # about 200 of the "about 270" panels (A11, READ); layout ESTIMATE
    for r in range(4):
        for g in range(5):
            for k in range(10):
                xa = 24+g*22+k*1.1; ya = Y_WALL+4+r*3.2
                pvb.quad((xa+.015, ya, zp+.33), (xa+1.085, ya, zp+.33), (xa+1.085, ya+1.87, zp), (xa+.015, ya+1.87, zp))
    BOX.extend(b.done() for b in (rf, fa, jt0)); SOLAR.append(pvb.done())

    # ---------------------------------------------------------------- 3. curtain wall on Y_WALL (A6): glazing, pale band, glazing two panes high, pale band
    gl = Batch('Glass', 'glass'); fr = Batch('Mullions', 'frame'); jt = Batch('Joints', 'joint'); fx = Batch('Fixtures', 'chrome'); cl = Batch('Cladding', 'clad'); dr = Batch('Gate doors', 'frame')
    def pane(xa, xb, z0, z1, y=Y_WALL+.06):
        j = lambda: rng.uniform(-.006, .006); gl.quad((xa, y+j(), z0), (xb, y+j(), z0), (xb, y+j(), z1), (xa, y+j(), z1))
    nm = round((X1-X0)/MULL); xs = [X0+(X1-X0)*i/nm for i in range(nm+1)]
    def clad_row(z0, z1, every):
        for a, b in zip(xs[::every], xs[every::every]+([X1] if nm % every else [])): cl.box((a+.008, Y_WALL-.05, z0+.008), (b-.008, Y_WALL, z1-.008))
    jt.box((X0+.02, Y_WALL+.005, Z_G), (X1-.02, Y_WALL+.12, Z_SILL)); jt.box((X0+.02, Y_WALL+.005, Z_HEAD), (X1-.02, Y_WALL+.12, H_COL))
    zb = (Z_G+Z_SILL)/2; clad_row(Z_G, zb, 2); clad_row(zb, Z_SILL, 2); clad_row(Z_HEAD, H_COL, 2)
    for a, b in zip(xs, xs[1:]): pane(a, b, Z_SILL, Z_MID); pane(a, b, Z_MID, Z_HEAD)
    for a in xs: fr.box((a-.03, Y_WALL-.03, Z_SILL), (a+.03, Y_WALL+.17, Z_HEAD))
    for z in (Z_SILL, Z_MID, Z_HEAD): fr.box((X0, Y_WALL-.02, z-.03), (X1, Y_WALL+.17, z+.03))
    z = Z_MID+.22
    while z < Z_HEAD-.1: fr.box((X0, Y_WALL-.045, z-.012), (X1, Y_WALL+.03, z+.012)); z += .21      # fine louvre lines in the top row
    # ground storey: one double sliding door per arch, an open recess in the narrow bay
    doors = [(cols[i]+cols[i+1])/2 for i in range(NB-1) if i != NARROW]
    jambs = {round(d+s_*DOOR_W/2, 4) for d in doors for s_ in (-1, 1)}
    blocked = lambda q: RX0-.15 < q < RX1+.15 or any(abs(q-d) < DOOR_W/2+.12 for d in doors)
    gx = sorted([q for q in xs if not blocked(q)]+[RX0, RX1]+list(jambs))
    for a, b in zip(gx, gx[1:]):
        if a == RX0 and b == RX1: continue                                                 # unglazed
        door = round(a, 4) in jambs and round(b, 4) in jambs and b-a > DOOR_W-.01
        pane(a, b, .02 if door else .12, Z_G); fr.box((a, Y_WALL-.02, Z_G-.06), (b, Y_WALL+.17, Z_G))
        if door:
            d = (a+b)/2; dr.box((a-.1, Y_WALL-.16, DOOR_H), (b+.1, Y_WALL+.2, DOOR_H+.28)); dr.box((d-.04, Y_WALL-.06, 0), (d+.04, Y_WALL+.1, DOOR_H))
            for s_ in (a, b-.07): dr.box((s_, Y_WALL-.06, 0), (s_+.07, Y_WALL+.1, DOOR_H))
            dr.box((a, Y_WALL-.06, 0), (b, Y_WALL+.1, .05))
        else: fr.box((a, Y_WALL-.02, 0), (b, Y_WALL+.17, .12)); fr.box((a, Y_WALL-.02, DOOR_H+.1), (b, Y_WALL+.17, DOOR_H+.16))
    for a in gx: fr.box((a-.035, Y_WALL-.03, 0), (a+.035, Y_WALL+.17, Z_G))
    rc = Batch('Recess', 'recess'); dl = Batch('Recess downlights', 'downl'); rl = Batch('Recess rail', 'steel')          # A9: dark, unglazed, ceiling downlights, a yellow rail
    rc.box((RX0-.15, Y_WALL+.01, 0), (RX0, Y_WALL+RDEPTH, Z_G-.07)); rc.box((RX1, Y_WALL+.01, 0), (RX1+.15, Y_WALL+RDEPTH, Z_G-.07)); rc.box((RX0-.15, Y_WALL+RDEPTH, 0), (RX1+.15, Y_WALL+RDEPTH+.15, Z_G-.07))
    rc.box((RX0, Y_WALL+.01, Z_G-.07), (RX1, Y_WALL+RDEPTH, Z_G-.02)); rc.box((RX0, Y_WALL+.01, .021), (RX1, Y_WALL+RDEPTH, .03))
    for qx in (RX0+(RX1-RX0)*.27, RX0+(RX1-RX0)*.73):
        for qy in (1.0, 2.5, 4.0): dl.tube((qx, Y_WALL+qy, Z_G-.085), (qx, Y_WALL+qy, Z_G-.071), .09, n=12)
    for z in (.55, 1.05): rl.tube((RX0, Y_WALL+.6, z), (RX1, Y_WALL+.6, z), .028, n=10)
    for k in range(4): qx = RX0+.06+(RX1-RX0-.12)*k/3; rl.tube((qx, Y_WALL+.6, .03), (qx, Y_WALL+.6, 1.05), .028, n=10)
    # east end (A9): the wall leans out to meet the diagonal roof edge; west end (not seen): a plain upright wall under the mapped edge
    def ruled(B, T, nu, nv, inward):
        P = lambda t, v: (B(t)[0]+(T(t)[0]-B(t)[0])*v, B(t)[1]+(T(t)[1]-B(t)[1])*v, H_COL*v)
        eu, ev = .012/max(1e-3, math.dist(B(0), B(1))), .012/H_COL
        for i in range(nu):
            for j in range(nv): cl.quad(P(i/nu+eu, j/nv+ev), P((i+1)/nu-eu, j/nv+ev), P((i+1)/nu-eu, (j+1)/nv-ev), P(i/nu+eu, (j+1)/nv-ev))
            jt.quad(*[(px+inward, py, pz) for px, py, pz in (P(i/nu, 0), P((i+1)/nu, 0), P((i+1)/nu, 1), P(i/nu, 1))])
    lerp = lambda p, q: (lambda t: (p[0]+(q[0]-p[0])*t, p[1]+(q[1]-p[1])*t))
    S_E = (ROOF_E[0]+.1, ROOF_E[1]); xt = roof_xe(Y_WALL)+.1
    ruled(lerp((X0, Y_WALL), S_E), lerp((xt, Y_WALL), S_E), 9, 5, .05)
    ruled(lerp(S_E, (wall_xe(Y_BACK), Y_BACK)), lerp(S_E, (wall_xe(Y_BACK), Y_BACK)), 3, 5, .05)
    ruled(lerp((X1, Y_WALL), (wall_xw(Y_BACK), Y_BACK)), lerp((X1, Y_WALL), (wall_xw(Y_BACK), Y_BACK)), 11, 5, -.05)
    for j in range(5):                                                                     # the pale cheek between the glass wall and the leaning wall
        z0, z1 = H_COL*j/5+.008, H_COL*(j+1)/5-.008; xl = lambda z: X0-(X0-xt)*z/H_COL
        cl.quad((xl(z0)+.012, Y_WALL-.05, z0), (X0-.045, Y_WALL-.05, z0), (X0-.045, Y_WALL-.05, z1), (xl(z1)+.012, Y_WALL-.05, z1))
    jt.ngon([(X0, Y_WALL-.01, 0), (X0, Y_WALL-.01, H_COL), (xt, Y_WALL-.01, H_COL)])

    # ---------------------------------------------------------------- 4. interior seen through the glass (ESTIMATE throughout; only "stairs behind the doors" and a neutral white light are seen)
    iw = Batch('Interior white', 'int_w'); fl = Batch('Interior floors', 'floor'); ce = Batch('Interior ceilings', 'ceil'); la = Batch('Ceiling lights', 'lamp'); seat = Batch('Seating', 'seat'); pav = Batch('Arcade paving', 'apron')
    G = [(X0+.1, Y_WALL+.2), (X1-.1, Y_WALL+.2), (wall_xw(EXT_BACK)-.1, EXT_BACK), (wall_xe(EXT_BACK)+.1, EXT_BACK), (S_E[0]+.1, S_E[1])]
    prism(fl, G, -.05, .02); prism(fl, G, Z_F1-.2, Z_F1); prism(ce, G, Z_G, Z_G+.15); prism(ce, G, Z_HEAD, Z_HEAD+.15)
    prism(pav, [(X_TIP-1, Y_EDGE-.2), (X_ROOF_W+1, Y_EDGE-.2), (X_ROOF_W+1, Y_WALL+.2), (X_TIP-1, Y_WALL+.2)], -.03, .012)
    q = XI0
    while q < XI1: ce.box((q, Y_WALL+.25, Z_HEAD-.17), (q+.05, EXT_BACK, Z_HEAD)); q += 1.2      # open grid baffles
    iw.box((wall_xe(EXT_BACK), EXT_BACK, 0), (wall_xw(EXT_BACK), Y_BACK, H_COL+.03))
    for cx in cols:
        if XI0 < cx < XI1:
            for yy in (Y_WALL+6, Y_WALL+12): iw.tube((cx, yy, 0), (cx, yy, Z_HEAD), .22, n=12)
    for i in range(NB-1):
        cx = (cols[i]+cols[i+1])/2
        if cx < XI0+1.5 or cx > XI1-1.5: continue
        for dx in (-1.6, 1.6):
            for yy in (2, 6.5, 11, 15.5): la.box((cx+dx-.62, Y_WALL+yy-.15, Z_HEAD-.22), (cx+dx+.62, Y_WALL+yy+.15, Z_HEAD-.19))
            if i != NARROW:
                for yy in (2.5, 8, 13.5): la.box((cx+dx-.62, Y_WALL+yy-.15, Z_G-.05), (cx+dx+.62, Y_WALL+yy+.15, Z_G-.02))
        if i == NARROW: continue
        for yy in (Y_WALL+4.6, Y_WALL+7.4):                                                # two rows of six seats upstairs, clear of the stair
            for k in range(6):
                sx = cols[i]+.7+k*.62; seat.box((sx, yy, Z_F1+.42), (sx+.54, yy+.5, Z_F1+.48)); seat.box((sx, yy+.48, Z_F1+.48), (sx+.54, yy+.54, Z_F1+.95))
            fx.box((cols[i]+.7, yy+.2, Z_F1+.3), (cols[i]+4.36, yy+.27, Z_F1+.4))
            for k in (.9, 4.0): fx.box((cols[i]+k, yy+.1, Z_F1), (cols[i]+k+.06, yy+.45, Z_F1+.35))
    NS = 24                                                                                # a stair from the gate floor down to each ground-floor door (A6: stairs visible behind)
    for d in doors:
        sx = d+1.9
        for k in range(NS): iw.box((sx-.75, Y_WALL+3.2+k*.3, (k+1)*Z_F1/NS-.06), (sx+.75, Y_WALL+3.5+k*.3, (k+1)*Z_F1/NS))
        for s_ in (-.79, .79):
            iw.beam((sx+s_, Y_WALL+3.2, .08), (sx+s_, Y_WALL+3.2+NS*.3, Z_F1+.08), .06, .3); fx.beam((sx+s_, Y_WALL+3.2, 1.05), (sx+s_, Y_WALL+3.2+NS*.3, Z_F1+1.05), .05)
    fx.box((X0+.3, Y_WALL+.5, Z_F1+1.05), (X1-.3, Y_WALL+.55, Z_F1+1.1))                    # rail along the glass upstairs

    PP = Batch('People inside', 'person', True); HV = Batch('Crew vests inside', 'hiviz', True); SK = Batch('Heads inside', 'skin', True)
    bays = [k for k in range(NB-1) if k != NARROW and cols[k] > XI0]
    for i in range(46):
        c = rng.choice(bays); person(PP, HV, SK, cols[c]+rng.uniform(.6, BAY-.6), Y_WALL+rng.choice([1.3, 2.2, 3.3, 9, 10.5]), Z_F1, rng.uniform(0, 6.28), h=rng.uniform(1.58, 1.88))
    for i in range(16):
        d = rng.choice(doors[1:]); person(PP, HV, SK, d+rng.uniform(-2.6, .9), Y_WALL+rng.uniform(1.2, 3), .02, rng.uniform(0, 6.28), h=rng.uniform(1.6, 1.86))
    PEOPLE.extend(b.done() for b in (PP, HV, SK))
    LAMPS.extend([la.done(), dl.done()])
    BOX.extend(b.done() for b in (jt, fx, gl, fr, cl, dr, rc, rl, iw, fl, ce, seat, pav))

    # ---------------------------------------------------------------- 5. the work front (imagined): mobile crane on the service road, scaffold tower, crew
    CR = group('Work front'); yc = Y_COL; ztip = H_COL+6.5; zs_ = H_COL-.6
    cw_ = Batch('Crane body', 'crane'); cb_ = Batch('Crane boom', 'boom'); ct = Batch('Crane tyres', 'dark', True); sc = Batch('Scaffold', 'scaf'); cg = Batch('Crane glass', 'glass')
    cw_.box((-5.6, yc-12.6, .95), (5.6, yc-10.0, 2.0)); cw_.box((3.6, yc-12.5, 2.0), (5.5, yc-10.1, 3.5)); cw_.box((-3.4, yc-12.7, 2.0), (1.0, yc-9.9, 3.4)); cw_.box((-5.5, yc-12.2, 2.0), (-3.5, yc-10.4, 2.9))
    cg.quad((5.52, yc-12.3, 2.5), (5.52, yc-10.3, 2.5), (5.52, yc-10.3, 3.4), (5.52, yc-12.3, 3.4))
    for xx in (-4.4, -2.9, 2.2, 3.8):
        for yy in (yc-12.75, yc-10.25): ct.tube((xx, yy, .6), (xx, yy+.4, .6), .6, n=22)
    for xx in (-5.0, 4.9):
        for yy in (yc-14.4, yc-8.2): cw_.box((xx-.25, min(yy, yc-11.3), .75), (xx+.25, max(yy, yc-11.3), 1.0)); cw_.box((xx-.45, yy-.45, 0), (xx+.45, yy+.45, .12)); sc.tube((xx, yy, .1), (xx, yy, .8), .09, n=10)
    foot = V((-1.2, yc-11.3, 3.2)); tip = V((1.2, yc-1.2, ztip)); cb_.beam(foot, tip, .75, .85, V((1, 0, 0))); cb_.beam(foot+V((0, 0, .05)), foot.lerp(tip, .45), .95, 1.05, V((1, 0, 0)))
    sc.beam(tip, (tip.x, tip.y, H_COL+1.6), .035); cb_.box((tip.x-.22, tip.y-.12, H_COL+1.2), (tip.x+.22, tip.y+.12, H_COL+1.6))
    for gx_ in (-13.2, -10.8):                                                             # scaffold tower two bays behind the crane, between fascia and columns
        for gy in (yc-3.4, yc-1.2): sc.tube((gx_, gy, 0), (gx_, gy, zs_), .03, n=8)
    decks = [float(z) for z in np.arange(2.0, zs_+.05, 2.0)]
    for z in decks:
        sc.beam((-13.2, yc-3.4, z), (-10.8, yc-3.4, z), .05); sc.beam((-13.2, yc-1.2, z), (-10.8, yc-1.2, z), .05); sc.beam((-13.2, yc-3.4, z), (-13.2, yc-1.2, z), .05); sc.beam((-10.8, yc-3.4, z), (-10.8, yc-1.2, z), .05)
        sc.beam((-13.2, yc-3.4, z-2), (-10.8, yc-3.4, z), .035); sc.box((-13.2, yc-3.4, z-.04), (-10.8, yc-1.2, z))
    attach(CR, cw_.done(), cb_.done(), ct.done(), sc.done(), cg.done())
    low = [z for z in decks if z <= H_COL-2.6]                                             # decks a figure can stand on under the soffit
    for g in range(3):
        pp, hv, sk = Batch('Crew %d' % g, 'person', True), Batch('Crew vest %d' % g, 'hiviz', True), Batch('Crew head %d' % g, 'skin', True); rg = random.Random(40+g)
        for k in range(7): person(pp, hv, sk, rg.uniform(-16, 8), rg.uniform(yc-8.2, yc-1.5), .012, rg.uniform(0, 6.28), True, rg.uniform(1.68, 1.86), .2)
        person(pp, hv, sk, -12+rg.uniform(-.6, .6), yc-2.3, low[(len(low)*2//3, len(low)-1, 1)[g]], 1.6, True, 1.78, .1)
        objs = [b.done() for b in (pp, hv, sk)]; attach(CR, *objs); CREW.append(objs)

    # ---------------------------------------------------------------- 6. light: one white downlight per column (A8), paired with its fixture; no strips, no uplights
    for i, cx in enumerate(cols):
        d = bpy.data.lights.new('Apron bounce %02d' % i, 'AREA'); d.energy = E_FILL; d.size = 3.2; d.color = (1, .93, .84); o = bpy.data.objects.new('Apron bounce %02d' % i, d); S.collection.objects.link(o)
        o.location = (cx, Y_EDGE-3.0, .35); o.rotation_euler = (math.radians(158), 0, 0); o.visible_camera = False; o.visible_glossy = False; UPS.append(d)   # invisible: stands in for light bounced off the apron slab
        p = bpy.data.lights.new('Downlight %02d' % i, 'SPOT'); p.energy = E_SPOT; p.spot_size = math.radians(96); p.spot_blend = .7; p.color = (1, .91, .79); p.shadow_soft_size = .08
        q = bpy.data.objects.new('Downlight %02d' % i, p); S.collection.objects.link(q); q.location = (cx, Y_LAMP, H_COL-.2); UPS.append(p)

def apply(ctx, f):
    y = ctx.year(f)
    box = ramp(y, Y_START, Y_BOX)                                      # the glazed volume rises first
    for o in BOX:
        o.scale = (1, 1, max(.002, box)); o.hide_render = o.hide_viewport = y <= Y_START
    show(LAMPS, y >= Y_BOX); show(PEOPLE, y >= Y_OPEN); show(SOLAR, y >= Y_OPEN)
    t = (y-Y_WAVE0)/(Y_WAVE1-Y_WAVE0)*T_DONE                           # the build wave, in its own seconds, east to west
    for o, kind, i in ANIM:
        s = t-tb_(i)
        if kind == 'col': v = ease(s/.8); o.scale = (1, 1, max(.002, v)); hide = s <= 0
        elif kind == 'wing': v = ease((s-.5)/.9); o.scale = (1, 1, max(.002, v)); hide = s <= .5
        elif kind == 'mesh': v = ease((s-1.1)/.5); o.scale = (1, 1, max(.002, v)); hide = s <= 1.1
        elif kind == 'canopy': v = ease((s-1.3)/.7); o.scale = (1, max(.002, v), 1); hide = s <= 1.3
        else: hide = s <= 2.0
        o.hide_render = o.hide_viewport = hide
    for j, d in enumerate(UPS):
        d.energy = (E_FILL if j % 2 == 0 else E_SPOT)*ease((t-tb_(j//2)-2.0)/.35)
    working = 0 < t < T_DONE+.6
    fi = (t-T0)/STEP+1.6
    cx = float(np.interp(fi, range(NB), cols)) if fi < NB-1 else cols[-1]+(fi-NB+1)*BAY*3.2
    CR.location = (cx, 0, 0)
    for o in CR.children: o.hide_render = o.hide_viewport = not working
    for g, objs in enumerate(CREW):
        show(objs, working and (f//3) % 3 == g)                        # the crew flickers every 3 frames
