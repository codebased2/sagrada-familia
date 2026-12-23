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
        for p, q in zip(r, r[1:]): stripe(tx[e], p, q, w, Z_TAXI); stripe(te[e], p, q, w+26, Z_EARTH+.004); stripe(ly[e], p, q, .3)
        for p in r: tx[e].ngon([(p[0]+w/2*math.cos(t), p[1]+w/2*math.sin(t), Z_TAXI-.001) for t in np.linspace(0, 2*math.pi, 13)[:-1]])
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

