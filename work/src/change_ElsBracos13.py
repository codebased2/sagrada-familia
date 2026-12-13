"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "creu": [
    [
      "    tiles,lining,mortar,nickel,gasket,glass,haze=enamel()\n    rng=Random(16023",
      "    if not up and not foot:\n        # The four side end squares stand on a corner. The 45° rotation is a\n        # symmetry of the inner octagon. The original bearing remains unchanged.\n        X,Y=(X+Y)/sqrt(2.),(Y-X)/sqrt(2.)\n    tiles,lining,mortar,nickel,gasket,glass,haze=enamel()\n    rng=Random(16023"
    ],
    [
      "'c6c2b9',.638",
      "'aaa7a3',.638"
    ],
    [
      ".641\n        bs.inputs['Coat Weight']",
      ".568\n        bs.inputs['Coat Weight']"
    ],
    [
      ".713*t**.972",
      ".719*t**.991"
    ],
    [
      "                for t in (v0,v1):",
      "                for t in (v0,v1):"
    ],
    [
      "                        curve=A*z+(B+C*s*u)*(recess*(.373+.627*w*w))",
      "                        if up:\n                            curve=A*z+(B+C*s*u)*(recess*(.373+.627*w*w))\n                        else:\n                            # Lozenges in the four enamel facets enclose a\n                            # concave luminaire with points on the cardinal axes.\n                            armature=.423+.224*u**3.447\n                            curve=A*(HALF+H-.096+.041*u)+(B+C*s*u)*armature"
    ],
    [
      "center=A*(HALF+H-(.013 if up else .188))",
      "center=A*(HALF+H-(.013 if up else .074))"
    ],
    [
      "                    if j==7:\n                        g.rod(q,r",
      "                    if j==7:\n                        g.rod(q,r"
    ],
    [
      "            if i==1 and k!='apex':\n                p=A*(HALF+H-.66)+B*2.046\n                g.rod(p,p+.24*ZZ,.096,nickel,11,.087)\n                g.rod(p+.24*ZZ,p+.322*ZZ,.071,'652a27',9)",
      "    if not foot:\n        # LED luminaires behind a perforated disc at the extremities. Red\n        # aviation lights and graphite leads are individually attached.\n        if not up:\n            c=A*(HALF+H-.041)\n            lens=mat('Projector • llentilla','a3bdcf',.081,.334)\n            if not lens.get('connected'):\n                timed(lens.node_tree.nodes['Principled BSDF'],4.551,'fff7dc')\n                lens['connected']=1\n            plate=c-.036*A\n            g.rod(plate-.077*A,plate,.451,gasket,42)\n            for j,rad in [(1,.0),(6,.104),(12,.207),(18,.314),(22,.401)]:\n                for b in circle(j,.228):\n                    p=plate+(X*cos(b)+Y*sin(b))*rad\n                    g.rod(p,p+A*.017,.041,lining,9)\n                    g.rod(p+A*.016,p+A*.025,.036,lens,10)\n            q=A*(HALF+H-.319)+ZZ*3.039\n        else:q=XX*1.809+YY*1.776+ZZ*(HALF+H-.032)\n        g.rod(q,q+ZZ*.101,.11,nickel,14)\n        g.rod(q+ZZ*.084,q+ZZ*.229,.162,gasket,18)\n        g.rod(q+ZZ*.118,q+ZZ*.19,.166,glass[3],18)\n        g.rod(q+ZZ*.218,q+ZZ*.258,.177,nickel,18)\n        g.rod(q+XX*.206+YY*.083,q+XX*.206+YY*.083+ZZ*.704,.009,nickel,8)\n        if up:\n            for l in (-1.,1.):\n                for r in (-1.,1.):\n                    p=V((2.087*l,2.084*r,7.238))\n                    g.box(p,(.226,.218,.117),nickel)\n                    g.rod(p-.047*ZZ,p+ZZ*.107,.049,gasket,10)\n            # Stainless steel underside, diaphragm and drilled ventilation row.\n            for i,b in enumerate(circle(8)):\n                a=b+T/8.\n                def ring(H,r,t):return ZZ*H+r*(XX*cos(t)+YY*sin(t))\n                polygon=[ring(HALF,0.,a),ring(HALF,1.737,a),ring(HALF,1.737,b)]\n                g.panel(polygon,nickel)\n                for j in range(1,14):\n                    t=j/14.\n                    for m in range(j):\n                        p=polygon[0].lerp(polygon[1].lerp(polygon[2],(m+.5)/j),t)\n                        g.rod(p,p-ZZ*.007,.029,gasket,7)\n            for s in (-1.,1.):\n                for z in np.arange(HALF,HALF+4.024,.247):\n                    g.rod((-1.077,s*.004,z),(-.557,s*.004,z),.019,nickel,8)\n                g.cyl(-.803+s*.247,.0,HALF,HALF+4.18,.026,nickel,8)"
    ],
    [
      "    g.rod((.0,.0,-1.854),(.0,.0,1.823),.23,haze,14,.114)",
      "    g.rod((.0,.0,-1.854),(.0,.0,1.823),.23,haze,14,.114)\n    # Temporary internal stair, bracing and bridle at the hub.\n    for j in range(25):\n        b=.372+j*.209\n        h=-2.331+.178*j\n        g.sector(0,0,b,b+.234,.216,1.003,h,h+.053,nickel,2)\n        p=V(polar(0.,0.,h,.972,b))\n        q=V(polar(0.,0.,h+.178,.972,b+.209))\n        g.rod(p+ZZ*.817,q+ZZ*.817,.016,nickel,8)\n        if j%3==0:g.rod(p,p+ZZ*.844,.017,nickel,7)\n    for a in circle(8,.3927):\n        for z in (-1.144,.591):\n            p=V(polar(0.,0.,z,1.871,a))\n            q=V(polar(0.,0.,z+1.193,1.841,a+.785398))\n            g.rod(p,q,.026,nickel,7)\n            g.rod(p,p+ZZ*1.193,.049,nickel,8)"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preElsBracos13")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
