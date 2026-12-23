p='/home/claude/film/modules/mod_airfield.py'; s=open(p,encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    assert s.count(old)==n, (s.count(old), old[:90])
    s=s.replace(old,new)
# generic levels helper after seg_len
rep("def seg_len(pts): return sum(math.dist(a, b_) for a, b_ in zip(pts, pts[1:]))",
'''def seg_len(pts): return sum(math.dist(a, b_) for a, b_ in zip(pts, pts[1:]))
def levels(items, margin=5., step=6.):
    """Greedy levels for ribbons given as [(points, width)]: two that come within touching distance never share a level,
    so no two of their faces are coincident (coincident faces render as black shards). Returns (levels, sample arrays)."""
    S_, lv = [], []
    for r, w in items:
        out = []
        for p, q in zip(r, r[1:]):
            n = max(1, int(math.dist(p, q)/step)); out += [(p[0]+(q[0]-p[0])*i/n, p[1]+(q[1]-p[1])*i/n) for i in range(n)]
        a = np.array(out+[r[-1]]); lo, hi = a.min(0), a.max(0); used = set()
        for (b_, lo2, hi2), (r2, w2), l2 in zip(S_, items, lv):
            m_ = (w+w2)/2+margin
            if lo[0]-m_ > hi2[0] or hi[0]+m_ < lo2[0] or lo[1]-m_ > hi2[1] or hi[1]+m_ < lo2[1] or l2 in used: continue
            if float(np.hypot(a[:, None, 0]-b_[None, :, 0], a[:, None, 1]-b_[None, :, 1]).min()) < m_: used.add(l2)
        S_.append((a, lo, hi)); lv.append(next(k for k in range(999) if k not in used))
    return lv, [q[0] for q in S_]''')
# pavements: use helper, fix discs, line levels
rep("""    def samples(r, step=6.):
        out = []
        for p, q in zip(r, r[1:]):
            n = max(1, int(math.dist(p, q)/step)); out += [(p[0]+(q[0]-p[0])*i/n, p[1]+(q[1]-p[1])*i/n) for i in range(n)]
        return np.array(out+[r[-1]])
    def gap(a, b_): return float(np.hypot(a[:, None, 0]-b_[None, :, 0], a[:, None, 1]-b_[None, :, 1]).min())
    for i, a in enumerate(ways):                                            # every pavement that touches another gets its own level
        a['s'] = samples(a['r']); used = {b_['lv'] for b_ in ways[:i] if gap(a['s'], b_['s']) < (a['w']+b_['w'])/2+5.}; a['lv'] = next(k for k in range(99) if k not in used)
""", """    lv, sm = levels([(a['r'], a['w']) for a in ways])                       # every pavement that touches another gets its own level
    for a, l_, s_ in zip(ways, lv, sm): a['lv'], a['s'] = l_, s_
""")
rep("""        ribbon(tx[e], r, w, z); ribbon(te[e], r, w+26, Z_TEARTH+a['lv']*.0005); ribbon(ly[e], r, .3, Z_MARK+a['lv']*.0004)
        for p in (r[0], r[-1]): tx[e].ngon(""", """        ribbon(tx[e], r, w, z); ribbon(te[e], r, w+26, Z_TEARTH+a['lv']*.0005); ribbon(ly[e], r, .3, .0045+a['lv']*.0002)
        for p in ((r[0], r[-1]) if math.dist(r[0], r[-1]) > w else (r[0],)): tx[e].ngon(""")
rep("            ribbon(ly[6], r, .3, Z_MARK+.0036)", "            ribbon(ly[6], r, .3, .0070)")
rep("rect(ty, x0-(30 if name == 'E' else 50 if name == 'D east' else 0), x1, -.2, .2, Z_MARK+.0046)", "rect(ty, x0-(30 if name == 'E' else 50 if name == 'D east' else 0), x1, -.2, .2, .0043)")
rep("            ribbon(sy[k], r, .3, .0048)", "            ribbon(sy[k], r, .3, .0072)")
rep("stripe(sy[k2], q-s_*2.2, q+s_*2.2, .45, .0052)\n", "stripe(sy[k2], q-s_*2.2, q+s_*2.2, .45, .0076)\n")
rep("ribbon(sr_[k2], r, .18, .0055+(int(ref) % 5)*.0003)", "ribbon(sr_[k2], r, .18, .0080+(int(ref) % 5)*.0002)")
rep("        for side in offsets(pts, 6.6): ribbon(sl, side, .15, .0062+i*.0003)", "        for side in offsets(pts, 6.6): ribbon(sl, side, .15, .0092+i*.0002)")
rep("stripe(zb, c+n_*k*1.-d*2., c+n_*k*1.+d*2., .5, .0082)", "stripe(zb, c+n_*k*1.-d*2., c+n_*k*1.+d*2., .5, .0106)")
rep("            for k in (-1, 1): v = c+n_*sd*(w/2+3.5)-d*1.5+n_*k*.8; SB.add(v.x, v.y, C_A, r=1.0, z=LZ['stop'], h=1.1, cs=.3)",
    "            for k in (-1, 1): v = c+n_*sd*(w/2+3.5)-d*1.5+n_*k*1.1; SB.add(v.x, v.y, C_A, r=.95, z=LZ['stop'], h=1.1, cs=.3)")
rep("        mast.tube((x, y, 0), (x, y, h), .3, .14, 10); mast.beam(top-s_*1.8, top+s_*1.8, .25)\n        for k in (-1.35, -.45, .45, 1.35):\n            c = top+s_*k+d*.2; hd.quad",
    "        mast.tube((x, y, -.2), (x, y, h), .3, .14, 10); mast.beam(top-s_*1.8, top+s_*1.8, .25)\n        for k in (-1.35, -.45, .45, 1.35):\n            c = top+s_*k+d*.2; hd.quad")
rep("    for x, y in ((0, 3.5), (18.5, -17), (-18.5, -17), (7, -38), (-7, -38)): c.tube((x, y, 0), (x, y, .7), .16, .03, 6)",
    "    for x, y in ((0, 3.5), (18.5, -17), (-18.5, -17), (7, -38), (-7, -38)): c.tube((x, y, .011), (x, y, .7), .16, .03, 6)")
# river chunks on alternating levels
rep("        ribbon(wa, c, 27, Z_WATER); ribbon(bk, c, 46, Z_BANK); _trees(tr, c, rng, 30, skip=clear); ribbon(da, c, 9, Z_WATER)\n        md = B('Old bed mud %02d' % i, 'mud'); ribbon(md, c, 29, Z_BED-.002)\n        fl = B('Old bed fill %02d' % i, 'fill'); ribbon(fl, c, 58, Z_BED+.008)",
    "        dz = (i % 2)*.0015                                                   # neighbouring pieces overlap where they join: alternate levels\n"
    "        ribbon(wa, c, 27, Z_WATER+dz); ribbon(bk, c, 46, Z_BANK+dz); _trees(tr, c, rng, 30, skip=clear); ribbon(da, c, 9, Z_WATER+dz)\n        md = B('Old bed mud %02d' % i, 'mud'); ribbon(md, c, 29, Z_BED-.002-dz)\n        fl = B('Old bed fill %02d' % i, 'fill'); ribbon(fl, c, 58, Z_BED+.008+dz)")
rep("    ribbon(wa, west, 26, Z_WATER); ribbon(bk, west, 44, Z_BANK); _trees(tr, west, rng, 30)", "    ribbon(wa, west, 26, Z_WATER-.0015); ribbon(bk, west, 44, Z_BANK-.003); _trees(tr, west, rng, 30)")
rep("ribbon(bc, smooth_line(OLD_BECAS, 30.), 6, Z_WATER-.004)", "ribbon(bc, smooth_line(OLD_BECAS, 30.), 6, Z_WATER-.006)")
rep("md = B('Old west bed, dry', 'mud'); ribbon(md, west, 22, Z_BED)", "md = B('Old west bed, dry', 'mud'); ribbon(md, west, 22, Z_BED-.004)")
# channel legs alternate
rep("""        if i in skip:                                                        # ground left uncut (the ring road): only its water, when it comes
            wa = B('%s water %d' % (name, i), 'water'); rect(wa, 0, g.L, -hw-.6, hw+.6, .22)""",
"""        ze = (i % 2)*.002; hd = 1.8+(i % 2)*.004                             # legs overlap at the bends: alternate their flat levels
        if i in skip:                                                        # ground left uncut (the ring road): only its water, when it comes
            wa = B('%s water %d' % (name, i), 'water'); rect(wa, 0, g.L, -hw-.6, hw+.6, .22+ze)""")
rep("st = B('%s corridor %d' % (name, i), 'earth'); rect(st, 0, L, -hw-sl-cr-ou-9, hw+sl+cr+ou+9, Z_EARTH)\n        bd = B('%s trench %d' % (name, i), 'mud'); rect(bd, 0, L, -hw, hw, Z_BED)",
    "st = B('%s corridor %d' % (name, i), 'earth'); rect(st, 0, L, -hw-sl-cr-ou-9, hw+sl+cr+ou+9, Z_EARTH+ze)\n        bd = B('%s trench %d' % (name, i), 'mud'); rect(bd, 0, L, -hw, hw, Z_BED+ze)")
rep("        rect(wa, 0, g.L, -hw-.6, hw+.6, .22)                                # the lined channel runs fuller than the natural bed",
    "        rect(wa, 0, g.L, -hw-.6, hw+.6, .22+ze)                             # the lined channel runs fuller than the natural bed")
# roads and rail on levels
a=s.index("    for o in OSM:\n        h = tagv(o, 'highway')\n        if h not in ('trunk'"); b=s.index("    shown(rd['old gravel'].done(), None, 1962.)")
s=s[:a]+"""    roads = []
    for o in OSM:
        h = tagv(o, 'highway')
        if h not in ('trunk', 'trunk_link', 'primary', 'primary_link', 'secondary', 'tertiary'): continue
        roads.append((o, h, dense([MP(p) for p in o['rings'][0]]), {'trunk': 13., 'primary': 9.5, 'secondary': 7.5}.get(h, 6.)))
    lv, _s = levels([(r, w) for o, h, r, w in roads], margin=3., step=20.)   # roads that meet lie on different levels
    for (o, h, r, w), l_ in zip(roads, lv):
        nm = tagv(o, 'name') or ''; z = Z_ROAD+l_*.0011
        if 'Nord Est' in nm: ribbon(rd['ne'], r, w, z, zr)
        elif h.startswith('trunk'): ribbon(rd['ring'], r, w, z, zr); ribbon(rd['ring earthworks'], r, w+10, z-.012, zr)
        else:
            ribbon(rd['old gravel'], r, w*.8, z-.0005, zr); ribbon(rd['old asphalt'], r, w, z, zr)
            if h == 'primary':
                for i, p in enumerate(r[::1]):
                    if hsh(o['id'], i) < .55 and gz(*p) < .3: lamp(sl, p[0]+5, p[1]+3, 1.8, 8.5)
"""+s[b:]
rep("""    rl = B('Railway', 'rail')
    for r in SITE['rails']: ribbon(rl, dense([tuple(p) for p in r]), 6.5, Z_ROAD+.002, zr)""",
"""    rl = B('Railway', 'rail'); rails = [dense([tuple(p) for p in r]) for r in SITE['rails']]; lv, _s = levels([(r, 6.5) for r in rails], margin=2., step=20.)
    for r, l_ in zip(rails, lv): ribbon(rl, r, 6.5, Z_ROAD-.0125-l_*.0011, zr)       # parallel tracks overlap: each on its own level, under the roads""")
open(p,'w',encoding='utf-8').write(s)
