"""Shared scene library for the Cluj airport film. Import once, before any module.
Model frame: +x WEST along the arcade from the terminal's north-east corner, +y SOUTH (into the building), +z up.
Site data (c) OpenStreetMap contributors, ODbL 1.0. Skies and textures: Poly Haven, CC0.
"""
import bpy, os, math, random, json, csv
import numpy as np
from mathutils import Vector as V, Matrix
HERE = os.path.dirname(os.path.abspath(__file__)); AS = os.path.join(HERE, 'assets'); DUSK = True
FPS = 24
random.seed(7)
bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene

# ---------------------------------------------------------------- dimensions of the 2023-24 arcade (round 2)
# SEEN = measured on published photographs as a fraction of the column height H. READ = map or text. ESTIMATE = no published figure.
BAY, GAP = 6.4, 4.5            # column bay, narrow finless bay. SEEN: bay 0.49 H, narrow bay 0.70 bay. Metres are an ESTIMATE from door scale (bay 5.7 to 7.2 m)
H_COL, H_NODE = 13.0, 4.4      # soffit height (ESTIMATE, 11.5 to 15 m); neighbouring fins touch at 0.34 H (SEEN)
RECESS = 2.3                   # how far the fin tips fold back toward the glass (ESTIMATE; the fold itself is SEEN)
Y_FRAME = 8.8                  # y of the mapped north edge of the departures terminal: fixes the model frame, never change it
Y_WALL, Y_EDGE = 21.7, 8.7     # curtain wall line, canopy fascia. Round 2: the mapped edge is the ROOF edge (READ), so everything sits 12.9 m further south
Y_COL = Y_EDGE+4.3             # column line. SEEN: fascia-to-column : column-to-wall about 1 : 2.2
Z_SILL, Z_HEAD = 6.5, 11.9     # upper glazing, 0.49 H to 0.92 H (SEEN)
Z_G = 3.85                     # ground-floor glazing head, 0.29 H (SEEN; lift-door scale)
COL0 = 4.0                     # first column from the east; the roof runs on 0.55 bay to a point (SEEN)
cols = [COL0, COL0+BAY, COL0+2*BAY]; x = COL0+2*BAY+GAP          # the one narrow bay is between the 3rd and 4th columns from the east (SEEN)
while x < 144: cols.append(x); x += BAY                          # 23 columns: ESTIMATE (21 to 24); no photograph shows the whole front
X_TIP, X_ROOF_W = 0.5, 144.7   # the two ends of the roof on the fascia line (READ: OSM way w175699273)
ROOF_E, ROOF_W = (8.1, 35.7), (140.2, 47.2)                      # READ: the east roof edge runs diagonally back from the point to ROOF_E; the west edge heads for ROOF_W
HALL_E = (5.2, 79.4)                                             # READ: next mapped corner south of ROOF_E (east wall of the 2009 hall)
def roof_xe(y):
    """x of the east roof edge at y (mapped outline)."""
    if y <= ROOF_E[1]: return X_TIP+(ROOF_E[0]-X_TIP)*(y-Y_EDGE)/(ROOF_E[1]-Y_EDGE)
    return ROOF_E[0]+(HALL_E[0]-ROOF_E[0])*(y-ROOF_E[1])/(HALL_E[1]-ROOF_E[1])
def roof_xw(y):
    """x of the west roof edge at y (mapped outline)."""
    return X_ROOF_W+(ROOF_W[0]-X_ROOF_W)*(y-Y_EDGE)/(ROOF_W[1]-Y_EDGE)
LEAN = 1.7                     # how far the east wall leans out to meet the roof edge at the glass line (ESTIMATE; the lean is SEEN)
X0, X1 = roof_xe(Y_WALL)+LEAN, roof_xw(Y_WALL)-.3                # east and west ends of the glass wall on Y_WALL
CX0, CX1 = X_TIP, X_ROOF_W                                       # east and west ends of the canopy on the fascia line

