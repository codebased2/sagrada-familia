"""The airfield: everything on the ground outside the buildings, 1917 to the forecast years after 2026.

Terrain and fields; the river Someșul Mic (natural bed, the straight west reach of 2012-14 with its oxbow, the new
east channel dug from 2021, the forecast moment water takes it, the old loop filled); the runways by era (grass
field, the 1964-65 concrete 08/26 lengthened in 2005-06, runway 07/25 of 2011-13 with its lights as the AIP of
November 2026 lists them, the forecast 1,360 m extension over the old riverbed); taxiways and aprons from the map
with their stand paint and lights; aircraft, apron buses and service vehicles; the 1944 craters; roads, railway
and a scatter of neighbouring buildings; the 17 surveyed floodlight poles.

Round 2 (22 Dec 2026) rebuilt parking and lighting from research/round2/parking.md (ids F1..F26 below) and
research/round2/airfield.md (rows quoted as "airfield item N" from its list of changes). Round 1 is kept as
mod_airfield_round1.py. Dates: research/facts.md unless a report is named. Map: site/airport_osm.json and
site/airfield_site.json, (c) OpenStreetMap contributors, ODbL 1.0. Everything else: modules/NOTES_airfield.md.
AIP: positions and heights of the floodlight poles, runway length and light colours and spacings, approach-light
lengths, which taxiways have edge lights, stand numbers and headings.
MAPPED: runway, taxiways, aprons, stand lines and safety boxes, airside service roads, river, corridor, roads.
ESTIMATED: construction order and months, the bed of the west reach before 2012, the old Becaș, the old runway's exact
line, where aircraft stood before 2008, the heading of jets on stands 4 to 6 in 2008-17, which year each pole went
up, PAPI and stop-bar distances, every vehicle, the roof floodlights of 2008-23.
FORECAST: everything after 2026.95.
Owner's rule (ROUND2.md): from 2017.67 stands 4, 5 and 6 are EMPTY, and stand 23 is never occupied. Jets stand on
4, 5, 6 only from 2008.39 (the 2008 hall opens) and thin out from 2014.5. tests_keep/sweep_airfield.py asserts it.
No building is made inside x -60..330, y -5..180 (mod_terminals, mod_extension).
"""
from lib import *

# ================================================================ dated constants (decimal years)
# Source of every date is research/facts.md (its chapter in brackets) unless a report is named. ESTIMATE = this module's guess.
Y_LAND = 1917.96          # 15 Dec 1917: airfield at Szamosfalva / Someșeni (facts c02, medium)
Y_FIRST_SVC = 1928.59     # 2 Aug 1928: first passenger landing, a twin-engine Farman Goliath (facts c02, low on the day)
Y_CIVIL = 1932.25         # 1 Apr 1932: civil airport founded (facts c03, high)
Y_GOLIATH_END = 1933.4    # 1 May 1933: Junkers F 13 take over the Bucharest route (facts c03)
Y_TWINS = 1935.87         # 15 Nov 1935: twin-engine all-metal airliners (DC-2, Electra) on new routes (facts c03)
Y_BOMB = 1944.71          # Sept 1944: destroyed by bombing (facts c04, high; day and attacker unresolved)
Y_REPAIR = (1945.6, 1948.3)   # ESTIMATE: craters filled before flights resume in 1948 (facts c05)
Y_RESUME = 1948.3         # flights resumed in 1948 (facts c05, medium)
Y_OLD_EARTH = 1963.0      # ESTIMATE: earthworks inside the modernisation that began in 1960 (facts c05)
Y_OLD_RWY = (1964.0, 1965.9)  # 1964-65: first hard runway 08/26, 1,850 m, 30 m of concrete and two 7.5 m asphalt strips; apron 101 x 80 m (facts c05)
Y_OLD_LIGHTS = 1970.0     # "fully equipped" by 1970 (facts c05); no electricity on the field in 1933 (facts c03)
Y_JETS = 1996.7           # international traffic reopened 12 Sep 1996 (facts c06): first jets shown. Where they stood is a GUESS
Y_APRON_2005 = (2005.0, 2005.8)   # 2005: apron enlarged from 8,000 to 20,000 square metres (facts c06, medium); its poles: ESTIMATE (parking F18)
Y_OLD_EXT = (2005.2, 2006.6)  # 2005-06: old runway lengthened to 2,100 m (165 m west, 85 m east: airfield report), centre-line lights (facts c06)
Y_APRON1 = (2007.6, 2008.38)  # ESTIMATE: Apron 1 with the terminals begun 26 Jun 2007, arrivals open 22 May 2008 (facts c06)
Y_FRONT = 2008.39         # jets on stands 4, 5, 6 from the opening of the 2008 hall (director's decision; parking F7, F8)
Y_BUSES = 2008.39         # ESTIMATE: one apron bus from 2008; no source before October 2013 (parking, section 3)
Y_BUS_RULE = 2013.79      # 17 Oct 2013: passengers on foot forbidden on both aprons (AIP SUP 03/13, parking F7): three buses
Y_HALL_2009 = 2009.37     # departures hall opens (mod_terminals); before it buses load at the arrivals hall (ESTIMATE)
Y_DOORS = 2024.45         # buses stop at the arcade's doors once its crane has left the front road (mod_extension: outriggers there to about 2024.45)
Y_RWY = (2011.69, 2013.82)    # runway 07/25: works from 8 Sep 2011, inaugurated 26 Oct 2013 (facts c07, high)
Y_RWY_LIGHTS = 2013.80    # runway and approach lights with the opening (AIP SUP 03/13 of 17 Oct 2013: 840 m and 900 m of approach lights)
Y_RIV_W = (2012.4, 2014.6)    # river works contracted 2012; Becaș and Murători moved and the Someș put in a straight bed beside the
                              # new runway in 2012-13, the 1.4 km "by 2014", 53 % of the EU-funded works on 20 Oct 2014 (facts c07,
                              # c08, medium). The months, and the day water took the straight bed, are ESTIMATES
Y_APRON4 = (2013.79, 2014.25)     # "Apron 4" = stands 10 and 11 with taxiway G, built Oct 2013 to Mar 2014 (airfield report)
Y_APRON4_OPEN = 2014.5            # commissioned 30 June 2014 (parking F8, high)
Y_TAPER = (2014.5, 2017.67)       # stands 4, 5, 6 thin out as Apron 2 takes the traffic (director's decision)
Y_BLOCK = (2016.9, 2017.67)       # stands 13 to 18 with taxilane C: tendered Sep 2016, pavement on the image of 1 Sep 2017 (parking F9, F10);
                                  # the opening day was not found, so the aircraft arrive on the image date
Y_TWY_H = (2022.7, 2023.82)   # parallel taxiway H and link J in use 27 Oct 2023 (facts c09, high); start of works is an ESTIMATE
Y_APRON2_E = (2023.5, 2024.16)    # stands 19-22 and taxiway B opened 29 Feb 2024 (facts c09, parking F15, high)
Y_ARCADE = (2023.46, 2024.43)     # terminal extension works, as in mod_extension; Apron 1 grows about 9,000 square metres east (parking F16)
Y_ALSF2 = 2025.1          # ESTIMATE: red side rows on the runway 25 approach and touchdown-zone lights (in the AIP by 22 Jan 2026, not in 2013)
Y_FIRE = 2025.33          # fire station north of the runway complete 30 April 2025 (mod_terminals draws the building; only the paved link is here)
Y_BYPASS = (2006.0, 2011.8)   # Apahida-Vâlcele ring road: begun 2006, opened October 2011 (airfield report, medium)
Y_NE_ROAD = 2022.0        # ESTIMATE (illustrative): "Centura Cluj Nord Est" road north of the river
TONIGHT = (2026.9, 2027.0)    # the cold open and the same evening in c10: a fixed evening picture (parking F22)
# The new channel east of the bend. Excavated from summer 2021 (press, airfield report); a water main cut in Apahida in July 2022;
# on 28 Aug 2025 about 1.06 km wide and lined, then 0.63 km of narrower cut as far as the ring road, whose embankment is uncut, and
# about 100 m of ground left at the bend. No work in 2025; back on site in 2026, "about 80 %" on 25 Nov 2026 (facts c10).
# The spread between those points is an ESTIMATE. Shares are of the 3.3 km centre line; the ring road is at share 0.56.
RIV_E_DIG = [(2021.4, 0.), (2021.9, .36), (2022.6, .46), (2024.9, .548), (2026.2, .548), (2026.25, .57), (2027.3, 1.)]   # share of the trench open
RIV_E_LINE = [(2022.0, 0.), (2023.9, .357), (2026.2, .357), (2027.5, 1.)]                               # share with lined banks and dikes
Y_BRIDGE = (2027.0, 2027.5)   # FORECAST: a short road bridge where the ring road crosses the new bed (a 2-lane bridge is only "proposed" on the map)
Y_PLUG = (2027.3, 2027.6)     # FORECAST: the last plug of earth at the bend is dug out
Y_SWITCH = (2027.6, 2027.9)   # FORECAST: water takes the new channel; works "to finish at the end of 2027" (facts c10)
Y_DRAIN = (2027.85, 2028.2)   # FORECAST: old loop drains
Y_FILL = (2028.1, 2028.8)     # FORECAST: old loop filled across the runway line
Y_EXT = (2027.75, 2030.5)     # FORECAST: tender early 2027, about three years of works, may start at the Apahida end (facts c11).
                              # The August 2025 strategy says 36 months and December 2030: the film finishes about five months early
EXT_LEN = 3400.           # FORECAST: planned length in metres (facts c11; 3,420 m in the airport's papers, 3,500 m also quoted)
def W_DIG(y): return lin(y, Y_RIV_W[0], Y_RIV_W[0]+1.1)         # west reach: trench, lining, water (shares of its length)
def W_LINE(y): return lin(y, Y_RIV_W[0]+.6, Y_RIV_W[1]-.3)
def W_WATER(y): return lin(y, Y_RIV_W[1]-.3, Y_RIV_W[1])
RWY_LEN = 2040.           # AIP AD 2.12: 2,040 x 45 m; the mapped way measures 2,027 m, so the object runs 13 m past the mapped east end
THR_07 = 240.             # threshold 07 displaced 240 m (AIP, high)
SHOW_LONG_HAUL = True      # FORECAST prop for the last second of the film (facts c11: "one wide-body aircraft, unmarked"); False removes it

# ================================================================ key places in the model frame (x west, y south)
RW_W, RW_E = (1453., -329.), (-539., -705.)        # runway 07/25 as mapped, OSM way 243437827 (west end first); the axis is kept, the length is the AIP's
_rl = math.dist(RW_W, RW_E); _ru = ((RW_E[0]-RW_W[0])/_rl, (RW_E[1]-RW_W[1])/_rl)
def rw_sn(x, y):
    """Model point -> (s along runway 07/25 from its west end, n north of the centreline)."""
    dx, dy = x-RW_W[0], y-RW_W[1]; return dx*_ru[0]+dy*_ru[1], -dx*_ru[1]+dy*_ru[0]
PAVED_END = 2167.                                  # s of the end of the pavement beyond threshold 25 (mapped, OSM way 1236142185): 127 m, with
                                                   # yellow chevrons. The AIP declares NO stopway: it is a pre-threshold area (airfield item 4)
# Old runway 08/26 lies under taxiways D and E (AIP 2013: "old runway becomes taxiway D"). Leg from its 2006 east end, running
# west. East end and length from the Landsat readings in facts c05/c06 (plus or minus 60 m): 1965 runway = 85..1935 m of it,
# which are also the displaced thresholds of 2006-13 (85 m at the 26 end, 165 m at the 08 end: airfield report, medium).
OLD_E, OLD_DIR, OLD_FULL, OLD_65 = (-690., -306.), (.99825, .05911), 2100., (85., 1935.)
OLD_KEEP = (1248., 1840.)                          # ESTIMATE: this stretch (model x 556..1147) was broken out when taxiway H was built
CH_W1 = [(1105., -724.), (801., -704.), (-410., -925.)]                         # west reach as mapped (river way nodes)
BRIDGE = (-2215., -1260.)                          # where the ring road meets the corridor (the narrow cut of Aug 2025 ends at about (-2201, -1265))
ROAD_GAP = 34.                                     # half-length of the ground left under the ring road until the forecast bridge
_c0, _c1 = (-410., -925.), (-2537., -1320.); _cl = math.dist(_c0, _c1); _cs = math.dist(_c0, BRIDGE)
CH_E = [_c0, tuple(_c0[i]+(_c1[i]-_c0[i])*(_cs-ROAD_GAP)/_cl for i in (0, 1)), tuple(_c0[i]+(_c1[i]-_c0[i])*(_cs+ROAD_GAP)/_cl for i in (0, 1)),
        _c1, (-2676., -1370.), (-3530., -1840.)]   # centre line of the mapped corridor (OSM way 1192504281), cut in two at the ring road
PLUG = 125.                                        # ground left at the bend in Aug 2025 (facts c10: "about 100 m")
# ESTIMATE: the bed of the west reach before 2012. It keeps the present bed to about x 840, runs through the mapped oxbow
# (OSM way 1337250262), then swings south into the bulge of the airport boundary (the 1985 Landsat reading has a bend at
# about (-176, -819)). The same reading puts a deeper loop to the north at x 60..470; that is not followed here.
OLD_WEST = [(1105, -724), (1057, -713), (937, -707), (841, -699), (765, -733), (665, -800), (560, -870), (480, -912), (420, -925), (393, -920),
            (352, -905), (313, -908), (283, -912), (246, -922), (213, -924), (185, -933), (133, -953), (102, -967), (68, -966),
            (12, -952), (-28, -938), (-48, -915), (-85, -878), (-135, -832), (-180, -806), (-235, -792), (-290, -805),
            (-335, -840), (-375, -882), (-410, -925)]
# ESTIMATE: the Becaș stream before 2012. "The new runway lies over the former Becaș valley" (facts c07); the line itself is a guess.
OLD_BECAS = [(1525, -567), (1330, -455), (1060, -440), (700, -500), (330, -585), (40, -660), (-120, -745), (-180, -806)]
# the grass flying field, 1917-1964 (ESTIMATE: the ground the later runway and aprons stand on)
FIELD = [(1230, -60), (880, -28), (610, -12), (440, 30), (-60, 6), (-480, 40), (-860, 10), (-880, -170), (-770, -300), (-760, -400),
         (-700, -455), (1250, -345), (1330, -200)]
# aprons. 1965: 101 x 80 m in front of the old terminal (facts c05; exact place is an ESTIMATE). Apron 1 (OSM way 175699280)
# is split by era: the west apron of 2005, the part of 2008 and (ESTIMATE, parking F16) the 9,000 square metres east of x 100
# that came with the arcade and stand 23. Apron 2 (way 596999728) is split in its three steps (parking F8, F10, F15).
APRON_65 = [(335, -47), (234, -47), (234, 34), (335, 34)]
APRON_05 = [(419, -70), (297, -78), (258, -80), (255, 34), (267, 34), (307, 33), (316, 34), (411, 42), (415, -7), (416, -11)]
APRON_1W = [(297, -78), (302, -138), (249, -134), (117, -126), (100, -135), (100, 9), (145, 9),
            (140, 47), (153, 46), (165, 46), (235, 40), (235, 34), (248, 34), (255, 34), (258, -80)]
APRON_1X = [(100, -135), (89, -151), (49, -152), (33, -67), (25, -32), (17, 9), (100, 9)]
APRON_4 = [(-227, -407), (-320, -424), (-342, -306), (-348, -261), (-328, -256), (-258, -248), (-245, -311)]
APRON_2B = [(-328, -256), (-331, -215), (-359, -67), (-294, -62), (-290, -87), (-180, -67), (-150, -231), (-206, -240), (-258, -248)]
APRON_2E = [(-342, -306), (-479, -314), (-482, -272), (-472, -265), (-470, -254), (-509, -48), (-402, -28), (-401, -33), (-358, -256),
            (-355, -260), (-348, -261)]
