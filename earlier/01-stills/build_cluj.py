"""Cluj "Avram Iancu" airport - north departures extension, procedural rebuild (Blender 4.5+ / 5.x).
Units: metres. x = along facade (camera looks toward +y, so +x is WEST), y = into building (south), z = up.
Usage: python3 build_cluj.py <day|dusk> <shot> <out.png> [--w 1920 --h 1080 --spp 96] [--save file.blend]
Dimensions: frontage from OpenStreetMap (~147 m); heights scaled from published photographs (estimates).
"""
import bpy, sys, os, math, random, argparse
import numpy as np
from mathutils import Vector as V, Matrix

ap = argparse.ArgumentParser()
ap.add_argument('mode'); ap.add_argument('shot'); ap.add_argument('out')
ap.add_argument('--w', type=int, default=1920); ap.add_argument('--h', type=int, default=1080)
ap.add_argument('--spp', type=int, default=96); ap.add_argument('--save'); ap.add_argument('--norender', action='store_true')
A = ap.parse_args([a for a in (sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else sys.argv[1:])])
HERE = os.path.dirname(os.path.abspath(__file__)); AS = os.path.join(HERE, 'assets')
random.seed(7); DUSK = A.mode == 'dusk'
bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene

# ---------------------------------------------------------------- dimensions
BAY, GAP = 7.2, 5.1            # column bay, passage bay
H_COL, H_NODE = 15.0, 6.3      # soffit height, height where neighbouring wings touch
RECESS = 2.6                   # how far the wing tips fold back toward the glass
Y_WALL, Y_EDGE = 8.8, -4.2     # curtain wall line, canopy front edge
Z_SILL, Z_HEAD = 7.5, 13.7     # upper glazing
Z_G = 4.5                      # ground-floor glazing head
cols = [0, BAY, 2*BAY]; x = 2*BAY+GAP
while x < 143: cols.append(x); x += BAY
X0, X1 = -0.9, cols[-1]+0.9
CX0, CX1 = X0-2.8, X1+2.8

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

YEL = (.86, .60, .014)
M = {}
M['steel'] = pbr('Yellow painted steel', YEL, .34, 0, .25, .10, .9, .05, 60)
M['soffit'] = pbr('Yellow soffit panel', (.84, .53, .014), .42, 0, .1, .07, .25)
M['clad'] = pbr('Champagne cladding', (.30, .255, .195), .42, .35, 0, .10, .35)
M['fascia'] = pbr('Canopy fascia', (.42, .385, .34), .36, .5, 0, .08, .3)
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
M['lamp'] = emit('Ceiling panel', (1, .93, .82), 34 if DUSK else 24)
M['spot'] = emit('Soffit downlight', (1, .86, .66), 260 if DUSK else 2)
M['mast'] = emit('Apron floodlight', (1, .95, .88), 90 if DUSK else 1)
M['lit_win'] = emit('Cabin windows', (1, .85, .62), 5 if DUSK else .04)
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
    l.new(k, b.inputs['Alpha']); return m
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
    def done(s, bevel=0):
        if not s.v: return
        me = bpy.data.meshes.new(s.n); me.from_pydata(s.v, [], s.f); me.materials.append(M[s.m])
        u = me.uv_layers.new(name='UVMap'); u.data.foreach_set('uv', np.array(s.uv, 'f').ravel())
        o = bpy.data.objects.new(s.n, me); S.collection.objects.link(o)
        if s.sm:
            me.polygons.foreach_set('use_smooth', [True]*len(me.polygons)); me.set_sharp_from_angle(angle=math.radians(38))
        if bevel:
            b = o.modifiers.new('Bevel', 'BEVEL'); b.width = bevel; b.segments = 2; b.limit_method = 'ANGLE'
        return o

# ---------------------------------------------------------------- 1. columns and folded arch wings
st = Batch('Arch steelwork', 'steel'); tb = Batch('Columns', 'steel', True); ms = Batch('Arch mesh', 'mesh')
def u_out(z):
    if z >= H_NODE: return .045 + .955*(1-(z-H_NODE)/(H_COL-.5-H_NODE))**1.55 if z < H_COL-.5 else .045
    return max(.045, 1-math.sqrt(max(0, 1-(z/H_NODE)**2)))