# ---------------------------------------------------------------- materials
def mat(name):
    m = bpy.data.materials.new(name)
    try: m.use_nodes = True
    except Exception: pass
    return m, m.node_tree.nodes, m.node_tree.links
def pbr(name, col, rough=.5, metal=0, coat=0, noise=0, nscale=.6, bump=0, bscale=40):
    m, n, l = mat(name); b = n['Principled BSDF']
    b.inputs['Base Color'].default_value = (*col, 1); b.inputs['Roughness'].default_value = rough
    b.inputs['Metallic'].default_value = metal; b.inputs['Coat Weight'].default_value = coat
    if noise or bump:
        g = n.new('ShaderNodeNewGeometry')
    if noise:
        t = n.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = nscale; t.inputs['Detail'].default_value = 6
        l.new(g.outputs['Position'], t.inputs['Vector'])
        r = n.new('ShaderNodeMapRange'); r.inputs['From Min'].default_value = .3; r.inputs['From Max'].default_value = .7
        r.inputs['To Min'].default_value = 1-noise; r.inputs['To Max'].default_value = 1+noise*.5
        l.new(t.outputs['Fac'], r.inputs['Value'])
        h = n.new('ShaderNodeVectorMath'); h.operation = 'SCALE'; h.inputs[0].default_value = col
        l.new(r.outputs['Result'], h.inputs['Scale']); l.new(h.outputs['Vector'], b.inputs['Base Color'])
        r2 = n.new('ShaderNodeMapRange'); r2.inputs['To Min'].default_value = rough*.75; r2.inputs['To Max'].default_value = min(1, rough*1.3)
        l.new(t.outputs['Fac'], r2.inputs['Value']); l.new(r2.outputs['Result'], b.inputs['Roughness'])
    if bump:
        t = n.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = bscale
        l.new(g.outputs['Position'], t.inputs['Vector'])
        bp = n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = bump; bp.inputs['Distance'].default_value = .01
        l.new(t.outputs['Fac'], bp.inputs['Height']); l.new(bp.outputs['Normal'], b.inputs['Normal'])
    return m
def emit(name, col, s):
    m, n, l = mat(name); e = n.new('ShaderNodeEmission'); e.inputs[0].default_value = (*col, 1); e.inputs[1].default_value = s
    l.new(e.outputs[0], n['Material Output'].inputs[0]); return m