PAD_E = [(-693, -325), (-697, -253), (-659, -249), (-611, -268), (-561, -266), (-561, -274), (-482, -272), (-479, -314)]
# Stands: tail end -> nose (the nose stands at the second point). Headings from the AIP charts (parking F3): 14, 16, 18 and 19 to 22 nose
# west; 13, 15, 17 and 10, 11 nose east; 1 to 3 nose north; 7 to 9 nose south. 'a' and 'b' are ESTIMATED places on the 1965 apron.
# 4, 5, 6: jets of 2008-17 were self-manoeuvring (AIP SUP 03/13), so they are NOT nose-in here: they stand broadside, nose west, with the
# fuselage 14 m north of the published stop point. Broadside and the 14 m are ESTIMATES (illustrative). Stand 23 has no entry: never occupied.
FRONT = {'4': (227., -45.), '5': (178., -42.), '6': (128., -39.), '23': (78., -36.)}       # AIP stop points (parking report)
STAND = {'a': ((262, -40), (262, 6)), 'b': ((310, -40), (310, 6)),
         '2': ((364, -18), (362, -60)), '8': ((338, -14), (338, 27)), '9': ((287, -16), (287, 24)),
         '10': ((-210, -379), (-283, -392)), '11': ((-218, -334), (-291, -348)), '13': ((-239, -221), (-312, -235)),
         '14': ((-239, -221), (-164, -207)), '15': ((-248, -172), (-319, -186)), '16': ((-248, -172), (-176, -158)),
         '17': ((-257, -123), (-330, -137)), '18': ((-257, -123), (-186, -109)), '19': ((-454, -235), (-383, -222)),
         '20': ((-463, -186), (-393, -174)), '21': ((-472, -137), (-403, -123)), '22': ((-480, -88), (-411, -75))}
for _k in ('4', '5', '6'): STAND[_k] = ((FRONT[_k][0]-18.75, FRONT[_k][1]-14.), (FRONT[_k][0]+18.75, FRONT[_k][1]-14.))
NEVER = ('23', '1', '3', '12')                     # 23: owner's rule; 1 and 3: too small for these jets (parking F2); 12: emergency position (F4)
TONIGHT_LIT, TONIGHT_DARK = ('19', '20', '21', '13', '15'), '16'     # parking F22 and its item 5 (the choice of stands is the researcher's)
# early aircraft stand on the grass north of the pre-war buildings (x, y, heading); positions are ESTIMATES
SPOTS_BIP = [(300, -140, 1.7), (262, -168, 2.0), (236, -150, 1.5)]
SPOTS_TWIN = [(345, -92, 2.2), (410, -118, 2.9), (520, -105, 2.5)]
CIRCLE = (450., -60., 35.)                         # the white landing circle of 1932 (seen in an air photo, buildings_history P1); its diameter, 60 to 100 m, is an ESTIMATE
SPOTS_GOL = [(380, -172, 2.4), (330, -196, 2.1)]
# Airside service roads as mapped (OSM ways 1192305008, 1192305006, 1192305007, 1336779805, 1420810207, 175698114).
SVC_FRONT = [(247.5, 34.0), (209.6, 15.9), (150.8, 0.7), (-8.9, 3.7), (-33.5, 4.1)]         # between the stand heads and the terminals (parking F6)
SVC_EAST = [(-33.5, 4.1), (-68.2, 1.9), (-82.3, .9), (-137.6, -2.8), (-251.9, -8.4), (-275.1, -12.2), (-289.6, -18.9), (-297.3, -29.8), (-300.3, -43.), (-298.7, -76.1)]
SVC_E2 = [(-275.1, -12.2), (-400.5, -33.3)]                                                  # to the stands of 2024
SVC_BR = [(-68.2, 1.9), (-35.8, -12.9), (25.5, -31.5)]                                       # to the east corner of Apron 1
SVC_OLD = [(-82.3, .9), (-84.5, -43.), (-94.5, -241.6)]                                      # mapped as a disused taxiway; the only way to stands 10, 11
def front_y(x): return .7+(150.8-x)*3./159.7 if x <= 150.8 else .7+(x-150.8)*.2585          # y of the front road's centre line
DOOR_X = (30.9, 75.7, 120.5)                       # bus stops on the front road: ground-floor doors of the arcade are every 12.8 m (mod_extension)
ZEBRA_X = (221., 172., 122., 72.)                  # four crossings, 6 m east of each stand line (Apron 1 chart, parking F6 and item 4)
EDGE_2E = [(-400.5, -33.3), (-401., -60.), (-393., -100.), (-383.5, -150.), (-374., -200.)]   # along the heads of stands 22 to 19, on the apron (ESTIMATE). The wedge
                                                   # between the two rows of stands is grass with the pole rows on the map, so no bus runs there
# Floodlight poles: AIP AD 2.10 obstacle table, converted with research/round2/_parking_conv.py (parking F18). x, y, height, aim, year.
# Positions and heights are surveyed; the year each went up is assigned from the survey numbering and the apron it lights (ESTIMATE).
POLES = [(215, -22, 18.4, (224, -72), Y_ARCADE[1]), (139, -15, 18.4, (152, -68), Y_ARCADE[1]), (62, -11, 18.4, (80, -66), Y_ARCADE[1]),
         (392, -84, 20.5, (384, -36), Y_APRON_2005[1]), (332, -88, 20.5, (334, -38), Y_APRON_2005[1]),
         (369, 41, 18.5, (372, 2), Y_APRON_2005[1]), (324, 41, 20.1, (326, 0), Y_APRON_2005[1]), (267, 36, 18.5, (276, -2), Y_APRON_2005[1]),
         (-343, -355, 20.5, (-272, -368), Y_APRON4_OPEN),
         (-169, -108, 21.1, (-218, -116), Y_BLOCK[1]), (-153, -185, 21.0, (-202, -190), Y_BLOCK[1]), (-241, -73, 20.3, (-252, -128), Y_BLOCK[1]),
         (-338, -238, 21.0, (-282, -226), Y_BLOCK[1]), (-348, -158, 20.8, (-292, -168), Y_BLOCK[1]),
         (-357, -219, 21.0, (-418, -228), Y_APRON2_E[1]), (-372, -143, 20.9, (-432, -152), Y_APRON2_E[1]), (-387, -63, 21.0, (-444, -84), Y_APRON2_E[1])]
# Floodlights on the hall fronts: the Apron 1 chart draws seven on the terminal roofs of the pre-2024 outline (parking F18). Their visible
# fixtures belong to mod_terminals (two on the west part of the departures front, four on the arrivals front, one on the link); this module
# only supplies the real light behind six of them, so there is exactly one set of fixtures. x, y, z, aim, from, until, watts.
HALL_Y = 46.1                                      # north facade of the 2009 departures hall (mod_terminals, round 2); its pointed bay reaches y 40.1 at x 74
def _arr_y(x): return 45.6+(x-165.3)*(40.4-45.6)/(234.7-165.3)      # the arrivals hall's front, as mapped
ROOF_FLOODS = [(105., HALL_Y-.9, 12.3, (120, -45), Y_HALL_2009, Y_ARCADE[0], 12000.), (128., HALL_Y-.9, 12.3, (160, -48), Y_HALL_2009, Y_ARCADE[0], 12000.)]+[
               (x, _arr_y(x)-.9, 12.3, (x+6., -50.), Y_APRON1[1], None, 8000.) for x in (176., 193., 210., 227.)]
FLOOD_W = 20000.                                   # spot power of a pole in watts (look, not data)
NO_BUILD = (-60., 330., -5., 180.)                  # box owned by the terminal modules
# buildings mod_terminals models from the same map (its NOTES_terminals.md); they are skipped in the scatter here
THEIRS = set('w1192304992 w1192304993 w1192305005 w1192332054 w1192332055 w1420692229 w1420810208 w1513977235 w175699273 w175699274 w175699275 '
             'w277371955 w277372114 w277372247 w277372322 w325884941 w975804443 w975804444 w975804445 w975804446 w975804447 w975804448 w975804449 '
             'w975804450 w975804451 w975804452 w1336779798 w1495460400 w1495460401'.split())      # the last three: car park and bus terminal of 2023-25

SITE = json.load(open(os.path.join(HERE, 'site', 'airfield_site.json'), encoding='utf-8'))
# Levels, lowest first. Surfaces that can overlap never share a level (coincident faces render as black shards).
Z_LAND, Z_GRASS, Z_BANK, Z_BED, Z_WATER, Z_EARTH, Z_BASE, Z_RWY, Z_TAXI, Z_ROAD, Z_MARK = -.12, -.07, -.058, -.05, -.04, -.055, -.045, -.036, -.025, -.028, .004
Z_TEARTH, Z_AEARTH, Z_SVC, Z_RWY2 = -.0535, -.0462, -.0265, -.004     # taxiway earthworks (+.0005 per level), apron earthworks, service roads, runway 07/25
# old runway: shoulders Z_RWY, concrete +.004, broken-out rubble +.0075; runway 07/25: shoulders Z_RWY2-.002, concrete Z_RWY2, so it lies over the taxiway ends
TAXI_STEP = .0015                                                    # taxiways that touch get levels this far apart, from Z_TAXI up to about -.008; aprons are at 0
LZ = dict(taxi=.012, tedge=.014, stand=.016, cl=.018, edge=.020, bar=.022, app=.024, tdz=.026, stop=.028)   # glow pools by family

# ================================================================ helpers
MAT = {}                                             # this module's own materials (lib.M is left alone)
GROW, SHOWS, LIGHTS = [], [], []                     # the clock's registries, filled by build()
PLACED = []                                          # taxiway centre-line lamps already planted (no two glows on one spot)
ST = {}                                              # named objects and groups used by apply()

class B(Batch):
    """lib.Batch that also accepts this module's materials."""
    def done(s, bevel=0, pivot=None):
        if not s.v: return None
        if pivot: s.v = [(a-pivot[0], b-pivot[1], c-pivot[2]) for a, b, c in s.v]
        me = bpy.data.meshes.new(s.n); me.from_pydata(s.v, [], s.f); me.materials.append(MAT.get(s.m) or M[s.m])
        o = bpy.data.objects.new(s.n, me); S.collection.objects.link(o)
        if s.sm:
            me.polygons.foreach_set('use_smooth', [True]*len(me.polygons)); me.set_sharp_from_angle(angle=math.radians(40))
        if pivot: o.location = pivot
        return o

class Leg:
    """A straight stretch with its own frame: x along from a to b, y to the left. Objects built in that frame and
    placed with put() can be grown from a by scaling x."""
    def __init__(s, a, b):
        s.a = (float(a[0]), float(a[1])); dx, dy = b[0]-a[0], b[1]-a[1]; s.L = math.hypot(dx, dy); s.ang = math.atan2(dy, dx); s.u = (dx/s.L, dy/s.L)
    def w(s, x, y=0.): return (s.a[0]+s.u[0]*x-s.u[1]*y, s.a[1]+s.u[1]*x+s.u[0]*y)
    def put(s, o):
        if o: o.location = (s.a[0], s.a[1], 0); o.rotation_euler = (0, 0, s.ang)
        return o

def rect(b, x0, x1, y0, y1, z): b.quad((x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z))
def lin(x, a, b): return min(1., max(0., (x-a)/(b-a))) if b != a else float(x >= a)
def pw(x, pts):
    """Piecewise-linear progress through [(year, value), ...]."""
    if x <= pts[0][0]: return pts[0][1]
    for (a, va), (b_, vb) in zip(pts, pts[1:]):
        if x <= b_: return va+(vb-va)*(x-a)/(b_-a)
    return pts[-1][1]
def hsh(*k):
    """Deterministic 0..1 from any key (Python's own hash is salted per process)."""
    h = 2166136261
    for c in repr(k).encode(): h = ((h ^ c)*16777619) & 0xffffffff
    h ^= h >> 15; h = (h*2246822519) & 0xffffffff; h ^= h >> 13
    return (h & 0xffffff)/float(0x1000000)
def smooth_line(pts, step=25.):
    """Catmull-Rom resample of a polyline at about step metres."""
    P = [V((p[0], p[1])) for p in pts]; out = []
    for i in range(len(P)-1):
        p0, p1, p2, p3 = P[max(i-1, 0)], P[i], P[i+1], P[min(i+2, len(P)-1)]; n = max(1, int((p2-p1).length/step))
        for k in range(n):
            t = k/n; out.append(.5*((2*p1)+(-p0+p2)*t+(2*p0-5*p1+4*p2-p3)*t*t+(-p0+3*p1-3*p2+p3)*t**3))
    out.append(P[-1]); return [(q.x, q.y) for q in out]
def offsets(pts, w):
    n = len(pts); L, R = [], []
    for i, (x, y) in enumerate(pts):
        a, b_ = pts[max(i-1, 0)], pts[min(i+1, n-1)]; dx, dy = b_[0]-a[0], b_[1]-a[1]; d = math.hypot(dx, dy) or 1.; nx, ny = -dy/d, dx/d
        L.append((x+nx*w/2, y+ny*w/2)); R.append((x-nx*w/2, y-ny*w/2))
    return L, R
def ribbon(b, pts, w, z, zf=None):
    """A strip of width w along a polyline; zf(x, y) drapes it on the relief."""
    L, R = offsets(pts, w); zz = [z+(zf(*p) if zf else 0.) for p in pts]
    for i in range(len(pts)-1):
        b.quad((R[i][0], R[i][1], zz[i]), (R[i+1][0], R[i+1][1], zz[i+1]), (L[i+1][0], L[i+1][1], zz[i+1]), (L[i][0], L[i][1], zz[i]))
def poly(b, pts, z): b.ngon([(x, y, z) for x, y in pts])
def seg_len(pts): return sum(math.dist(a, b_) for a, b_ in zip(pts, pts[1:]))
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
    return lv, [q[0] for q in S_]
def cut(pts, n):
    """Split a polyline into n runs of about equal length (neighbours share a point)."""
    tot = seg_len(pts); out = [[pts[0]]]; acc = 0.
    for a, b_ in zip(pts, pts[1:]):
        acc += math.dist(a, b_); out[-1].append(b_)
        if acc >= tot*len(out)/n and len(out) < n: out.append([b_])
    return [r for r in out if len(r) > 1]
def grow(o, t0, t1, ax=0, off=None, fn=None):
    if o: GROW.append((o, t0, t1, ax, off, fn))
    return o
def shown(objs, t0, t1=None, fn=None):
    objs = [o for o in (objs if isinstance(objs, (list, tuple)) else [objs]) if o]
    if objs: SHOWS.append((objs, t0, t1, fn))
    return objs
def instances(objs, name, n):
    """n movable copies of a model built at the origin (meshes shared): a list of empties."""
    out = []
    for i in range(n):
        e = group('%s %d' % (name, i))
        for o in objs:
            if not o: continue
            c = o if i == 0 else bpy.data.objects.new('%s %s %d' % (o.name, name, i), o.data)
            if i: S.collection.objects.link(c)
            c.parent = e
        out.append(e)
    return out
def place(e, x=0., y=0., ang=0., on=True):
    if on: e.location = (x, y, 0); e.rotation_euler = (0, 0, ang)
    for c in e.children: c.hide_render = c.hide_viewport = not on
def heading(a, b_): return math.atan2(-(b_[0]-a[0]), b_[1]-a[1])        # rotation that turns local +y (the nose) along a -> b

