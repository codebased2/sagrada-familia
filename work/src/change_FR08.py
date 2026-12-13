"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "encofrats": [
    [
      "    rise=zedge-z\n    for i,a",
      "    rise=zedge-z\n    # Rim girders and radial bearers are set before the first planking.\n    # Two triangular bridle trusses span the rectangular working stage.\n    ring=c(start-1.186,None,0,release+2,0.)\n    def post(t,radius,k):return V((x+radius*cos(t),y+radius*sin(t),z+k))\n    if not upper:\n        for s in (-1.,1.):\n            x0=4.883*(1 if x>0 else -1) if abs(x)<8 else x+1.131*s\n            y0=y+1.874 if abs(x)<8 else y\n            base=V((x0,y0,39.683))\n            seat=V((x+r*.791*s,y,z-.182))\n            ring.beam(base,seat,.143,.119,red)\n            ring.rod(base-V((0.,0.,.661)),seat,.073,green,7)\n            ring.beam(base,(x+s*.76*r,y+.623*r,z-.144),.101,.091,gold)\n        g=c(start-2,None,0,release+2,0.)\n        for sign in [-1,1]:\n            warren(g,(x+sign*r*.59,y-r*.819,z-.226),(x+sign*r*.59,y+r*.815,z-.226),green,light,.53,1.287,.064)\n    for a in circle(n,pi/n):\n        u=a+T/n\n        ring.rod(post(a,r,-.56),post(u,r,-.56),.063,green,7)\n        ring.rod(post(a,r,-.141),post(u,r,-.141),.06,orange,7)\n        ring.rod(post(a,r,-.56),post(a,r,-.022),.052,zinc,6)\n        ring.rod(post(a,r,-.56),post(u,r,-.141),.045,zinc,6)\n        ring.rod(post(a,r,-.56),post(a,rcore,-.166),.058,green,7)\n        ring.rod(post(a,rcore,-.166),post(u,rcore,-.166),.048,red,7)\n    for i,a"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preFR08")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
