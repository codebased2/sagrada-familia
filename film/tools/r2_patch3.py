p='/home/claude/film/modules/mod_airfield.py'; s=open(p,encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    assert s.count(old)==n, (s.count(old), old[:90])
    s=s.replace(old,new)
rep("Z_LAND, Z_GRASS, Z_BANK, Z_BED, Z_WATER, Z_EARTH, Z_BASE, Z_RWY, Z_TAXI, Z_ROAD, Z_MARK = -.12, -.07, -.058, -.05, -.04, -.055, -.045, -.03, -.02, -.028, .004",
    "Z_LAND, Z_GRASS, Z_BANK, Z_BED, Z_WATER, Z_EARTH, Z_BASE, Z_RWY, Z_TAXI, Z_ROAD, Z_MARK = -.12, -.07, -.058, -.05, -.04, -.055, -.045, -.036, -.025, -.028, .004")
rep("Z_TEARTH, Z_AEARTH, Z_SVC, Z_RWY2 = -.0525, -.0462, -.024, -.004      # taxiway earthworks (+.001 per level), apron earthworks, service roads, runway 07/25",
    "Z_TEARTH, Z_AEARTH, Z_SVC, Z_RWY2 = -.0535, -.0462, -.0265, -.004     # taxiway earthworks (+.0005 per level), apron earthworks, service roads, runway 07/25\n"
    "# old runway: shoulders Z_RWY, concrete +.004, broken-out rubble +.0075; runway 07/25: shoulders Z_RWY2-.002, concrete Z_RWY2, so it lies over the taxiway ends")
rep("TAXI_STEP = .0025                                                    # taxiways that touch get levels this far apart, up to -.0075; aprons are at 0",
    "TAXI_STEP = .0015                                                    # taxiways that touch get levels this far apart, from Z_TAXI up to about -.008; aprons are at 0")
a=s.index("# ---------------------------------------------------------------- taxiways, aprons, stands"); b=s.index("# ---------------------------------------------------------------- 1944")
new = r'''# ---------------------------------------------------------------- taxiways, aprons, stands
# taxiway eras: 0 = 1965 stub to the first apron, 1 = 2008 with Apron 1, 2 = 2013 with the new runway (F and the turn pad), 3 = 2014 taxiway G
# with stands 10 and 11, 4 = 2024 taxiway B, 5 = 2023 parallel taxiway H and link J, 6 = 2005 with the enlarged west apron, 7 = 2017 taxilane C
# with stands 13 to 18, 8 = 2024 the east end of lane K with stand 23. Dated by the reports: F only in Oct 2013 (AIP SUP 03/13: no J, no G),
# G 30 June 2014, C with the 2017 block, H 27 Oct 2023, B 29 Feb 2024. The rest is an ESTIMATE.
ERA_TAXI = {'w35534847': 0, 'w941234197': 0, 'w600177435': 0, 'w600177438': 0, 'w426874509': 1, 'w600177431': 2, 'w941266337': 2,
            'w426874524': 3, 'w600177441': 3, 'w600177443': 3, 'w600177446': 3, 'w941266346': 3, 'w993594017': 3, 'w993594018': 3, 'w993594020': 3,
            'w597010958': 7, 'w941266341': 7, 'w941266345': 7, 'w993594019': 7, 'w1336779799': 4, 'w1420810844': 4,
            'w1121690486': 5, 'w1121690487': 5, 'w1420810845': 5, 'w1420810846': 5, 'w1420810847': 5, 'w1420810848': 5, 'w426874515': 6, 'w426874519': 6}
ERA_T = [(Y_OLD_RWY[0]+.8, Y_OLD_RWY[1]), Y_APRON1, (Y_RWY[0]+1.3, Y_RWY[1]-.05), Y_APRON4, Y_APRON2_E, Y_TWY_H, Y_APRON_2005, Y_BLOCK, (Y_ARCADE[0]+.3, Y_ARCADE[1]-.03)]
TWY_W = {'A': 18., 'C': 18., 'K': 18., 'B': 23., 'H': 23., 'I': 23., 'F': 25., 'G': 25.}      # AIP AD 2.8 (J is tagged I on the map)
TWY_EDGE = {'A', 'F', 'G', 'H', 'I', 'w941266337'}     # blue edge lights only on A, D, E, F, G, H, J (AIP AD 2.15); D and E are on the old runway
STAND_GRP = dict([(k, 'old') for k in '123789']+[(k, '456') for k in '456']+[('23', '23'), ('10', 'a4'), ('11', 'a4'), ('12', 'pad')]
                 + [(str(k), 'blk') for k in range(13, 19)]+[(str(k), '2e') for k in range(19, 23)])
LEADIN_LIT = set('4 5 6 10 11 13 14 15 16 17 18 19 20 21 22 23'.split())       # yellow guidance lights along the lead-in line (AIP, parking F19)
def _inside(p, poly_):
    x, y = p; c = False
    for (x0, y0), (x1, y1) in zip(poly_, poly_[1:]+poly_[:1]):
        if (y0 > y) != (y1 > y) and x < x0+(x1-x0)*(y-y0)/(y1-y0): c = not c
    return c
def _pavements():
    ne = len(ERA_T); tx = [B('Taxiways era %d' % i, 'taxi') for i in range(ne)]; te = [B('Taxiway earthworks era %d' % i, 'earth') for i in range(ne)]
    ly = [B('Taxi lines era %d' % i, 'line_y') for i in range(ne)]
    lc = [Lamps('Taxiway centre lights era %d' % i, pool=9., core=30.) for i in range(ne)]; lb = [Lamps('Taxiway edge lights era %d' % i, pool=9., core=30.) for i in range(ne)]
    ways = []
    def way(e, r, w=21., ref=None, edge=False, lit=True): ways.append(dict(e=e, r=[(float(a), float(b_)) for a, b_ in r], w=w, ref=ref, edge=edge, lit=lit))
    way(0, [(284., -81.), (284., -47.)], 18.)                               # the 1965 stub reaches the 1965 apron (ESTIMATE)
    for o in OSM:
        if tagv(o, 'aeroway') != 'taxiway': continue
        r = [MP(p) for p in o['rings'][0]]
        if not near(r, 1800): continue
        ref = tagv(o, 'ref'); w = TWY_W.get(ref, 21.); edge = ref in TWY_EDGE or o['id'] in TWY_EDGE
        if ref in ('D', 'E'):                                               # the old runway itself; only E's turning loop is extra pavement
            if ref == 'E': way(6, r[3:], 18., 'E')
            continue
        if ref == 'K':                                                      # lane K ended at the 2008 apron edge until stand 23 and link J came
            i = next(k for k, p in enumerate(r) if p[0] < 100.); way(1, r[:i]+[(100., -110.)], w, ref); way(8, [(100., -110.)]+r[i:], w, ref); continue
        if all(250 < p[0] < 425 and -70 < p[1] < 45 for p in r):            # lead-in curves on the west apron: lines only
            for p, q in zip(r, r[1:]): stripe(ly[6], p, q, .3)
            continue
        way(ERA_TAXI.get(o['id'], 2), r, w, ref, edge, lit=o['id'] != 'w941266337')
    def samples(r, step=6.):
        out = []
        for p, q in zip(r, r[1:]):
            n = max(1, int(math.dist(p, q)/step)); out += [(p[0]+(q[0]-p[0])*i/n, p[1]+(q[1]-p[1])*i/n) for i in range(n)]
        return np.array(out+[r[-1]])
    def gap(a, b_): return float(np.hypot(a[:, None, 0]-b_[None, :, 0], a[:, None, 1]-b_[None, :, 1]).min())
    for i, a in enumerate(ways):                                            # every pavement that touches another gets its own level
        a['s'] = samples(a['r']); used = {b_['lv'] for b_ in ways[:i] if gap(a['s'], b_['s']) < (a['w']+b_['w'])/2+5.}; a['lv'] = next(k for k in range(99) if k not in used)
    assert max(a['lv'] for a in ways) <= 11, 'too many taxiway levels'
    old = ST['old']; solid = [APRON_65, APRON_05, APRON_1W, APRON_1X, APRON_4, APRON_2B, APRON_2E, PAD_E]
    def paved(p, me):
        """Is point p on some other pavement? (edge lights are not planted in a neighbour's concrete)"""
        s_, n_ = rw_sn(*p)
        if -5 < s_ < PAVED_END and abs(n_) < 31: return True
        dx, dy = p[0]-old.a[0], p[1]-old.a[1]; xo, yo = dx*old.u[0]+dy*old.u[1], -dx*old.u[1]+dy*old.u[0]
        if abs(yo) < 23.5 and (0 < xo < OLD_KEEP[0] or OLD_KEEP[1] < xo < OLD_FULL): return True
        if any(_inside(p, q) for q in solid): return True
        return any(b_ is not me and float(np.hypot(b_['s'][:, 0]-p[0], b_['s'][:, 1]-p[1]).min()) < b_['w']/2+.5 for b_ in ways)
    for a in ways:
        e, r, w = a['e'], a['r'], a['w']; z = Z_TAXI+a['lv']*TAXI_STEP
        for p, q in zip(r, r[1:]): stripe(tx[e], p, q, w, z); stripe(te[e], p, q, w+26, Z_TEARTH+a['lv']*.0005); stripe(ly[e], p, q, .3)
        for p in r: tx[e].ngon([(p[0]+w/2*math.cos(t), p[1]+w/2*math.sin(t), z-.0005) for t in np.linspace(0, 2*math.pi, 13)[:-1]])
        tot = seg_len(r); step = 15. if tot/(len(r)-1) < 14. else 30.; acc = step/2; k = 0   # green centre-line lights, closer on curves (airfield item 6)
        for p, q in zip(r, r[1:]):
            d = math.dist(p, q); ux, uy = (q[0]-p[0])/(d or 1), (q[1]-p[1])/(d or 1)
            while acc < d:
                c = (p[0]+ux*acc, p[1]+uy*acc); s_, n_ = rw_sn(*c); k += 1; acc += step
                if not a['lit'] or (-5 < s_ < PAVED_END and abs(n_) < 9): continue
                lead = 0 < s_ < RWY_LEN and -104 < n_ < 40 and e in (2, 3)          # lead-off lights of F and G: green and amber by turns as far as the stop bar
                lc[e].add(c[0], c[1], C_A if lead and k % 2 else C_G, r=.9, z=LZ['taxi'], h=.2, cs=.22)
            acc -= d
        if a['edge']:                                                       # blue edge lights every 60 m
            acc = 30.
            for p, q in zip(r, r[1:]):
                d = math.dist(p, q); ux, uy = (q[0]-p[0])/(d or 1), (q[1]-p[1])/(d or 1)
                while acc < d:
                    for sd in (-1, 1):
                        c = (p[0]+ux*acc-uy*sd*(w/2+1), p[1]+uy*acc+ux*sd*(w/2+1))
                        if not paved(c, a): lb[e].add(c[0], c[1], C_B, r=1.25, z=LZ['tedge'], h=.5, cs=.4)
                    acc += 60.
                acc -= d
    for e in range(ne):
        t0, t1 = ERA_T[e]
        shown(te[e].done(), t0, t1+.8); shown(tx[e].done(), t0+(t1-t0)*.55); shown(ly[e].done(), t1-.05)
        shown(lb[e].done(), max(t1, Y_OLD_LIGHTS)); shown(lc[e].done(), max(t1, Y_RWY_LIGHTS))       # when the green centre lines came is not known: with the 2013 lighting at the earliest
    # runway holding positions: red stop bars with amber guard lights on G and where F meets H (AIP AD 2.9, 2.15; the distances are ESTIMATES)
    for name, p, q, w, t in (('G', (-184.1, -513.9), (-171.3, -582.0), 25., Y_APRON4_OPEN), ('F', (1347.4, -205.5), (1383.3, -243.5), 25., Y_RWY_LIGHTS)):
        d = V((q[0]-p[0], q[1]-p[1], 0)).normalized(); n_ = V((-d.y, d.x, 0)); c = V((p[0], p[1], 0))+d*(22. if name == 'G' else 26.); SB = Lamps('Stop bar '+name, pool=9., core=50.)
        for j in range(9): v = c+n_*(-w/2+(j+.5)*w/9); SB.add(v.x, v.y, C_R, r=1.1, z=LZ['stop'], h=.2, cs=.25)
        for sd in (-1, 1):
            for k in (-1, 1): v = c+n_*sd*(w/2+3.5)-d*1.5+n_*k*.8; SB.add(v.x, v.y, C_A, r=1.0, z=LZ['stop'], h=1.1, cs=.3)
        objs = SB.done()
        if name == 'G':                                                     # the red runway sign beside G (no lettering is drawn)
            v = c+n_*(w/2+9.)-d*1.5; sg = B('Runway sign G', lamp_mat(C_R, None, 5., None)); sg.box((v.x-1.3, v.y-.15, .5), (v.x+1.3, v.y+.15, 1.4)); objs.append(sg.done())
        shown(objs, t)
    # aprons: earth, then base, then the slab growing from the side it joins
    for name, pts, (t0, t1), ax, piv, z in (('Apron of 1965', APRON_65, (Y_OLD_RWY[0]+.3, Y_OLD_RWY[1]-.1), 1, (284, -47), -.002), ('West apron 2005', APRON_05, Y_APRON_2005, 0, (300, -20), 0.),
                                         ('East pad', PAD_E, (Y_OLD_EXT[0]+.1, Y_OLD_EXT[1]-.3), 0, (-479, -290), 0.), ('Apron 1', APRON_1W, Y_APRON1, 0, (302, -40), 0.),
                                         ('Apron 1 east part 2024', APRON_1X, ERA_T[8], 0, (100, -60), 0.), ('Apron 4, stands 10-11', APRON_4, Y_APRON4, 1, (-280, -250), 0.),
                                         ('Apron 2, stands 13-18', APRON_2B, Y_BLOCK, 1, (-250, -256), 0.), ('Apron 2, stands 19-22', APRON_2E, Y_APRON2_E, 0, (-342, -180), 0.)):
        e = B(name+' earthworks', 'earth'); poly(e, pts, Z_AEARTH); shown(e.done(), t0, t1+.1)
        g_ = B(name+' base', 'gravel'); poly(g_, pts, Z_BASE+.01); shown(g_.done(), t0+(t1-t0)*.3, t1+.1)
        a = B(name, 'apron'); poly(a, pts, z)
        if name == 'Apron 1': rect(a, 17, 145, 9, EXT_BACK, -.003)             # the paving in front of the 2009 hall, later under the arcade
        grow(a.done(pivot=(piv[0], piv[1], 0)), t0+(t1-t0)*.5, t1-.08, ax=ax)
    lp = B('Landside paving 1969', 'road'); rect(lp, 235, 430, 50, 150, -.0385); shown(lp.done(), 1968.3)   # forecourts, kept simple (ESTIMATE)
    lp = B('Landside paving 2008', 'road'); rect(lp, -90, 235, 9, 172, -.04); shown(lp.done(), Y_APRON1[1]-.3)
    # airside service roads as mapped: pavement where they leave the aprons, white edge lines everywhere. The years are ESTIMATES.
    for name, pts, t in (('front', SVC_FRONT+SVC_EAST[1:3], Y_APRON1[1]-.2), ('old link', SVC_OLD, Y_APRON1[1]-.2), ('east', SVC_EAST[2:], Y_BLOCK[0]+.3),
                         ('2024', SVC_E2, Y_APRON2_E[0]+.4), ('corner', SVC_BR, Y_ARCADE[1]-.1)):
        sr = B('Service road '+name, 'taxi'); ribbon(sr, pts, 7., Z_SVC); shown(sr.done(), t)
        sl = B('Service road lines '+name, 'line_w')
        for side in offsets(pts, 6.6):
            for p, q in zip(side, side[1:]): stripe(sl, p, q, .15, .005)
        shown(sl.done(), t+.1)
    zb = B('Apron crossings', 'line_w')                                     # four pedestrian crossings of the front road, one beside each stand head (parking F6)
    for x in ZEBRA_X:
        c = V((x, front_y(x), 0)); d = V((1., -3./159.7 if x <= 150.8 else .2585, 0)).normalized(); n_ = V((-d.y, d.x, 0))
        for k in range(-3, 4): stripe(zb, c+n_*k*1.-d*2., c+n_*k*1.+d*2., .5, .006)
    shown(zb.done(), Y_ARCADE[1])
    # Stand paint from the map, by the year its apron opened. Yellow lead-in lines for every stand. Stands 4, 5, 6 get their line with the
    # 2008 apron and the red safety box, stop bar, lead-in lights and number board with the 2024 layout (what was painted before is not known).
    T = {'old': Y_APRON_2005[1], '456': Y_APRON1[1], '456n': Y_ARCADE[1], '23': Y_ARCADE[1], 'a4': Y_APRON4[1], 'pad': Y_APRON4_OPEN, 'blk': Y_BLOCK[1], '2e': Y_APRON2_E[1]}
    sy = {k: B('Stand lines '+k, 'line_y') for k in T}; sr_ = {k: B('Stand safety lines '+k, 'line_r') for k in T}
    sl_ = {k: Lamps('Stand lead-in lights '+k, pool=9., core=40.) for k in T}; sb = {k: B('Stand number boards '+k, lamp_mat(C_Y, None, 2.5, None)) for k in T}
    for o in OSM:
        if tagv(o, 'aeroway') != 'parking_position': continue
        r = [MP(p) for p in o['rings'][0]]; ref = tagv(o, 'ref'); k = STAND_GRP.get(ref)
        if not near(r, 800) or not k: continue
        k2 = '456n' if k == '456' else k
        if len(r) <= 3:
            for p, q in zip(r, r[1:]): stripe(sy[k], p, q, .3)
            if ref in '123': r = r[::-1]                                    # nose at the north end
            elif ref in STAND and ref not in FRONT and math.dist(r[0], STAND[ref][1]) < math.dist(r[-1], STAND[ref][1]): r = r[::-1]
            p, q = V((*r[-2], 0)), V((*r[-1], 0)); d = (q-p).normalized(); s_ = V((-d.y, d.x, 0)); stripe(sy[k2], q-s_*2.2, q+s_*2.2, .45)
            if ref in LEADIN_LIT:
                tot = seg_len(r)
                for fr_ in (.16, .34, .52, .70, .88): c, _a = _along(r, tot*fr_); sl_[k2].add(c[0], c[1], C_Y, r=.8, z=LZ['stand'], h=.15, cs=.2)
                v = V((*r[0], 0))+s_*7.; sb[k2].box((v.x-.9, v.y-.12, .45), (v.x+.9, v.y+.12, 1.25))
        elif len(r) >= 5:
            for p, q in zip(r, r[1:]): stripe(sr_[k2], p, q, .18, .0055)
    for k, t in T.items(): shown([sy[k].done(), sr_[k].done(), sb[k].done()]+sl_[k].done(), t-.03)

'''
s=s[:a]+new+s[b:]
# _along must exist before _pavements is called (it is defined later at module level: fine at call time)
# ---- context: ring road dates, fire station link
rep("    rd = {k: B('Roads '+k, m) for k, m in (('old gravel', 'road_old'), ('old asphalt', 'road'), ('ring', 'road'), ('ne', 'road'))}",
    "    rd = {k: B('Roads '+k, m) for k, m in (('old gravel', 'road_old'), ('old asphalt', 'road'), ('ring', 'road'), ('ring earthworks', 'earth'), ('ne', 'road'))}")
rep("        elif h.startswith('trunk'): ribbon(rd['ring'], r, w, Z_ROAD, zr)",
    "        elif h.startswith('trunk'): ribbon(rd['ring'], r, w, Z_ROAD, zr); ribbon(rd['ring earthworks'], r, w+10, Z_ROAD-.005, zr)")
rep("shown(rd['ring'].done(), Y_BYPASS); shown(rd['ne'].done(), Y_NE_ROAD); shown(sl.done(), 1966.)",
    "shown(rd['ring'].done(), Y_BYPASS[1]); shown(rd['ring earthworks'].done(), Y_BYPASS[0], Y_BYPASS[1]+.4); shown(rd['ne'].done(), Y_NE_ROAD); shown(sl.done(), 1966.)\n"
    "    rw = ST['rw']; fl = B('Fire station link', 'taxi'); ribbon(fl, [rw.w(1502., 178.), rw.w(1502., 29.)], 12., Z_SVC)     # paved link from the 2025 fire station (mod_terminals) to the runway\n"
    "    shown(fl.done(), Y_FIRE)")
open(p,'w',encoding='utf-8').write(s)