# ---------------------------------------------------------------- materials
def _materials():
    P = lambda k, name, col, rough=.85, **kw: MAT.__setitem__(k, pbr(name, col, rough, **kw))
    P('rwy', 'Runway concrete 2013', (.20, .205, .21), .7, noise=.12, nscale=.03)
    P('rwy_old', 'Runway concrete 1960s', (.15, .145, .135), .75, noise=.2, nscale=.04)
    P('asph', 'Asphalt', (.045, .046, .05), .7, noise=.15, nscale=.05)
    P('road', 'Road asphalt', (.07, .07, .072), .75)
    P('road_old', 'Road gravel', (.20, .17, .12), .9, noise=.2, nscale=.05)
    P('rail', 'Railway ballast', (.11, .095, .085), .9)
    P('earth', 'Bare earth', (.22, .15, .09), .95, noise=.3, nscale=.03)
    P('gravel', 'Compacted base', (.31, .28, .24), .95, noise=.2, nscale=.08)
    P('fill', 'Fresh fill', (.25, .175, .10), .95, noise=.35, nscale=.02)
    P('mud', 'River mud', (.05, .042, .032), .45, noise=.3, nscale=.05)
    P('lining', 'Bank lining', (.30, .30, .285), .8, noise=.12, nscale=.2)
    P('dike', 'Grassed dike', (.055, .085, .03), .95, noise=.3, nscale=.05)
    P('bank', 'River bank', (.035, .055, .022), .95, noise=.35, nscale=.04)
    P('tree', 'Riverside trees', (.016, .036, .014), .95, noise=.4, nscale=.08)
    P('strip', 'Worn grass strip', (.115, .125, .055), .95, noise=.3, nscale=.02)
    P('crater', 'Crater earth', (.045, .035, .025), .95, noise=.3, nscale=.15)
    P('rim', 'Crater rim', (.16, .12, .075), .95, noise=.3, nscale=.2)
    P('house', 'Plaster', (.24, .215, .18), .9, noise=.15, nscale=.02)
    P('tile', 'Roof tile', (.13, .05, .032), .85, noise=.25, nscale=.03)
    P('shed', 'Industrial sheet', (.20, .21, .22), .6, metal=.3, noise=.15, nscale=.02)
    P('fabric', 'Doped fabric', (.42, .38, .25), .6)
    P('olive', 'Olive drab', (.09, .10, .045), .7)
    P('alu', 'Bare aluminium', (.52, .53, .55), .32, metal=.85)
    P('machine', 'Machine yellow', (.75, .42, .02), .5)
    P('bus', 'Bus white', (.72, .73, .74), .35, coat=.4)
    P('truck', 'Truck grey', (.30, .31, .33), .5)
    P('wsock', 'Windsock', (.85, .25, .03), .7)
    for k, col, s in (('l_white', (1, .9, .68), 70), ('l_glow', (1, .88, .62), 8), ('l_blue', (.03, .16, 1), 9), ('l_green', (.03, 1, .2), 10),
                      ('l_red', (1, .03, .01), 12), ('l_amber', (1, .5, .12), 9), ('l_head', (1, .93, .8), 60), ('l_win', (1, .8, .5), 6), ('bus_win', (1, .86, .64), 1.6)):
        MAT[k] = emit('Airfield light '+k, col, s)
    # river water: dark, mirror-like, a little lighter than the ground under a dusk sky
    m, n, l = mat('River water'); out = n['Material Output']; g = n.new('ShaderNodeNewGeometry')
    t = n.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = .09; t.inputs['Detail'].default_value = 2; l.new(g.outputs['Position'], t.inputs['Vector'])
    bp = n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = .03; bp.inputs['Distance'].default_value = .4; l.new(t.outputs['Fac'], bp.inputs['Height'])
    gl = n.new('ShaderNodeBsdfGlossy'); gl.inputs['Roughness'].default_value = .07; gl.inputs['Color'].default_value = (.15, .20, .29, 1); l.new(bp.outputs['Normal'], gl.inputs['Normal'])
    df = n.new('ShaderNodeBsdfDiffuse'); df.inputs['Color'].default_value = (.012, .022, .036, 1)
    fr = n.new('ShaderNodeFresnel'); fr.inputs[0].default_value = 1.33
    a = n.new('ShaderNodeMath'); a.operation = 'ADD'; a.inputs[1].default_value = .30; a.use_clamp = True; l.new(fr.outputs[0], a.inputs[0])
    mx = n.new('ShaderNodeMixShader'); l.new(a.outputs[0], mx.inputs[0]); l.new(df.outputs[0], mx.inputs[1]); l.new(gl.outputs[0], mx.inputs[2]); l.new(mx.outputs[0], out.inputs[0])
    MAT['water'] = m
    # farmland in long parcels on the valley floor, woods on the slopes, blue haze with distance
    m, n, l = mat('Fields and slopes'); b = n['Principled BSDF']; b.inputs['Roughness'].default_value = .95; g = n.new('ShaderNodeNewGeometry')
    def bricks(rot, w, h):
        mp = n.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value[2] = rot; mp.inputs['Scale'].default_value = (.02, .02, .02); l.new(g.outputs['Position'], mp.inputs[0])
        br = n.new('ShaderNodeTexBrick'); br.offset = .5; br.inputs['Scale'].default_value = 1; br.inputs['Brick Width'].default_value = w/50; br.inputs['Row Height'].default_value = h/50
        br.inputs['Mortar Size'].default_value = .02; br.inputs['Mortar Smooth'].default_value = .3; br.inputs['Bias'].default_value = 0
        br.inputs['Color1'].default_value = (.030, .062, .022, 1); br.inputs['Color2'].default_value = (.15, .13, .062, 1); br.inputs['Mortar'].default_value = (.026, .046, .02, 1)
        l.new(mp.outputs[0], br.inputs[0]); return br.outputs['Color']
    def mixc(fac, a_, b_):
        k = n.new('ShaderNodeMix'); k.data_type = 'RGBA'
        if isinstance(fac, float): k.inputs[0].default_value = fac
        else: l.new(fac, k.inputs[0])
        for i, q in ((6, a_), (7, b_)):
            if isinstance(q, tuple): k.inputs[i].default_value = q
            else: l.new(q, k.inputs[i])
        return k.outputs[2]
    def noise(scale, lo, hi):
        t = n.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = scale; t.inputs['Detail'].default_value = 4; l.new(g.outputs['Position'], t.inputs['Vector'])
        r = n.new('ShaderNodeMapRange'); r.inputs['From Min'].default_value = lo; r.inputs['From Max'].default_value = hi; l.new(t.outputs['Fac'], r.inputs['Value']); return r.outputs['Result']
    parcels = mixc(noise(.0016, .45, .55), bricks(.33, 240., 34.), bricks(1.82, 170., 28.))
    sp = n.new('ShaderNodeSeparateXYZ'); l.new(g.outputs['Position'], sp.inputs[0])
    up = n.new('ShaderNodeMapRange'); up.inputs['From Min'].default_value = 6; up.inputs['From Max'].default_value = 45; l.new(sp.outputs['Z'], up.inputs['Value'])
    wood = n.new('ShaderNodeMath'); wood.operation = 'MULTIPLY'; l.new(up.outputs['Result'], wood.inputs[0]); l.new(noise(.004, .35, .6), wood.inputs[1])
    land = mixc(wood.outputs[0], parcels, mixc(noise(.02, .3, .7), (.014, .032, .014, 1), (.03, .05, .02, 1)))
    cam = n.new('ShaderNodeCameraData'); far = n.new('ShaderNodeMapRange'); far.inputs['From Min'].default_value = 1500; far.inputs['From Max'].default_value = 9000; far.inputs['To Max'].default_value = .55
    l.new(cam.outputs['View Distance'], far.inputs['Value']); l.new(mixc(far.outputs['Result'], land, (.030, .045, .085, 1)), b.inputs['Base Color'])
    MAT['land'] = m

# ---------------------------------------------------------------- relief
def _relief():
    """Hills from the pack's elevation grid, pressed flat across the valley floor the airfield stands on."""
    R = SITE['relief']; nx, ny, st, x0, y0 = R['nx'], R['ny'], R['step'], R['x0'], R['y0']
    H = np.array(R['h'], 'f').reshape(ny, nx); xs = x0+st*np.arange(nx); ys = y0+st*np.arange(ny); X, Y = np.meshgrid(xs, ys)
    keep = []                                                            # everything this module lays flat on the ground
    for a, b_ in ((RW_W, RW_E), (CH_E[0], CH_E[1]), (CH_E[2], CH_E[3]), ((1700, -280), (RW_W)), (RW_E, (-3600, -1280)), ((-1000, 250), (1200, 130))):
        n = int(math.dist(a, b_)/120)+2; keep += [(a[0]+(b_[0]-a[0])*i/(n-1), a[1]+(b_[1]-a[1])*i/(n-1)) for i in range(n)]
    for k in ('river_upstream', 'river_east_old', 'river_downstream'): keep += [tuple(p) for p in SITE[k][::2]]
    K = np.array(keep); D = np.full(X.shape, 1e9)
    for kx, ky in K: D = np.minimum(D, np.hypot(X-kx, Y-ky))
    d = np.maximum(0, H-8.); Z = d*d/(d+12.); m = np.clip((D-380.)/800., 0, 1); Z *= m*m*(3-2*m)
    edge = np.minimum(np.minimum(X-xs[0], xs[-1]-X), np.minimum(Y-ys[0], ys[-1]-Y)); Z = np.maximum(Z, 60.*np.clip(1-edge/700., 0, 1)*(D > 1500))
    def gz(x, y):
        a = min(max((x-x0)/st, 0), nx-1.001); b_ = min(max((y-y0)/st, 0), ny-1.001); i, j = int(a), int(b_); fa, fb = a-i, b_-j
        return float((Z[j, i]*(1-fa)+Z[j, i+1]*fa)*(1-fb)+(Z[j+1, i]*(1-fa)+Z[j+1, i+1]*fa)*fb)
    t = B('Terrain', 'land', True)
    t.add([(float(X[j, i]), float(Y[j, i]), float(Z[j, i])+Z_LAND) for j in range(ny) for i in range(nx)],
          [(j*nx+i, j*nx+i+1, (j+1)*nx+i+1, (j+1)*nx+i) for j in range(ny-1) for i in range(nx-1)])
    t.done()
    s = B('Far land', 'land'); s.quad((-40000, -40000, -6), (40000, -40000, -6), (40000, 40000, -6), (-40000, 40000, -6)); s.done()
    return gz

# ---------------------------------------------------------------- river
def _trees(b, pts, rng, width, dens=.5, step=28., skip=None):
    """Low riverside trees on both banks of a polyline; skip(x, y) leaves a clearing (same random sequence either way)."""
    acc = 0.
    for p, q in zip(pts, pts[1:]):
        d = math.dist(p, q); ux, uy = (q[0]-p[0])/(d or 1), (q[1]-p[1])/(d or 1); s = step-acc
        while s < d:
            for side in (-1, 1):
                if rng.random() < dens:
                    o = side*(width/2+rng.uniform(3, 14)); x, y = p[0]+ux*s-uy*o, p[1]+uy*s+ux*o; r = rng.uniform(3.5, 6.5); h = rng.uniform(7, 13)
                    a0 = rng.uniform(0, 1.2); rings = [[(x+r*k*math.cos(a0+a), y+r*k*math.sin(a0+a), h*z) for a in np.linspace(0, 2*math.pi, 7)[:-1]] for k, z in ((.35, .12), (.95, .36), (1., .6), (.62, .86), (.12, 1.))]
                    if skip and skip(x, y): continue
                    b.loft(rings); b.tube((x, y, 0), (x, y, h*.14), .28, n=4, caps=False)       # a rounded crown on a short trunk
            s += step
        acc = d-(s-step)
def _channel(name, pts, t_dig, t_line, t_water, t_green, plug=0., water_w=30., skip=()):
    """A regularised channel along straight legs: stripped corridor, trench between raw dikes, lined banks, water.
    t_dig, t_line, t_water are functions year -> 0..1 share of the whole length. Returns [(leg, from, to)], length;
    the first leg starts where the plug of unexcavated ground ends."""
    legs = [Leg(a, b_) for a, b_ in zip(pts, pts[1:])]; tot = sum(g.L for g in legs); acc = 0.; out = []
    hw, sl, cr, ou, hd = water_w/2, 6., 4., 5., 1.8
    for i, g in enumerate(legs):
        ze = (i % 2)*.002; hd = 1.8+(i % 2)*.004                             # legs overlap at the bends: alternate their flat levels
        if i in skip:                                                        # ground left uncut (the ring road): only its water, when it comes
            wa = B('%s water %d' % (name, i), 'water'); rect(wa, 0, g.L, -hw-.6, hw+.6, .22+ze)
            grow(g.put(wa.done()), 0, 1, fn=lambda y, a=acc/tot, b_=(acc+g.L)/tot: lin(t_water(y), a, b_)); acc += g.L; continue
        x0 = plug if i == 0 else 0.; lo, hi = (acc+x0)/tot, (acc+g.L)/tot; h = Leg(g.w(x0), g.w(g.L)); L = h.L
        st = B('%s corridor %d' % (name, i), 'earth'); rect(st, 0, L, -hw-sl-cr-ou-9, hw+sl+cr+ou+9, Z_EARTH+ze)
        bd = B('%s trench %d' % (name, i), 'mud'); rect(bd, 0, L, -hw, hw, Z_BED+ze)
        dk, dg, ln, wa = (B('%s %s %d' % (name, k, i), m) for k, m in (('raw dikes', 'fill'), ('grassed dikes', 'dike'), ('lining', 'lining'), ('water', 'water')))
        for s_ in (-1, 1):
            a0, a1, a2, a3 = s_*hw, s_*(hw+sl), s_*(hw+sl+cr), s_*(hw+sl+cr+ou)
            for bb in (dk, dg):
                q = [(0, a1, hd), (L, a1, hd), (L, a2, hd), (0, a2, hd)]; bb.quad(*(q if s_ > 0 else q[::-1]))
                q = [(0, a2, hd), (L, a2, hd), (L, a3, Z_GRASS), (0, a3, Z_GRASS)]; bb.quad(*(q if s_ > 0 else q[::-1]))
            q = [(0, a0, Z_BED), (L, a0, Z_BED), (L, a1, hd), (0, a1, hd)]; dk.quad(*(q if s_ > 0 else q[::-1]))
            q = [(0, a0, Z_BED+.03), (L, a0, Z_BED+.03), (L, a1, hd+.03), (0, a1, hd+.03)]; ln.quad(*(q if s_ > 0 else q[::-1]))
            q = [(0, a1-s_*.3, hd+.03), (L, a1-s_*.3, hd+.03), (L, a1+s_*2.2, hd+.03), (0, a1+s_*2.2, hd+.03)]; ln.quad(*(q if s_ > 0 else q[::-1]))
        rg = random.Random(int(L)+i); x = 25.                               # spoil heaps beside the raw trench, carted away as the banks are grassed
        while x < L-10:
            s_ = rg.choice((-1, 1)); yy = s_*(hw+sl+cr+ou+rg.uniform(5, 8)); r = rg.uniform(4, 6.5); hh = rg.uniform(2.2, 3.8)
            ring = [(x+r*math.cos(a), yy+r*.8*math.sin(a), Z_GRASS) for a in np.linspace(0, 2*math.pi, 7)[:-1]]
            dk.add(ring+[(x+rg.uniform(-1, 1), yy, hh)], [(k, (k+1) % 6, 6) for k in range(6)]); x += rg.uniform(30, 60)
        rect(wa, 0, g.L, -hw-.6, hw+.6, .22+ze)                             # the lined channel runs fuller than the natural bed
        sub = lambda fn, lo=lo, hi=hi: (lambda y: lin(fn(y), lo, hi))
        o_st, o_bd, o_dk, o_dg, o_ln = (h.put(bb.done()) for bb in (st, bd, dk, dg, ln)); o_wa = g.put(wa.done())
        grow(o_st, 0, 1, fn=sub(lambda y: min(1., t_dig(y)*1.04)), off=t_green)
        grow(o_bd, 0, 1, fn=sub(t_dig)); grow(o_dk, 0, 1, fn=sub(t_dig), off=t_green); grow(o_dg, 0, 1, fn=lambda y: float(y >= t_green))
        grow(o_ln, 0, 1, fn=sub(t_line)); grow(o_wa, 0, 1, fn=lambda y, a=acc/tot, b_=(acc+g.L)/tot: lin(t_water(y), a, b_))
        out.append((h, lo, hi)); acc += g.L
    return out, tot
