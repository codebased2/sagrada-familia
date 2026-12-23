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
    w_dig = lambda yy: lin(yy, Y_RIV_W[0], Y_RIV_W[0]+.8); e_dig = lambda yy: pw(yy, RIV_E_DIG); e_line = lambda yy: pw(yy, RIV_E_LINE)
    for key, ch, fn, side in (('riv_w', ST['ch_w'], w_dig, 0.), ('riv_e', ST['ch_e'], e_dig, 0.), ('riv_line', ST['ch_e'], e_line, 24.)):
        kk = fn(y)
        if 0 < kk < 1 and _moving(fn, y):                                    # no machines while the site stands still (all of 2025)
            g, lo, hi = next((q for q in ch[0] if kk <= q[2]), ch[0][-1]); _front(key, True, f, *g.w(g.L*lin(kk, lo, hi), side), g.ang)
        else: _front(key, False, f)
    g = ST['ch_e'][0][0][0]; _front('plug', Y_PLUG[0]-.05 <= y < Y_SWITCH[1], f, *g.w(PLUG*.5), g.ang)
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
    if hard and tw: park(ST['twin'], ['a', 'b'] if y < 1966. else ['b'], .6)
    else: grass(ST['twin'], SPOTS_TWIN, tw, .65, key='twin')
    if 1966.0 <= y < 2001.0: park(ST['tprop'], ['a', 'b'] if y >= 1972. and y < 1996.7 else ['a'], .6, 90)
    else:
        for e in ST['tprop']: place(e, on=False)
    refs = [] if y < 1996.7 else ['b'] if y < Y_APRON_2005[1] else ['1', '2', '3'] if y < Y_APRON2_W[1] else ['18', '16', '14', '17', '15', '13', '11', '10']+(['22', '21', '20', '19'] if y >= Y_APRON2_E[1] else [])
    occ = park(ST['jets'], refs, .55 if y < Y_APRON2_W[1] else .62)
    for i, e in enumerate(ST['svc']):
        if i < len(occ) and hsh('svc', occ[i], f//28) < .8: a, b_ = STAND[occ[i]]; place(e, b_[0], b_[1], heading(a, b_))
        else: place(e, on=False)
    wide = ST['wide'][0]; on = y >= Y_EXT[1]+.2 and (f//60) % 2 == 0           # FORECAST: one long-haul twin lined up on the new threshold
    place(wide, *ex.w(70), ex.ang-math.pi/2, on)
    # ---- apron buses: terminal doors <-> aircraft, jumping every five frames
    buses = y >= Y_BUSES and bool(occ); dy = 0. if y >= Y_ARCADE[1] else -8. if y >= Y_ARCADE[0] else EXT_BACK-9.-BUS_DOORS[0][1]
    for i, e in enumerate(ST['bus']):
        if not buses: place(e, on=False); continue
        ref = occ[(i+f//240) % len(occ)]; a, b_ = STAND[ref]; h = heading(a, b_); c, s_ = math.cos(h), math.sin(h)
        stop = (b_[0]+c*(-11)-s_*(-8), b_[1]+s_*(-11)+c*(-8)); door = (BUS_DOORS[i % 3][0], BUS_DOORS[i % 3][1]+dy)
        if ref in ('1', '2', '3', 'b'): road = BUS_WEST+[a]
        elif ref in ('19', '20', '21', '22'): road = BUS_ROAD[:5]+BUS_EAST+[a]
        else: road = BUS_ROAD+BUS_SPINE[:{'17': 1, '18': 1, '15': 2, '16': 2, '13': 3, '14': 3}.get(ref, 4)]+([(-223., -305.), a] if ref in ('10', '11') else [])
        path = [door]*4+[(door[0], -11.)]+road+[stop]*5; n = len(path); j = ((f+i*23)//5) % (2*n-2); j = j if j < n else 2*n-2-j
        p = path[j]; q = path[min(j+1, n-1)] if path[min(j+1, n-1)] != p else path[max(j-1, 0)]
        ang = math.pi/2 if j < 4 else h if j >= n-5 else heading(p, q) if p != q else 0.
        place(e, p[0], p[1], ang)
    for i, e in enumerate(ST['car']):
        on = y >= 1997. and hsh('car', i, f//9) < .7; k = hsh('carp', i, f//9)
        if on and y >= Y_APRON2_W[1] and i == 0: p, a = _along(BUS_ROAD, k*seg_len(BUS_ROAD)); place(e, p[0]+3, p[1]+3, a-math.pi/2)
        elif on: place(e, 270+k*130, -84-hsh('cy', i, f//9)*40, 1.5)
        else: place(e, on=False)
