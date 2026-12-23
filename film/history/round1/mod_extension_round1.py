"""The 2023-24 north extension of the departures terminal: new glazed volume, then the arcade of yellow
columns and folded steel arches rising bay by bay, canopy, lights, and the work front that builds it.
Dates: works start 20 June 2023 (airport press conference), opening early June 2024. The order of assembly,
the crane, scaffold and crew are imagined. Heights and bay spacing are estimates from published photographs.
Occupies x from -3.7 to 147.3, y from the canopy edge -4.2 to its back wall EXT_BACK.
"""
from lib import *
Y_START, Y_BOX, Y_WAVE0, Y_WAVE1, Y_OPEN = 2023.46, 2023.70, 2023.68, 2024.40, 2024.43
Y_BACK = EXT_BACK+.2
T0, STEP = .6, .27
NB = len(cols)
def tb_(i): return T0+i*STEP
T_DONE = tb_(NB-1)+2.3
ANIM, BOX, PEOPLE, LAMPS, UPS, CREW = [], [], [], [], [], []
CR = None

def build(ctx):
    global CR, edges
    # ---------------------------------------------------------------- 1. columns and folded arch wings, one object set per bay
    def u_out(z):
        if z >= H_NODE: return .045 + .955*(1-(z-H_NODE)/(H_COL-.5-H_NODE))**1.55 if z < H_COL-.5 else .045
        return max(.045, 1-math.sqrt(max(0, 1-(z/H_NODE)**2)))
    def wing(st, ms, cx, side, half):
        P = lambda z, u: V((cx+side*u*half, u*RECESS, z))
        zs = list(np.linspace(.15, H_NODE, 26))+list(np.linspace(H_NODE, H_COL-.45, 30))[1:]
        edge = [P(z, u_out(z)) for z in zs]; L = math.hypot(half, RECESS)
        nrm = V((-side*RECESS, half, 0)).normalized()
        for a, b in zip(edge, edge[1:]): st.beam(a, b, .13, .17, nrm)
        for z0, z1 in zip(zs, zs[1:]):
            w0, w1 = u_out(z0), u_out(z1); off = nrm*.09
            ms.quad(P(z0,.03)+off, P(z0,w0)+off, P(z1,w1)+off, P(z1,.03)+off, [(0,z0),(w0*L,z0),(w1*L,z1),(0,z1)])
        lv = [1.3, 2.7, 4.2, H_NODE-.02, 7.9, 9.4, 10.9, 12.3]
        for z in lv: st.beam(P(z, .02), P(z, u_out(z)), .11, .11, nrm)
        for i, (a, b) in enumerate(zip(lv, lv[1:])):
            if i % 2 == 0: st.beam(P(a, u_out(a)), P(b, .02), .09, .09, nrm)
            else: st.beam(P(a, .02), P(b, u_out(b)), .09, .09, nrm)
        st.beam(P(4.2, .5*u_out(H_NODE)*.62), P(9.4, u_out(9.4)*.75), .08, .08, nrm)
        n = P(H_NODE, 1); st.beam(n, (n.x, Y_WALL, H_NODE+.1), .16, .2)
    def panels(so, xa, xb, ya, yb, nx, ny):
        for i in range(nx):
            for j in range(ny):
                a, b = xa+(xb-xa)*i/nx, xa+(xb-xa)*(i+1)/nx; c, d = ya+(yb-ya)*j/ny, ya+(yb-ya)*(j+1)/ny
                t = random.uniform(-.0025, .0025)
                so.add([(a+.011,c+.011,H_COL+t),(a+.011,d-.011,H_COL-t),(b-.011,d-.011,H_COL+t),(b-.011,c+.011,H_COL-t)], [(0,1,2,3)])
    edges = [CX0]+[(a+b)/2 for a, b in zip(cols, cols[1:])]+[CX1]
    for i, cx in enumerate(cols):
        tb = Batch('Column %02d' % i, 'steel', True); st = Batch('Arch steel %02d' % i, 'steel'); ms = Batch('Arch mesh %02d' % i, 'mesh')
        tb.tube((cx,0,0), (cx,0,H_COL), .2, n=28); tb.tube((cx,0,0), (cx,0,.05), .42, n=28)
        for z in (1.3, 2.7, 4.2, 6.28, 7.9, 9.4, 10.9, 12.3, 13.7): tb.tube((cx,0,z-.05), (cx,0,z+.05), .265, n=28)
        tb.tube((cx,0,H_COL-.12), (cx,0,H_COL), .38, n=28)
        if i > 0 and i != 3: wing(st, ms, cx, -1, BAY/2)
        if i < NB-1 and i != 2: wing(st, ms, cx, 1, BAY/2)
        ANIM.append((tb.done(), 'col', i)); ANIM.append((st.done(.012), 'wing', i)); ANIM.append((ms.done(), 'mesh', i))
        # canopy segment carried by this column: slides out from the wall line once the arch stands
        a, b = edges[i], edges[i+1]; so = Batch('Soffit %02d' % i, 'soffit'); fa = Batch('Fascia %02d' % i, 'fascia'); core = Batch('Canopy core %02d' % i, 'joint'); lm = Batch('Downlight %02d' % i, 'spot')
        core.box((a, Y_EDGE+.05, H_COL+.03), (b, Y_WALL, H_COL+.8)); panels(so, a, b, Y_EDGE, Y_WALL, max(2, round((b-a)/1.8)), 4)
        k = max(1, round((b-a)/3.6))
        for j in range(k):
            p, q = a+(b-a)*j/k, a+(b-a)*(j+1)/k
            fa.box((p+.008, Y_EDGE-.03, H_COL-.02), (q-.008, Y_EDGE+.02, H_COL+.62)); fa.box((p+.008, Y_EDGE-.07, H_COL+.63), (q-.008, Y_EDGE+.3, H_COL+.86))
        for xx, d, ok in ((CX0, -.03, i == 0), (CX1, .03, i == NB-1)):
            if ok: fa.box((min(xx,xx+d), Y_EDGE, H_COL-.02), (max(xx,xx+d), Y_WALL, H_COL+.86))
        lx = min(cx+BAY*.5, b-.4)
        core.tube((lx,-2.2,H_COL-.16), (lx,-2.2,H_COL), .085, n=20); lm.tube((lx,-2.2,H_COL-.165), (lx,-2.2,H_COL-.161), .07, n=20)
        pv = (0, Y_WALL, 0)
        for bt in (so, fa, core): ANIM.append((bt.done(pivot=pv), 'canopy', i))
        ANIM.append((lm.done(), 'lamp', i))
    # static roof over the building and the side returns
    rf = Batch('Roof', 'roof'); so = Batch('Side soffits', 'soffit'); fa = Batch('Side fascia', 'fascia'); jt0 = Batch('Roof core', 'joint')
    jt0.box((CX0+.05, Y_WALL, H_COL+.03), (CX1-.05, Y_BACK, H_COL+.8)); rf.box((CX0, Y_WALL, H_COL+.8), (CX1, Y_BACK, H_COL+.84))
    panels(so, CX0, X0, Y_WALL, Y_BACK, 2, 16); panels(so, X1, CX1, Y_WALL, Y_BACK, 2, 16)
    for xx, d in ((CX0, -.03), (CX1, .03)):
        for j in range(14):
            c, e = Y_WALL+(Y_BACK-Y_WALL)*j/14, Y_WALL+(Y_BACK-Y_WALL)*(j+1)/14
            fa.box((min(xx,xx+d), c+.008, H_COL-.02), (max(xx,xx+d), e-.008, H_COL+.86))
    for k in range(9): rf.box((12+k*15, 22, H_COL+.8), (16+k*15, 27, H_COL+2.4))
    BOX.extend(b.done() for b in (rf, so, fa, jt0))

    # ---------------------------------------------------------------- 3. curtain wall
    gl = Batch('Glass', 'glass'); fr = Batch('Mullions', 'frame'); jt = Batch('Joints', 'joint'); fx = Batch('Fixtures', 'chrome'); cl = Batch('Cladding', 'clad')
    def pane(x0, x1, z0, z1, y):
        j = lambda: random.uniform(-.006, .006)
        gl.quad((x0,y+j(),z0), (x1,y+j(),z0), (x1,y+j(),z1), (x0,y+j(),z1))
    def clad_row(z0, z1, w, y=Y_WALL-.05):
        n = round((X1-X0)/w)
        for i in range(n):
            a, b = X0+(X1-X0)*i/n, X0+(X1-X0)*(i+1)/n; cl.box((a+.008, y, z0+.008), (b-.008, y+.05, z1-.008))
    jt.box((X0+.02, Y_WALL+.0, Z_G), (X1-.02, Y_WALL+.12, Z_SILL)); jt.box((X0+.02, Y_WALL, Z_HEAD), (X1-.02, Y_WALL+.12, H_COL))
    clad_row(Z_HEAD, H_COL, 1.44); clad_row(Z_G, Z_SILL, 1.44)
    nm = round((X1-X0)/1.44); xs = [X0+(X1-X0)*i/nm for i in range(nm+1)]
    for a, b in zip(xs, xs[1:]):
        pane(a, b, Z_SILL, 10.9, Y_WALL+.06); pane(a, b, 10.9, Z_HEAD, Y_WALL+.06)
    for a in xs: fr.box((a-.03, Y_WALL-.03, Z_SILL), (a+.03, Y_WALL+.17, Z_HEAD))
    for z in (Z_SILL, 10.9, Z_HEAD): fr.box((X0, Y_WALL-.02, z-.03), (X1, Y_WALL+.17, z+.03))
    PASS = (2*BAY+.6, 3*BAY-.6+0)   # open passage between column groups
    doors = [cols[i]+BAY/2 for i in range(len(cols)-1) if i != 2 and i % 2 == 0]
    for a, b in zip(xs, xs[1:]):
        if a > PASS[0]-1.2 and b < PASS[1]+1.2: continue
        dd = any(abs((a+b)/2-d) < 1.45 for d in doors)
        pane(a, b, 3.1, Z_G, Y_WALL+.06); pane(a, b, .12, 3.1, Y_WALL+.06)
        fr.box((a-.035, Y_WALL-.03, 0), (a+.035, Y_WALL+.17, Z_G))
        fr.box((a, Y_WALL-.02, 3.05), (b, Y_WALL+.17, 3.13 if not dd else 3.35)); fr.box((a, Y_WALL-.02, 0), (b, Y_WALL+.17, .12))
    fr.box((X0, Y_WALL-.02, Z_G-.05), (X1, Y_WALL+.17, Z_G))
    # passage reveal
    iy = Batch('Interior yellow', 'int_y'); iw = Batch('Interior white', 'int_w'); fl = Batch('Interior floors', 'floor'); ce = Batch('Interior ceilings', 'ceil'); la = Batch('Ceiling lights', 'lamp')
    iy.box((PASS[0]-.9, Y_WALL, 0), (PASS[0]-.75, Y_WALL+14, Z_G)); iy.box((PASS[1]+.75, Y_WALL, 0), (PASS[1]+.9, Y_WALL+14, Z_G)); jt.box((PASS[0]-.8, Y_WALL+14, 0), (PASS[1]+.8, Y_WALL+14.1, Z_G))
    # side walls: cladding + strip glazing
    for xx, d in ((X0, -1), (X1, 1)):
        for j in range(10):
            c = Y_WALL+j*1.8
            for z0, z1 in ((0, 4.5), (4.5, 7.5), (13.7, 15)): cl.box((min(xx,xx+.05*d), c+.008, z0+.008), (max(xx,xx+.05*d), c+1.792, z1-.008))
            gl.quad((xx, c, 7.5), (xx, c+1.8, 7.5), (xx, c+1.8, 13.7), (xx, c, 13.7)); fr.box((xx-.05, c-.03, 7.5), (xx+.05, c+.03, 13.7))
        jt.box((xx-.02 if d > 0 else xx+.0, Y_WALL, 0), (xx if d > 0 else xx+.02, Y_BACK, Z_SILL))

    # ---------------------------------------------------------------- 4. interior seen through the glass
    D = Y_WALL+18
    fl.box((X0, Y_WALL+.2, 7.0), (X1, D, 7.2)); fl.box((X0, Y_WALL+.2, -.05), (X1, D, .02))
    ce.box((X0, Y_WALL+.2, 13.55), (X1, D, 13.7)); ce.box((X0, Y_WALL+.2, 4.35), (X1, D, 4.5))
    for i in range(int((X1-X0)/.6)): ce.box((X0+i*.6, Y_WALL+.25, 13.38), (X0+i*.6+.05, D, 13.55))   # open grid baffles
    iw.box((X0, D, 0), (X1, D+.2, 13.7))
    for i in range(len(cols)-1):
        cx = cols[i]+3.6
        if i % 3 != 1: iy.box((cx-3.3, D-.25, 7.2), (cx+3.3, D-.02, 13.4))
        for y in (Y_WALL+3.2, Y_WALL+11):
            iy.tube((cols[i], y, 0), (cols[i], y, 13.6), .26, n=18)
        for y in (Y_WALL+2, Y_WALL+6.5, Y_WALL+11, Y_WALL+15.5):
            for dx in (-1.8, 1.8):
                la.box((cx+dx-.62, y-.15, 13.33), (cx+dx+.62, y+.15, 13.36));
                if i != 2: la.box((cx+dx-.62, y-.15, 4.30), (cx+dx+.62, y+.15, 4.33))
    seat = Batch('Seating', 'seat');
    for i in range(len(cols)-1):
        if i in (2,): continue
        for y in (Y_WALL+4.6, Y_WALL+7.4):
            for k in range(8):
                sx = cols[i]+1+k*.62
                seat.box((sx,y,7.62), (sx+.54,y+.5,7.68)); seat.box((sx,y+.48,7.68), (sx+.54,y+.54,8.15))
            fx.box((cols[i]+1, y+.2, 7.5), (cols[i]+6, y+.27, 7.6));
            for q in (1.2, 5.6): fx.box((cols[i]+q, y+.1, 7.2), (cols[i]+q+.06, y+.45, 7.55))
    # stairs behind the gate doors
    for d in doors[::2]:
        for k in range(20): iy.box((d-.9, Y_WALL+4+k*.29, k*.35), (d+.9, Y_WALL+4.29+k*.29, k*.35+.06))
        for s_ in (-.95, .95): iy.beam((d+s_, Y_WALL+4, .1), (d+s_, Y_WALL+9.9, 7.1), .08, .3); fx.beam((d+s_, Y_WALL+4, 1.1), (d+s_, Y_WALL+9.9, 8.1), .05)
    # glass balustrade rail on upper floor
    fx.box((X0, Y_WALL+.5, 8.25), (X1, Y_WALL+.55, 8.3))

    PP = Batch('People inside', 'person', True); HV = Batch('Crew vests inside', 'hiviz', True); SK = Batch('Heads inside', 'skin', True)
    for i in range(46):
        c = random.choice([k for k in range(len(cols)-1) if k != 2]); person(PP, HV, SK, cols[c]+random.uniform(.6, 6.6), Y_WALL+random.choice([1.3, 2.2, 3.3, 9, 10.5]), 7.2, random.uniform(0, 6.28), h=random.uniform(1.58, 1.88))
    for i in range(16):
        c = random.choice([k for k in range(len(cols)-1) if k != 2]); person(PP, HV, SK, cols[c]+random.uniform(1, 6), Y_WALL+random.uniform(1.2, 3), 0.02, random.uniform(0, 6.28), h=random.uniform(1.6, 1.86))
    PEOPLE.extend(b.done() for b in (PP, HV, SK))
    LAMPS.append(la.done())
    BOX.extend(b.done() for b in (jt, fx, gl, fr, cl, iy, iw, fl, ce, seat))
    # ---------------------------------------------------------------- 7b. the work front: mobile crane, scaffold tower, crew
    CR = group('Work front')
    cw_ = Batch('Crane body', 'crane'); cb_ = Batch('Crane boom', 'boom'); ct = Batch('Crane tyres', 'dark', True); sc = Batch('Scaffold', 'scaf'); cg = Batch('Crane glass', 'glass')
    cw_.box((-5.6,-12.6,.95), (5.6,-10.0,2.0)); cw_.box((3.6,-12.5,2.0), (5.5,-10.1,3.5)); cw_.box((-3.4,-12.7,2.0), (1.0,-9.9,3.4)); cw_.box((-5.5,-12.2,2.0), (-3.5,-10.4,2.9))
    cg.quad((5.52,-12.3,2.5), (5.52,-10.3,2.5), (5.52,-10.3,3.4), (5.52,-12.3,3.4))
    for xx in (-4.4, -2.9, 2.2, 3.8):
        for yy in (-12.75, -10.25): ct.tube((xx,yy,.6), (xx,yy+.4,.6), .6, n=22)
    for xx in (-5.0, 4.9):
        for yy, d in ((-14.4, -1), (-8.2, 1)): cw_.box((xx-.25,min(yy,-11.3),.75), (xx+.25,max(yy,-11.3),1.0)); cw_.box((xx-.45,yy-.45,0), (xx+.45,yy+.45,.12)); sc.tube((xx,yy,.1), (xx,yy,.8), .09, n=10)
    tip = V((1.2, -1.2, 21.5)); cb_.beam((-1.2,-11.3,3.2), tip, .75, .85, V((1,0,0))); cb_.beam((-1.2,-11.3,3.25), (-1.2+(tip.x+1.2)*.45, -11.3+(tip.y+11.3)*.45, 3.2+(tip.z-3.2)*.45), .95, 1.05, V((1,0,0)))
    sc.beam(tip, (tip.x, tip.y, 16.6), .035); cb_.box((tip.x-.22,tip.y-.12,16.2), (tip.x+.22,tip.y+.12,16.6))
    # scaffold tower two bays behind the crane
    for gx in (-13.2, -10.8):
        for gy in (-3.4, -1.2):
            sc.tube((gx,gy,0), (gx,gy,14.4), .03, n=8)
    for z in np.arange(2.0, 14.5, 2.0):
        sc.beam((-13.2,-3.4,z), (-10.8,-3.4,z), .05); sc.beam((-13.2,-1.2,z), (-10.8,-1.2,z), .05); sc.beam((-13.2,-3.4,z), (-13.2,-1.2,z), .05); sc.beam((-10.8,-3.4,z), (-10.8,-1.2,z), .05)
        sc.beam((-13.2,-3.4,z-2), (-10.8,-3.4,z), .035); sc.box((-13.2,-3.4,z-.04), (-10.8,-1.2,z))
    attach(CR, cw_.done(.04), cb_.done(), ct.done(), sc.done(), cg.done())
    CREW = []
    for g in range(3):
        pp, hv, sk = Batch('Crew %d' % g, 'person', True), Batch('Crew vest %d' % g, 'hiviz', True), Batch('Crew head %d' % g, 'skin', True); rg = random.Random(40+g)
        for k in range(7): person(pp, hv, sk, rg.uniform(-16, 8), rg.uniform(-8.5, -1.5), 0, rg.uniform(0, 6.28), True, rg.uniform(1.68, 1.86), .2)
        person(pp, hv, sk, -12+rg.uniform(-.6, .6), -2.3, [8.0, 12.0, 4.0][g], 1.6, True, 1.78, .1)
        objs = [b.done() for b in (pp, hv, sk)]; attach(CR, *objs); CREW.append(objs)

    for i, cx in enumerate(cols):                                     # light spilling from each finished bay onto its arches and the apron
        d = bpy.data.lights.new('Bay light %02d' % i, 'AREA'); d.energy = 330; d.size = 3.2; d.color = (1, .86, .64); o = bpy.data.objects.new('Bay light %02d' % i, d); S.collection.objects.link(o)
        o.location = (min(cx+3.6, X1-1), -7.2, .35); o.rotation_euler = (math.radians(158), 0, 0); o.visible_camera = False; o.visible_glossy = False; UPS.append(d)
        p = bpy.data.lights.new('Downlight %02d' % i, 'SPOT'); p.energy = 2600; p.spot_size = math.radians(115); p.spot_blend = .6; p.color = (1, .84, .6); p.shadow_soft_size = .08
        q = bpy.data.objects.new('Downlight %02d' % i, p); S.collection.objects.link(q); q.location = (min(cx+BAY*.5, edges[i+1]-.4), -2.2, H_COL-.2); UPS.append(p)

