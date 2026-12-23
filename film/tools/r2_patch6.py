p='/home/claude/film/modules/mod_airfield.py'; s=open(p,encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    assert s.count(old)==n, (s.count(old), old[:90])
    s=s.replace(old,new)
a=s.index("# ESTIMATE: roof floodlights on the 2008 and 2009 halls"); b=s.index("FLOOD_W, ROOF_W = 20000., 9000.")
s=s[:a]+"""# Floodlights on the hall fronts: the Apron 1 chart draws seven on the terminal roofs of the pre-2024 outline (parking F18). Their visible
# fixtures belong to mod_terminals (two on the west part of the departures front, four on the arrivals front, one on the link); this module
# only supplies the real light behind six of them, so there is exactly one set of fixtures. x, y, z, aim, from, until, watts.
HALL_Y = 46.1                                      # north facade of the 2009 departures hall (mod_terminals, round 2); its pointed bay reaches y 40.1 at x 74
def _arr_y(x): return 45.6+(x-165.3)*(40.4-45.6)/(234.7-165.3)      # the arrivals hall's front, as mapped
ROOF_FLOODS = [(105., HALL_Y-.9, 12.3, (120, -45), Y_HALL_2009, Y_ARCADE[0], 12000.), (128., HALL_Y-.9, 12.3, (160, -48), Y_HALL_2009, Y_ARCADE[0], 12000.)]+[
               (x, _arr_y(x)-.9, 12.3, (x+6., -50.), Y_APRON1[1], None, 8000.) for x in (176., 193., 210., 227.)]
"""+s[b:]
rep("FLOOD_W, ROOF_W = 20000., 9000.                    # spot power in watts (look, not data)", "FLOOD_W = 20000.                                   # spot power of a pole in watts (look, not data)")
rep("""    for x, y, h, (tx, ty), t in ROOF_FLOODS:
        br, hd = B('Roof floodlight bracket', 'chrome'), B('Roof floodlight head', 'mast')
        br.box((x-.5, y-.3, h-.5), (x+.5, y+.5, h-.2)); hd.quad((x-.45, y-.32, h-.75), (x+.45, y-.32, h-.75), (x+.45, y-.32, h-.3), (x-.45, y-.32, h-.3))
        shown([br.done(), hd.done()], t, Y_ARCADE[0]); _spot(x, y-.6, h-.5, (tx, ty), t, Y_ARCADE[0], ROOF_W, 110.)
""", """    for x, y, z, aim, t0, t1, watts in ROOF_FLOODS: _spot(x, y, z, aim, t0, t1, watts, 110.)      # light only: the fixtures are mod_terminals'
""")
rep("""    and the roof floodlights of the 2008 and 2009 halls (ESTIMATE), which light stands 4 to 6 until the arcade is built.\"\"\"""",
    """    and the light of the floodlights on the hall fronts, which light stands 4 to 6 (their fixtures are drawn by mod_terminals).\"\"\"""")
rep("             'w975804450 w975804451 w975804452'.split())", "             'w975804450 w975804451 w975804452 w1336779798 w1495460400 w1495460401'.split())      # the last three: car park and bus terminal of 2023-25")
rep("Y_FIRE = 2025.5           # ESTIMATE within 2025: fire station north of the runway (the building is mod_terminals'; the paved link is here)",
    "Y_FIRE = 2025.33          # fire station north of the runway complete 30 April 2025 (mod_terminals draws the building; only the paved link is here)")
rep("Y_HALL_2009 = 2009.37     # departures hall opens (mod_terminals); before it buses load at the arrivals hall (ESTIMATE)",
    "Y_HALL_2009 = 2009.37     # departures hall opens (mod_terminals); before it buses load at the arrivals hall (ESTIMATE)\n"
    "Y_DOORS = 2024.45         # buses stop at the arcade's doors once its crane has left the front road (mod_extension: outriggers there to about 2024.45)")
rep("    if y >= Y_ARCADE[1]-.13: doors, dang = [(x, front_y(x)+1.6) for x in DOOR_X], math.pi/2      # on the front road at the arcade's doors (and for the last weeks of fitting out: ESTIMATE)",
    "    if y >= Y_DOORS: doors, dang = [(x, front_y(x)+1.6) for x in DOOR_X], math.pi/2              # on the front road at the arcade's doors")
rep("    elif y >= Y_HALL_2009: doors, dang = [(x, EXT_BACK-6.) for x in DOOR_X], math.pi/2           # at the 2009 hall's apron doors",
    "    elif y >= Y_HALL_2009: doors, dang = [(x, HALL_Y-9.6) for x in DOOR_X], math.pi/2            # in front of the 2009 hall, clear of its pointed bay (ESTIMATE)")
rep("        if name == 'Apron 1': rect(a, 17, 145, 9, EXT_BACK, -.003)             # the paving in front of the 2009 hall, later under the arcade",
    "        if name == 'Apron 1': rect(a, 17, 145, 9, HALL_Y+.4, -.003)            # the paving in front of the 2009 hall, later under the arcade (whose own paving lies at z +0.012)")
# landing circle
rep("SPOTS_TWIN = [(345, -92, 2.2), (410, -118, 2.9), (455, -70, 2.5)]", "SPOTS_TWIN = [(345, -92, 2.2), (410, -118, 2.9), (520, -105, 2.5)]\nCIRCLE = (450., -60., 35.)                         # the white landing circle of 1932 (seen in an air photo, buildings_history P1); its diameter, 60 to 100 m, is an ESTIMATE")
rep("    ws.tube((470, -55, 0), (470, -55, 7), .09, n=6); ws.tube((470, -55, 6.8), (474.5, -56.5, 6.5), .5, .2, 8)",
    "    ws.tube((392, -38, 0), (392, -38, 7), .09, n=6); ws.tube((392, -38, 6.8), (396.5, -39.5, 6.5), .5, .2, 8)")
rep("    shown([mk.done(), ws.done()], Y_LAND+.3, Y_OLD_RWY[1])",
    "    shown([mk.done(), ws.done()], Y_LAND+.3, Y_OLD_RWY[1])\n"
    "    lc_ = B('Landing circle 1932', 'line_w'); cx, cy, cr = CIRCLE; an = np.linspace(0, 2*math.pi, 49)   # no lettering: no names on any surface\n"
    "    for a0, a1 in zip(an, an[1:]): lc_.quad(*[(cx+r_*math.cos(a_), cy+r_*math.sin(a_), Z_GRASS+.022) for r_, a_ in ((cr-2.5, a0), (cr, a0), (cr, a1), (cr-2.5, a1))])\n"
    "    shown(lc_.done(), Y_CIVIL, Y_BOMB)")
open(p,'w',encoding='utf-8').write(s)
# sweep: west door window by year
p='/home/claude/film/tests_keep/sweep_airfield.py'; s=open(p,encoding='utf-8').read()
rep("  4. Buses: never on taxilane C; one at the west door (x 120.5) in frames 0..104 and 4694..4900.",
    "  4. Buses: never on taxilane C; one waits at the west door (x 120.5) in frames 0..104, and through frames 4694..4900 one waits at the\n     west stop of the day: by the arrivals hall (x 190) while the arcade's crane stands on the front road, at the west door from 2024.45.")
rep("            nwin[key] += 1; west_door[key] += any(on(e) and abs(e.location.x-120.5) < 1. and 0 < e.location.y < 9 for e in m.ST['bus'])",
    "            wx = 120.5 if y >= m.Y_DOORS else 190.\n            nwin[key] += 1; west_door[key] += any(on(e) and abs(e.location.x-wx) < 1. and 0 < e.location.y < 14 for e in m.ST['bus'])\n"
    "    if m.Y_ARCADE[0]+.2 <= y < m.Y_DOORS and any(on(e) and 100 < e.location.x < 145 and -6 < e.location.y < 9 for e in m.ST['bus']): bad('bus under the arcade crane', f, round(y, 2))")
open(p,'w',encoding='utf-8').write(s)
