p='/home/claude/film/modules/mod_airfield.py'; s=open(p,encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    assert s.count(old)==n, (s.count(old), old[:90])
    s=s.replace(old,new)
rep("            if ref in '123': r = r[::-1]                                    # nose at the north end",
    "            if ref in ('1', '2', '3'): r = r[::-1]                          # nose at the north end")
rep("                lead = 0 < s_ < RWY_LEN and -104 < n_ < 40 and e in (2, 3)          # lead-off lights of F and G: green and amber by turns as far as the stop bar",
    "                lead = 0 < s_ < RWY_LEN and (-104 if e == 3 else -122) < n_ < 40 and e in (2, 3)   # lead-off lights of F and G: green and amber by turns as far as the stop bar")
# ---- service set
a=s.index("def _service():"); b=s.index("def _works(name, seed")
s=s[:a]+r'''def _service():
    """What stands round a parked jet (jet frame: nose at 0, tail toward -y, port side at -x): steps at both doors, baggage carts,
    fuel truck (the AIP lists trucks, no hydrants: parking F20), cones, and as a separate last object a push-back tug on the nose."""
    w, g, d, c, t = B('Service white', 'bus'), B('Service grey', 'truck'), B('Service tyres', 'dark'), B('Service cones', 'cone'), B('Service tug', 'machine')
    for y0 in (-7.2, -31.6):                                                # passenger steps at the forward and rear doors
        _box(g, -5.6, -3.0, y0, y0+2.6, .5, 1.3)
        for i in range(6): w.box((-5.4+i*.42, y0+.6, 1.3+i*.4), (-4.9+i*.42, y0+2.0, 1.4+i*.4))
    for i in range(4): _box(g, 4.0+i*3.3, 6.8+i*3.3, -24.5, -22.9, .45, 1.9 if i else 1.5)   # tractor and three carts at the aft hold
    _box(w, 7.5, 10.0, -17.5, -10.0, .9, 2.9); _box(g, 7.6, 9.9, -9.9, -8.0, .6, 2.5)        # fuel truck under the right wing
    for x, y in ((0, 3.5), (18.5, -17), (-18.5, -17), (7, -38), (-7, -38)): c.tube((x, y, 0), (x, y, .7), .16, .03, 6)
    for x, y in ((-5.4, -6.9), (-3.4, -6.9), (-5.4, -31.3), (-3.4, -31.3), (7.7, -16), (7.7, -11), (9.6, -16), (9.6, -11)): d.tube((x, y, .4), (x+.25, y, .4), .4, n=8)
    _box(t, -1.5, 1.5, 1.2, 7.2, .35, 1.25); _box(t, -1.1, 1.1, 4.6, 6.4, 1.25, 2.0); t.beam((0, -4.6, .45), (0, 1.2, .5), .16)
    return [b_.done() for b_ in (w, g, d, c, t)]
def _deicer():
    """A de-icing truck with its boom raised (the AIP lists seven; de-icing is done on the stand). Jet frame, off the starboard nose."""
    w, g, d = B('De-icer body', 'machine'), B('De-icer boom', 'bus'), B('De-icer tyres', 'dark')
    _box(w, 9.0, 11.6, -9.0, -1.0, .8, 3.0); _box(w, 9.2, 11.4, -.9, 1.2, .7, 2.6); g.beam((10.3, -6.5, 3.0), (7.2, -9.5, 7.6), .35); _box(g, 6.2, 8.0, -10.4, -8.8, 7.4, 8.6)
    for x, y in ((8.9, -7.5), (8.9, -2.5), (11.45, -7.5), (11.45, -2.5)): d.tube((x, y, .5), (x+.25, y, .5), .5, n=8)
    return [b_.done() for b_ in (w, g, d)]
'''+s[b:]
# ---- fleet
a=s.index("def _fleet():"); b=s.index("def _followme():")
s=s[:a]+r'''def _fleet():
    ST['bip'] = instances(_biplane(1.), 'Biplane', 2); ST['gol'] = instances(_biplane(2.5, True), 'Twin biplane', 1)
    ST['twin'] = instances(_twin(False), 'Piston twin', 2); ST['tprop'] = instances(_twin(True), 'Turboprop', 2)
    base = jet(0., 0., 0.); ST['jets'] = instances(base, 'Jet', 5); ST['svc'] = instances(_service(), 'Stand service', 5)
    def again(tag, unlit=False):
        """The jet's meshes once more under new objects; unlit swaps the cabin glazing (sixth object of lib.jet) for a dark copy."""
        out = []
        for i, o in enumerate(base):
            me = o.data
            if unlit and i == 5: me = me.copy(); me.materials[0] = M['dark']
            c = bpy.data.objects.new('%s %s' % (o.name, tag), me); S.collection.objects.link(c); out.append(c)
        return out
    ST['jet_dark'] = instances(again('dark', True), 'Jet parked dark', 1)       # tonight: one aircraft parked all day, cabin unlit (parking F22)
    ST['jet_s'] = instances(again('small'), 'Small jet', 1); ST['jet_s'][0].scale = (.85, .85, .85)     # ESTIMATE: a 100-seat jet before 2008 and on stand 2
    ST['wide'] = instances(again('long-haul'), 'Long-haul twin', 1); ST['wide'][0].scale = (1.6, 1.6, 1.6)   # FORECAST prop: a 60 m twin, no markings
    ST['deice'] = instances(_deicer(), 'De-icing truck', 1)
    ST['bus'] = instances(_bus(), 'Apron bus', 3); ST['car'] = instances(_followme(), 'Follow-me car', 2)
    ST['twy_h'] = next([MP(p) for p in o['rings'][0]][::-1] for o in OSM if o['id'] == 'w1121690487')
    ST['works'] = {k: _works(n, i+3, *a) for i, (k, n, a) in enumerate((('riv_w', 'River works west', (2, 2)), ('riv_e', 'River works east', (3, 3)), ('riv_line', 'Lining crew', (1, 2, 1)),
                   ('plug', 'Plug works', (2, 2, 0, (38., 18.))), ('fill', 'Riverbed fill', (1, 3, 2, (60., 30.))), ('rwy_old', 'Runway works 1960s', (1, 2, 2)),
                   ('rwy', 'Runway works 2011-13', (2, 3, 3, (90., 30.))), ('ext', 'Extension works', (2, 3, 3, (90., 30.))), ('apron', 'Apron works', (1, 2, 2, (45., 30.)))))}
'''+s[b:]
# ---- masts
a=s.index("def _masts():"); b=s.index("# ================================================================ build")
s=s[:a]+r'''def _spot(x, y, z, aim, t0, t1, watts, size=118.):
    li = bpy.data.lights.new('Apron flood', 'SPOT'); li.energy = 0; li.spot_size = math.radians(size); li.spot_blend = .55; li.color = (1, .93, .82); li.shadow_soft_size = .6
    o = bpy.data.objects.new('Apron flood', li); S.collection.objects.link(o); o.location = (x, y, z)
    o.rotation_euler = (V((aim[0], aim[1], 0))-V(o.location)).to_track_quat('-Z', 'Y').to_euler(); LIGHTS.append((li, t0, t1, watts))
def _masts():
    """The 17 lit poles of the AIP obstacle table (parking F18), each a visible fixture with a real spot light, by the year its apron opens;
    and the roof floodlights of the 2008 and 2009 halls (ESTIMATE), which light stands 4 to 6 until the arcade is built."""
    by = {}
    for x, y, h, (tx, ty), t in POLES:
        by.setdefault(t, [B('Apron poles %.2f' % t, 'chrome', True), B('Pole lamp heads %.2f' % t, 'mast'), B('Pole obstruction lights %.2f' % t, 'red')])
        mast, hd, rd = by[t]; d = V((tx-x, ty-y, 0)).normalized(); s_ = V((-d.y, d.x, 0)); top = V((x, y, h))
        mast.tube((x, y, 0), (x, y, h), .3, .14, 10); mast.beam(top-s_*1.8, top+s_*1.8, .25)
        for k in (-1.35, -.45, .45, 1.35):
            c = top+s_*k+d*.2; hd.quad(*[tuple(c+s_*i*.32+V((0, 0, j*.22))-d*abs(j)*.05) for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))])
        rd.tube((x, y, h+.2), (x, y, h+.45), .09, n=6); _spot(x+d.x*1.5, y+d.y*1.5, h-.6, (tx, ty), t, None, FLOOD_W)
    for t, bs in by.items(): shown([b_.done() for b_ in bs], t-.25)
    for x, y, h, (tx, ty), t in ROOF_FLOODS:
        br, hd = B('Roof floodlight bracket', 'chrome'), B('Roof floodlight head', 'mast')
        br.box((x-.5, y-.3, h-.5), (x+.5, y+.5, h-.2)); hd.quad((x-.45, y-.32, h-.75), (x+.45, y-.32, h-.75), (x+.45, y-.32, h-.3), (x-.45, y-.32, h-.3))
        shown([br.done(), hd.done()], t, Y_ARCADE[0]); _spot(x, y-.6, h-.5, (tx, ty), t, Y_ARCADE[0], ROOF_W, 110.)

'''+s[b:]
# ---- build
rep("""    assert not set(EMPTY_STANDS) & set(STAND), 'stands in front of the arcade must stay empty'
""", """    assert not set(NEVER) & set(STAND), 'stand 23 is never occupied; 1, 3 and 12 take no airliner'
""")
rep("_river(gz); _runways(); _pavements(); _craters(); _context(gz); _masts(); _fleet()", "_river(gz); _runways(gz); _pavements(); _craters(); _context(gz); _masts(); _fleet()")
# ---- apply
rep("    for li, t, e in LIGHTS: li.energy = e if y >= t else 0.", "    for li, t0, t1, e in LIGHTS: li.energy = e if y >= t0 and (t1 is None or y < t1) else 0.")
rep("""    ap = next((piv for piv, (t0, t1) in (((284, -10), (Y_OLD_RWY[0]+.3, Y_OLD_RWY[1])), ((350, -30), Y_APRON_2005), ((150, -70), Y_APRON1), ((-250, -200), Y_APRON2_W), ((-440, -160), Y_APRON2_E)) if t0 < y < t1), None)""",
"""    ap = next((piv for piv, (t0, t1) in (((284, -10), (Y_OLD_RWY[0]+.3, Y_OLD_RWY[1])), ((350, -30), Y_APRON_2005), ((180, -80), Y_APRON1), ((-280, -350), Y_APRON4), ((-250, -160), Y_BLOCK),
                                         ((-440, -160), Y_APRON2_E), ((66, -80), ERA_T[8])) if t0 < y < t1), None)""")
a=s.index("    # ---- aircraft in blocks of a few seconds."); 
s=s[:a]+r'''    # ---- aircraft. Each stand is taken or free for blocks of a few seconds, except "tonight", which is one fixed evening.
    tonight = TONIGHT[0] <= y < TONIGHT[1]
    def park(pool, occ):
        for i, e in enumerate(pool):
            if i < len(occ): a, b_ = STAND[occ[i]]; place(e, b_[0], b_[1], heading(a, b_))
            else: place(e, on=False)
        return occ[:len(pool)]
    def grass(pool, spots, on, p, L=96, key=''):
        j0 = int(hsh(key, f//L)*len(spots))
        for i, e in enumerate(pool):
            x_, y_, a = spots[(j0+i) % len(spots)]; place(e, x_, y_, a+hsh(key, i, f//L, 'a')*.8, on and hsh(key, i, f//L, 'p') < p)
    hard = y >= Y_OLD_RWY[1]                                                  # the 1965 apron
    grass(ST['bip'], SPOTS_BIP, Y_LAND+1.2 <= y < Y_BOMB, .75, key='bip'); grass(ST['gol'], SPOTS_GOL, Y_FIRST_SVC <= y < Y_GOLIATH_END, .6, key='gol')
    tw = (Y_TWINS <= y < Y_BOMB) or (Y_RESUME <= y < 1972.0)
    if hard and tw: park(ST['twin'], _occupied(['a', 'b'] if y < 1966. else ['b'], f, .7))
    else: grass(ST['twin'], SPOTS_TWIN, tw, .65, key='twin')
    # turboprops: on the 1965 apron until the 2005 works (ESTIMATE), then now and then on stands 8 and 9 in front of the old terminal
    # (turboprops use 1 to 3 and 7 to 9: parking F11). None at the evening hour of "tonight" or after (F22).
    if 1966.0 <= y < Y_APRON_2005[0]: park(ST['tprop'], _occupied(['a', 'b'] if 1972. <= y < Y_JETS else ['a'], f, .7, 90))
    elif Y_APRON_2005[1] <= y < TONIGHT[0]: park(ST['tprop'], _occupied(['8', '9'], f, .35, 90))
    else: park(ST['tprop'], [])
    # a small jet: on the 1965 apron from 1996, on stand 2 from 2005 (the airport's 2016 list gives stand 2 to a 737-300: parking F8). GUESS before 2008.
    sref, sp = ('b', .65) if Y_JETS <= y < Y_APRON_2005[0] else ('2', .65) if Y_APRON_2005[1] <= y < Y_FRONT else ('2', .3) if Y_FRONT <= y < Y_TAPER[1] else (None, 0)
    park(ST['jet_s'], _occupied([sref], f, sp) if sref else [])
    # A320-size jets. 2008.39 to 2014.5: stands 4, 5, 6 (one or two, three from 2013); thinning to none by 2017.67 while 10 and 11 take over;
    # then stands 13 to 18, and 19 to 22 from 2024. From 2017.67 nothing stands on 4, 5, 6; stand 23 is never used (owner's rule).
    front = ['5', '4', '6']
    if tonight: occ = list(TONIGHT_LIT)
    elif y < Y_FRONT: occ = []
    elif y < Y_TAPER[0]: occ = _occupied(front, f, .55)[:2 if y < 2013. else 3]
    elif y < Y_TAPER[1]: occ = _occupied(front, f, .55*(1-lin(y, *Y_TAPER)))[:2]+_occupied(['11', '10'], f, .6)
    elif y < Y_APRON2_E[1]: occ = _occupied(['15', '17', '13', '16', '18', '14'], f, .6)+_occupied(['11', '10'], f, .25)
    else: occ = _occupied(['19', '20', '21', '13', '15', '17', '16', '18', '14', '22'], f, .5)+_occupied(['11', '10'], f, .15)
    occ = park(ST['jets'], occ); park(ST['jet_dark'], [TONIGHT_DARK] if tonight else [])
    for i, e in enumerate(ST['svc']):
        on = i < len(occ) and (tonight or hsh('svc', occ[i], f//28) < .8)
        if on: a, b_ = STAND[occ[i]]; place(e, b_[0], b_[1], heading(a, b_))
        else: place(e, on=False)
        tug = on and occ[i] not in FRONT and y >= Y_BLOCK[1] and hsh('tug', occ[i], f//84) < .45     # push-back from the nose-in stands (parking F4, F11)
        for c in e.children:
            if c.name.startswith('Service tug'): c.hide_render = c.hide_viewport = not tug
    a, b_ = STAND['20']; place(ST['deice'][0], b_[0], b_[1], heading(a, b_), tonight)        # December: one de-icing truck at work (illustrative)
    wide = ST['wide'][0]; on = SHOW_LONG_HAUL and y >= Y_EXT[1]+.2             # FORECAST: one long-haul twin lined up on the new threshold
    place(wide, *ex.w(70), ex.ang-math.pi/2, on)
    # ---- apron buses: terminal doors <-> aircraft, jumping every five frames, on the mapped service roads (never on taxilane C)
    nb = 0 if (y < Y_BUSES or not occ) else 1 if y < Y_BUS_RULE else 3
    if y >= Y_ARCADE[1]-.13: doors, dang = [(x, front_y(x)+1.6) for x in DOOR_X], math.pi/2      # on the front road at the arcade's doors (and for the last weeks of fitting out: ESTIMATE)
    elif y >= Y_ARCADE[0]: doors, dang = [(x, front_y(x)+1.6) for x in (158., 174., 190.)], heading(SVC_FRONT[1], SVC_FRONT[2])   # during the works: by the arrivals hall (ESTIMATE)
    elif y >= Y_HALL_2009: doors, dang = [(x, EXT_BACK-6.) for x in DOOR_X], math.pi/2           # at the 2009 hall's apron doors
    else: doors, dang = [(x, 39.6-(x-165.3)*.075) for x in (186., 204., 222.)], math.pi/2        # 2008-09: at the arrivals hall (ESTIMATE)
    for i, e in enumerate(ST['bus']):
        if i >= nb or i > len(occ): place(e, on=False); continue            # one stand served: two buses are enough
        ref = occ[(i+f//240) % len(occ)]; a, b_ = STAND[ref]; h = heading(a, b_); c, s_ = math.cos(h), math.sin(h)
        stop = (b_[0]+c*(-11)-s_*(-8), b_[1]+s_*(-11)+c*(-8)); door = doors[i % 3]
        # Buses wait at the doors for two thirds of a 25-second cycle, then run out to the aircraft and back, jumping every five frames.
        # The three are a third of a cycle apart, and the phase puts one at the west door for the opening shot and for the arcade's opening.
        ph = (f//5*5+(306, 506, 106)[i % 3]) % 600
        if ph < 400: p, ang = door, dang
        else:
            path = [door]+_route(ref, door, y)+[stop]*3; n = len(path); u = 1-abs(2*(ph-400)/200-1); j = min(n-1, int(u*n))
            p = path[j]; q = path[min(j+1, n-1)] if path[min(j+1, n-1)] != p else path[max(j-1, 0)]
            ang = h if j >= n-3 else heading(p, q) if p != q else 0.
        place(e, p[0], p[1], ang)
    for i, e in enumerate(ST['car']):
        on = y >= 1997. and hsh('car', i, f//9) < .7; k = hsh('carp', i, f//9)
        if on and y >= Y_BLOCK[1] and i == 0: p, a = _along(SVC_EAST, k*seg_len(SVC_EAST)); place(e, p[0]+2, p[1]+2, a-math.pi/2)
        elif on: place(e, 270+k*130, -84-hsh('cy', i, f//9)*40, 1.5)
        else: place(e, on=False)
'''
# _route before apply
a=s.index("def _moving(fn, y):")
s=s[:a]+r'''def _route(ref, door, y):
    """Waypoints for a bus from a door stop to the aircraft on stand ref: along the front road, then the mapped service roads
    (parking item 8). Stands 4 to 6: straight along the front road. Stands 10, 11: the old link and across taxiway D (there is no other way).
    13 to 18 before 2024: from the road's end at the south of the block, past the stand heads. From 2024, 13/15/17 and 19 to 22: the lane
    between the two rows. The pieces off the mapped roads are ESTIMATES."""
    x0 = door[0]; road = [(x0, front_y(x0))]
    if ref in FRONT: return road+[(STAND[ref][1][0]-8., front_y(STAND[ref][1][0]-8.))]
    road += [p for p in SVC_FRONT if p[0] < x0-5]+SVC_EAST[1:3]
    if ref in ('10', '11'): return road+SVC_OLD[1:]+[(-150., -266.), (-215., -290.), (-232., -318.)]+([(-234., -345.), (-228., -392.)] if ref == '10' else [])
    if ref == '22': return road+SVC_EAST[3:6]+[SVC_E2[1]]
    if ref in ('19', '20', '21') or y >= Y_APRON2_E[1] and ref in ('13', '15', '17'): return road+SVC_EAST[3:6]+GAP[:{'21': 3, '17': 4, '20': 4, '15': 5, '19': 5, '13': 6}[ref]]
    return road+SVC_EAST[3:]+{'18': [(-262., -78.), (-215., -76.)], '16': [(-262., -78.), (-200., -74.), (-176., -92.), (-172., -128.)],
                              '14': [(-262., -78.), (-200., -74.), (-176., -92.), (-172., -128.), (-163., -178.)],
                              '17': [(-322., -80.), (-343., -100.), (-345., -150.)], '15': [(-322., -80.), (-343., -100.), (-340., -150.), (-336., -200.)],
                              '13': [(-322., -80.), (-343., -100.), (-340., -150.), (-336., -200.), (-330., -250.)]}[ref]
'''+s[a:]
rep("""def _occupied(refs, f, p, L=84):
    \"\"\"Stands taken at frame f: each stand holds or misses an aircraft for blocks of L frames (a few seconds).\"\"\"""",
"""def _occupied(refs, f, p, L=84):
    \"\"\"Stands taken at frame f: each stand holds or misses an aircraft for blocks of L frames (a few seconds).
    The same stand asked with a lower p is taken on a subset of the frames, so a taper only ever removes aircraft.\"\"\"""")
open(p,'w',encoding='utf-8').write(s)