def wing(cx, side, half):
    P = lambda z, u: V((cx+side*u*half, u*RECESS, z))
    zs = list(np.linspace(.15, H_NODE, 26))+list(np.linspace(H_NODE, H_COL-.45, 30))[1:]
    edge = [P(z, u_out(z)) for z in zs]; L = math.hypot(half, RECESS)
    nrm = V((-side*RECESS, half, 0)).normalized()
    for a, b in zip(edge, edge[1:]): st.beam(a, b, .13, .17, nrm)
    for z0, z1 in zip(zs, zs[1:]):                               # expanded metal between column and curve
        w0, w1 = u_out(z0), u_out(z1); off = nrm*.09
        ms.quad(P(z0,.03)+off, P(z0,w0)+off, P(z1,w1)+off, P(z1,.03)+off, [(0,z0),(w0*L,z0),(w1*L,z1),(0,z1)])
    lv = [1.3, 2.7, 4.2, H_NODE-.02, 7.9, 9.4, 10.9, 12.3]
    for z in lv: st.beam(P(z, .02), P(z, u_out(z)), .11, .11, nrm)
    for i, (a, b) in enumerate(zip(lv, lv[1:])):                 # zig-zag lacing, as photographed
        if i % 2 == 0: st.beam(P(a, u_out(a)), P(b, .02), .09, .09, nrm)
        else: st.beam(P(a, .02), P(b, u_out(b)), .09, .09, nrm)
    zm = .55*H_NODE+.45*9.4
    st.beam(P(4.2, .5*u_out(H_NODE)*.62), P(9.4, u_out(9.4)*.75), .08, .08, nrm)
    n = P(H_NODE, 1); st.beam(n, (n.x, Y_WALL, H_NODE+.1), .16, .2)  # tie back to the building
    return n
for i, cx in enumerate(cols):
    tb.tube((cx,0,0), (cx,0,H_COL), .2, n=28); tb.tube((cx,0,0), (cx,0,.05), .42, n=28)
    for z in (1.3, 2.7, 4.2, 6.28, 7.9, 9.4, 10.9, 12.3, 13.7): tb.tube((cx,0,z-.05), (cx,0,z+.05), .265, n=28)
    tb.tube((cx,0,H_COL-.12), (cx,0,H_COL), .38, n=28)
    if i > 0 and i != 3: wing(cx, -1, BAY/2)
    if i < len(cols)-1 and i != 2: wing(cx, 1, BAY/2)
tb.done(); st.done(.012); ms.done()

# ---------------------------------------------------------------- 2. canopy (individual panels with open joints)
so = Batch('Soffit panels', 'soffit'); fa = Batch('Fascia', 'fascia'); jt = Batch('Joints', 'joint'); lm = Batch('Downlights', 'spot'); fx = Batch('Fixtures', 'chrome')
Y_BACK = 60
jt.box((CX0+.05, Y_EDGE+.05, H_COL+.03), (CX1-.05, Y_BACK, H_COL+.8))
def panels(xa, xb, ya, yb, nx, ny):
    for i in range(nx):
        for j in range(ny):
            a, b = xa+(xb-xa)*i/nx, xa+(xb-xa)*(i+1)/nx; c, d = ya+(yb-ya)*j/ny, ya+(yb-ya)*(j+1)/ny
            t = random.uniform(-.0025, .0025)
            so.add([(a+.011,c+.011,H_COL+t),(a+.011,d-.011,H_COL-t),(b-.011,d-.011,H_COL+t),(b-.011,c+.011,H_COL-t)], [(0,1,2,3)])
panels(CX0, CX1, Y_EDGE, Y_WALL, 80, 4)
panels(CX0, X0, Y_WALL, Y_BACK, 2, 16); panels(X1, CX1, Y_WALL, Y_BACK, 2, 16)
n = 40
for i in range(n):
    a, b = CX0+(CX1-CX0)*i/n, CX0+(CX1-CX0)*(i+1)/n
    fa.box((a+.008, Y_EDGE-.03, H_COL-.02), (b-.008, Y_EDGE+.02, H_COL+.62)); fa.box((a+.008, Y_EDGE-.07, H_COL+.63), (b-.008, Y_EDGE+.3, H_COL+.86))
