"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "muntatge": [
    [
      "        g.hoop(0.,0.,-.132,.7,.077,red,16,6)",
      "        g.hoop(0.,0.,-.132,.7,.077,red,16,6)\n        if j==M_LIFT+1:\n            # Planks cover the spokes in the active arc. Loosely coiled line,\n            # shoring timber, two gang boxes and a corner of the dust sheet.\n            for l in range(11):\n                u=.322*(l-5)\n                g.box((.186,u,-.037),(3.416,.305,.071),board(l%5),.011)\n            for x,y,a in [(-1.121,.798,-.283),(.792,-1.047,.087)]:\n                g.box((x,y,.198),(.834,.528,.386),green,a)\n                g.box((x,y,.411),(.861,.549,.053),tarp,a)\n                for dx in (-.272,.272):g.box((x+dx,y-.245,.348),(.053,.072,.113),zinc,a)\n            for j0 in range(5):\n                pts=[]\n                for r in range(36):\n                    a=r*T/35.\n                    d=.393+.036*j0+.024*sin(a*4+j0)\n                    pts.append((d*cos(a),.226+d*sin(a)*.764,.045+.021*sin(a*3.227+.583*j0)))\n                g.pipe(pts,.017,'291f17',7)\n            for l in range(20):\n                def U(a,d):return (-1.142+a*.11,.847+d, .479+.056*sin(a*2.114+d)+.093*cos(d*5.831))\n                g.panel([U(l,0),U(l+1,0),U(l+1,.694),U(l,.694)],white if l<15 else tarp)\n"
    ]
  ],
  "claraboia": [
    [
      "sides&=~((X>15.921)&(z<16.847))",
      "sides&=~((X>15.921)&(z<16.847))\n        if 'gent' in args:\n            sides&=~((X>20.513)&(z-.5*gap[:,2]<17.369))"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preXapa11")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