def _river(gz):
    rng = random.Random(21); up = [tuple(p) for p in SITE['river_upstream']]; dn = [tuple(p) for p in SITE['river_downstream']]
    east = [tuple(p) for p in SITE['river_east_old']]; west = smooth_line(OLD_WEST, 22.)
    # the parts that never move
    wa, bk, tr = B('River, fixed reaches', 'water'), B('River banks, fixed', 'bank'), B('Riverside trees, fixed', 'tree', True)
    for pts in (up, dn): ribbon(wa, pts, 27, Z_WATER); ribbon(bk, pts, 46, Z_BANK); _trees(tr, pts, rng, 30)
    nb = B('Becaș stream, moved', 'water')
    for s_ in SITE['streams']:
        s_ = [tuple(p) for p in s_]; moved = {round(s_[0][0], -2), round(s_[-1][0], -2)} == {1500., 1000.}      # the reach laid round the runway's west end
        ribbon(nb if moved else wa, s_, 5, Z_WATER-.004, gz)
    shown(nb.done(), Y_RIV_W[0]+.1)
    for b_ in (wa, bk, tr): b_.done()
    # old west bed: river until the straight reach takes the water, then the mapped oxbow is all that is left
    wa, bk, tr = B('Old west bed water', 'water'), B('Old west bed banks', 'bank'), B('Old west bed trees', 'tree', True)
    ribbon(wa, west, 26, Z_WATER-.0015); ribbon(bk, west, 44, Z_BANK-.003); _trees(tr, west, rng, 30)
    shown(wa.done(), None, Y_RIV_W[1]); bk.done(); tr.done()
    bc = B('Old Becaș stream', 'water'); ribbon(bc, smooth_line(OLD_BECAS, 30.), 6, Z_WATER-.006); shown(bc.done(), None, Y_RIV_W[0]+.15)
    md = B('Old west bed, dry', 'mud'); ribbon(md, west, 22, Z_BED-.004); shown(md.done(), Y_RIV_W[1]-.3, Y_RIV_W[1]+3.)
    ox = B('Oxbow', 'water')
    for o in OSM:
        if tagv(o, 'water') == 'oxbow': r = [MP(p) for p in o['rings'][0]]; poly(ox, r[:-1] if r[0] == r[-1] else r, Z_WATER+.004)
        elif tagv(o, 'water') == 'wastewater' and o['type'] in ('Polygon', 'LineString'):
            r = [MP(p) for p in o['rings'][0]]; ST.setdefault('basins', B('Treatment basins', 'water')).ngon([(x, y, Z_WATER) for x, y in (r[:-1] if r[0] == r[-1] else r)])
    shown(ox.done(), Y_RIV_W[1]-.1)
    if 'basins' in ST: shown(ST.pop('basins').done(), 1976.)          # ESTIMATE (illustrative): the treatment works north of the river
    # the two regularised reaches
    ST['ch_w'] = _channel('West reach', CH_W1, W_DIG, W_LINE, W_WATER, Y_RIV_W[1]+1.5, plug=60., water_w=34.)
    ST['ch_e'] = _channel('New channel', CH_E, lambda y: pw(y, RIV_E_DIG), lambda y: pw(y, RIV_E_LINE), lambda y: lin(y, *Y_SWITCH), Y_SWITCH[1]+1.6, plug=PLUG, water_w=32., skip=(1,))
    for name, a, b_, pl_, t0, t1, zb in (('West plug', CH_W1[0], CH_W1[1], 60., Y_RIV_W[1]-.5, Y_RIV_W[1]-.22, Z_BED), ('Upstream plug', CH_E[0], CH_E[1], PLUG, Y_PLUG[0], Y_PLUG[1], Z_BED),
                                         ('Ring-road cut', CH_E[1], CH_E[2], 2*ROAD_GAP, Y_BRIDGE[0]+.15, Y_BRIDGE[1], Z_ROAD+.006)):     # FORECAST: cut under the new bridge
        g = Leg(a, b_); pl = B(name+' trench', 'mud'); rect(pl, 0, pl_, -16, 16, zb); ln = B(name+' lining', 'lining')
        for s_ in (-1, 1): q = [(0, s_*16, Z_BED+.03), (pl_, s_*16, Z_BED+.03), (pl_, s_*22, 1.83), (0, s_*22, 1.83)]; ln.quad(*(q if s_ > 0 else q[::-1]))
        o = g.put(pl.done()); o.location = (*g.w(pl_), 0); o.rotation_euler = (0, 0, g.ang+math.pi); grow(o, t0, t1)
        o = g.put(ln.done()); o.location = (*g.w(pl_), 0); o.rotation_euler = (0, 0, g.ang+math.pi); grow(o, t0+.05, t1)
    # old east bed round the runway end: water, then mud, then (across the runway line) fill; elsewhere a dead arm
    chunks = cut(east, 26); ST['east_chunks'] = []; rw = Leg(RW_W, RW_E)
    def clear(x, y): s_, n_ = rw_sn(x, y); return RWY_LEN < s_ < RWY_LEN+940 and abs(n_) < 30      # no trees under the approach lights
    for i, c in enumerate(chunks):
        mid = c[len(c)//2]; dx, dy = mid[0]-RW_E[0], mid[1]-RW_E[1]; s_ = dx*rw.u[0]+dy*rw.u[1]; t_ = -dx*rw.u[1]+dy*rw.u[0]
        fillz = -60 < s_ < EXT_LEN-rw.L+330 and abs(t_) < 235            # inside the future runway strip (facts c11: about E 8300 to 8500)
        wa, bk, tr, da = B('Old bed water %02d' % i, 'water'), B('Old bed banks %02d' % i, 'bank'), B('Old bed trees %02d' % i, 'tree', True), B('Dead arm %02d' % i, 'water')
        dz = (i % 2)*.0015                                                   # neighbouring pieces overlap where they join: alternate levels
        ribbon(wa, c, 27, Z_WATER+dz); ribbon(bk, c, 46, Z_BANK+dz); _trees(tr, c, rng, 30, skip=clear); ribbon(da, c, 9, Z_WATER+dz)
        md = B('Old bed mud %02d' % i, 'mud'); ribbon(md, c, 29, Z_BED-.002-dz)
        fl = B('Old bed fill %02d' % i, 'fill'); ribbon(fl, c, 58, Z_BED+.008+dz)
        k = i/(len(chunks)-1); td = Y_DRAIN[0]+(Y_DRAIN[1]-Y_DRAIN[0])*k
        shown(wa.done(), None, td); o = bk.done(); om = md.done()
        if fillz:
            tf = Y_FILL[0]+(Y_FILL[1]-Y_FILL[0])*lin(i, 0, 9); shown([o, om], None, tf); shown(tr.done(), None, tf-.05); shown(fl.done(), tf); ST['east_chunks'].append((c, tf))
        else:
            tr.done(); shown(da.done(), td); shown(om, None, td+4.)
    # closing dam across the old bed at the bend, and the ring-road bridge over the new channel
    g = Leg(east[0], east[2]); dm = B('Closing dam', 'fill')
    for a0, a1, z0, z1 in ((-26, -9, Z_GRASS, 2.), (-9, 9, 2., 2.), (9, 26, 2., Z_GRASS)): dm.quad((75+a0, -28, z0), (75+a1, -28, z1), (75+a1, 28, z1), (75+a0, 28, z0))
    o = g.put(dm.done()); grow(o, Y_SWITCH[0]+.1, Y_SWITCH[1]+.05, ax=2)
    # FORECAST: a short two-lane bridge carries the ring road over the new bed (the map has one only as "proposed", about 38 m long;
    # the deck here spans the modelled 46 m between the dikes). Nothing shows a bridge under construction in 2026.
    br = B('Ring-road bridge', 'road'); pr = B('Bridge parapets', 'lining'); g = Leg((BRIDGE[0]+6.1, BRIDGE[1]+77.8), (BRIDGE[0]-6.1, BRIDGE[1]-77.8))
    for x0, x1, z0, z1 in ((0, 55, Z_ROAD, 2.6), (55, 101, 2.6, 2.6), (101, 156, 2.6, Z_ROAD)):
        br.quad((x0, -4.5, z0), (x1, -4.5, z1), (x1, 4.5, z1), (x0, 4.5, z0)); br.quad((x0, -4.5, Z_ROAD), (x1, -4.5, Z_ROAD), (x1, -4.5, z1), (x0, -4.5, z0)); br.quad((x1, 4.5, Z_ROAD), (x0, 4.5, Z_ROAD), (x0, 4.5, z0), (x1, 4.5, z1))
    for s_ in (-4.7, 4.3): pr.box((55, s_, 2.6), (101, s_+.4, 3.6))
    for o in (g.put(br.done()), g.put(pr.done())): grow(o, *Y_BRIDGE, ax=2)

# ---------------------------------------------------------------- runways
def digits(b, text, x, d, z=Z_MARK, h=9., w=3., th=.75, gap=2.2):
    """Seven-segment runway numerals read by a pilot moving in direction d (+1 or -1) along the leg's x."""
    SEG = {'0': 'abcdef', '2': 'abged', '5': 'afgcd', '6': 'afgecd', '7': 'abc', '8': 'abcdefg'}
    tot = len(text)*w+(len(text)-1)*gap
    for i, ch in enumerate(text):
        u0 = -tot/2+i*(w+gap)
        R = {'a': (u0+th, u0+w-th, h-th, h), 'd': (u0+th, u0+w-th, 0, th), 'g': (u0+th, u0+w-th, h/2-th/2, h/2+th/2), 'f': (u0, u0+th, h/2, h), 'e': (u0, u0+th, 0, h/2),
             'b': (u0+w-th, u0+w, h/2, h), 'c': (u0+w-th, u0+w, 0, h/2)}                    # no two segments overlap
        for s_ in SEG[ch]:
            ua, ub, va, vb = R[s_]; xa, xb = x+va*d, x+vb*d; ya, yb = -ua*d, -ub*d
            rect(b, min(xa, xb), max(xa, xb), min(ya, yb), max(ya, yb), z)
def end_marks(b, x, d, num, half=22.5):
    """Threshold bars, number, touchdown-zone and aiming-point marks for the end at x, reading in direction d."""
    n = 6 if half > 20 else 4; pitch = (half*.92-3.6)/(n-1)                 # the outer stripe stops short of the side stripe
    for i in range(n):
        for s_ in (-1, 1): y0 = s_*(1.8+i*pitch); rect(b, *sorted((x+6*d, x+36*d)), min(y0, y0+s_*1.8), max(y0, y0+s_*1.8), Z_MARK)
    digits(b, num, x+48*d, d)
    for xx, k in ((150, 3), (450, 2), (600, 1)):
        for j in range(k):
            for s_ in (-1, 1): y0 = s_*(half*.4+j*3.0); rect(b, *sorted((x+xx*d, x+(xx+22.5)*d)), min(y0, y0+s_*1.8), max(y0, y0+s_*1.8), Z_MARK)
    for s_ in (-1, 1): y0 = s_*half*.4; rect(b, *sorted((x+300*d, x+345*d)), min(y0, y0+s_*half*.27), max(y0, y0+s_*half*.27), Z_MARK)
def centre_marks(b, x0, x1, w=.9):
    x = x0
    while x+30 <= x1: rect(b, x, x+30, -w/2, w/2, Z_MARK); x += 50
def lamp(b, x, y, r=2., z=.02, core=None, h=.55, cs=.45):
    """One fixture: a flat glowing pool on the ground and, with core, a small bright body above it."""
    b.ngon([(x+r*math.cos(a), y+r*math.sin(a), z) for a in np.linspace(0, 2*math.pi, 7)[:-1]])
    if core: core.add([(x-cs, y, h), (x, y-cs, h), (x+cs, y, h), (x, y+cs, h), (x, y, h+cs), (x, y, h-cs)], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4), (1, 0, 5), (2, 1, 5), (3, 2, 5), (0, 3, 5)])
def edge_lamps(b, core, x0, x1, half, step=60.):
    x = x0
    while x <= x1+.1:
        for s_ in (-1, 1): lamp(b, x, s_*(half+1.5), core=core)
        x += step
def bar(b, core, x, half, n=7, r=1.3):
    for i in range(n*2): lamp(b, x, -half+(i+.5)*half/n, min(r, half/n*.48), core=core)
def approach(b, core, x, d, n=10, step=30.):
    """A simple centre-line approach row with one crossbar, running out from the threshold at x in direction d."""
    for i in range(1, n+1):
        lamp(b, x+d*i*step, 0, 2., core=core)
        if i == n//2:
            for j in (-3, -2, -1, 1, 2, 3): lamp(b, x+d*i*step, j*4.5, 1.6, core=core)
C_W, C_R, C_A, C_G, C_B, C_Y = (1., .9, .68), (1., .03, .01), (1., .5, .12), (.03, 1., .2), (.03, .16, 1.), (1., .72, .08)
C_OFF = (0., 0., 0.)
def dim(c, k=.07): return tuple(v*k for v in c)
def lamp_mat(ce, cw, strength, axis):
    """Emissive material for a small light. With an axis and two colours it is two-way: ce toward a viewer on the axis side
    (east of the lamp for the runway), cw toward the other, as real runway lamps are colour-coded by direction."""
    two = axis is not None and cw is not None and cw != ce
    k = 'L %s %s %g %s' % (ce, cw if two else '', strength, tuple(round(v, 3) for v in axis) if two else '')
    if k in MAT: return k
    if not two: MAT[k] = emit('Airfield lamp %d' % len(MAT), ce, strength); return k
    m, n, l = mat('Airfield lamp %d two-way' % len(MAT)); g = n.new('ShaderNodeNewGeometry')
    d = n.new('ShaderNodeVectorMath'); d.operation = 'DOT_PRODUCT'; l.new(g.outputs['Incoming'], d.inputs[0]); d.inputs[1].default_value = (axis[0], axis[1], 0.)
    gt = n.new('ShaderNodeMath'); gt.operation = 'GREATER_THAN'; l.new(d.outputs['Value'], gt.inputs[0]); gt.inputs[1].default_value = 0.
    mx = n.new('ShaderNodeMix'); mx.data_type = 'RGBA'; l.new(gt.outputs[0], mx.inputs[0]); mx.inputs[6].default_value = (*cw, 1); mx.inputs[7].default_value = (*ce, 1)
    e = n.new('ShaderNodeEmission'); l.new(mx.outputs[2], e.inputs[0]); e.inputs[1].default_value = strength
    l.new(e.outputs[0], n['Material Output'].inputs[0]); MAT[k] = m; return k
class Lamps:
    """Many small lights kept cheap: per colour, ONE mesh of glow pools on the ground and ONE mesh of lamp bodies.
    Coordinates are in whatever frame the caller later puts the objects in."""
    def __init__(s, name, axis=None, pool=8., core=60.): s.name, s.axis, s.ps, s.cs, s.b, s.n = name, axis, pool, core, {}, 0
    def _get(s, ce, cw):
        k = (ce, cw if (cw is not None and cw != ce and s.axis is not None) else None)
        if k not in s.b:
            i = len(s.b); s.b[k] = (B('%s glow %d' % (s.name, i), lamp_mat(ce, k[1], s.ps, s.axis)), B('%s lamps %d' % (s.name, i), lamp_mat(ce, k[1], s.cs, s.axis)))
        return s.b[k]
    def add(s, x, y, ce, cw=None, r=1.6, z=.02, h=.55, cs=.45):
        pl, co = s._get(ce, cw); lamp(pl, x, y, r, z, co, h, cs); s.n += 1
    def row(s, x, y0, y1, ce, cw=None, depth=2.4, z=.02, h=.5, n=5):
        """A barrette: n lamps in a row across (along y) drawn as one glow and n small bodies."""
        pl, co = s._get(ce, cw); rect(pl, x-depth/2, x+depth/2, min(y0, y1)-.8, max(y0, y1)+.8, z)
        for i in range(n): yy = y0+(y1-y0)*(i+.5)/n; co.box((x-.25, yy-.25, h-.25), (x+.25, yy+.25, h+.25))
        s.n += n
    def done(s, leg=None):
        out = []
        for pl, co in s.b.values():
            for o in (pl.done(), co.done()):
                if o: out.append(leg.put(o) if leg else o)
        return out
