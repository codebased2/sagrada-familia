"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "cranes": [
    [
      "scale=1.,pendant=3.85):",
      "scale=1.,pendant=3.85,climb=None):"
    ],
    [
      "    pitch=2.26 if heavy",
      "    # Under-hook heights are absolute elevations. A moving short inner mast\n    # travels in the tower below the head. The new outer sections are wrapped\n    # around it while its lower end is still deep in the previous mast.\n    def zslew(f):return top if not climb else prop(f,climb)\n    def make_rise(o):\n        if climb:anim(o,'location',[(f,h-top+o.location.z) for f,h in climb],index=2)\n        return o\n    pitch=2.26 if heavy"
    ],
    [
      "        g=mast(max(1,a-install+int(i*install/n)),foot,drop=0)",
      "        if climb:\n            if z2+z<=climb[0][1]-1.31:at=max(1,a-install+int((z2/(climb[0][1]-z))*install))\n            else:at=next((f for f in range(a,b) if zslew(f)>=z2+z+.968),b)\n        else:at=max(1,a-install+int(i*install/n))\n        g=mast(at,foot,drop=0)"
    ],
    [
      "    g.make('Slew ring',cat,a,b)\n    swivel=empty('Giratòria',cat,(x,y,top))",
      "    if climb:\n        # Laced climbing core and bolting platform with a double guard rail.\n        for j in range(4):\n            u=V((.686*W*(1 if j in [1,2] else -1),.686*W*(1 if j in [2,3] else -1),0.))\n            v=V((-u.y,u.x,0.))\n            g.beam(u-V((0,0,7.446)),u-V((0,0,.971)),.118,.122,color)\n            for k in range(6):\n                q=V((0.,0.,1.186+k*1.052))\n                g.rod(u-q,v-q,.054,color,6)\n                g.rod(u-q,v-q-V((0,0,1.052)),.055,color,6)\n            g.rod(u*2.751-V((0,0,1.291)),u*2.751-V((0,0,.131)),.051,'Steel',7)\n            for q0 in [.162,.623]:\n                g.rod(u*2.751-V((0,0,q0)),v*2.751-V((0,0,q0)),.033,'Steel',5)\n        g.box((0,0,-1.261),(3.041,3.04,.128),'Steel')\n    make_rise(g.make('Slew ring',cat,a,b))\n    swivel=make_rise(empty('Giratòria',cat,(x,y,top)))"
    ],
    [
      "            hook=top-(5.697",
      "            hook=zslew(f)-(5.697"
    ],
    [
      "[(f,max(.27,top-h)) for f,q,d,h,k in controls]",
      "[(f,max(.27,zslew(f)-h)) for f,q,d,h,k in controls]"
    ],
    [
      "[(f,h-top) for f,q,d,h,k in controls]",
      "[(f,h-zslew(f)) for f,q,d,h,k in controls]"
    ]
  ],
  "ponent": [
    [
      "            g.prism([p(a),p(b),(s*b,-3.784,zlow(b)-.653),(s*a,-3.784,zlow(a)-.653)],(0,0,.498),PAS)",
      "            if j<2:\n                g.prism([p(a),p(b),(s*b,-11.397,zlow(b)-.174),(s*a,-11.397,zlow(a)-.174)],(0,0,.497),PAS)\n                g.prism([(s*a,-7.576,zlow(a)-.318),(s*b,-7.576,zlow(b)-.318),(s*b,-3.784,zlow(b)-.653),(s*a,-3.784,zlow(a)-.653)],(0,0,.497),PAS)\n                cap=c(797+j,base,rot)\n                cap.prism([(s*a,-11.397,zlow(a)-.174),(s*b,-11.397,zlow(b)-.174),(s*b,-7.576,zlow(b)-.318),(s*a,-7.576,zlow(a)-.318)],(0,0,.498),PAS)\n            else:g.prism([p(a),p(b),(s*b,-3.784,zlow(b)-.653),(s*a,-3.784,zlow(a)-.653)],(0,0,.498),PAS)"
    ],
    [
      "            g.beam(p(a),(s*a,-3.531,zlow(a)-.404),.264,.797,HNY)",
      "            if j>=2:g.beam(p(a),(s*a,-3.531,zlow(a)-.404),.264,.797,HNY)"
    ],
    [
      "            if j%2==1:",
      "            if j%2==1 and j>=2:"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preAB07")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