YEL = (.831, .515, .005)            # sampled on photographs: about sRGB (235, 190, 15) in neutral light; RAL not published
M = {}
M['steel'] = pbr('Yellow painted steel', YEL, .34, 0, .25, .10, .9, .05, 60)
M['soffit'] = pbr('Yellow soffit panel', YEL, .45, 0, .1, .06, .25)                       # same yellow as the steel (seen)
M['clad'] = pbr('Fibre-cement panel', (.456, .413, .352), .78, 0, 0, .06, .35)             # pale warm grey, matt: about sRGB (180, 172, 160)
M['fascia'] = pbr('Canopy fascia', (.456, .413, .352), .72, 0, 0, .05, .3)
M['joint'] = pbr('Dark joint', (.02, .018, .015), .8)
M['frame'] = pbr('Mullion bronze', (.17, .145, .11), .35, .7)
M['int_y'] = pbr('Interior yellow', (.76, .47, .02), .5)
M['int_w'] = pbr('Interior white', (.62, .61, .58), .6)
M['floor'] = pbr('Interior terrazzo', (.36, .35, .33), .18, 0, 0, .15, 3)
M['ceil'] = pbr('Dark grid ceiling', (.035, .033, .03), .7)
M['seat'] = pbr('Seat', (.03, .032, .036), .45)
M['chrome'] = pbr('Steel brushed', (.55, .55, .55), .3, 1)
M['grey'] = pbr('Corrugated grey', (.16, .17, .18), .45, .5, 0, .12, .3)
M['roof'] = pbr('Roof', (.2, .2, .2), .7)
M['white'] = pbr('Aircraft white', (.78, .79, .80), .22, 0, .6, .03, .2)
M['belly'] = pbr('Aircraft grey', (.45, .46, .48), .3, .1, .3)
M['dark'] = pbr('Black rubber', (.02, .02, .021), .65)
M['tail'] = pbr('Tail navy', (.012, .03, .09), .25, 0, .7)
M['cone'] = pbr('Cone orange', (.8, .13, .01), .5)
M['line_y'] = pbr('Paint yellow', (.62, .40, .03), .65, 0, 0, .35, 2.2)
M['line_w'] = pbr('Paint white', (.55, .55, .53), .65, 0, 0, .35, 2.2)
M['line_r'] = pbr('Paint red', (.42, .03, .02), .65, 0, 0, .35, 2.2)
M['person'] = pbr('Clothes dark', (.03, .035, .05), .8)
M['hiviz'] = pbr('Hi-viz', (.62, .75, .03), .7)
M['skin'] = pbr('Skin', (.35, .2, .13), .6)
M['lamp'] = emit('Ceiling panel', (1, .96, .90), 34 if DUSK else 24)                      # neutral to cool white interior (dusk photographs)
M['spot'] = emit('Soffit downlight', (1, .91, .79), 90 if DUSK else 2)                    # neutral white, about sRGB (255, 244, 229)
M['downl'] = emit('Recess downlight', (1, .93, .84), 14 if DUSK else 2)
M['recess'] = pbr('Recess dark lining', (.028, .028, .03), .8)
M['pv'] = pbr('Solar panel', (.012, .018, .045), .18, 0, .5)
M['mast'] = emit('Apron floodlight', (1, .95, .88), 90 if DUSK else 1)
M['lit_win'] = emit('Cabin windows', (1, .85, .62), 5 if DUSK else .04)
M['crane'] = pbr('Crane white', (.72, .72, .70), .35, 0, .3)
M['boom'] = pbr('Crane boom', (.62, .08, .05), .4, 0, .2)
M['scaf'] = pbr('Scaffold tube', (.42, .43, .44), .35, .9)
M['red'] = emit('Obstruction', (1, .03, .01), 40 if DUSK else 1)

def m_glass():
    m, n, l = mat('Curtain wall glass'); out = n['Material Output']
    fr = n.new('ShaderNodeFresnel'); fr.inputs[0].default_value = 1.9
    tr = n.new('ShaderNodeBsdfTransparent'); tr.inputs[0].default_value = (.66, .72, .70, 1)
    gl = n.new('ShaderNodeBsdfGlossy'); gl.inputs['Roughness'].default_value = .004; gl.inputs['Color'].default_value = (.93, .97, 1, 1)
    g = n.new('ShaderNodeNewGeometry'); t = n.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = .55
    l.new(g.outputs['Position'], t.inputs['Vector'])
    b = n.new('ShaderNodeBump'); b.inputs['Strength'].default_value = .02; b.inputs['Distance'].default_value = .1
    l.new(t.outputs['Fac'], b.inputs['Height']); l.new(b.outputs['Normal'], gl.inputs['Normal'])
    a = n.new('ShaderNodeMath'); a.operation = 'ADD'; a.inputs[1].default_value = .12; a.use_clamp = True
    l.new(fr.outputs[0], a.inputs[0])
    mx = n.new('ShaderNodeMixShader'); l.new(a.outputs[0], mx.inputs[0]); l.new(tr.outputs[0], mx.inputs[1]); l.new(gl.outputs[0], mx.inputs[2])
    l.new(mx.outputs[0], out.inputs[0]); return m
M['glass'] = m_glass()