def _rwy_lights(rw, tag, Ltot):
    """Lights of runway 07/25 for a runway Ltot long, in the leg's frame (x = s from the west pavement end, y north).
    AIP AD 2.14 (airfield items 3, 4, 8): edges every 60 m, centre line every 15 m, each colour-coded toward the end it faces;
    green threshold bars with wing bars; the red end bar of runway 07 on the line of threshold 25; PAPI on the pilot's left."""
    LS = Lamps('Runway %s' % tag, axis=rw.u); W, R, A, G = C_W, C_R, C_A, C_G
    for i in range(int(Ltot/60)+1):
        s_ = i*60.; ce = A if s_ < 600 else W; cw = R if s_ < THR_07 else A if s_ > Ltot-600 else W
        for side in (-1, 1): LS.add(s_, side*24., ce, cw, r=1.7, z=LZ['edge'])
    for i in range(int(Ltot/15)+1):
        s_ = i*15.; alt = i % 2 == 0
        ce = R if s_ < 300 else (R if alt else W) if s_ < 900 else W
        cw = R if s_ < THR_07 else W if s_ < Ltot-900 else (R if alt else W) if s_ < Ltot-300 else R
        LS.add(s_, 0., ce, cw, r=1.0, z=LZ['cl'], h=.2, cs=.22)
    for j in range(15):
        LS.add(Ltot+2., -21+j*3., G, R, r=1.2, z=LZ['bar'])                 # threshold 25 (green from the east) = end of runway 07 (red from the west)
        LS.add(THR_07-2., -21+j*3., dim(G), G, r=1.2, z=LZ['bar'])          # displaced threshold 07
    for side in (-1, 1):
        for j in range(5): LS.add(Ltot+2., side*(26.2+j*2.), G, dim(G), r=.95, z=LZ['bar']); LS.add(THR_07-2., side*(26.2+j*2.), dim(G), G, r=.95, z=LZ['bar'])
    for j in range(11): LS.add(-2., -20+j*4., R, R, r=1.1, z=LZ['bar'])      # west pavement end
    for j in range(4):                                                      # PAPI: four units from 15 m outside the edge, 9 m apart (distance from threshold: ESTIMATE)
        c = R if j < 2 else W
        LS.add(540., 37.5+j*9, C_OFF, c, r=1.5, z=LZ['bar']); LS.add(Ltot-300., -(37.5+j*9), c, C_OFF, r=1.5, z=LZ['bar'])
    return LS.done(rw)
def _runways(gz):
    # ---- grass field and its landing strip, 1917-1964
    f = B('Flying field', 'grass'); poly(f, FIELD, Z_GRASS+.005); shown(f.done(), Y_LAND)
    old = Leg(OLD_E, (OLD_E[0]+OLD_DIR[0]*OLD_FULL, OLD_E[1]+OLD_DIR[1]*OLD_FULL)); ST['old'] = old; a65, b65 = OLD_65
    s = B('Grass landing strip', 'strip'); rect(s, 520, 1500, -32, 32, Z_GRASS+.012)
    for x in (520, 1010, 1500):                                              # whitewashed corner and mid markers
        for y in (-34, 34): rect(s, x-3, x+3, y-1, y+1, Z_GRASS+.02)
    shown(old.put(s.done()), Y_LAND+.6, Y_OLD_EARTH+.8)
    mk = B('Field markers', 'line_w'); ws = B('Windsock', 'wsock')
    for (x, y) in FIELD[::2]: mk.box((x-2.5, y-.6, -.03), (x+2.5, y+.6, .5)); mk.box((x-.6, y-2.5, -.02), (x+.6, y+2.5, .52))
    ws.tube((392, -38, 0), (392, -38, 7), .09, n=6); ws.tube((392, -38, 6.8), (396.5, -39.5, 6.5), .5, .2, 8)
    shown([mk.done(), ws.done()], Y_LAND+.3, Y_OLD_RWY[1])
    lc_ = B('Landing circle 1932', 'line_w'); cx, cy, cr = CIRCLE; an = np.linspace(0, 2*math.pi, 49)   # no lettering: no names on any surface
    for a0, a1 in zip(an, an[1:]): lc_.quad(*[(cx+r_*math.cos(a_), cy+r_*math.sin(a_), Z_GRASS+.022) for r_, a_ in ((cr-2.5, a0), (cr, a0), (cr, a1), (cr-2.5, a1))])
    shown(lc_.done(), Y_CIVIL, Y_BOMB)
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
    rub = B('Old runway middle, broken out', 'earth'); rect(rub, k0, k1, -24, 24, Z_RWY+.0075); shown(old.put(rub.done()), Y_TWY_H[0]+.1, Y_TWY_H[1]+1.2)
    for name, x0, x1, rev in (('east', 0, a65, True), ('west', b65, L, False)):  # the 2005-06 lengthening: 85 m east, 165 m west, 30 m of concrete (airfield item 11)
        part('Old runway 2006 earthworks, '+name, x0-(30 if rev else 0), x1+(0 if rev else 30), 'earth', 45, Z_EARTH, Y_OLD_EXT[0], Y_OLD_EXT[0]+.6, Y_OLD_EXT[1]+1., rev)
        part('Old runway 2006 shoulders, '+name, x0, x1, 'asph', 22.5, Z_RWY, Y_OLD_EXT[0]+.45, Y_OLD_EXT[1]-.25, None, rev)
        part('Old runway 2006 extension, '+name, x0, x1, 'rwy_old', 15, Z_RWY+.004, Y_OLD_EXT[0]+.5, Y_OLD_EXT[1]-.2, None, rev)
    # markings and lights: the landing thresholds stay at the 1965 ends when the runway is lengthened (displaced 85 m and 165 m)
    for era, x0, x1, ta, tb, cl in ((1965, a65, b65, t1-.15, Y_OLD_EXT[0]+.4, False), (2006, 0, L, Y_OLD_EXT[1]-.1, Y_RWY[1], True)):
        m = B('Old runway markings %d' % era, 'line_w'); centre_marks(m, a65+60, b65-60, .6); end_marks(m, a65, 1, '26', 15); end_marks(m, b65, -1, '08', 15)
        for s_ in (-1, 1): rect(m, x0, x1, s_*14.2-.25, s_*14.2+.25, Z_MARK)
        if cl:
            for xa, d in ((12., 1), (48., 1), (L-12., -1), (L-62., -1), (L-112., -1)):   # centre-line arrows on the two added blocks
                rect(m, min(xa, xa+d*18), max(xa, xa+d*18), -.3, .3, Z_MARK); m.add([(xa+d*18, -3.2, Z_MARK), (xa+d*30, 0, Z_MARK), (xa+d*18, 3.2, Z_MARK)], [(0, 1, 2) if d > 0 else (2, 1, 0)])
            rect(m, a65-1.2, a65, -13.8, 13.8, Z_MARK); rect(m, b65, b65+1.2, -13.8, 13.8, Z_MARK)
        shown(old.put(m.done()), ta, tb)
        lw, lc, lg, lr = (B('Old runway %s %d' % (k, era), mm) for k, mm in (('edge lights', 'l_glow'), ('edge lamps', 'l_white'), ('threshold lights', 'l_green'), ('end lights', 'l_red')))
        edge_lamps(lw, lc, x0, x1, 22.5); bar(lg, lg, a65-3, 15, 5); bar(lg, lg, b65+3, 15, 5); bar(lr, lr, x0-7, 15, 4, 1.); bar(lr, lr, x1+7, 15, 4, 1.); approach(lw, lc, x1, 1, 8); approach(lw, lc, x0, -1, 3)
        if cl:
            x = x0+30.
            while x < x1: lamp(lw, x, 0, 1.1, z=LZ['cl']); x += 30.          # centre-line lights came with the 2006 lengthening
        shown([old.put(b_.done()) for b_ in (lw, lc, lg, lr)], Y_OLD_LIGHTS if era == 1965 else ta, tb)
    # taxiways D and E on the old runway from October 2013 (AIP: green centre line; blue edges, D 18 m wide, E 23 m: airfield item 6).
    # Until taxiway H (2023) D ran the whole way west to F.
    for name, x0, x1, half, tb in (('E', 60, 440, 13., None), ('D east', 490, k0+10, 10.5, None), ('D middle', k0+10, k1, 10.5, Y_TWY_H[0]+.1), ('D west', k1, L-40, 10.5, Y_TWY_H[0]+.1)):
        ty = B('Taxiway D-E centre line, '+name, 'line_y'); rect(ty, x0-(30 if name == 'E' else 50 if name == 'D east' else 0), x1, -.2, .2, .0043); shown(old.put(ty.done()), Y_RWY[1]+.1, tb)
        LS = Lamps('Taxiway '+name, pool=9., core=30.); x = x0
        while x <= x1:
            LS.add(x, 0, C_G, r=.9, z=LZ['taxi'], h=.2, cs=.22); PLACED.append(old.w(x, 0.))
            if int(round((x-x0)/30)) % 2 == 0:
                for s_ in (-1, 1): LS.add(x, s_*half, C_B, r=1.25, z=LZ['tedge'], h=.5, cs=.4)
            x += 30.
        shown(LS.done(old), Y_RWY[1]+.1, tb)
    # ---- runway 07/25, 2011-2013; laid here from the west end (order of works is an ESTIMATE). Leg x = s, west -> east; y north.
    rw = Leg(RW_W, RW_E); ST['rw'] = rw; L = RWY_LEN; t0, t1 = Y_RWY
    e = B('Runway 07/25 earthworks', 'earth'); rect(e, -60, PAVED_END+30, -75, 75, Z_EARTH); grow(rw.put(e.done()), t0, t0+.95, off=t1+1.4)
    g_ = B('Runway 07/25 base', 'gravel'); rect(g_, -5, PAVED_END, -32, 32, Z_BASE); grow(rw.put(g_.done()), t0+.5, t0+1.45, off=t1+.3)
    c = B('Runway 07/25', 'rwy'); rect(c, 0, L, -22.5, 22.5, Z_RWY2); sh = B('Runway 07/25 shoulders and paved end', 'asph')
    rect(sh, 0, L, -30, -22.5, Z_RWY2-.002); rect(sh, 0, L, 22.5, 30, Z_RWY2-.002); rect(sh, L, PAVED_END, -30, 30, Z_RWY2-.002)
    grow(rw.put(c.done()), t0+1.0, t1-.3); grow(rw.put(sh.done()), t0+1.05, t1-.22)
    m = B('Runway 07/25 markings', 'line_w'); centre_marks(m, THR_07+75, L-75); end_marks(m, THR_07, 1, '07')
    for s_ in (-1, 1): rect(m, 0, L, s_*21.2-.45, s_*21.2+.45, Z_MARK)
    for x in (40, 105, 170):                                                 # arrows of the displaced threshold
        rect(m, x, x+30, -.45, .45, Z_MARK); m.add([(x+30, -4.5, Z_MARK), (x+52, 0, Z_MARK), (x+30, 4.5, Z_MARK)], [(0, 1, 2)])
    rect(m, THR_07-1.8, THR_07, -20.6, 20.6, Z_MARK); grow(rw.put(m.done()), t1-.28, t1-.1)
    m = B('Runway 07/25 east end markings', 'line_w'); end_marks(m, L, -1, '25'); shown(rw.put(m.done()), t1-.1, Y_EXT[1]-.3)
    ch = B('Paved end chevrons', 'line_y')                                   # yellow, apex toward the threshold: a pre-threshold area, not a stopway
    for k in range(4):
        x = L+12+k*27
        for s_ in (-1, 1): q = [(x, 0, Z_MARK), (x+2, 0, Z_MARK), (x+20, s_*18, Z_MARK), (x+18, s_*18, Z_MARK)]; ch.quad(*(q if s_ > 0 else q[::-1]))
    shown(rw.put(ch.done()), t1-.1, Y_EXT[0]+2.25)
    shown(_rwy_lights(rw, 'today', L), Y_RWY_LIGHTS, Y_EXT[1])
    # touchdown-zone lights, runway 25 only: 900 m of white barrettes, three lamps each side (AIP; 60 m spacing is an ESTIMATE; airfield item 5)
    TZ = Lamps('Touchdown zone 25', axis=rw.u)
    for k in range(15):
        for side in (-1, 1): TZ.row(L-30-60*k, side*8.2, side*12.8, C_W, dim(C_W, .12), depth=2., z=LZ['tdz'], h=.15, n=3)
    shown(TZ.done(rw), Y_ALSF2, Y_EXT[1]-.3)
    # approach lights (AIP AD 2.14; airfield items 1, 2). Shown from every side here, though real ones shine toward the landing pilot.
    # Runway 07: 810 m from the displaced threshold, so seven stations are set in the pavement; crossbar 300 m out.
    zf = lambda s_: max(0., gz(*rw.w(s_, 0.)))
    AP = Lamps('Approach 07', pool=9., core=70.)
    for i in range(27):
        s_ = 210.-30*i
        if s_ == -60.: AP.row(s_, -15, 15, C_W, depth=2.6, z=LZ['app']+zf(s_), h=.6+zf(s_), n=15)
        else: AP.row(s_, -2.2, 2.2, C_W, z=LZ['app']+zf(s_), h=(.15 if s_ > 0 else .6)+zf(s_))
    shown(AP.done(rw), Y_RWY_LIGHTS)
    # Runway 25: 900 m, 30 stations, crossbars at 150 and 300 m, out over the paved end, the river and into the fields. Red side rows on the
    # inner 270 m from about 2025. The two stations at the river stand on frames (form is an ESTIMATE). Taken down as the forecast extension arrives.
    fr = B('Approach light frames', 'chrome')
    for g_i, (i0, i1, toff) in enumerate(((1, 10, Y_EXT[0]+1.1), (11, 20, Y_EXT[0]+.85), (21, 30, Y_EXT[0]+.6))):
        AP = Lamps('Approach 25 part %d' % g_i, pool=9., core=70.)
        for i in range(i0, i1+1):
            s_ = L+30.*i; paved = s_ < PAVED_END-5; river = 2182 < s_ < 2226; hh = .15 if paved else 3.2 if river else .7+zf(s_); wide = i in (5, 10)
            AP.row(s_, -15 if wide else -2.2, 15 if wide else 2.2, C_W, depth=2.6 if wide else 2.4, z=LZ['app']+(0 if paved or river else zf(s_)), h=hh, n=15 if wide else 5)
            if river:
                for yy in ((-14, -5, 5, 14) if wide else (-2, 2)): fr.tube((s_, yy, -.5), (s_, yy, hh-.2), .12, n=6, caps=False)
                fr.beam((s_, -15.5 if wide else -2.8, hh-.35), (s_, 15.5 if wide else 2.8, hh-.35), .22, .22, V((0, 0, 1)))
        shown(AP.done(rw), Y_RWY_LIGHTS, toff)
    shown(rw.put(fr.done()), Y_RWY_LIGHTS, Y_EXT[0]+1.1)
    SR = Lamps('Approach 25 red side rows', pool=9., core=50.)
    for i in range(1, 10):
        s_ = L+30.*i; hh = .15 if s_ < PAVED_END-5 else 3.2 if 2182 < s_ < 2226 else .7
        if i != 5:
            for side in (-1, 1): SR.row(s_, side*8.2, side*12.8, C_R, depth=2., z=LZ['tdz'], h=hh, n=3)
    shown(SR.done(rw), Y_ALSF2, Y_EXT[0]+1.1)
    # ---- navigation aids as small lit objects (airfield item 10; the localiser's form is the usual one, not seen)
    na = B('Navigation aids', 'cone'); nm = B('Navigation aid masts', 'chrome'); nr = Lamps('Navigation aid lights', pool=6., core=40.)
    for j in range(12): yy = -15+j*30/11.; na.box((-249.6, yy-.25, 1.4), (-248.4, yy+.25, 2.6)); nm.tube((-249, yy, 0), (-249, yy, 1.4), .08, n=5, caps=False)
    for yy in (-15.6, 15.6): nr.add(-249., yy, C_R, r=1.2, z=LZ['bar'], h=2.9, cs=.3)
    nm.tube((L-316, -121, 0), (L-316, -121, 7.6), .22, .14, 6); na.box((L-316.5, -122, 3.), (L-315.5, -120, 6.5)); nr.add(L-316., -121., C_R, r=1.4, z=LZ['bar'], h=7.9, cs=.3)   # glide path, 7.6 m
    for sx, sy in ((L-350., -112.), (330., -95.)):                           # lit wind cones by the two touchdown zones
        nm.tube((sx, sy, 0), (sx, sy, 6), .1, n=5, caps=False); na.tube((sx, sy, 5.9), (sx+3.4, sy+1.1, 5.6), .45, .18, 8); nr.add(sx, sy, C_W, r=1.6, z=LZ['bar'], h=6.5, cs=.25)
    shown([rw.put(na.done()), rw.put(nm.done())]+nr.done(rw), Y_RWY_LIGHTS)
    # ---- FORECAST: 1,360 m more to the east, over the filled riverbed. Built from the far (Apahida) end, which the
    # county says may start before the river is finished. Leg x runs from the new east end back to today's.
    X = EXT_LEN-RWY_LEN; ex = Leg(rw.w(EXT_LEN), rw.w(L)); ST['ex'] = ex; t0, t1 = Y_EXT
    def at(o, x): o.location = (*ex.w(x), 0); o.rotation_euler = (0, 0, ex.ang); return o
    e = B('Extension earthworks', 'earth'); rect(e, 0, X+300, -85, 85, -.038); grow(at(e.done(), -300), t0, t0+1.35)
    g_ = B('Extension base', 'gravel'); rect(g_, 0, X+60, -32, 32, -.034); grow(at(g_.done(), -60), t0+.95, t0+1.95)
    c = B('Runway extension', 'rwy'); rect(c, 0, X, -22.5, 22.5, Z_RWY2+.0012); grow(at(c.done(), 0), t0+1.55, t0+2.45)
    sh = B('Extension shoulders', 'asph'); rect(sh, 0, X+60, -30, 30, Z_RWY2-.0008); grow(at(sh.done(), -60), t0+1.5, t0+2.4)
    m = B('Extension markings', 'line_w'); centre_marks(m, 75, X+45); end_marks(m, 0, 1, '25')
    for s_ in (-1, 1): rect(m, 0, X, s_*21.2-.45, s_*21.2+.45, Z_MARK)
    grow(ex.put(m.done()), t0+2.45, t0+2.65)
    objs = _rwy_lights(rw, 'forecast', EXT_LEN)                             # FORECAST: the same colour coding moved to a 3,400 m runway
    AP = Lamps('Approach 25 forecast', pool=9., core=70.)                    # illustrative: nine stations, stopping short of the ring road; no design is published
    for i in range(1, 10): s_ = EXT_LEN+30.*i; AP.row(s_, -2.2, 2.2, C_W, z=LZ['app']+zf(s_), h=.7+zf(s_))
    shown(objs+AP.done(rw), t1)

