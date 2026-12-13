"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "nervis": [
    [
      "def angels(c,x,y,n,at,carving,collar,m):",
      "def lift_count(p,q):\n    return max(1,min(5,round((q[2]-p[2])/3.24)))\ndef finish(a,p,q):\n    return round(a)+lift_count(p,q)-1\ndef angels(c,x,y,n,at,carving,collar,m):"
    ],
    [
      "        g=c(a,drop=.069)\n        carving(g,p,q,r,w,m,8 if r>.521 else 7,.17*j,.213,.0,1.,.055,1.159,b)\n        if d:\n            g=c(min(a+1.746,e-1),drop=.041)",
      "        ncast=lift_count(p,q)\n        last=finish(a,p,q)\n        for i in range(ncast):\n            g=c(round(a)+i,drop=.058)\n            carving(g,p,q,r,w,m,8 if r>.521 else 7,.17*j,.213,i/ncast,(i+1)/ncast,.055,1.159,b)\n        if d:\n            g=c(max(last,min(round(a+1.746),e-1)),drop=.041)"
    ]
  ],
  "esperes": [
    [
      "        start=int(af+.72)",
      "        start=round(af)"
    ],
    [
      "g=c(start-3+k,None,0,bf-1-k,0.)",
      "g=c(start+int(k==1 and bf-start>=5),None,0,max(start+2,bf-1-k),0.)"
    ],
    [
      "                    from nervis import ribs\n                    for k,(af,p,q,r,w,tip,e,tipcollar) in enumerate(ribs(x,y,n,at)):\n                        collar(p,q,w*tip*.968,af,e,k%3!=1)",
      "                    from nervis import ribs,lift_count,finish\n                    for k,(af,p,q,r,w,tip,e,tipcollar) in enumerate(ribs(x,y,n,at)):\n                        count=lift_count(p,q)\n                        for i in range(count-1):\n                            t=(i+1)/count\n                            head=V(p).lerp(V(q),t)\n                            axis=(V(q)-V(p)).normalized()\n                            u=axis.cross(V((0,1,0))).normalized()\n                            v=axis.cross(u)\n                            radius=blend(r,w,t)\n                            a=round(af)+i\n                            g=c(a,None,0,a+1,0.)\n                            # Upper rebars and hoops project out of the fresh lift.\n                            def athead(z,b,t):return head+axis*z+b*(cos(t)*u+sin(t)*v)\n                            cnt=10 if r>.46 else 8\n                            for j,b in enumerate(circle(cnt)):\n                                g.rod(athead(-.156,radius*.67,b),athead(.919+.181*sin(1.36*j),radius*.67,b),.021,rust,5)\n                            for h0 in [.14,.445,.743]:\n                                g.pipe([athead(h0,radius*.709,b) for b in circle(cnt)],.013,rust,5,True)\n                            g=c(a,None,0,a+2,0.)\n                            for h0 in [-.197,-.438,-1.384]:\n                                g.pipe([athead(h0,radius*1.119+.047,b) for b in circle(12)],.043,zinc,5,True)\n                            rings=[ [athead(h0,radius*1.116+.03,b) for b in circle(12)] for h0 in [-1.431,-.145]]\n                            g.strip(rings,green if (k+i)%2 else orange,True,False)\n                        collar(p,q,w*tip*.968,finish(af,p,q),e,k%3!=1)"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preNV08")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
