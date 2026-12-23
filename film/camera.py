"""The one continuous camera move. pose(ctx, f) -> (location, target, lens_mm, shift_y).
Model frame: x west, y south, z up. Keys are (frame, location, target, lens, shift). Location and target run through
a time-parameterised Catmull-Rom spline, so velocity is continuous and the camera never cuts.
Heading logic: start looking east along the arcade, fly east to the river (hook), pull back west to the old field,
stay on the buildings from the apron side, cross to the landside for the 2008-09 halls, rise to see the new runway,
cross to the bend, pull back to the arcade, then east again for the last bend and the long runway.
"""
from mathutils import Vector as V
KEYS = [
    # c01 Tonight: arcade from its west end, buses at the doors, far apron beyond; then east to the river
    (0,    (134, -22, 2.6),    (72, 14, 2.9),       20, .05),
    (40,   (130, -24, 2.9),    (68, 13, 3.1),       20, .05),
    (98,   (108, -42, 12),     (12, 0, 2),          21, .04),
    (176,  (40, -90, 40),      (-180, -190, 0),     22, .02),
    (222,  (-220, -400, 105),  (-680, -790, 0),     24, 0),
    (268,  (-400, -620, 84),   (-960, -1010, 0),    26, 0),
    (336,  (-420, -640, 80),   (-1000, -1040, 0),   26, 0),
    # c02 A field by the Somes: pull back west over the empty valley, swing south to the first hangars
    (436,  (20, -480, 150),    (-700, -520, 0),     24, 0),
    (645,  (300, -250, 80),    (350, 40, 0),        26, 0),
    (705,  (318, -22, 9),      (385, 66, 4),        30, .02),
    (768,  (314, -28, 9.5),    (380, 65, 4),        30, .02),
    # c03 Cluj gets an airport: the field with aircraft, then the 1939 building
    (880,  (268, -8, 9),       (296, 66, 5),        27, .02),
    (1000, (252, 22, 5.5),     (286, 68, 5),        26, .03),
    (1200, (249, 18, 6.5),     (296, 69, 6),        25, .03),
    # c04 War: the loss, then back and up over the cratered strip, seen from the north-west corner of the field
    (1260, (246, 8, 8),        (318, 70, 7),        24, .02),
    (1345, (247, 4, 10),       (320, 68, 6),        24, .02),
    (1500, (150, -330, 100),   (420, -170, 0),      24, 0),
    (1560, (130, -300, 105),   (440, -190, 0),      24, 0),
    # c05 Rebuilt in concrete: the 1965 runway laid below, then down to the new terminal
    (1650, (90, -150, 110),    (420, -40, 0),       24, 0),
    (1740, (60, -10, 110),     (500, -240, 0),      26, 0),
    (1860, (80, 0, 100),       (480, -220, 0),      26, 0),
    (1958, (150, -25, 55),     (330, 30, 3),        27, .01),
    (2030, (226, 18, 13),      (286, 82, 7),        28, .02),
    (2095, (236, 14, 7),       (287, 78, 8.5),      30, .03),
    # across the empty ground east of the old terminal to the landside (the halls do not exist yet)
    (2190, (186, 84, 20),      (268, 84, 5),        27, 0),
    # c06 Two new terminals, from the landside
    (2345, (110, 215, 44),     (150, 70, 5),        24, 0),
    (2500, (75, 232, 54),      (115, 64, 5),        24, 0),
    (2665, (40, 240, 60),      (85, 60, 5),         24, 0),
    # c07 A new runway: first the apron in front of the halls (jets stood here until 2014), then out over the old runway
    (2760, (250, 200, 110),    (140, -100, 0),      24, 0),
    (2832, (600, 120, 200),    (420, -520, 0),      22, 0),
    (3100, (900, -150, 260),   (500, -640, 0),      24, 0),
    (3360, (700, -250, 300),   (150, -700, 0),      24, 0),
    # c08 Moving the river: along the runway to the bend
    (3650, (-170, -380, 210),  (-700, -900, 0),     24, 0),
    (3800, (-420, -640, 84),   (-1000, -1040, 0),   26, 0),
    (4060, (-400, -615, 92),   (-985, -1030, 0),    26, 0),
    # c09 The yellow arcade: pull back west, still looking east, down to the arcade's west end
    (4130, (-90, -360, 115),   (-560, -640, 0),     24, 0),
    (4205, (90, -200, 52),     (-190, -260, 0),     22, .02),
    (4285, (187, -65, 9),      (77, 5, 8.5),        20, .05),
    (4420, (150, -70, 8),      (78, 8, 6),          20, .05),
    (4560, (128, -40, 5),      (72, 14, 4),         20, .05),
    (4700, (134, -22, 2.6),    (72, 14, 2.9),       20, .05),
    (4770, (133, -23, 2.8),    (72, 13, 3.0),       20, .05),
    # c10 The last bend: east again, the same flight as the opening
    (4915, (40, -90, 40),      (-180, -190, 0),     22, .02),
    (4990, (-220, -400, 105),  (-680, -790, 0),     24, 0),
    (5070, (-400, -620, 84),   (-700, -990, 0),     26, 0),
    (5280, (-420, -630, 88),   (-720, -1000, 0),    26, 0),
    # c11 Room for a longer runway: up and east along the extension
    (5500, (-620, -560, 175),  (-1500, -900, 0),    26, 0),
    (5690, (-1050, -690, 150), (-1900, -960, 0),    26, 0),
    (5759, (-1070, -695, 152), (-1910, -962, 0),    26, 0),
]
def _spline(i, f, col):
    t0, t1 = KEYS[i][0], KEYS[i+1][0]; p1, p2 = V(KEYS[i][col]), V(KEYS[i+1][col])
    p0 = V(KEYS[i-1][col]) if i > 0 else p1; p3 = V(KEYS[i+2][col]) if i+2 < len(KEYS) else p2
    tm = KEYS[i-1][0] if i > 0 else t0; tp = KEYS[i+2][0] if i+2 < len(KEYS) else t1
    m1 = (p2-p0)/max(1, t1-tm)*(t1-t0) if i > 0 else (p2-p1); m2 = (p3-p1)/max(1, tp-t0)*(t1-t0) if i+2 < len(KEYS) else (p2-p1)
    s = (f-t0)/(t1-t0); s2, s3 = s*s, s*s*s
    return p1*(2*s3-3*s2+1)+m1*(s3-2*s2+s)+p2*(-2*s3+3*s2)+m2*(s3-s2)
def pose(ctx, f):
    f = max(KEYS[0][0], min(KEYS[-1][0], f))
    i = max(k for k in range(len(KEYS)-1) if KEYS[k][0] <= f)
    s = (f-KEYS[i][0])/(KEYS[i+1][0]-KEYS[i][0]); e = s*s*(3-2*s)
    loc = _spline(i, f, 1); tgt = _spline(i, f, 2); loc.z = max(1.6, loc.z)
    return loc, tgt, KEYS[i][3]+(KEYS[i+1][3]-KEYS[i][3])*e, KEYS[i][4]+(KEYS[i+1][4]-KEYS[i][4])*e