for xx, d in ((CX0, -.03), (CX1, .03)):
    for j in range(17):
        c, e = Y_EDGE+(Y_BACK-Y_EDGE)*j/17, Y_EDGE+(Y_BACK-Y_EDGE)*(j+1)/17
        fa.box((min(xx,xx+d), c+.008, H_COL-.02), (max(xx,xx+d), e-.008, H_COL+.86))
for i, cx in enumerate(cols):
    lx = cx+BAY*.5 if i < len(cols)-1 else cx
    fx.tube((lx,-2.2,H_COL-.16), (lx,-2.2,H_COL), .085, n=20); lm.tube((lx,-2.2,H_COL-.165), (lx,-2.2,H_COL-.161), .07, n=20)
rf = Batch('Roof', 'roof'); rf.box((CX0, Y_EDGE, H_COL+.8), (CX1, Y_BACK, H_COL+.84))
for k in range(9): rf.box((12+k*15, 22, H_COL+.8), (16+k*15, 27, H_COL+2.4))

# ---------------------------------------------------------------- 3. curtain wall
gl = Batch('Glass', 'glass'); fr = Batch('Mullions', 'frame'); cl = Batch('Cladding', 'clad')
def pane(x0, x1, z0, z1, y):
    j = lambda: random.uniform(-.006, .006)
    gl.quad((x0,y+j(),z0), (x1,y+j(),z0), (x1,y+j(),z1), (x0,y+j(),z1))
def clad_row(z0, z1, w, y=Y_WALL-.05):
    n = round((X1-X0)/w)
    for i in range(n):
        a, b = X0+(X1-X0)*i/n, X0+(X1-X0)*(i+1)/n; cl.box((a+.008, y, z0+.008), (b-.008, y+.05, z1-.008))
jt.box((X0+.02, Y_WALL+.0, Z_G), (X1-.02, Y_WALL+.12, Z_SILL)); jt.box((X0+.02, Y_WALL, Z_HEAD), (X1-.02, Y_WALL+.12, H_COL))
clad_row(Z_HEAD, H_COL, 1.44); clad_row(Z_G, Z_SILL, 1.44)
nm = round((X1-X0)/1.44); xs = [X0+(X1-X0)*i/nm for i in range(nm+1)]
for a, b in zip(xs, xs[1:]):
    pane(a, b, Z_SILL, 10.9, Y_WALL+.06); pane(a, b, 10.9, Z_HEAD, Y_WALL+.06)
for a in xs: fr.box((a-.03, Y_WALL-.03, Z_SILL), (a+.03, Y_WALL+.17, Z_HEAD))
for z in (Z_SILL, 10.9, Z_HEAD): fr.box((X0, Y_WALL-.02, z-.03), (X1, Y_WALL+.17, z+.03))
PASS = (2*BAY+.6, 3*BAY-.6+0)   # open passage between column groups
doors = [cols[i]+BAY/2 for i in range(len(cols)-1) if i != 2 and i % 2 == 0]
for a, b in zip(xs, xs[1:]):
    if a > PASS[0]-1.2 and b < PASS[1]+1.2: continue
    dd = any(abs((a+b)/2-d) < 1.45 for d in doors)
    pane(a, b, 3.1, Z_G, Y_WALL+.06); pane(a, b, .12, 3.1, Y_WALL+.06)
    fr.box((a-.035, Y_WALL-.03, 0), (a+.035, Y_WALL+.17, Z_G))
    fr.box((a, Y_WALL-.02, 3.05), (b, Y_WALL+.17, 3.13 if not dd else 3.35)); fr.box((a, Y_WALL-.02, 0), (b, Y_WALL+.17, .12))