# ---------------------------------------------------------------- taxiways, aprons, stands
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
            ribbon(ly[6], r, .3, .0070)
            continue
        way(ERA_TAXI.get(o['id'], 2), r, w, ref, edge, lit=o['id'] != 'w941266337')
    lv, sm = levels([(a['r'], a['w']) for a in ways])                       # every pavement that touches another gets its own level
    for a, l_, s_ in zip(ways, lv, sm): a['lv'], a['s'] = l_, s_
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
        # one mitred ribbon per way (no face of a way overlaps another of the same way), a disc under each end to round the joins
        ribbon(tx[e], r, w, z); ribbon(ly[e], r, .3, .0045+a['lv']*.0002)
        if a['lit'] and (a['ref'] or seg_len(r) > 100.): ribbon(te[e], r, w+14, Z_TEARTH+a['lv']*.0005)     # earthworks only under the main ways: wide ribbons fold on tight curves
        for p in ((r[0], r[-1]) if math.dist(r[0], r[-1]) > w else (r[0],)): tx[e].ngon([(p[0]+w/2*math.cos(t), p[1]+w/2*math.sin(t), z-.0007) for t in np.linspace(0, 2*math.pi, 13)[:-1]])
        tot = seg_len(r); step = 15. if tot/(len(r)-1) < 14. else 30.; acc = step/2; k = 0   # green centre-line lights, closer on curves (airfield item 6)
        if a['ref'] is None and tot < 100.: a['lit'] = False                 # short junction fillets carry no lamps of their own: the picture stays readable
        for p, q in zip(r, r[1:]):
            d = math.dist(p, q); ux, uy = (q[0]-p[0])/(d or 1), (q[1]-p[1])/(d or 1)
            while acc < d:
                c = (p[0]+ux*acc, p[1]+uy*acc); s_, n_ = rw_sn(*c); k += 1; acc += step
                if not a['lit'] or (-5 < s_ < PAVED_END and abs(n_) < 9) or any(abs(c[0]-q[0])+abs(c[1]-q[1]) < 5. for q in PLACED): continue
                PLACED.append(c)
                lead = 0 < s_ < RWY_LEN and (-104 if e == 3 else -122) < n_ < 40 and e in (2, 3)   # lead-off lights of F and G: green and amber by turns as far as the stop bar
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
            for k in (-1, 1): v = c+n_*sd*(w/2+3.5)-d*1.5+n_*k*1.1; SB.add(v.x, v.y, C_A, r=.95, z=LZ['stop'], h=1.1, cs=.3)
        objs = SB.done()
        if name == 'G':                                                     # the red runway sign beside G (no lettering is drawn)
            v = c+n_*(w/2+9.)-d*1.5; sg = B('Runway sign G', lamp_mat(C_R, None, 5., None)); sg.box((v.x-1.3, v.y-.15, .5), (v.x+1.3, v.y+.15, 1.4)); objs.append(sg.done())
        shown(objs, t)
    # aprons: earth, then base, then the slab growing from the side it joins. Every slab has its own level (0 to -4.5 mm), because a
    # half-grown slab lies over its neighbour for a while and two slabs on one level would render as black shards.
    for name, pts, (t0, t1), ax, piv, z in (('Apron of 1965', APRON_65, (Y_OLD_RWY[0]+.3, Y_OLD_RWY[1]-.1), 1, (284, -47), -.0045), ('West apron 2005', APRON_05, Y_APRON_2005, 0, (300, -20), 0.),
                                         ('East pad', PAD_E, (Y_OLD_EXT[0]+.1, Y_OLD_EXT[1]-.3), 0, (-479, -290), -.001), ('Apron 1', APRON_1W, Y_APRON1, 0, (302, -40), -.001),
                                         ('Apron 1 east part 2024', APRON_1X, ERA_T[8], 0, (100, -60), -.002), ('Apron 4, stands 10-11', APRON_4, Y_APRON4, 1, (-280, -250), 0.),
                                         ('Apron 2, stands 13-18', APRON_2B, Y_BLOCK, 1, (-250, -256), -.001), ('Apron 2, stands 19-22', APRON_2E, Y_APRON2_E, 0, (-342, -180), -.002)):
        e = B(name+' earthworks', 'earth'); poly(e, pts, Z_AEARTH); shown(e.done(), t0, t1+.1)
        g_ = B(name+' base', 'gravel'); poly(g_, pts, Z_BASE+.01); shown(g_.done(), t0+(t1-t0)*.3, t1+.1)
        a = B(name, 'apron'); poly(a, pts, z)
        if name == 'Apron 1': rect(a, 17, 145, 9, HALL_Y+.4, -.0035)            # the paving in front of the 2009 hall, later under the arcade (whose own paving lies at z +0.012)
        grow(a.done(pivot=(piv[0], piv[1], 0)), t0+(t1-t0)*.5, t1-.08, ax=ax)
    lp = B('Landside paving 1969', 'road'); rect(lp, 235, 430, 50, 150, -.0385); shown(lp.done(), 1968.3)   # forecourts, kept simple (ESTIMATE)
    lp = B('Landside paving 2008', 'road'); rect(lp, -90, 235, 9, 172, -.04); shown(lp.done(), Y_APRON1[1]-.3)
    # airside service roads as mapped: pavement where they leave the aprons, white edge lines everywhere. The years are ESTIMATES.
    for i, (name, pts, t) in enumerate((('front', SVC_FRONT+SVC_EAST[1:3], Y_APRON1[1]-.2), ('old link', SVC_OLD, Y_APRON1[1]-.2), ('east', SVC_EAST[2:], Y_BLOCK[0]+.3),
                                        ('2024', SVC_E2, Y_APRON2_E[0]+.4), ('corner', SVC_BR, Y_ARCADE[1]-.1))):
        sr = B('Service road '+name, 'taxi'); ribbon(sr, pts, 7., Z_SVC-i*.0009); shown(sr.done(), t)       # each on its own level: they overlap where they join
        sl = B('Service road lines '+name, 'line_w')
        for side in offsets(pts, 6.6): ribbon(sl, side, .15, .0092+i*.0002)
        shown(sl.done(), t+.1)
    zb = B('Apron crossings', 'line_w')                                     # four pedestrian crossings of the front road, one beside each stand head (parking F6)
    for x in ZEBRA_X:
        c = V((x, front_y(x), 0)); d = V((1., -3./159.7 if x <= 150.8 else .2585, 0)).normalized(); n_ = V((-d.y, d.x, 0))
        for k in range(-3, 4): stripe(zb, c+n_*k*1.-d*2., c+n_*k*1.+d*2., .5, .0106)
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
            ribbon(sy[k], r, .3, .0072)
            if ref in ('1', '2', '3'): r = r[::-1]                          # nose at the north end
            elif ref in STAND and ref not in FRONT and math.dist(r[0], STAND[ref][1]) < math.dist(r[-1], STAND[ref][1]): r = r[::-1]
            p, q = V((*r[-2], 0)), V((*r[-1], 0)); d = (q-p).normalized(); s_ = V((-d.y, d.x, 0)); stripe(sy[k2], q-s_*2.2, q+s_*2.2, .45, .0076)
            if ref in LEADIN_LIT:
                tot = seg_len(r)
                for fr_ in (.16, .34, .52, .70, .88): c, _a = _along(r, tot*fr_); sl_[k2].add(c[0], c[1], C_Y, r=.8, z=LZ['stand'], h=.15, cs=.2)
                v = V((*r[0], 0))+s_*7.; sb[k2].box((v.x-.9, v.y-.12, .45), (v.x+.9, v.y+.12, 1.25))
        elif len(r) >= 5:
            ribbon(sr_[k2], r, .18, .0080+(int(ref) % 5)*.0002)        # neighbouring boxes cross: each on its own level
    for k, t in T.items(): shown([sy[k].done(), sr_[k].done(), sb[k].done()]+sl_[k].done(), t-.03)

# ---------------------------------------------------------------- 1944
def _craters():
    """Bomb craters on the grass field and its landing strip (positions imagined), filled in over the next years."""
    rng = random.Random(1944); old = ST['old']; groups = [(B('Craters %d' % i, 'crater'), B('Crater rims %d' % i, 'rim', True)) for i in range(4)]; spots = []
    for i in range(46):
        if i < 20: x, y = old.w(rng.uniform(540, 1480), rng.gauss(0, 22))
        else:
            x, y = rng.uniform(-400, 1150), rng.uniform(-420, -40)
        r = rng.uniform(4.5, 10.5); c, rm = groups[i % 4]; n = 10; spots.append((x, y, r))
        inner = [(x+r*.72*math.cos(a), y+r*.72*math.sin(a), .5) for a in np.linspace(0, 2*math.pi, n+1)[:-1]]
        crest = [(x+r*math.cos(a)*rng.uniform(.9, 1.1), y+r*math.sin(a)*rng.uniform(.9, 1.1), .8) for a in np.linspace(0, 2*math.pi, n+1)[:-1]]
        outer = [(x+r*1.9*math.cos(a)*rng.uniform(.85, 1.2), y+r*1.9*math.sin(a)*rng.uniform(.85, 1.2), Z_GRASS+.03) for a in np.linspace(0, 2*math.pi, n+1)[:-1]]
        c.ngon([(px, py, .08) for px, py, _ in inner]); rm.loft([[(px, py, .08) for px, py, _ in inner], crest, outer], False)
    for i, (c, rm) in enumerate(groups):
        t1 = Y_REPAIR[0]+(Y_REPAIR[1]-Y_REPAIR[0])*(i+1)/4; shown([c.done(), rm.done()], Y_BOMB, t1)
    sc = B('Scorched ground', 'crater')
    for x, y, r in spots[::3]: sc.ngon([(x+r*3.2*math.cos(a), y+r*2.6*math.sin(a), Z_GRASS+.022) for a in np.linspace(0, 2*math.pi, 9)[:-1]])
    shown(sc.done(), Y_BOMB, Y_REPAIR[1]+1.5)

# ---------------------------------------------------------------- context: roads, railway, neighbours
def _context(gz):
    zr = lambda x, y: (gz(x, y)+.5 if gz(x, y) > .3 else 0.)
    def dense(r, step=70.):
        out = [r[0]]
        for p, q in zip(r, r[1:]):
            n = max(1, int(math.dist(p, q)/step)); out += [(p[0]+(q[0]-p[0])*i/n, p[1]+(q[1]-p[1])*i/n) for i in range(1, n+1)]
        return out
    rd = {k: B('Roads '+k, m) for k, m in (('old gravel', 'road_old'), ('old asphalt', 'road'), ('ring', 'road'), ('ring earthworks', 'earth'), ('ne', 'road'))}
    sl = B('Street lights', 'l_amber')
    roads = []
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
    shown(rd['old gravel'].done(), None, 1962.); shown(rd['old asphalt'].done(), 1960.); shown(rd['ring'].done(), Y_BYPASS[1]); shown(rd['ring earthworks'].done(), Y_BYPASS[0], Y_BYPASS[1]+.4); shown(rd['ne'].done(), Y_NE_ROAD); shown(sl.done(), 1966.)
    rw = ST['rw']; fl = B('Fire station link', 'taxi'); ribbon(fl, [rw.w(1502., 178.), rw.w(1502., 29.)], 12., Z_SVC-.006)     # paved link from the 2025 fire station (mod_terminals) to the runway
    shown(fl.done(), Y_FIRE)
    rl = B('Railway', 'rail'); rails = [dense([tuple(p) for p in r]) for r in SITE['rails']]; lv, _s = levels([(r, 6.5) for r in rails], margin=2., step=20.)
    for r, l_ in zip(rails, lv): ribbon(rl, r, 6.5, Z_ROAD-.0125-l_*.0011, zr)       # parallel tracks overlap: each on its own level, under the roads
    rl.done()                                                               # the Cluj-Apahida line predates the airfield
    # neighbours from mapped footprints; ages and heights are ILLUSTRATIVE (deterministic scatter by decade)
    eras = list(range(1900, 2030, 10)); bb = {(e, k): B('Neighbours %d %s' % (e, k), m) for e in eras for k, m in (('walls', 'house'), ('roofs', 'tile'), ('sheds', 'shed'), ('shed roofs', 'roof'), ('lights', 'l_win'))}
    for o in OSM:
        t = o['tags']
        if 'building' not in t or o['id'] in THEIRS: continue
        r = [MP(p) for p in o['rings'][0]]
        if r[0] == r[-1]: r = r[:-1]
        if len(r) < 3: continue
        cx, cy = sum(p[0] for p in r)/len(r), sum(p[1] for p in r)/len(r); ar = abs(sum(a[0]*b_[1]-b_[0]*a[1] for a, b_ in zip(r, r[1:]+r[:1])))/2
        xs, ys = [p[0] for p in r], [p[1] for p in r]
        if ar < 22 or (max(xs) > NO_BUILD[0] and min(xs) < NO_BUILD[1] and max(ys) > NO_BUILD[2] and min(ys) < NO_BUILD[3]): continue
        u = hsh(o['id']); big = ar > 1500 or t['building'] in ('industrial', 'commercial', 'retail', 'hangar')
        if t.get('start_date', '')[:4].isdigit(): yr = int(t['start_date'][:4])
        elif big: yr = 1962+u*52
        elif ar > 300: yr = 1950+u*65
        else: yr = 1900 if u < .28 else 1921+(u-.28)/.72*96
        if -900 < cx < 1500 and -880 < cy < 60 and not t.get('start_date'): yr = max(yr, 2008.)       # airside sheds: recent, exact years unknown
        e = min(eras[-1], int(yr)//10*10); h = (float(t['building:levels'])*3.2 if t.get('building:levels', '').replace('.', '').isdigit() else (7+hsh(o['id'], 'h')*6 if big else 3.6+hsh(o['id'], 'h')*3.6))
        z0 = gz(cx, cy); z0 = z0-1.5 if z0 > .3 else Z_GRASS; wl, rf = (bb[(e, 'sheds')], bb[(e, 'shed roofs')]) if big else (bb[(e, 'walls')], bb[(e, 'roofs')])
        for p, q in zip(r, r[1:]+r[:1]): wl.quad((p[0], p[1], z0), (q[0], q[1], z0), (q[0], q[1], z0+h), (p[0], p[1], z0+h))
        rf.ngon([(x, y, z0+h) for x, y in r])
        if hsh(o['id'], 'l') < .3 and yr > 1935: lamp(bb[(e, 'lights')], cx+max(xs)-min(xs), cy, 1.5, z0+3.2)
    for (e, k), b_ in bb.items(): shown(b_.done(), None if e == 1900 else e+5.)

# ---------------------------------------------------------------- aircraft, vehicles, machines
def _wing(b, root, tip, cr, ct, th):
    """A tapered slab from root to tip (leading-edge points), chords cr and ct running back toward -y."""
    (x0, y0, z0), (x1, y1, z1) = root, tip
    b.add([(x0, y0, z0-th/2), (x0, y0-cr, z0-th/2), (x1, y1-ct, z1-th*.3), (x1, y1, z1-th*.3), (x0, y0, z0+th/2), (x0, y0-cr, z0+th/2), (x1, y1-ct, z1+th*.3), (x1, y1, z1+th*.3)],
          [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)])
