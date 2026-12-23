"""A quick flat-shaded sketch of mod_terminals at given years and views, drawn with OpenCV and a depth buffer (no Blender
render, a few seconds on one core). For checking forms and positions before spending a real still.
  python3 tests/tm_preview.py out.jpg "YEAR|x,y,z,tx,ty,tz,lens|label" ...          (tiles of 640 x 360, two per row)"""
import sys, os, math
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path[:0] = [HERE, os.path.join(HERE, 'modules')]
import numpy as np, cv2
import lib; from lib import *
import mod_terminals as m
ctx = lib.Ctx(); m.build(ctx); W, H = 640, 360
def frame_of(y):
    if y >= 2026.9: return 0
    for f in range(336, ctx.N):
        if ctx.year(f) >= y: return f
def colour(mt):
    n = mt.node_tree.nodes; e = next((k for k in n if k.type == 'EMISSION'), None)
    if e and e.outputs[0].links: c = np.array(e.inputs[0].default_value[:3]); return np.clip(c*1.2, 0, 1), True
    b = n.get('Principled BSDF')
    if mt.name.startswith('Curtain wall glass'): return np.array((.10, .16, .22)), True
    if mt.name == 'Smoke': return np.array((.2, .2, .2)), True
    return (np.array(b.inputs['Base Color'].default_value[:3]) if b else np.array((.5, .5, .5))), False
def draw(year, view, label):
    f = frame_of(year); ctx.frame = f; m.apply(ctx, f); S.view_layers[0].update()
    v = [float(q) for q in view.split(',')]; C, T, lens = np.array(v[:3]), np.array(v[3:6]), v[6]; fw = T-C; fw /= np.linalg.norm(fw); rt = np.cross(fw, (0, 0, 1)); rt /= np.linalg.norm(rt); up = np.cross(rt, fw); fpx = lens/36.*W
    img = np.zeros((H, W, 3), np.float32); img[:] = (.20, .12, .07)
    for r in range(H): img[r] = np.array((.42, .28, .16))*(1-r/H)+np.array((.55, .45, .38))*(r/H) if r < H/2+fpx*fw[2]/max(.05, math.hypot(fw[0], fw[1])) else np.array((.07, .10, .06))
    L = np.array((-.4, -.5, .76)); L /= np.linalg.norm(L); polys = []
    for o in S.objects:
        if o.type != 'MESH' or o.hide_render: continue
        col, em = colour(o.data.materials[0]); mw = np.array(o.matrix_world); co = np.array([q.co for q in o.data.vertices]); wc = co @ mw[:3, :3].T+mw[:3, 3]
        d = wc-C; cam = np.stack([d @ rt, d @ up, d @ fw], 1)
        for p in o.data.polygons:
            idx = list(p.vertices); c3 = cam[idx]
            if c3[:, 2].min() < .6: continue
            px = np.stack([W/2+fpx*c3[:, 0]/c3[:, 2], H/2-fpx*c3[:, 1]/c3[:, 2]], 1)
            if px[:, 0].max() < 0 or px[:, 0].min() > W or px[:, 1].max() < 0 or px[:, 1].min() > H: continue
            if abs(cv2.contourArea(px.astype(np.float32))) < .3: continue                        # edge-on or tiny: its depth plane is ill-defined
            w3 = wc[idx]; nn = np.cross(w3[1]-w3[0], w3[2]-w3[0]); ln = np.linalg.norm(nn); sh = 1. if em or ln < 1e-9 else .32+.68*abs(nn @ L)/ln
            polys.append((c3[:, 2].mean(), px, col*sh, c3))
    zb = np.zeros((H, W), np.float32)                                   # inverse depth buffer: each polygon is a plane, so 1/z is affine on screen
    for _, px, c, c3 in polys:
        x0, y0 = np.floor(px.min(0)).astype(int); x1, y1 = np.ceil(px.max(0)).astype(int); x0, y0, x1, y1 = max(0, x0), max(0, y0), min(W-1, x1), min(H-1, y1)
        if x1 < x0 or y1 < y0: continue
        A_ = np.c_[px, np.ones(len(px))]; coef, *_ = np.linalg.lstsq(A_, 1./c3[:, 2], rcond=None)
        mk = np.zeros((y1-y0+1, x1-x0+1), np.uint8); cv2.fillPoly(mk, [np.round((px-(x0, y0))*8).astype(np.int32)], 1, shift=3)
        yy, xx = np.mgrid[y0:y1+1, x0:x1+1]; iz = coef[0]*xx+coef[1]*yy+coef[2]; sub = zb[y0:y1+1, x0:x1+1]; win = (mk > 0) & (iz > sub+1e-7)
        sub[win] = iz[win]; img[y0:y1+1, x0:x1+1][win] = c[::-1]
    out = (np.clip(img, 0, 1)**(1/2.2)*255).astype(np.uint8); cv2.putText(out, '%s  %.1f f%d  %d polys' % (label, ctx.year(f), f, len(polys)), (6, 16), cv2.FONT_HERSHEY_SIMPLEX, .45, (255, 255, 255), 1, cv2.LINE_AA); return out
tiles = [draw(float(a.split('|')[0]), a.split('|')[1], a.split('|')[2]) for a in sys.argv[2:]]
while len(tiles) % 2: tiles.append(np.zeros_like(tiles[0]))
cv2.imwrite(sys.argv[1], np.vstack([np.hstack(tiles[i:i+2]) for i in range(0, len(tiles), 2)]), [cv2.IMWRITE_JPEG_QUALITY, 88])