fr.box((X0, Y_WALL-.02, Z_G-.05), (X1, Y_WALL+.17, Z_G))
# passage reveal
iy = Batch('Interior yellow', 'int_y'); iw = Batch('Interior white', 'int_w'); fl = Batch('Interior floors', 'floor'); ce = Batch('Interior ceilings', 'ceil'); la = Batch('Ceiling lights', 'lamp')
iy.box((PASS[0]-.9, Y_WALL, 0), (PASS[0]-.75, Y_WALL+14, Z_G)); iy.box((PASS[1]+.75, Y_WALL, 0), (PASS[1]+.9, Y_WALL+14, Z_G)); jt.box((PASS[0]-.8, Y_WALL+14, 0), (PASS[1]+.8, Y_WALL+14.1, Z_G))
# side walls: cladding + strip glazing
for xx, d in ((X0, -1), (X1, 1)):
    for j in range(28):
        c = Y_WALL+j*1.8
        for z0, z1 in ((0, 4.5), (4.5, 7.5), (13.7, 15)): cl.box((min(xx,xx+.05*d), c+.008, z0+.008), (max(xx,xx+.05*d), c+1.792, z1-.008))
        gl.quad((xx, c, 7.5), (xx, c+1.8, 7.5), (xx, c+1.8, 13.7), (xx, c, 13.7)); fr.box((xx-.05, c-.03, 7.5), (xx+.05, c+.03, 13.7))
    jt.box((xx-.02 if d > 0 else xx+.0, Y_WALL, 0), (xx if d > 0 else xx+.02, Y_BACK, Z_SILL))

# ---------------------------------------------------------------- 4. interior seen through the glass
D = Y_WALL+18
fl.box((X0, Y_WALL+.2, 7.0), (X1, D, 7.2)); fl.box((X0, Y_WALL+.2, -.05), (X1, D, .02))
ce.box((X0, Y_WALL+.2, 13.55), (X1, D, 13.7)); ce.box((X0, Y_WALL+.2, 4.35), (X1, D, 4.5))
for i in range(int((X1-X0)/.6)): ce.box((X0+i*.6, Y_WALL+.25, 13.38), (X0+i*.6+.05, D, 13.55))   # open grid baffles
iw.box((X0, D, 0), (X1, D+.2, 13.7))
for i in range(len(cols)-1):
    cx = cols[i]+3.6
    if i % 3 != 1: iy.box((cx-3.3, D-.25, 7.2), (cx+3.3, D-.02, 13.4))
    for y in (Y_WALL+3.2, Y_WALL+11):
        iy.tube((cols[i], y, 0), (cols[i], y, 13.6), .26, n=18)
    for y in (Y_WALL+2, Y_WALL+6.5, Y_WALL+11, Y_WALL+15.5):
        for dx in (-1.8, 1.8):
            la.box((cx+dx-.62, y-.15, 13.33), (cx+dx+.62, y+.15, 13.36));
            if i != 2: la.box((cx+dx-.62, y-.15, 4.30), (cx+dx+.62, y+.15, 4.33))
seat = Batch('Seating', 'seat');
for i in range(len(cols)-1):
    if i in (2,): continue
    for y in (Y_WALL+4.6, Y_WALL+7.4):
        for k in range(8):
            sx = cols[i]+1+k*.62
            seat.box((sx,y,7.62), (sx+.54,y+.5,7.68)); seat.box((sx,y+.48,7.68), (sx+.54,y+.54,8.15))
        fx.box((cols[i]+1, y+.2, 7.5), (cols[i]+6, y+.27, 7.6));
        for q in (1.2, 5.6): fx.box((cols[i]+q, y+.1, 7.2), (cols[i]+q+.06, y+.45, 7.55))
# stairs behind the gate doors
for d in doors[::2]:
    for k in range(20): iy.box((d-.9, Y_WALL+4+k*.29, k*.35), (d+.9, Y_WALL+4.29+k*.29, k*.35+.06))
    for s_ in (-.95, .95): iy.beam((d+s_, Y_WALL+4, .1), (d+s_, Y_WALL+9.9, 7.1), .08, .3); fx.beam((d+s_, Y_WALL+4, 1.1), (d+s_, Y_WALL+9.9, 8.1), .05)
# glass balustrade rail on upper floor
fx.box((X0, Y_WALL+.5, 8.25), (X1, Y_WALL+.55, 8.3))