def apply(ctx, f):
    y = ctx.year(f)
    box = ramp(y, Y_START, Y_BOX)
    for o in BOX:
        o.scale = (1, 1, max(.002, box)); o.hide_render = o.hide_viewport = y <= Y_START
    show(LAMPS, y >= Y_BOX); show(PEOPLE, y >= Y_OPEN)
    t = (y-Y_WAVE0)/(Y_WAVE1-Y_WAVE0)*T_DONE                         # the build wave, in its own seconds
    for o, kind, i in ANIM:
        s = t-tb_(i)
        if kind == 'col': v = ease(s/.8); o.scale = (1, 1, max(.002, v)); hide = s <= 0
        elif kind == 'wing': v = ease((s-.5)/.9); o.scale = (1, 1, max(.002, v)); hide = s <= .5
        elif kind == 'mesh': v = ease((s-1.1)/.5); o.scale = (1, 1, max(.002, v)); hide = s <= 1.1
        elif kind == 'canopy': v = ease((s-1.3)/.7); o.scale = (1, max(.002, v), 1); hide = s <= 1.3
        else: hide = s <= 2.0
        o.hide_render = o.hide_viewport = hide
    for j, d in enumerate(UPS):
        d.energy = (330 if j % 2 == 0 else 2600)*ease((t-tb_(j//2)-2.0)/.35)
    working = 0 < t < T_DONE+.6
    fi = (t-T0)/STEP+1.6
    cx = float(np.interp(fi, range(NB), cols)) if fi < NB-1 else cols[-1]+(fi-NB+1)*BAY*3.2
    CR.location = (cx, 0, 0)
    for o in CR.children: o.hide_render = o.hide_viewport = not working
    for g, objs in enumerate(CREW):
        show(objs, working and (f//3) % 3 == g)