def m_mesh():
    """Expanded-metal infill: real diamond openings from UVs in metres."""
    m, n, l = mat('Expanded metal mesh'); b = n['Principled BSDF']
    b.inputs['Base Color'].default_value = (*YEL, 1); b.inputs['Roughness'].default_value = .4
    uv = n.new('ShaderNodeUVMap'); sp = n.new('ShaderNodeSeparateXYZ'); l.new(uv.outputs[0], sp.inputs[0])
    def math_(op, a, bb=None):
        k = n.new('ShaderNodeMath'); k.operation = op
        for i, q in enumerate((a, bb)):
            if q is None: continue
            if isinstance(q, (int, float)): k.inputs[i].default_value = q
            else: l.new(q, k.inputs[i])
        return k.outputs[0]
    u = math_('DIVIDE', sp.outputs[0], .115); v = math_('DIVIDE', sp.outputs[1], .06)
    def strand(op):
        f = math_('FRACT', math_(op, u, v)); return math_('LESS_THAN', math_('ABSOLUTE', math_('SUBTRACT', f, .5)), .115)
    k = math_('MAXIMUM', strand('ADD'), strand('SUBTRACT'))
    cam = n.new('ShaderNodeCameraData'); far = n.new('ShaderNodeMapRange'); far.inputs['From Min'].default_value = 22; far.inputs['From Max'].default_value = 50
    l.new(cam.outputs['View Distance'], far.inputs['Value']); mxa = n.new('ShaderNodeMix'); mxa.data_type = 'FLOAT'
    l.new(far.outputs['Result'], mxa.inputs[0]); l.new(k, mxa.inputs[2]); mxa.inputs[3].default_value = .40
    l.new(mxa.outputs[0], b.inputs['Alpha']); return m
M['mesh'] = m_mesh()

def tex(n, l, f, vec, cs=True, box=False):
    t = n.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(os.path.join(AS, f));
    if not cs: t.image.colorspace_settings.name = 'Non-Color'
    l.new(vec, t.inputs[0]); return t
def m_ground(name, base, size, tint, slab=None):
    m, n, l = mat(name); b = n['Principled BSDF']; g = n.new('ShaderNodeNewGeometry')
    mp = n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1/size,)*3; l.new(g.outputs['Position'], mp.inputs[0])
    d = tex(n, l, base+'_Diffuse.jpg', mp.outputs[0]); r = tex(n, l, base+'_Rough.jpg', mp.outputs[0], False); nm = tex(n, l, base+'_nor_gl.jpg', mp.outputs[0], False)
    ns = n.new('ShaderNodeTexNoise'); ns.inputs['Scale'].default_value = .045; ns.inputs['Detail'].default_value = 9; ns.inputs['Roughness'].default_value = .62
    l.new(g.outputs['Position'], ns.inputs[0])
    mr = n.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value = .3; mr.inputs['From Max'].default_value = .7; mr.inputs['To Min'].default_value = .62; mr.inputs['To Max'].default_value = 1.2
    l.new(ns.outputs[0], mr.inputs[0])
    sc = n.new('ShaderNodeVectorMath'); sc.operation = 'MULTIPLY'; sc.inputs[1].default_value = tint; l.new(d.outputs[0], sc.inputs[0])
    s2 = n.new('ShaderNodeVectorMath'); s2.operation = 'SCALE'; l.new(sc.outputs[0], s2.inputs[0]); l.new(mr.outputs[0], s2.inputs['Scale'])
    last = s2.outputs[0]
    if slab:
        br = n.new('ShaderNodeTexBrick'); br.offset = 0; br.inputs['Scale'].default_value = 1; br.inputs['Brick Width'].default_value = slab; br.inputs['Row Height'].default_value = slab
        br.inputs['Mortar Size'].default_value = .018; br.inputs['Mortar Smooth'].default_value = .2
        br.inputs['Color1'].default_value = (1, 1, 1, 1); br.inputs['Color2'].default_value = (.88, .88, .87, 1); br.inputs['Mortar'].default_value = (.22, .21, .2, 1)
        l.new(g.outputs['Position'], br.inputs[0])
        s3 = n.new('ShaderNodeVectorMath'); s3.operation = 'MULTIPLY'; l.new(last, s3.inputs[0]); l.new(br.outputs[0], s3.inputs[1]); last = s3.outputs[0]
    l.new(last, b.inputs['Base Color'])
    rr = n.new('ShaderNodeMapRange'); rr.inputs['To Min'].default_value = .38; rr.inputs['To Max'].default_value = .95
    l.new(r.outputs[0], rr.inputs[0]); l.new(rr.outputs[0], b.inputs['Roughness'])
    nn = n.new('ShaderNodeNormalMap'); nn.inputs[0].default_value = .6; l.new(nm.outputs[0], nn.inputs[1]); l.new(nn.outputs[0], b.inputs['Normal'])
    return m