# people
pp = Batch('People', 'person', True); hv = Batch('Crew vests', 'hiviz', True); sk = Batch('Heads', 'skin', True)
def person(x, y, z, a=0, crew=False, h=1.74, step=.16):
    c, s = math.cos(a), math.sin(a); W = lambda lx, ly, lz: (x+c*lx-s*ly, y+s*lx+c*ly, z+lz*h/1.74)
    ell = lambda b, p, rx, ry, rz: b.loft([[W(p[0]+rx*math.sin(f)*math.cos(t), p[1]+ry*math.sin(f)*math.sin(t), p[2]-rz*math.cos(f)) for t in np.linspace(0, 2*math.pi, 13)[:-1]] for f in np.linspace(.08, math.pi-.08, 9)])
    for q in (-1, 1):
        pp.tube(W(q*.09, q*step, .07), W(q*.095, q*step*.35, .48), .058, .072, 10); pp.tube(W(q*.095, q*step*.35, .48), W(q*.085, 0, .92), .072, .088, 10)
        pp.box(*[tuple(map(f, zip(W(q*.09-.05, q*step-.17, 0), W(q*.09+.05, q*step+.09, .09)))) for f in (min, max)])
        (hv if crew else pp).tube(W(q*.21, 0, 1.40), W(q*.25, q*-.07, 1.12), .05, .043, 10); pp.tube(W(q*.25, q*-.07, 1.12), W(q*.23, q*-.07-.13, .88), .042, .032, 10)
    ell(hv if crew else pp, (0, 0, 1.18), .195, .125, .34); ell(sk, (0, -.01, 1.62), .078, .095, .118)
    ell(pp, (0, .012, 1.665), .084, .1, .09)
for i in range(46):
    c = random.choice([k for k in range(len(cols)-1) if k != 2]); person(cols[c]+random.uniform(.6, 6.6), Y_WALL+random.choice([1.3, 2.2, 3.3, 9, 10.5]), 7.2, random.uniform(0, 6.28), h=random.uniform(1.58, 1.88))
for i in range(16):
    c = random.choice([k for k in range(len(cols)-1) if k != 2]); person(cols[c]+random.uniform(1, 6), Y_WALL+random.uniform(1.2, 3), 0.02, random.uniform(0, 6.28), h=random.uniform(1.6, 1.86))
for px, py, a in ((21.5, -9.5, 1.2), (23.0, -9.1, -1.9), (47, -12, .4), (66, -8, 2.2)): person(px, py, 0, a, True, 1.8, .2)

# ---------------------------------------------------------------- 5. apron, markings, field
def plane(name, m, x0, x1, y0, y1, z): b = Batch(name, m); b.quad((x0,y0,z), (x1,y0,z), (x1,y1,z), (x0,y1,z)); b.done()
plane('Airfield', 'grass', -2600, 2600, -2600, 2600, -.06)
plane('Apron 1', 'apron', -60, 330, -185, 160, 0)
plane('Runway', 'roof', -1000, 1090, -420, -375, -.03)
ly, lw, lr = Batch('Yellow lines', 'line_y'), Batch('White lines', 'line_w'), Batch('Red lines', 'line_r')
def stripe(b, p, q, w, z=.004):
    p, q = V((*p, z)), V((*q, z)); d = (q-p).normalized(); s_ = V((-d.y, d.x, 0))*w/2; b.quad(p-s_, q-s_, q+s_, p+s_)
stripe(lr, (-20, -7.6), (175, -7.6), .16); stripe(lw, (-60, -9.4), (330, -9.4), .14); stripe(lw, (-60, -17.4), (330, -17.4), .14)
for k in range(65): stripe(lw, (-60+k*6, -13.4), (-57+k*6, -13.4), .12)
for sx in (22, 62, 102, 142):
    stripe(ly, (sx, -26), (sx, -110), .18); stripe(ly, (sx-2, -30), (sx+2, -30), .2); stripe(lr, (sx-19, -20), (sx+19, -20), .14)
    for q in (-1, 1): stripe(lr, (sx+q*19, -20), (sx+q*19, -66), .14)
