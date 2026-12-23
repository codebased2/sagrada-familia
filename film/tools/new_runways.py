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
    shown(rw.put(ch.done()), t1-.1, Y_EXT[0]+1.9)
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
    e = B('Extension earthworks', 'earth'); rect(e, -300, X, -85, 85, -.038); o = ex.put(e.done()); o.location = (*ex.w(-300), 0); e2 = o
    b_ = B('Extension earthworks', 'earth'); rect(b_, 0, X+300, -85, 85, -.038); bpy.data.objects.remove(e2); o = b_.done(); o.location = (*ex.w(-300), 0); o.rotation_euler = (0, 0, ex.ang); grow(o, t0, t0+1.35)
    g_ = B('Extension base', 'gravel'); rect(g_, -60, X, -32, 32, -.034); o = g_.done(); o.location = (*ex.w(-60), 0); o.rotation_euler = (0, 0, ex.ang); o.data.transform(Matrix.Translation((60, 0, 0))); grow(o, t0+.95, t0+1.95)
    c = B('Runway extension', 'rwy'); rect(c, 0, X, -22.5, 22.5, -.028); sh = B('Extension shoulders', 'asph'); rect(sh, -60, X, -30, 30, -.031)
    grow(ex.put(c.done()), t0+1.55, t0+2.45); o = sh.done(); o.location = (*ex.w(-60), 0); o.rotation_euler = (0, 0, ex.ang); o.data.transform(Matrix.Translation((60, 0, 0))); grow(o, t0+1.5, t0+2.4)
    m = B('Extension markings', 'line_w'); centre_marks(m, 75, X+45); end_marks(m, 0, 1, '25')
    for s_ in (-1, 1): rect(m, 0, X, s_*21.2-.45, s_*21.2+.45, Z_MARK)
    grow(ex.put(m.done()), t0+2.45, t0+2.65)
    lw, lc, lg, lr = B('Extension edge lights', 'l_glow'), B('Extension edge lamps', 'l_white'), B('Extension threshold lights', 'l_green'), B('Extension end lights', 'l_red')
    edge_lamps(lw, lc, 0, X-60, 22.5); bar(lg, lg, -3, 22.5); bar(lr, lr, -8, 22.5, 5, 1.); approach(lw, lc, 0, -1, 9)
    x = 30.
    while x < X: lamp(lw, x, 0, 1.1); x += 30.
    shown([ex.put(b_.done()) for b_ in (lw, lc, lg, lr)], t1)