M['apron'] = m_ground('Apron concrete', 'brushed_concrete', 5.3, (1.80, 1.95, 2.10), 5.0)
M['taxi'] = m_ground('Taxiway asphalt', 'brushed_concrete', 6.3, (.95, 1.0, 1.08))
M['grass'] = m_ground('Airfield grass', 'aerial_grass_rock', 14, (.62, .78, .40))

def m_hill():
    m, n, l = mat('Hills'); g = n.new('ShaderNodeNewGeometry'); t = n.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = .006; t.inputs['Detail'].default_value = 12
    l.new(g.outputs['Position'], t.inputs[0]); r = n.new('ShaderNodeValToRGB'); l.new(t.outputs[0], r.inputs[0])
    r.color_ramp.elements[0].position = .42; r.color_ramp.elements[1].position = .6
    r.color_ramp.elements[0].color = (.05, .085, .03, 1); r.color_ramp.elements[1].color = (.24, .25, .09, 1)
    d = n.new('ShaderNodeBsdfDiffuse'); l.new(r.outputs[0], d.inputs[0]); e = n.new('ShaderNodeEmission')
    e.inputs[0].default_value = (.05, .075, .16, 1) if DUSK else (.36, .42, .46, 1); e.inputs[1].default_value = .22 if DUSK else .55
    mx = n.new('ShaderNodeMixShader'); mx.inputs[0].default_value = .42 if DUSK else .30; l.new(d.outputs[0], mx.inputs[1]); l.new(e.outputs[0], mx.inputs[2]); l.new(mx.outputs[0], n['Material Output'].inputs[0]); return m
M['hill'] = m_hill()

# ---------------------------------------------------------------- mesh batching
class Batch:
    def __init__(s, name, m, smooth=False): s.n, s.m, s.v, s.f, s.uv, s.sm = name, m, [], [], [], smooth
    def add(s, vs, fs, uvs=None):
        o = len(s.v); s.v += [tuple(p) for p in vs]; s.f += [tuple(i+o for i in f) for f in fs]
        s.uv += uvs if uvs else [(0, 0)]*sum(len(f) for f in fs)
    def box(s, a, b):
        x0, y0, z0 = a; x1, y1, z1 = b
        s.add([(x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0),(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)],
              [(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)])
    def beam(s, p, q, w, h=None, up=V((0, 1, 0))):
        p, q = V(p), V(q); h = h or w; d = (q-p)
        if d.length < 1e-4: return
        d.normalize(); a = d.cross(up); a = a.normalized() if a.length > 1e-3 else d.cross(V((1,0,0))).normalized(); b = a.cross(d)
        c = [(a*i*w/2+b*j*h/2) for i, j in ((-1,-1),(1,-1),(1,1),(-1,1))]
        s.add([p+k for k in c]+[q+k for k in c], [(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)])
    def tube(s, p, q, r, r2=None, n=16, caps=True):
        p, q = V(p), V(q); r2 = r if r2 is None else r2; d = (q-p).normalized()
        a = d.orthogonal().normalized(); b = d.cross(a); vs = []
        for c, rr in ((p, r), (q, r2)):
            vs += [c+(a*math.cos(t)+b*math.sin(t))*rr for t in (2*math.pi*i/n for i in range(n))]
        fs = [(i, (i+1)%n, n+(i+1)%n, n+i) for i in range(n)]
        if caps: fs += [tuple(range(n-1,-1,-1)), tuple(range(n, 2*n))]
        s.add(vs, fs)
    def quad(s, a, b, c, d, uvs=None): s.add([a, b, c, d], [(0,1,2,3)], uvs)
    def loft(s, rings, close=True):
        n = len(rings[0]); vs = [p for r in rings for p in r]
        fs = [(k*n+i, k*n+(i+1)%n, (k+1)*n+(i+1)%n, (k+1)*n+i) for k in range(len(rings)-1) for i in range(n)]
        if close: fs += [tuple(range(n-1,-1,-1)), tuple(range(len(vs)-n, len(vs)))]
        s.add(vs, fs)
    def ngon(s, pts): s.add(pts, [tuple(range(len(pts)))])
    def done(s, bevel=0, pivot=None):
        if not s.v: return
        if pivot: s.v = [(a-pivot[0], b-pivot[1], c-pivot[2]) for a, b, c in s.v]
        me = bpy.data.meshes.new(s.n); me.from_pydata(s.v, [], s.f); me.materials.append(M[s.m])
        u = me.uv_layers.new(name='UVMap'); u.data.foreach_set('uv', np.array(s.uv, 'f').ravel())
        o = bpy.data.objects.new(s.n, me); S.collection.objects.link(o)
        if s.sm:
            me.polygons.foreach_set('use_smooth', [True]*len(me.polygons)); me.set_sharp_from_angle(angle=math.radians(38))
        if bevel:
            b = o.modifiers.new('Bevel', 'BEVEL'); b.width = bevel; b.segments = 2; b.limit_method = 'ANGLE'
        if pivot: o.location = pivot
        return o