stripe(ly, (-60, -112), (330, -112), .2)
for k in range(10):                                              # zebra crossing to the gates
    for d in doors[2:8:2]: stripe(lw, (d-1.6, -9.9-k*.8), (d+1.6, -9.9-k*.8), .42)

# cones, bollards
cn = Batch('Cones', 'cone', True); wh = Batch('Cone bands', 'line_w', True); dk = Batch('Rubber', 'dark')
for x_, y_ in [(16.8, -7), (18.9, -7.1), (31, -19.5), (33, -20.4), (34.6, -21.9), (13.5, -21), (11.3, -20.6), (55, -8.3)]:
    dk.box((x_-.19, y_-.19, 0), (x_+.19, y_+.19, .035)); cn.tube((x_, y_, .035), (x_, y_, .72), .14, .025, 18); wh.tube((x_, y_, .36), (x_, y_, .5), .0875, .064, 18)

# baggage carts and tug
def cart(x_, y_, a=0):
    c, s = math.cos(a), math.sin(a);
    def bx(b, p, q):
        cs = [(i, j, k) for k in (p[2], q[2]) for i, j in ((p[0],p[1]),(q[0],p[1]),(q[0],q[1]),(p[0],q[1]))]
        b.add([(x_+c*i-s*j, y_+s*i+c*j, k) for i, j, k in cs], [(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)])
    bx(gr, (-1.4,-.75,.42), (1.4,.75,.52)); bx(gr, (-1.42,-.77,1.95), (1.42,.77,2.0))
    for i in (-1.38, 1.34):
        for j in (-.74, .7): bx(fx, (i,j,.5), (i+.04,j+.04,1.96))
    bx(gr, (-1.4,.7,.5), (1.4,.74,1.95))
    for i in (-1, 1):
        for j in (-.62, .52): W = lambda u, v, w: (x_+c*u-s*v, y_+s*u+c*v, w); dk.tube(W(i, j, .21), W(i, j+.12, .21), .21, n=18)
    for k in range(7): u = random.uniform(-1.2, .7); v = random.uniform(-.6, .1); z = .52+(k%2)*.36; bx(random.choice([seat, tl, cn2]), (u,v,z), (u+.62,v+.42,z+.35))
gr = Batch('Carts', 'grey'); tl = Batch('Luggage A', 'tail'); cn2 = Batch('Luggage B', 'line_r')
for k in range(3): cart(40+k*3.6, -11.4, .03*k)
def tug(x_, y_):
    wv = Batch('Tug', 'line_w'); wv.box((x_-1.5,y_-.8,.38), (x_+1.4,y_+.8,.95)); wv.box((x_-1.5,y_-.75,.95), (x_-.5,y_+.75,1.15)); wv.done(.05)
    seat.box((x_+.1,y_-.6,.95), (x_+.6,y_+.6,1.15)); seat.box((x_+.6,y_-.6,.95), (x_+.7,y_+.6,1.6))
    for i in (-.95, .9):
        for j in (-.86, .64): dk.tube((x_+i,y_+j,.33), (x_+i,y_+j+.22,.33), .33, n=20)
    for i, j in ((-.45,-.72),(-.45,.68),(1.3,-.72),(1.3,.68)): fx.box((x_+i,y_+j,.95), (x_+i+.05,y_+j+.05,2.0))
    gr.box((x_-.6,y_-.8,2.0), (x_+1.45,y_+.8,2.06))
tug(36.2, -11.4)

# floodlight masts
mast = Batch('Masts', 'chrome', True); hd = Batch('Mast lamps', 'mast'); rd = Batch('Obstruction lights', 'red')
for x_, y_ in ((-26, 20), (178, 14), (-26, -120), (90, -190), (240, -40)):
    mast.tube((x_,y_,0), (x_,y_,24), .26, .12, 14); mast.box((x_-1.6,y_-.12,23.6), (x_+1.6,y_+.12,23.8))
    s_ = -1 if y_ > -60 else 1
    for k in (-1.3, -.45, .45, 1.3): mast.box((x_+k-.28,y_-.2,23.8), (x_+k+.28,y_+.2,24.25)); hd.quad(*[(x_+k+i*.25, y_+s_*.23, 24.0+j*.17) for i, j in ((-1,-1),(1,-1),(1,1),(-1,1))])
    rd.tube((x_,y_,24.3), (x_,y_,24.5), .07, n=10)