def _body(b, prof, n=8, sq=1.):
    """Fuselage loft: prof is [(y back from the nose, radius, centre height)]."""
    b.loft([[(r*math.sin(t)*sq, -y, zc+r*math.cos(t)) for t in np.linspace(0, 2*math.pi, n+1)[:-1]] for y, r, zc in prof])
def _biplane(k=1., twin=False, skin='fabric'):
    """A generic 1920s biplane (tail-dragger). k scales it; twin puts two engines on the lower wing."""
    f, d = B('Biplane skin', skin, True), B('Biplane struts and wheels', 'dark'); span, ch = 9.6*k, 1.7*k
    _body(f, [(0, .25*k, 1.75*k), (.5*k, .55*k, 1.75*k), (2.6*k, .62*k, 1.7*k), (5.2*k, .38*k, 1.45*k), (7.4*k, .12*k, 1.2*k)], 6, .8)
    for z in (1.2*k, 2.95*k):
        for s_ in (-1, 1): _wing(f, (0, -1.3*k-(.25*k if z < 2*k else 0), z), (s_*span/2, -1.3*k-(.25*k if z < 2*k else 0), z+.05*k), ch, ch*.9, .16*k)
    for s_ in (-1, 1):
        for x in (span*.2, span*.42):
            for y in (-1.6*k, -2.7*k): d.beam((s_*x, y, 1.25*k), (s_*x, y+.2*k, 2.95*k), .07*k)
        _wing(f, (0, -6.5*k, 1.3*k), (s_*1.7*k, -6.6*k, 1.3*k), 1.1*k, .8*k, .08*k)
        d.tube((s_*.95*k-.08*k, -1.5*k, .42*k), (s_*.95*k+.08*k, -1.5*k, .42*k), .42*k, n=10); d.beam((s_*.95*k, -1.5*k, .5*k), (s_*.4*k, -1.6*k, 1.3*k), .08*k)
        if twin:
            f.tube((s_*span*.2, -.6*k, 1.55*k), (s_*span*.2, -2.6*k, 1.5*k), .3*k, .22*k, 8); d.tube((s_*span*.2, -.52*k, 1.55*k), (s_*span*.2, -.56*k, 1.55*k), .95*k, n=10)
    _wing(f, (0, -6.3*k, 1.3*k), (0, -6.9*k, 2.6*k), 1.2*k, .7*k, .08*k)
    if not twin: d.tube((0, .06*k, 1.75*k), (0, .02*k, 1.75*k), 1.15*k, n=10)
    return [f.done(), d.done()]
def _twin(high=False, k=1.):
    """A generic twin-engined propeller airliner: low wing and tail wheel (1930s-50s) or high wing on three wheels (1960s-80s)."""
    f, w, d = B('Prop airliner fuselage', 'alu' if not high else 'white', True), B('Prop airliner wings', 'alu' if not high else 'belly', True), B('Prop airliner wheels and props', 'dark')
    L = 19.5*k if not high else 23.5*k; r = 1.25*k if not high else 1.4*k; zc = 2.75*k if not high else 2.15*k; zt = 1.75*k if not high else 2.5*k
    _body(f, [(0, .12*r, zc-.15), (.7*k, .6*r, zc-.08), (2.2*k, .95*r, zc), (3.8*k, r, zc), (L*.55, r, zc+(zt-zc)*.35), (L*.82, .55*r, zc+(zt-zc)*.8), (L, .12*r, zt+.1)], 10)
    span = 29.*k; zw = zc-.75*r if not high else zc+.9*r; yw = -5.2*k if not high else -8.4*k
    for s_ in (-1, 1):
        _wing(w, (0, yw, zw), (s_*span/2, yw-1.2*k, zw+(.9*k if not high else -.2)), 4.4*k, 1.7*k, .5*k)
        ex = s_*3.5*k; ez = zw+(.15 if not high else -.55*k)
        w.tube((ex, yw+2.0*k, ez), (ex, yw-2.6*k, ez-.1), .62*k, .4*k, 10); d.tube((ex, yw+2.06*k, ez), (ex, yw+2.1*k, ez), 1.75*k, n=12)
        d.tube((ex-.2*k, yw-.9*k, .6*k), (ex+.2*k, yw-.9*k, .6*k), .6*k, n=10); d.beam((ex, yw-.9*k, .6*k), (ex, yw-.9*k, ez), .12*k)
        _wing(w, (0, -L+2.9*k, zt+.2), (s_*4.3*k, -L+2.2*k, zt+.3), 2.4*k, 1.2*k, .2*k)
    _wing(w, (0, -L+3.6*k, zt+.3), (0, -L+1.0*k, zt+4.3*k), 3.4*k, 1.5*k, .22*k)
    if high: d.tube((-.15*k, -2.4*k, .4*k), (.15*k, -2.4*k, .4*k), .4*k, n=10); d.beam((0, -2.4*k, .4*k), (0, -2.4*k, zc-r), .1*k)
    else: d.tube((-.1*k, -L+1.6*k, .28*k), (.1*k, -L+1.6*k, .28*k), .28*k, n=8)
    return [f.done(), w.done(), d.done()]
def _box(b, x0, x1, y0, y1, z0, z1): b.box((x0, y0, z0), (x1, y1, z1))
def _bus():
    """A generic low-floor apron bus, 13 m long, 2.7 m wide, 3 m high, nose toward local +y. Unbranded: nothing lettered.
    Dark glass band with slim pillars over a dimly lit interior with standing figures; three double doors a side down to the floor
    line; two axles with round wheels in dark arches; windscreen, back window, modest head and tail lamps, roof air unit, a steady
    amber beacon. About 2,000 triangles. The form is the usual one for the class (parking F21), not a particular vehicle."""
    if 'bus_glass' not in MAT:
        MAT['bus_roof'] = pbr('Bus roof', (.80, .81, .82), .4, coat=.3); MAT['bus_skirt'] = pbr('Bus skirt', (.035, .036, .04), .6)
        MAT['bus_hub'] = pbr('Bus wheel hub', (.42, .43, .45), .4, metal=.6); MAT['bus_rail'] = pbr('Bus handrail', (.75, .55, .1), .4)
        for k, col, st in (('bus_int', (1., .8, .56), .28), ('bus_floor', (.8, .68, .52), .13), ('bus_ceil', (1., .9, .75), 1.1),
                           ('bus_head', (1., .93, .8), 9.), ('bus_tail', (1., .03, .01), 3.5), ('bus_beacon', (1., .5, .08), 6.)): MAT[k] = emit('Bus light '+k, col, st)
        m, n, l = mat('Bus glass'); fr = n.new('ShaderNodeFresnel'); fr.inputs[0].default_value = 1.6            # dark tinted glass: the interior shows through dimly
        tr = n.new('ShaderNodeBsdfTransparent'); tr.inputs[0].default_value = (.30, .36, .38, 1)
        gl = n.new('ShaderNodeBsdfGlossy'); gl.inputs['Roughness'].default_value = .03; gl.inputs['Color'].default_value = (.9, .95, 1, 1)
        ad = n.new('ShaderNodeMath'); ad.operation = 'ADD'; ad.inputs[1].default_value = .10; ad.use_clamp = True; l.new(fr.outputs[0], ad.inputs[0])
        mx = n.new('ShaderNodeMixShader'); l.new(ad.outputs[0], mx.inputs[0]); l.new(tr.outputs[0], mx.inputs[1]); l.new(gl.outputs[0], mx.inputs[2])
        l.new(mx.outputs[0], n['Material Output'].inputs[0]); MAT['bus_glass'] = m
    w, rf, sk, g, d, hb = B('Bus body', 'bus'), B('Bus roof', 'bus_roof'), B('Bus skirt and frames', 'bus_skirt'), B('Bus glass', 'bus_glass'), B('Bus tyres', 'dark', True), B('Bus hubs', 'bus_hub')
    it, fl, ce, pp, rl = B('Bus interior', 'bus_int'), B('Bus floor', 'bus_floor'), B('Bus ceiling lights', 'bus_ceil'), B('Bus passengers', 'person'), B('Bus handrails', 'bus_rail')
    hl, tl, bc = B('Bus head lamps', 'bus_head'), B('Bus tail lamps', 'bus_tail'), B('Bus beacon', 'bus_beacon')
    X, Y0, Y1 = 1.35, -6.5, 6.5; ZS, ZF, ZW0, ZW1, ZC = .46, .37, 1.20, 2.45, 2.72        # skirt top, floor, window sill and head, cant rail
    DOORS = (3.2, .3, -2.6); AX = (5.2, -4.9)                                           # door centres (1.3 m wide), axles
    SPANS = [(-6.2, -3.25), (-1.95, -.35), (.95, 2.55), (3.85, 6.1)]                    # body and windows between the doors
    def side(b_, sx, y0, y1, z0, z1, x=X): b_.quad((sx*x, y0, z0), (sx*x, y1, z0), (sx*x, y1, z1), (sx*x, y0, z1))
    def end(b_, y, x0, x1, z0, z1): b_.quad((x0, y, z0), (x1, y, z0), (x1, y, z1), (x0, y, z1))
    for sx in (-1, 1):
        side(sk, sx, Y0, Y1, .26, ZS, X+.004); side(w, sx, Y0, Y1, ZW1, ZC)             # dark skirt line; cant panel over the windows
        side(w, sx, Y0, -6.2, ZS, ZW1); side(w, sx, 6.1, Y1, ZS, ZW1)                   # corner posts
        for y0, y1 in SPANS:
            side(w, sx, y0, y1, ZS, ZW0); side(g, sx, y0, y1, ZW0, ZW1, X-.006); side(it, sx, y0, y1, ZF, ZW0-.03, X-.06)
            n = max(1, math.ceil((y1-y0)/1.4))
            for k in range(1, n): yy = y0+(y1-y0)*k/n; w.box((sx*(X-.02) if sx > 0 else sx*(X+.006), yy-.045, ZW0), (sx*(X+.006) if sx > 0 else sx*(X-.02), yy+.045, ZW1))
        for yd in DOORS:                                                                # double door: two glass leaves in dark frames, down to the floor line
            side(w, sx, yd-.65, yd+.65, 2.36, ZW1)
            for y0 in (yd-.65, yd+.02): side(g, sx, y0+.05, y0+.58, ZS+.10, 2.30, X-.004)
            for y0, y1, z0, z1 in ((yd-.65, yd-.60, ZS, 2.36), (yd-.03, yd+.03, ZS, 2.36), (yd+.60, yd+.65, ZS, 2.36), (yd-.60, yd+.60, ZS, ZS+.10), (yd-.60, yd+.60, 2.30, 2.36)):
                sk.box((min(sx*(X-.03), sx*(X+.002)), y0, z0), (max(sx*(X-.03), sx*(X+.002)), y1, z1))
        for ya in AX:                                                                   # wheel arch, tyre and hub
            sk.ngon([(sx*(X+.003), ya+.66*math.cos(t), max(.26, .48+.66*math.sin(t))) for t in np.linspace(0, math.pi, 11)])
            d.tube((sx*1.06, ya, .48), (sx*1.372, ya, .48), .48, n=18); hb.tube((sx*1.372, ya, .48), (sx*1.386, ya, .48), .27, .22, 12)
        rf.quad((sx*X, Y0, ZC), (sx*X, Y1, ZC), (sx*1.2, 6.3, 3.0), (sx*1.2, -6.3, 3.0))  # roof shoulder
        sk.box((sx*1.36-.07, 6.32, 1.9), (sx*1.36+.07, 6.44, 2.35)); sk.beam((sx*1.3, 6.4, 2.3), (sx*1.42, 6.4, 2.3), .05)     # mirrors
        hl.quad((sx*.78-.2, Y1+.004, .72), (sx*.78+.2, Y1+.004, .72), (sx*.78+.2, Y1+.004, .92), (sx*.78-.2, Y1+.004, .92))
        tl.quad((sx*1.05-.09, Y0-.004, .95), (sx*1.05+.09, Y0-.004, .95), (sx*1.05+.09, Y0-.004, 1.35), (sx*1.05-.09, Y0-.004, 1.35))
    # ends: windscreen over a low front panel with a blank dark destination strip above it; back window in the rear panel
    end(w, Y1, -X, X, ZS, 1.05); end(g, Y1-.004, -1.22, 1.22, 1.05, 2.42); end(sk, Y1+.002, -1.0, 1.0, 2.47, 2.68); end(w, Y1, -X, X, 2.42, ZC)
    for sx in (-1, 1): end(w, Y1, sx*1.22, sx*X, 1.05, 2.42); end(w, Y0, sx*1.05, sx*X, 1.45, 2.32)
    end(sk, Y1+.002, -X, X, .26, ZS); end(sk, Y0-.002, -X, X, .26, ZS)
    end(w, Y0, -X, X, ZS, 1.45); end(g, Y0+.004, -1.05, 1.05, 1.45, 2.32); end(w, Y0, -X, X, 2.32, ZC)
    rf.quad((-X, Y1, ZC), (X, Y1, ZC), (1.2, 6.3, 3.0), (-1.2, 6.3, 3.0)); rf.quad((X, Y0, ZC), (-X, Y0, ZC), (-1.2, -6.3, 3.0), (1.2, -6.3, 3.0))
    rf.quad((-1.2, -6.3, 3.0), (1.2, -6.3, 3.0), (1.2, 6.3, 3.0), (-1.2, 6.3, 3.0))
    rf.box((-.85, -3.0, 3.0), (.85, .6, 3.24)); sk.box((-.8, -2.9, 3.24), (.8, .5, 3.27))      # roof air unit with a dark grille on top
    bc.tube((0, 5.5, 3.0), (0, 5.5, 3.16), .09, .07, 8)                                   # amber beacon, steady
    sk.box((-1.25, -6.3, .2), (1.25, 6.3, ZF-.012))                                       # underside
    # interior: floor, lit ceiling, low side walls (above), end walls, handrails and nine standing figures
    fl.quad((-1.29, -6.4, ZF), (1.29, -6.4, ZF), (1.29, 6.4, ZF), (-1.29, 6.4, ZF)); ce.quad((-1.0, -6.2, 2.5), (1.0, -6.2, 2.5), (1.0, 5.2, 2.5), (-1.0, 5.2, 2.5))
    it.quad((-1.29, -6.4, 2.52), (1.29, -6.4, 2.52), (1.29, 6.4, 2.52), (-1.29, 6.4, 2.52)); end(it, -6.4, -1.29, 1.29, ZF, 1.42); end(it, 6.38, -1.29, 1.29, ZF, 1.0)
    for sx in (-1, 1): rl.tube((sx*.5, -6.0, 2.12), (sx*.5, 5.0, 2.12), .02, n=5, caps=False)
    for yd in DOORS:
        for sx in (-1, 1): rl.tube((sx*.5, yd+.75, ZF), (sx*.5, yd+.75, 2.12), .02, n=5, caps=False)
    for px, py, ph in ((-.55, 4.2, 1.72), (.5, 2.3, 1.66), (-.2, 1.6, 1.8), (.62, -.9, 1.7), (-.6, -1.4, 1.62), (.1, -3.5, 1.76), (-.5, -4.2, 1.68), (.55, -5.0, 1.74), (-.1, -5.6, 1.6)):
        pp.box((px-.16, py-.11, ZF), (px+.16, py+.11, ZF+ph*.5)); pp.box((px-.22, py-.13, ZF+ph*.5), (px+.22, py+.13, ZF+ph*.86)); pp.box((px-.09, py-.1, ZF+ph*.87), (px+.09, py+.1, ZF+ph))
    return [b_.done() for b_ in (w, rf, sk, g, d, hb, it, fl, ce, pp, rl, hl, tl, bc)]
