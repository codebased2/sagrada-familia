p='/home/claude/film/modules/mod_airfield.py'; s=open(p,encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    assert s.count(old)==n, (s.count(old), old[:80])
    s=s.replace(old,new)
rep("RIV_E_DIG = [(2021.4, 0.), (2021.9, .36), (2022.6, .46), (2024.9, .548), (2026.2, .57), (2027.3, 1.)]",
    "RIV_E_DIG = [(2021.4, 0.), (2021.9, .36), (2022.6, .46), (2024.9, .548), (2026.2, .548), (2026.25, .57), (2027.3, 1.)]")
# helper for runway coordinates
rep("PAVED_END = 2167.", "_rl = math.dist(RW_W, RW_E); _ru = ((RW_E[0]-RW_W[0])/_rl, (RW_E[1]-RW_W[1])/_rl)\ndef rw_sn(x, y):\n    \"\"\"Model point -> (s along runway 07/25 from its west end, n north of the centreline).\"\"\"\n    dx, dy = x-RW_W[0], y-RW_W[1]; return dx*_ru[0]+dy*_ru[1], -dx*_ru[1]+dy*_ru[0]\nPAVED_END = 2167.")
# trees with a clearing
rep("""def _trees(b, pts, rng, width, dens=.5, step=28.):
    \"\"\"Low riverside trees on both banks of a polyline.\"\"\"""",
"""def _trees(b, pts, rng, width, dens=.5, step=28., skip=None):
    \"\"\"Low riverside trees on both banks of a polyline; skip(x, y) leaves a clearing (same random sequence either way).\"\"\"""")
rep("""                    b.loft(rings); b.tube((x, y, 0), (x, y, h*.14), .28, n=4, caps=False)       # a rounded crown on a short trunk""",
"""                    if skip and skip(x, y): continue
                    b.loft(rings); b.tube((x, y, 0), (x, y, h*.14), .28, n=4, caps=False)       # a rounded crown on a short trunk""")
rep("def _channel(name, pts, t_dig, t_line, t_water, t_green, plug=0., water_w=30.):",
    "def _channel(name, pts, t_dig, t_line, t_water, t_green, plug=0., water_w=30., skip=()):")
rep("""    for i, g in enumerate(legs):
        x0 = plug if i == 0 else 0.; lo, hi = (acc+x0)/tot, (acc+g.L)/tot; h = Leg(g.w(x0), g.w(g.L)); L = h.L""",
"""    for i, g in enumerate(legs):
        if i in skip:                                                        # ground left uncut (the ring road): only its water, when it comes
            wa = B('%s water %d' % (name, i), 'water'); rect(wa, 0, g.L, -hw-.6, hw+.6, .22)
            grow(g.put(wa.done()), 0, 1, fn=lambda y, a=acc/tot, b_=(acc+g.L)/tot: lin(t_water(y), a, b_)); acc += g.L; continue
        x0 = plug if i == 0 else 0.; lo, hi = (acc+x0)/tot, (acc+g.L)/tot; h = Leg(g.w(x0), g.w(g.L)); L = h.L""")
rep("ST['ch_e'] = _channel('New channel', CH_E, lambda y: pw(y, RIV_E_DIG), lambda y: pw(y, RIV_E_LINE), lambda y: lin(y, *Y_SWITCH), Y_SWITCH[1]+1.6, plug=PLUG, water_w=32.)",
    "ST['ch_e'] = _channel('New channel', CH_E, lambda y: pw(y, RIV_E_DIG), lambda y: pw(y, RIV_E_LINE), lambda y: lin(y, *Y_SWITCH), Y_SWITCH[1]+1.6, plug=PLUG, water_w=32., skip=(1,))")
rep("""    for name, a, b_, pl_, t0, t1 in (('West plug', CH_W1[0], CH_W1[1], 60., Y_RIV_W[1]-.5, Y_RIV_W[1]-.22), ('Upstream plug', CH_E[0], CH_E[1], PLUG, Y_PLUG[0], Y_PLUG[1])):
        g = Leg(a, b_); pl = B(name+' trench', 'mud'); rect(pl, 0, pl_, -16, 16, Z_BED); ln = B(name+' lining', 'lining')""",
"""    for name, a, b_, pl_, t0, t1, zb in (('West plug', CH_W1[0], CH_W1[1], 60., Y_RIV_W[1]-.5, Y_RIV_W[1]-.22, Z_BED), ('Upstream plug', CH_E[0], CH_E[1], PLUG, Y_PLUG[0], Y_PLUG[1], Z_BED),
                                         ('Ring-road cut', CH_E[1], CH_E[2], 2*ROAD_GAP, Y_BRIDGE[0]+.15, Y_BRIDGE[1], Z_ROAD+.006)):     # FORECAST: cut under the new bridge
        g = Leg(a, b_); pl = B(name+' trench', 'mud'); rect(pl, 0, pl_, -16, 16, zb); ln = B(name+' lining', 'lining')""")
# east bed: clearing for the approach lights
rep("ribbon(wa, c, 27, Z_WATER); ribbon(bk, c, 46, Z_BANK); _trees(tr, c, rng, 30); ribbon(da, c, 9, Z_WATER)",
    "ribbon(wa, c, 27, Z_WATER); ribbon(bk, c, 46, Z_BANK); _trees(tr, c, rng, 30, skip=clear); ribbon(da, c, 9, Z_WATER)")
rep("    chunks = cut(east, 26); ST['east_chunks'] = []; rw = Leg(RW_W, RW_E)",
    "    chunks = cut(east, 26); ST['east_chunks'] = []; rw = Leg(RW_W, RW_E)\n    def clear(x, y): s_, n_ = rw_sn(x, y); return RWY_LEN < s_ < RWY_LEN+940 and abs(n_) < 30      # no trees under the approach lights")
rep("fillz = -60 < s_ < EXT_LEN-RWY_LEN+330 and abs(t_) < 235", "fillz = -60 < s_ < EXT_LEN-rw.L+330 and abs(t_) < 235")
# bridge
a=s.index("    br = B('Ring-road bridge', 'road')"); b=s.index("# ---------------------------------------------------------------- runways")
s=s[:a]+"""    # FORECAST: a short two-lane bridge carries the ring road over the new bed (the map has one only as "proposed", about 38 m long;
    # the deck here spans the modelled 46 m between the dikes). Nothing shows a bridge under construction in 2026.
    br = B('Ring-road bridge', 'road'); pr = B('Bridge parapets', 'lining'); g = Leg((BRIDGE[0]+6.1, BRIDGE[1]+77.8), (BRIDGE[0]-6.1, BRIDGE[1]-77.8))
    for x0, x1, z0, z1 in ((0, 55, Z_ROAD, 2.6), (55, 101, 2.6, 2.6), (101, 156, 2.6, Z_ROAD)):
        br.quad((x0, -4.5, z0), (x1, -4.5, z1), (x1, 4.5, z1), (x0, 4.5, z0)); br.quad((x0, -4.5, Z_ROAD), (x1, -4.5, Z_ROAD), (x1, -4.5, z1), (x0, -4.5, z0)); br.quad((x1, 4.5, Z_ROAD), (x0, 4.5, Z_ROAD), (x0, 4.5, z0), (x1, 4.5, z1))
    for s_ in (-4.7, 4.3): pr.box((55, s_, 2.6), (101, s_+.4, 3.6))
    for o in (g.put(br.done()), g.put(pr.done())): grow(o, *Y_BRIDGE, ax=2)

"""+s[b:]
open(p,'w',encoding='utf-8').write(s)