# ---------------------------------------------------------------- site frame from the map
OSM = json.load(open(os.path.join(HERE, 'site', 'airport_osm.json'), encoding='utf-8'))
_E = (7706., 1476.); _u = (-126/127.14, -17/127.14); _n = (-.1337, .9910)
def MP(p):
    """World metres (east, north of St Michael's) -> model frame (x west along the arcade, y south)."""
    dx, dy = p[0]-_E[0], p[1]-_E[1]; return (dx*_u[0]+dy*_u[1], Y_FRAME-(dx*_n[0]+dy*_n[1]))
def tagv(o, k): return o['tags'].get(k)
def near(r, lim=900): return any(abs(p[0]) < lim and abs(p[1]) < lim for p in r)
STANDS = {}                                                        # ref -> taxi-in line in the model frame, stop end last
for _o in OSM:
    if tagv(_o, 'aeroway') == 'parking_position' and _o['type'] == 'LineString' and len(_o['rings'][0]) <= 3 and tagv(_o, 'ref'):
        STANDS[tagv(_o, 'ref')] = [MP(p) for p in _o['rings'][0]]
EXT_BACK = Y_WALL+18.0                                              # south face of the 2023-24 extension = north facade of the 2009 hall

from clock import Ctx, ease, ramp
def group(name):
    e = bpy.data.objects.new(name, None); S.collection.objects.link(e); return e
def attach(e, *objs):
    for o in objs:
        if o: o.parent = e
def show(objs, on):
    """Hide or show a list of objects for render and viewport."""
    for o in objs:
        if o: o.hide_render = o.hide_viewport = not on
def stripe(b, p, q, w, z=.004):
    """A painted line of width w from p to q (x, y) on the ground, added to Batch b."""
    p, q = V((p[0], p[1], z)), V((q[0], q[1], z)); d = (q-p)
    if d.length < .05: return
    d.normalize(); s_ = V((-d.y, d.x, 0))*w/2; b.quad(p-s_, q-s_, q+s_, p+s_)