def _service():
    """What stands round a parked jet (jet frame: nose at 0, tail toward -y, port side at -x): steps at both doors, baggage carts,
    fuel truck (the AIP lists trucks, no hydrants: parking F20), cones, and as a separate last object a push-back tug on the nose."""
    w, g, d, c, t = B('Service white', 'bus'), B('Service grey', 'truck'), B('Service tyres', 'dark'), B('Service cones', 'cone'), B('Service tug', 'machine')
    for y0 in (-7.2, -31.6):                                                # passenger steps at the forward and rear doors
        _box(g, -5.6, -3.0, y0, y0+2.6, .5, 1.3)
        for i in range(6): w.box((-5.4+i*.42, y0+.6, 1.3+i*.4), (-4.9+i*.42, y0+2.0, 1.4+i*.4))
    for i in range(4): _box(g, 4.0+i*3.3, 6.8+i*3.3, -24.5, -22.9, .45, 1.9 if i else 1.5)   # tractor and three carts at the aft hold
    _box(w, 7.5, 10.0, -17.5, -10.0, .9, 2.9); _box(g, 7.6, 9.9, -9.9, -8.0, .6, 2.5)        # fuel truck under the right wing
    for x, y in ((0, 3.5), (18.5, -17), (-18.5, -17), (7, -38), (-7, -38)): c.tube((x, y, .011), (x, y, .7), .16, .03, 6)
    for x, y in ((-5.4, -6.9), (-3.4, -6.9), (-5.4, -31.3), (-3.4, -31.3), (7.7, -16), (7.7, -11), (9.6, -16), (9.6, -11)): d.tube((x, y, .4), (x+.25, y, .4), .4, n=8)
    _box(t, -1.5, 1.5, 1.2, 7.2, .35, 1.25); _box(t, -1.1, 1.1, 4.6, 6.4, 1.25, 2.0); t.beam((0, -4.6, .45), (0, 1.2, .5), .16)
    return [b_.done() for b_ in (w, g, d, c, t)]
def _deicer():
    """A de-icing truck with its boom raised (the AIP lists seven; de-icing is done on the stand). Jet frame, off the starboard nose."""
    w, g, d = B('De-icer body', 'machine'), B('De-icer boom', 'bus'), B('De-icer tyres', 'dark')
    _box(w, 9.0, 11.6, -9.0, -1.0, .8, 3.0); _box(w, 9.2, 11.4, -.9, 1.2, .7, 2.6); g.beam((10.3, -6.5, 3.0), (7.2, -9.5, 7.6), .35); _box(g, 6.2, 8.0, -10.4, -8.8, 7.4, 8.6)
    for x, y in ((8.9, -7.5), (8.9, -2.5), (11.45, -7.5), (11.45, -2.5)): d.tube((x, y, .5), (x+.25, y, .5), .5, n=8)
    return [b_.done() for b_ in (w, g, d)]
def _works(name, seed, n_exc=2, n_truck=2, n_roll=0, spread=(70., 22.)):
    """A work front: three sets of machines in different places, shown in turn so they jump as a timelapse does.
    Local frame of its empty: x along the work, y across."""
    e = group(name); poses = []
    for k in range(3):
        rg = random.Random(seed*10+k); y_, dk, gr, hv = (B('%s %s %d' % (name, q, k), m) for q, m in (('machines', 'machine'), ('tracks', 'dark'), ('trucks', 'truck'), ('crew', 'hiviz')))
        def tf(cx, cy, a): c, s_ = math.cos(a), math.sin(a); return lambda x, y, z: (cx+c*x-s_*y, cy+s_*x+c*y, z)
        def bx(b_, T, x0, x1, y0, y1, z0, z1):
            b_.add([T(x, y, z) for z in (z0, z1) for x, y in ((x0, y0), (x1, y0), (x1, y1), (x0, y1))], [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)])
        for i in range(n_exc):                                              # excavators
            T = tf(rg.uniform(-spread[0], spread[0]*.2), rg.choice((-1, 1))*rg.uniform(4, spread[1]), rg.uniform(0, 6.28))
            for s_ in (-1.3, .8): bx(dk, T, -2.2, 2.2, s_, s_+.55, 0, .9)
            bx(y_, T, -1.9, 1.7, -1.25, 1.25, .95, 2.3); bx(y_, T, -.2, 1.5, -1.2, -.1, 2.3, 3.2); el = rg.uniform(4.2, 6.5)
            y_.beam(T(1.2, .5, 2.0), T(4.6, .5, el), .5, .6, V((0, 1, 0))); y_.beam(T(4.6, .5, el), T(7.6, .5, rg.uniform(.6, 2.2)), .4, .45, V((0, 1, 0)))
        for i in range(n_truck):                                            # tipper trucks
            T = tf(rg.uniform(-spread[0], spread[0]), rg.choice((-1, 1))*rg.uniform(spread[1]*.6, spread[1]*1.6), rg.uniform(-.3, .3)+rg.choice((0, math.pi)))
            bx(gr, T, -3.6, 1.2, -1.25, 1.25, 1.1, 2.6); bx(y_, T, 1.5, 3.6, -1.2, 1.2, .9, 2.9); bx(dk, T, -3.3, 3.3, -1.3, 1.3, .1, .95)
        for i in range(n_roll):                                             # rollers and a paver
            T = tf(rg.uniform(-spread[0]*.6, spread[0]*.3), rg.uniform(-spread[1]*.7, spread[1]*.7), rg.uniform(-.1, .1))
            bx(y_, T, -1.6, 1.4, -1.0, 1.0, .9, 2.2); dk.tube(T(2.0, -1.05, .75), T(2.0, 1.05, .75), .75, n=10); dk.tube(T(-2.0, -1.05, .75), T(-2.0, 1.05, .75), .75, n=10)
        for i in range(6):                                                  # crew in high-visibility jackets
            T = tf(rg.uniform(-spread[0]*.5, spread[0]*.3), rg.uniform(-spread[1], spread[1]), 0); bx(hv, T, -.25, .25, -.18, .18, .75, 1.5); bx(dk, T, -.2, .2, -.15, .15, 0, .75)
        objs = [b_.done() for b_ in (y_, dk, gr, hv)]; attach(e, *objs); poses.append([o for o in objs if o])
    return e, poses
def _fleet():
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
def _followme():
    w, d, l = B('Car body', 'machine'), B('Car tyres', 'dark'), B('Car beacon', 'l_amber')
    _box(w, -.9, .9, -2.2, 2.2, .35, 1.0); _box(w, -.85, .85, -1.6, .6, 1.0, 1.6); _box(l, -.3, .3, -.6, -.3, 1.6, 1.78)
    for y in (-1.4, 1.4):
        for x in (-.95, .75): d.tube((x, y, .33), (x+.2, y, .33), .33, n=8)
    return [b_.done() for b_ in (w, d, l)]
def _spot(x, y, z, aim, t0, t1, watts, size=118.):
    li = bpy.data.lights.new('Apron flood', 'SPOT'); li.energy = 0; li.spot_size = math.radians(size); li.spot_blend = .55; li.color = (1, .93, .82); li.shadow_soft_size = .6
    o = bpy.data.objects.new('Apron flood', li); S.collection.objects.link(o); o.location = (x, y, z)
    o.rotation_euler = (V((aim[0], aim[1], 0))-V(o.location)).to_track_quat('-Z', 'Y').to_euler(); LIGHTS.append((li, t0, t1, watts))
def _masts():
    """The 17 lit poles of the AIP obstacle table (parking F18), each a visible fixture with a real spot light, by the year its apron opens;
    and the light of the floodlights on the hall fronts, which light stands 4 to 6 (their fixtures are drawn by mod_terminals)."""
    by = {}
    for x, y, h, (tx, ty), t in POLES:
        by.setdefault(t, [B('Apron poles %.2f' % t, 'chrome', True), B('Pole lamp heads %.2f' % t, 'mast'), B('Pole obstruction lights %.2f' % t, 'red')])
        mast, hd, rd = by[t]; d = V((tx-x, ty-y, 0)).normalized(); s_ = V((-d.y, d.x, 0)); top = V((x, y, h))
        mast.tube((x, y, -.2), (x, y, h), .3, .14, 10); mast.beam(top-s_*1.8, top+s_*1.8, .25)
        for k in (-1.35, -.45, .45, 1.35):
            c = top+s_*k+d*.2; hd.quad(*[tuple(c+s_*i*.32+V((0, 0, j*.22))-d*abs(j)*.05) for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))])
        rd.tube((x, y, h+.2), (x, y, h+.45), .09, n=6); _spot(x+d.x*1.5, y+d.y*1.5, h-.6, (tx, ty), t, None, FLOOD_W)
    for t, bs in by.items(): shown([b_.done() for b_ in bs], t-.25)
    for x, y, z, aim, t0, t1, watts in ROOF_FLOODS: _spot(x, y, z, aim, t0, t1, watts, 110.)      # light only: the fixtures are mod_terminals'

# ================================================================ build
def build(ctx):
    assert not set(NEVER) & set(STAND), 'stand 23 is never occupied; 1, 3 and 12 take no airliner'
    _materials(); gz = _relief(); ST['gz'] = gz
    g = B('Airport grass', 'grass')
    for o in OSM:
        if o['id'] == 'w84575461': r = [MP(p) for p in o['rings'][0]]; poly(g, r[:-1], Z_GRASS)
    shown(g.done(), Y_RWY[0]-.2)                                            # the land north of the old runway was fields until the new runway
    _river(gz); _runways(gz); _pavements(); _craters(); _context(gz); _masts(); _fleet()

# ================================================================ the clock
def _occupied(refs, f, p, L=84):
    """Stands taken at frame f: each stand holds or misses an aircraft for blocks of L frames (a few seconds).
    The same stand asked with a lower p is taken on a subset of the frames, so a taper only ever removes aircraft."""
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
def _route(ref, door, y):
    """Waypoints for a bus from a door stop to the aircraft on stand ref: along the front road, then the mapped service roads
    (parking item 8). Stands 4 to 6: straight along the front road. Stands 10, 11: the old link and across taxiway D (there is no other way).
    13 to 18: from the road's end at the south of the block, then past the stand heads along the apron's edges. 19 to 22: the 2024 road,
    then past the stand heads. The pieces off the mapped roads are ESTIMATES; the bus stops on the aircraft's port side."""
    x0 = door[0]; road = [(x0, front_y(x0))]
    if ref in FRONT: return road+[(STAND[ref][1][0]-8., front_y(STAND[ref][1][0]-8.))]
    road += [p for p in SVC_FRONT if p[0] < x0-5]+SVC_EAST[1:3]
    if ref in ('10', '11'): return road+SVC_OLD[1:]+[(-150., -266.), (-215., -290.), (-232., -318.)]+([(-234., -345.), (-228., -392.)] if ref == '10' else [])
    if ref in ('19', '20', '21', '22'): return road+SVC_EAST[3:6]+EDGE_2E[:{'22': 2, '21': 3, '20': 4, '19': 5}[ref]]
    return road+SVC_EAST[3:]+{'18': [(-262., -78.), (-215., -76.)], '16': [(-262., -78.), (-200., -74.), (-176., -92.), (-172., -128.)],
                              '14': [(-262., -78.), (-200., -74.), (-176., -92.), (-172., -128.), (-163., -178.)],
                              '17': [(-322., -80.), (-343., -100.), (-340., -150.)], '15': [(-322., -80.), (-343., -100.), (-340., -150.), (-331., -196.)],
                              '13': [(-322., -80.), (-343., -100.), (-340., -150.), (-331., -196.), (-325., -246.)]}[ref]
def _moving(fn, y): return abs(fn(y+.03)-fn(y-.03)) > 1e-6
def apply(ctx, f):
    y = ctx.year(f)
    for o, t0, t1, ax, off, fn in GROW:
        k = fn(y) if fn else lin(y, t0, t1); hide = k <= 0 or (off is not None and y >= off)
        o.hide_render = o.hide_viewport = hide
        if not hide: sc = [1., 1., 1.]; sc[ax] = max(.002, k); o.scale = sc
    for objs, t0, t1, fn in SHOWS: show(objs, (t0 is None or y >= t0) and (t1 is None or y < t1))
    for li, t0, t1, e in LIGHTS: li.energy = e if y >= t0 and (t1 is None or y < t1) else 0.
    # ---- work fronts: machines stand at the head of whatever is being built and jump every three frames
    rw, ex, old = ST['rw'], ST['ex'], ST['old']
    k = lin(y, Y_OLD_EARTH, Y_OLD_RWY[1]-.5); kh = lin(y, *Y_TWY_H)
    if 0 < k < 1: _front('rwy_old', True, f, *old.w(OLD_65[0]+k*(OLD_65[1]-OLD_65[0])), old.ang)
    elif 0 < kh < 1: p, a = _along(ST['twy_h'], kh*seg_len(ST['twy_h'])); _front('rwy_old', True, f, p[0], p[1], a)
    else: _front('rwy_old', False, f)
    k = lin(y, Y_RWY[0], Y_RWY[1]-.3); _front('rwy', 0 < k < 1, f, *rw.w(k*rw.L), rw.ang)
    k = lin(y, Y_EXT[0], Y_EXT[0]+2.45); _front('ext', 0 < k < 1, f, *ex.w(-300+k*(ex.L+300)), ex.ang)
    e_dig = lambda yy: pw(yy, RIV_E_DIG); e_line = lambda yy: pw(yy, RIV_E_LINE)
    for key, ch, fn, side in (('riv_w', ST['ch_w'], W_DIG, 0.), ('riv_e', ST['ch_e'], e_dig, 0.), ('riv_line', ST['ch_e'], e_line, 24.)):
        kk = fn(y)
        if 0 < kk < 1 and _moving(fn, y):                                    # no machines while the site stands still (all of 2025)
            g, lo, hi = next((q for q in ch[0] if kk <= q[2]), ch[0][-1]); _front(key, True, f, *g.w(g.L*lin(kk, lo, hi), side), g.ang)
        else: _front(key, False, f)
    g = ST['ch_e'][0][0][0]; _front('plug', Y_PLUG[0]-.05 <= y < Y_SWITCH[1], f, *g.w(-PLUG*.5), g.ang)
    kf = lin(y, Y_FILL[0]-.1, Y_FILL[1]); ec = ST['east_chunks']
    if 0 < kf < 1 and ec: c = ec[min(len(ec)-1, int(kf*len(ec)))][0]; _front('fill', True, f, *c[len(c)//2], 0.)
    else: _front('fill', False, f)
    ap = next((piv for piv, (t0, t1) in (((284, -10), (Y_OLD_RWY[0]+.3, Y_OLD_RWY[1])), ((350, -30), Y_APRON_2005), ((180, -80), Y_APRON1), ((-280, -350), Y_APRON4), ((-250, -160), Y_BLOCK),
                                         ((-440, -160), Y_APRON2_E), ((66, -80), ERA_T[8])) if t0 < y < t1), None)
    _front('apron', ap, f, *(ap or (0, 0)), .2)
    # ---- aircraft. Each stand is taken or free for blocks of a few seconds, except "tonight", which is one fixed evening.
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
    if y >= Y_DOORS: doors, dang = [(x, front_y(x)+1.6) for x in DOOR_X], math.pi/2              # on the front road at the arcade's doors
    elif y >= Y_ARCADE[0]: doors, dang = [(x, front_y(x)+1.6) for x in (158., 174., 190.)], heading(SVC_FRONT[1], SVC_FRONT[2])   # during the works: by the arrivals hall (ESTIMATE)
    elif y >= Y_HALL_2009: doors, dang = [(x, HALL_Y-9.6) for x in DOOR_X], math.pi/2            # in front of the 2009 hall, clear of its pointed bay (ESTIMATE)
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
