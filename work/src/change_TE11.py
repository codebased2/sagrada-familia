"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "tetramorf": [
    [
      "    g.add(p.tolist(),f.tolist(),tassos(),True)",
      "    # On its solid seat, the projecting muzzle and the head clear the open book.\n    lift={'A':.791,'K':.873,'L':.686,'J':.749}[k]\n    p[:,2]+=lift*np.clip(p[:,2]/2.228,.0,1.)\n    p[:,1]-=(.138 if k!='A' else .341)*np.clip(p[:,2]/2.79,.0,1.)\n    g.add(p.tolist(),f.tolist(),tassos(),True)"
    ],
    [
      "h=(2.981-.534*u)*v-.419*u-.031",
      "h=(2.664-.541*u)*v-.317*u-.019"
    ],
    [
      "-2.201,2.969",
      "-2.201,2.609"
    ],
    [
      "-.221*v-.07*sin(u*pi)",
      "-.081*v-.097*sin(u*pi)"
    ],
    [
      ".129,.363",
      " .129,.363"
    ],
    [
      "q=pt(8",
      "q=pt(8"
    ],
    [
      "        x=blend(inner,out,u)",
      "        x=blend(inner,out,u)*1.073"
    ],
    [
      "        v=.397+1.43*h*h-.714*sin(h*pi)-.413*u*(1.-h)+.921*(u-.51)*(.66-h)",
      "        v=.318+.94*h*h-.603*sin(h*pi)-.448*u*(1.-h)+1.853*(u-.51)*(.76-h)"
    ],
    [
      "    n=6\n    for i in range(len(rings)-1):",
      "    n=5\n    for i in range(len(rings)-1):"
    ],
    [
      "m=pt(i,(a+b)/2,.5,0,.117-.054*i/8.)",
      "m=pt(i,(a+b)/2,.546-.096*(j%2),0,.057-.029*i/8.)"
    ],
    [
      "g.panel([A,B,m],white)",
      "g.panel([A,B,m],white, smooth=(j==0))"
    ],
    [
      "                g.prism(tri,V((0.,.079-.158*back,.0)),white)",
      "                g.prism(tri,V((0.,.113-.226*back,.0)),white)"
    ],
    [
      "(.0,.634,.0),white)",
      "(.0,.634,.0),white)\n    g.beam((1.413*sign,.042,.108),(2.184*sign,-.119,3.727),.433,.592,white)"
    ],
    [
      ".098,red,rng,.024",
      ".087,red,rng,.024"
    ],
    [
      "            for j in range(18):",
      "            for j in range(18):"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preTE11")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