# ---------------------------------------------------------------- people and aircraft
def person(pp, hv, sk, x, y, z, a=0, crew=False, h=1.74, step=.16):
    """Add one figure to three Batches: clothes (person), vest (hiviz) and head (skin). a = facing angle."""
    c, s = math.cos(a), math.sin(a); W = lambda lx, ly, lz: (x+c*lx-s*ly, y+s*lx+c*ly, z+lz*h/1.74)
    ell = lambda b, p, rx, ry, rz: b.loft([[W(p[0]+rx*math.sin(f)*math.cos(t), p[1]+ry*math.sin(f)*math.sin(t), p[2]-rz*math.cos(f)) for t in np.linspace(0, 2*math.pi, 13)[:-1]] for f in np.linspace(.08, math.pi-.08, 9)])
    for q in (-1, 1):
        pp.tube(W(q*.09, q*step, .07), W(q*.095, q*step*.35, .48), .058, .072, 10); pp.tube(W(q*.095, q*step*.35, .48), W(q*.085, 0, .92), .072, .088, 10)
        pp.box(*[tuple(map(f, zip(W(q*.09-.05, q*step-.17, 0), W(q*.09+.05, q*step+.09, .09)))) for f in (min, max)])
        (hv if crew else pp).tube(W(q*.21, 0, 1.40), W(q*.25, q*-.07, 1.12), .05, .043, 10); pp.tube(W(q*.25, q*-.07, 1.12), W(q*.23, q*-.07-.13, .88), .042, .032, 10)
    ell(hv if crew else pp, (0, 0, 1.18), .195, .125, .34); ell(sk, (0, -.01, 1.62), .078, .095, .118)
    ell(pp, (0, .012, 1.665), .084, .1, .09)
