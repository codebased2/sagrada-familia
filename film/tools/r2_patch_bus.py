p='/home/claude/film/modules/mod_airfield.py'; s=open(p,encoding='utf-8').read()
a=s.index("def _bus():"); b=s.index("def _service():")
new = r'''def _bus():
    """A generic low-floor apron bus, 13 m long, 2.7 m wide, 3 m high, nose toward local +y. Unbranded: nothing lettered.
    Dark glass band with slim pillars over a dimly lit interior with standing figures; three double doors a side down to the floor
    line; two axles with round wheels in dark arches; windscreen, back window, modest head and tail lamps, roof air unit, a steady
    amber beacon. About 2,000 triangles. The form is the usual one for the class (parking F21), not a particular vehicle."""
    if 'bus_glass' not in MAT:
        MAT['bus_roof'] = pbr('Bus roof', (.80, .81, .82), .4, coat=.3); MAT['bus_skirt'] = pbr('Bus skirt', (.035, .036, .04), .6)
        MAT['bus_hub'] = pbr('Bus wheel hub', (.42, .43, .45), .4, metal=.6); MAT['bus_rail'] = pbr('Bus handrail', (.75, .55, .1), .4)
        for k, col, st in (('bus_int', (1., .8, .56), .42), ('bus_floor', (.8, .68, .52), .16), ('bus_ceil', (1., .9, .75), 1.1),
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
'''
s=s[:a]+new+s[b:]
open(p,'w',encoding='utf-8').write(s)
