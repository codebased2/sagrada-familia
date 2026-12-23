p='/home/claude/film/modules/mod_airfield.py'; s=open(p,encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    assert s.count(old)==n, (s.count(old), old[:90])
    s=s.replace(old,new)
# A. ways as ribbons
rep("""        for p, q in zip(r, r[1:]): stripe(tx[e], p, q, w, z); stripe(te[e], p, q, w+26, Z_TEARTH+a['lv']*.0005); stripe(ly[e], p, q, .3)
        for p in r: tx[e].ngon([(p[0]+w/2*math.cos(t), p[1]+w/2*math.sin(t), z-.0005) for t in np.linspace(0, 2*math.pi, 13)[:-1]])
        tot = seg_len(r); step = 15. if tot/(len(r)-1) < 14. else 30.; acc = step/2; k = 0   # green centre-line lights, closer on curves (airfield item 6)""",
"""        # one mitred ribbon per way (no face of a way overlaps another of the same way), a disc under each end to round the joins
        ribbon(tx[e], r, w, z); ribbon(te[e], r, w+26, Z_TEARTH+a['lv']*.0005); ribbon(ly[e], r, .3, Z_MARK+a['lv']*.0004)
        for p in (r[0], r[-1]): tx[e].ngon([(p[0]+w/2*math.cos(t), p[1]+w/2*math.sin(t), z-.0007) for t in np.linspace(0, 2*math.pi, 13)[:-1]])
        tot = seg_len(r); step = 15. if tot/(len(r)-1) < 14. else 30.; acc = step/2; k = 0   # green centre-line lights, closer on curves (airfield item 6)
        if a['ref'] is None and tot < 100.: a['lit'] = False                 # short junction fillets carry no lamps of their own: the picture stays readable""")
rep("""                if not a['lit'] or (-5 < s_ < PAVED_END and abs(n_) < 9): continue""",
    """                if not a['lit'] or (-5 < s_ < PAVED_END and abs(n_) < 9) or any(abs(c[0]-q[0])+abs(c[1]-q[1]) < 5. for q in PLACED): continue
                PLACED.append(c)""")
rep("""            for p, q in zip(r, r[1:]): stripe(ly[6], p, q, .3)
            continue
        way(ERA_TAXI""", """            ribbon(ly[6], r, .3, Z_MARK+.0036)
            continue
        way(ERA_TAXI""")
# D-E leg lamps register
rep("""            LS.add(x, 0, C_G, r=.9, z=LZ['taxi'], h=.2, cs=.22)
            if int(round((x-x0)/30)) % 2 == 0:""", """            LS.add(x, 0, C_G, r=.9, z=LZ['taxi'], h=.2, cs=.22); PLACED.append(old.w(x, 0.))
            if int(round((x-x0)/30)) % 2 == 0:""")
rep("GROW, SHOWS, LIGHTS = [], [], []                     # the clock's registries, filled by build()",
    "GROW, SHOWS, LIGHTS = [], [], []                     # the clock's registries, filled by build()\nPLACED = []                                          # taxiway centre-line lamps already planted (no two glows on one spot)")
# B. service roads on their own levels
rep("""    for name, pts, t in (('front', SVC_FRONT+SVC_EAST[1:3], Y_APRON1[1]-.2), ('old link', SVC_OLD, Y_APRON1[1]-.2), ('east', SVC_EAST[2:], Y_BLOCK[0]+.3),
                         ('2024', SVC_E2, Y_APRON2_E[0]+.4), ('corner', SVC_BR, Y_ARCADE[1]-.1)):
        sr = B('Service road '+name, 'taxi'); ribbon(sr, pts, 7., Z_SVC); shown(sr.done(), t)
        sl = B('Service road lines '+name, 'line_w')
        for side in offsets(pts, 6.6):
            for p, q in zip(side, side[1:]): stripe(sl, p, q, .15, .005)
        shown(sl.done(), t+.1)""",
"""    for i, (name, pts, t) in enumerate((('front', SVC_FRONT+SVC_EAST[1:3], Y_APRON1[1]-.2), ('old link', SVC_OLD, Y_APRON1[1]-.2), ('east', SVC_EAST[2:], Y_BLOCK[0]+.3),
                                        ('2024', SVC_E2, Y_APRON2_E[0]+.4), ('corner', SVC_BR, Y_ARCADE[1]-.1))):
        sr = B('Service road '+name, 'taxi'); ribbon(sr, pts, 7., Z_SVC-i*.0009); shown(sr.done(), t)       # each on its own level: they overlap where they join
        sl = B('Service road lines '+name, 'line_w')
        for side in offsets(pts, 6.6): ribbon(sl, side, .15, .0062+i*.0003)
        shown(sl.done(), t+.1)""")
rep("        for k in range(-3, 4): stripe(zb, c+n_*k*1.-d*2., c+n_*k*1.+d*2., .5, .006)", "        for k in range(-3, 4): stripe(zb, c+n_*k*1.-d*2., c+n_*k*1.+d*2., .5, .0082)")
rep("ribbon(fl, [rw.w(1502., 178.), rw.w(1502., 29.)], 12., Z_SVC)", "ribbon(fl, [rw.w(1502., 178.), rw.w(1502., 29.)], 12., Z_SVC-.006)")
# F. stand paint levels
rep("""            for p, q in zip(r, r[1:]): stripe(sy[k], p, q, .3)
            if ref in ('1', '2', '3'): r = r[::-1]""", """            ribbon(sy[k], r, .3, .0048)
            if ref in ('1', '2', '3'): r = r[::-1]""")
rep("stripe(sy[k2], q-s_*2.2, q+s_*2.2, .45)\n", "stripe(sy[k2], q-s_*2.2, q+s_*2.2, .45, .0052)\n")
rep("            for p, q in zip(r, r[1:]): stripe(sr_[k2], p, q, .18, .0055)", "            ribbon(sr_[k2], r[:-1] if r[0] == r[-1] and False else r, .18, .0055+(int(ref) % 5)*.0003)")
# C. markings without overlaps
rep("""        R = {'a': (u0, u0+w, h-th, h), 'd': (u0, u0+w, 0, th), 'g': (u0, u0+w, h/2-th/2, h/2+th/2), 'f': (u0, u0+th, h/2, h), 'e': (u0, u0+th, 0, h/2),
             'b': (u0+w-th, u0+w, h/2, h), 'c': (u0+w-th, u0+w, 0, h/2)}""",
"""        R = {'a': (u0+th, u0+w-th, h-th, h), 'd': (u0+th, u0+w-th, 0, th), 'g': (u0+th, u0+w-th, h/2-th/2, h/2+th/2), 'f': (u0, u0+th, h/2, h), 'e': (u0, u0+th, 0, h/2),
             'b': (u0+w-th, u0+w, h/2, h), 'c': (u0+w-th, u0+w, 0, h/2)}                    # no two segments overlap""")
rep("""    n = 6 if half > 20 else 4
    for i in range(n):
        for s_ in (-1, 1): y0 = s_*(1.8+i*3.6); rect(b, *sorted((x+6*d, x+36*d)), min(y0, y0+s_*1.8), max(y0, y0+s_*1.8), Z_MARK)""",
"""    n = 6 if half > 20 else 4; pitch = (half*.92-3.6)/(n-1)                 # the outer stripe stops short of the side stripe
    for i in range(n):
        for s_ in (-1, 1): y0 = s_*(1.8+i*pitch); rect(b, *sorted((x+6*d, x+36*d)), min(y0, y0+s_*1.8), max(y0, y0+s_*1.8), Z_MARK)""")
rep("rect(m, min(xa, xa+d*22), max(xa, xa+d*22), -.3, .3, Z_MARK); m.add([(xa+d*18, -3.2, Z_MARK)", "rect(m, min(xa, xa+d*18), max(xa, xa+d*18), -.3, .3, Z_MARK); m.add([(xa+d*18, -3.2, Z_MARK)")
rep("rect(m, a65-1.2, a65, -14, 14, Z_MARK); rect(m, b65, b65+1.2, -14, 14, Z_MARK)", "rect(m, a65-1.2, a65, -13.8, 13.8, Z_MARK); rect(m, b65, b65+1.2, -13.8, 13.8, Z_MARK)")
rep("        rect(m, x, x+38, -.45, .45, Z_MARK); m.add([(x+30, -4.5, Z_MARK), (x+52, 0, Z_MARK), (x+30, 4.5, Z_MARK)], [(0, 1, 2)])",
    "        rect(m, x, x+30, -.45, .45, Z_MARK); m.add([(x+30, -4.5, Z_MARK), (x+52, 0, Z_MARK), (x+30, 4.5, Z_MARK)], [(0, 1, 2)])")
rep("    rect(m, THR_07-1.8, THR_07, -21, 21, Z_MARK); grow(rw.put(m.done()), t1-.28, t1-.1)", "    rect(m, THR_07-1.8, THR_07, -20.6, 20.6, Z_MARK); grow(rw.put(m.done()), t1-.28, t1-.1)")
# E. flood power
rep("FLOOD_W, ROOF_W = 30000., 9000.", "FLOOD_W, ROOF_W = 20000., 9000.")
open(p,'w',encoding='utf-8').write(s)