def jet(px, py, ang, tag=''):
    """A generic twin-jet (37.5 m). Nose at (px, py), tail toward local -y, rotated by ang about z. Returns its objects."""
    R = Matrix.Translation((px, py, 0)) @ Matrix.Rotation(ang, 4, 'Z'); T = lambda p: tuple(R @ V(p))
    fu = Batch('Fuselage', 'white', True); be = Batch('Wings', 'belly', True); ta = Batch('Fin', 'tail', True); nk = Batch('Tyres', 'dark', True); mt = Batch('Engine metal', 'chrome', True); cw = Batch('Cabin glazing', 'lit_win'); ck = Batch('Cockpit', 'dark')
    zc, rad = 3.55, 1.98                                          # nose at y=0, tail toward -y (37.5 m)
    prof = [(0,.03,-.55),(.12,.32,-.52),(.4,.62,-.47),(.9,.95,-.38),(1.6,1.28,-.26),(2.5,1.57,-.14),(3.6,1.80,-.05),(5,1.95,0),(6.5,1.98,0),(24,1.98,0),(27,1.86,.10),(30,1.52,.40),(33,1.05,.80),(35.5,.62,1.12),(37.2,.28,1.32),(37.5,.1,1.36)]
    n = 40; fu.loft([[T((r*math.sin(t), -y, zc+dz+r*1.03*math.cos(t))) for t in np.linspace(0, 2*math.pi, n+1)[:-1]] for y, r, dz in prof])
    for q in (-1, 1):
        for k in range(38):
            y = 6.4+k*.533
            if 14.2 < y < 14.9: continue
            zz = zc+.42; hw = rad*math.sqrt(1-(.42/ (rad*1.03))**2)+.006
            cw.quad(*[T((q*(hw-abs(b)*.03), -(y+a), zz+b)) for a, b in ((-.115,-.165),(.115,-.165),(.115,.165),(-.115,.165))])
        # cockpit panes following the nose surface
        def surf(y, t):
            for (y0,r0,d0),(y1,r1,d1) in zip(prof, prof[1:]):
                if y0 <= y <= y1: f=(y-y0)/(y1-y0); r=r0+(r1-r0)*f+.012; return T((q*r*math.sin(t), -y, zc+d0+(d1-d0)*f+r*1.03*math.cos(t)))
        for (ya, yb, yc, yd, t0, t1) in ((1.55,1.62,2.45,2.38,.04,.52), (1.66,1.85,2.72,2.5,.56,.92), (1.95,2.3,3.1,2.8,.96,1.18)):
            g = 5
            for i in range(g):
                f0, f1 = i/g, (i+1)/g; ta0, ta1 = t0+(t1-t0)*f0, t0+(t1-t0)*f1
                lo0, lo1 = ya+(yb-ya)*f0, ya+(yb-ya)*f1; hi0, hi1 = yd+(yc-yd)*f0, yd+(yc-yd)*f1
                ck.quad(surf(lo0,ta0), surf(lo1,ta1), surf(hi1,ta1), surf(hi0,ta0))
        def foil(b, root, tip, cr, ct, th, vertical=False, m=9):
            rings = []
            for f in np.linspace(0, 1, m):
                c = cr+(ct-cr)*f; o = [root[i]+(tip[i]-root[i])*f for i in range(3)]; ring = []
                for a in np.linspace(0, 2*math.pi, 25)[:-1]:
                    u = (1+math.cos(a))/2; t = 5*th*c*(.2969*math.sqrt(u)-.126*u-.3516*u*u+.2843*u**3-.1036*u**4)*(1 if a < math.pi else -1)
                    ring.append(T((o[0]+t, o[1]-u*c, o[2])) if vertical else T((o[0], o[1]-u*c, o[2]+t)))
                rings.append(ring)
            b.loft(rings)
        foil(be, (q*1.5,-11.6,2.45), (q*6.4,-14.3,2.85), 6.6, 3.9, .125); foil(be, (q*6.4,-14.3,2.85), (q*16.9,-19.6,3.75), 3.9, 1.55, .11)
        foil(ta, (q*16.9,-19.65,3.75), (q*17.35,-21.0,5.9), 1.5, .5, .08); foil(be, (q*.6,-31.6,4.9), (q*6.2,-35.0,5.5), 3.4, 1.35, .10)
        ex, ey, ez = q*5.75, -10.7, 1.55                           # engine
        en = [(0,1.02),(.12,1.12),(.5,1.2),(1.4,1.22),(2.4,1.1),(3.1,.93)]
        fu.loft([[T((ex+r*math.sin(t), ey-y, ez+r*math.cos(t))) for t in np.linspace(0,2*math.pi,33)[:-1]] for y, r in en], False)
        mt.loft([[T((ex+r*math.sin(t), ey-y, ez+r*math.cos(t))) for t in np.linspace(0,2*math.pi,33)[:-1]] for y, r in ((.16,1.125),(.03,1.09),(-.03,1.03),(.03,.97),(.2,.93),(.7,.9))], False)
        nk.tube(T((ex,ey-.7,ez)), T((ex,ey-.75,ez)), .9, n=32); mt.tube(T((ex,ey-.35,ez)), T((ex,ey-.7,ez)), .03, .27, 20)
        for k in range(24): a = k*math.pi/12; mt.beam(T((ex+.2*math.sin(a),ey-.68,ez+.2*math.cos(a))), T((ex+.88*math.sin(a+.12),ey-.66,ez+.88*math.cos(a+.12))), .1, .015)
        mt.loft([[T((ex+r*math.sin(t), ey-y, ez+r*math.cos(t))) for t in np.linspace(0,2*math.pi,25)[:-1]] for y, r in ((2.9,.7),(3.6,.52),(4.2,.3),(4.7,.05))])
        be.loft([[T((ex+w*a, ey-y, z)) for a, y, z in ((-.12,.9,ez+1.15),(.12,.9,ez+1.15),(.12,4.4,ez+1.2),(-.12,4.4,ez+1.2))] for w, z in ((1,0),(1,0))] , True) if False else be.beam(T((ex,ey-1.0,ez+1.2)), T((ex,ey-4.6,ez+1.25)), .26, .5, V((0,0,1)))
        for s_ in (-.25, .25): nk.tube(T((q*3.8+s_-.17,-17.9,.58)), T((q*3.8+s_+.17,-17.9,.58)), .58, n=28);
        mt.tube(T((q*3.8,-17.9,.58)), T((q*3.7,-17.5,2.6)), .11, n=14)
        nk.tube(T((q*.24-.11,-5.1,.38)), T((q*.24+.11,-5.1,.38)), .38, n=24)
    foil(ta, (0,-28.6,5.2), (0,-34.4,11.75), 6.0, 2.1, .10, True); mt.tube(T((0,-5.1,.38)), T((0,-4.8,1.9)), .08, n=14)
    fu.tube(T((0,-28.4,5.0)), T((0,-31.5,5.25)), .25, .5, 14)
    return [b.done() for b in (fu, be, ta, nk, mt, cw, ck)]