# ---------------------------------------------------------------- 6. neighbouring buildings (OSM plan positions)
def shed(x0, x1, y0, y1, h, m='grey', rib=.3):
    b = Batch('Building', m); b.box((x0,y0,0), (x1,y1,h))
    if rib:
        for i in range(int((x1-x0)/rib)): b.box((x0+i*rib, y0-.05, .3), (x0+i*rib+rib*.45, y0, h-.3))
        for i in range(int((y1-y0)/rib)): b.box((x1, y0+i*rib, .3), (x1+.05, y0+i*rib+rib*.45, h-.3));
    b.done(); e = Batch('Trim', 'fascia'); e.box((x0-.15,y0-.15,h-.05), (x1+.15,y1+.15,h+.25)); e.done()
shed(-32, -14.5, 24, 88, 7.2)                                      # power and heating plant (east)
for k in range(4): fx.tube((-24+k*1.1, 40, 7), (-24+k*1.1, 40, 13.5-(k%2)), .28, n=18)
jt.box((-20, 23.9, 0), (-18.6, 23.95, 2.3)); jt.box((-27, 23.9, 0), (-23.5, 23.95, 4.2))
shed(166, 238, 46, 108, 11.5, 'clad', 0)                           # arrivals terminal (west)
for k in range(40): gl.quad((168+k*1.7,45.9,1), (169.6+k*1.7,45.9,1), (169.6+k*1.7,45.9,9.6), (168+k*1.7,45.9,9.6))
shed(20, 130, 60, 118, 17.5, 'clad', 0)                            # original departures hall
for x_, y_, w, d, h in ((260, 60, 30, 40, 9), (310, 80, 40, 30, 12), (-75, 60, 26, 30, 8), (-120, 90, 40, 30, 10), (-180, 70, 30, 60, 7)): shed(x_, x_+w, y_, y_+d, h, 'grey', 0)

# ---------------------------------------------------------------- 7. twin-jet, generic livery, no operator markings
def jet(px, py, ang):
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
    for b in (fu, be, ta, nk, mt, cw, ck): b.done()
jet(62, -27, 0); jet(102, -27, 0)

for b in (so, fa, jt, lm, fx, rf, gl, fr, cl, iy, iw, fl, ce, la, seat, pp, hv, sk, ly, lw, lr, cn, wh, dk, gr, tl, cn2, mast, hd, rd): b.done()

