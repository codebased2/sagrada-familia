"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "creu": [
    [
      "MASS={'foot':24.,'N':12.8,'P':12.8",
      "MASS={'foot':24.,'N':11.3,'P':11.3"
    ],
    [
      "['b9c4c7','c0bcb2','bdc1bf','b3b4b4']",
      "['94b1d3','758eaf','8694aa','b4bcd1']"
    ],
    [
      "s,.103+j*.024,.081",
      "s,.048+j*.012,.482"
    ],
    [
      "default_value=.568",
      "default_value=.478"
    ],
    [
      "default_value=.326",
      "default_value=.843"
    ],
    [
      "'ffdda6',.059+.013*j",
      "'ffdda6',.004+.001*j"
    ],
    [
      ".034-.074*v1",
      ".04-.097*v1"
    ],
    [
      "g.panel(w,rng.choice(tiles))",
      "# Triangular enamel modules, broad edge bevel and white grout.\n            # The alternating diagonal is visible in the November 25 photograph.\n            if (i+j)%2:w=w[1:]+w[:1]\n            for loop in ([w[0],w[1],w[2]],[w[0],w[2],w[3]]):\n                centre=sum(loop,ZERO)/3\n                near=[x.lerp(centre,.026) for x in loop]\n                inner=[x.lerp(centre,.069)+n*.0024 for x in loop]\n                tile=rng.choice(tiles)\n                g.panel(inner,tile)\n                for j0 in range(3):g.panel([near[j0-1],near[j0],inner[j0],inner[j0-1]],tile)\n                g.panel([x-n*.003 for x in loop],mortar)"
    ],
    [
      "z=HALF+H-.175-e*w+.019*sin(pi*u)",
      "z=HALF+H-.175-e*w+.019*sin(pi*u)\n                        if up:z=HALF+H-.014-.063*u"
    ],
    [
      "center=A*(HALF+H-(.013 if up else .074))",
      "center=A*(HALF+H-(.004 if up else .074))"
    ],
    [
      "def piece(k,origin=ZERO):",
      "def flange(g,k):\n    # Mating frame and radial web, visible against the open joint during a lift.\n    # Bolt plates, inspection slots, diagonal struts and ring of lifting sockets.\n    A,X,Y,H=AXES[k];D=HALF+.054\n    _,_,mortar,nickel,gasket,glass,_=enamel()\n    steel=mat('Vora interior • acer rectificat','adacac',.223,.636)\n    def p(a,r,d=0.):return (D+d)*A+r*(X*cos(a)+Y*sin(a))\n    for j,a in enumerate(circle(8)):\n        b=a+T/8.\n        g.beam(p(a,1.69),p(b,1.69),.195,.149,nickel)\n        for s in (-1.,1.):\n            g.beam(p(a,1.699,s*.065),p(b,1.699,s*.065),.188,.021,steel)\n        g.beam(p(a,.294),p(a,1.618),.082,.067,steel)\n        g.beam(p(a,.298),p(b,.298),.118,.114,nickel)\n        g.beam(p(a,.251,.004),p(a,.437,.004),.148,.112,nickel)\n        for r in (.26,.368,1.508,1.575):\n            g.rod(p(a,r,-.061),p(a,r,-.079),.031,steel,6)\n        for u in (.098,.267,.454,.63,.779,.901):\n            q=p(a,1.707,-.071).lerp(p(b,1.707,-.071),u)\n            g.rod(q,q-A*.022,.027,gasket,8)\n            if u in (.098,.63,.901):g.rod(q-.023*A,q-.034*A,.023,steel,6)\n        g.beam(p(a,1.542),p(a,1.692,.473),.056,.052,nickel)\n        if j%2:\n            g.beam(p(a,1.529,.115),p(a,1.766,H-.244),.129,.117,nickel)\n            g.beam(p(a,.365,.122),p(a,1.713,H-1.814),.063,.064,nickel)\n    for s in (-1.,1.):\n        p0=A*(D+.209)+X*(.582*s)+Y*1.561\n        p1=A*(HALF+H-.914)+X*(.26*s)+Y*2.654\n        for v in [p0,p1]:\n            g.beam(v-.077*A,v+.077*A,.119,.112,nickel)\n            g.rod(v-Y*.177,v+Y*.157,.059,steel,8)\ndef piece(k,origin=ZERO):"
    ],
    [
      "else:brachium(g,k)\n    return g",
      "else:brachium(g,k)\n    if k in ('N','P','M','G'):flange(g,k)\n    return g"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".prePorcellana13")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