# ---------------------------------------------------------------- 8. Somes valley hills
rng = np.random.default_rng(3); hb = Batch('Hills', 'hill', True); nA, nR = 420, 16
ph = rng.uniform(0, 6.28, 14); fr_ = np.arange(1, 15)*1.0
def ridge(a): return 95+sum(38/(k**.75)*math.sin(fr_[k-1]*a*1.7//1*0+fr_[k-1]*a+ph[k-1]) for k in range(1, 15))
rings = []
for j in range(nR):
    f = j/(nR-1); rr = 2100+f*2300; ring = []
    for i in range(nA):
        a = 2*math.pi*i/nA; h = max(18, ridge(a))*(math.sin(f*math.pi*.5)**1.4)+(rng.uniform(-5, 5) if 0 < j else 0)
        ring.append((70+rr*math.cos(a), rr*math.sin(a), h-1))
    rings.append(ring)
hb.loft(rings, False); hb.done()

# ---------------------------------------------------------------- 9. light
w = bpy.data.worlds.new('Sky'); S.world = w
try: w.use_nodes = True
except Exception: pass
n, l = w.node_tree.nodes, w.node_tree.links; bg = n.get('Background') or n.new('ShaderNodeBackground')
tc = n.new('ShaderNodeTexCoord'); mp = n.new('ShaderNodeMapping'); env = n.new('ShaderNodeTexEnvironment')
env.image = bpy.data.images.load(os.path.join(AS, ('qwantani_dusk_2' if DUSK else 'kloofendal_48d_partly_cloudy')+'_puresky.hdr'))
l.new(tc.outputs['Generated'], mp.inputs[0]); l.new(mp.outputs[0], env.inputs[0])
cl_ = n.new('ShaderNodeVectorMath'); cl_.operation = 'MINIMUM'; cl_.inputs[1].default_value = (6, 6, 6); l.new(env.outputs[0], cl_.inputs[0])
tn = n.new('ShaderNodeVectorMath'); tn.operation = 'MULTIPLY'; l.new(cl_.outputs[0], tn.inputs[0])
tn.inputs[1].default_value = (.32, .60, 1.45) if DUSK else (1.10, 1.0, .92)
l.new(tn.outputs[0], bg.inputs[0]); mp.inputs['Rotation'].default_value[2] = math.radians(125 if DUSK else 200)
bg.inputs[1].default_value = .20 if DUSK else .62
if not DUSK:
    sd = bpy.data.lights.new('Evening sun', 'SUN'); sd.energy = 5.2; sd.color = (1, .77, .50); sd.angle = math.radians(.6)
    so_ = bpy.data.objects.new('Evening sun', sd); S.collection.objects.link(so_)
    el, az = math.radians(11), math.radians(38)                   # low, from the north-west
    src = V((math.sin(az)*math.cos(el), -math.cos(az)*math.cos(el), math.sin(el))); so_.rotation_euler = src.to_track_quat('Z', 'Y').to_euler()
else:
    for i, cx in enumerate(cols):                                 # canopy downlights, and light spilling back onto the arches
        d = bpy.data.lights.new('Up', 'AREA'); d.energy = 330; d.size = 3.2; d.color = (1, .86, .64); o = bpy.data.objects.new('Up', d); S.collection.objects.link(o)
        o.location = (cx+3.6, -7.2, .35); o.rotation_euler = (math.radians(158), 0, 0); o.visible_camera = False; o.visible_glossy = False

# ---------------------------------------------------------------- 10. cameras
SH = {  # location, target, lens, exposure offset
 'front': ((13.5, -36, 1.75), (13.5, 0, 1.75), 28, 0, 5.6),
 'oblique': ((-7.5, -17.0, 1.65), (30, 6.0, 8.6), 25, 0, 0),
 'up': ((10.2, -3.0, .7), (8.6, 1.9, 9.5), 17, 0, 0),
 'wide': ((-34, -68, 7.5), (56, -4, 6.6), 30, 0, 0),
}
for k, (lo, ta_, le, ex, shy) in SH.items():
    c = bpy.data.cameras.new(k); c.lens = le; c.clip_end = 12000; o = bpy.data.objects.new('CAM_'+k, c); S.collection.objects.link(o)
    o.location = lo; o.rotation_euler = (V(ta_)-V(lo)).to_track_quat('-Z', 'Y').to_euler()
    if shy: c.shift_y = .165
    if k == A.shot: S.camera = o
S.render.engine = 'CYCLES'; cy = S.cycles; cy.samples = A.spp; cy.use_adaptive_sampling = True; cy.adaptive_threshold = .02
cy.use_denoising = True; cy.denoiser = 'OPENIMAGEDENOISE'; cy.max_bounces = 10; cy.diffuse_bounces = 4; cy.glossy_bounces = 5; cy.transparent_max_bounces = 48
cy.sample_clamp_indirect = 6; cy.caustics_reflective = False; cy.caustics_refractive = False; cy.use_light_tree = True
S.render.resolution_x, S.render.resolution_y = A.w, A.h; S.render.film_transparent = False
S.view_settings.view_transform = 'AgX'; S.view_settings.look = 'AgX - Medium High Contrast'; S.view_settings.exposure = .75 if DUSK else .1
S.render.image_settings.file_format = 'PNG'; S.render.filepath = os.path.abspath(A.out); S.render.threads_mode = 'AUTO'
if A.save:
    bpy.ops.file.pack_all(); bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(A.save), compress=True)
print('tris', sum(len(p.vertices)-2 for o in S.objects if o.type == 'MESH' for p in o.data.polygons), 'objects', len(S.objects), flush=True)
if not A.norender: bpy.ops.render.render(write_still=True)
