"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "rasants": [
    [
      "done=604+k*1.483\n        for i,x in enumerate([-40.723,-35.632,-30.542]):",
      "for i,x in enumerate([-40.723,-35.632,-30.542]):\n            # Interleaving wet passes on the three raft strips. The last\n            # bay under an abutment is set before its first above-grade bed.\n            done=604+k*1.483+[-.927,.034,.573][(i+k//2)%3]+.157*sin(1.01*k+4.414*i)"
    ],
    [
      "g.box((0,0,7.637),(5.096,5.016,.374),'Mortar')\n            g.box((0,0,7.872),(5.074,5.029,.114),DRESSED[k%7])",
      "g.box((0,0,7.637),(5.096,5.016,.374),'Mortar')\n            for ax in (-1,1):\n                for ay in (-1,1):\n                    g=c(done+.31+.163*ax+.287*ay,at,drop=.016)\n                    g.box((ax*1.269,ay*1.253,7.872),(2.531,2.496,.114),DRESSED[(k+i+int(ay>0))%7])\n            shoes=c(done-4.,at,0,done+2.167,0.)\n            for sgn in (-1.,1.):\n                for l in range(4):\n                    p=(-1.735+l*1.196,sgn*2.461,7.521)\n                    shoes.box(p,(.122,.144,1.116),'Timber',sgn*.12)\n                for j0 in range(3):\n                    shoes.box((0.,sgn*2.463,7.373+j0*.208),(4.967,.098,.206),timber)"
    ]
  ],
  "paret": [
    [
      "steel=[bright,tube,tube,'Steel',rust]",
      "stained=mat('Muntants • acer fosc','514c3d',.711,.328)\n    steel=[stained,tube,tube,stained,rust]"
    ],
    [
      "g.rod(p(j,y-.043,z1-.075),p(j+1,y-.047,z+.074),.033,rng.choice(steel),6)",
      "g.rod(p(j,y-.043,z1-.075),p(j+1,y-.047,z+.074),.033,rng.choice(steel),6)"
    ],
    [
      "for j1 in range(4):\n                        g.roughblock(*p(j+.16+.174*(j1%3),.119,z1+.128+.258*(j1//3)),.325,.423,.241,.011,white0() if j1%2 else PAS,.0047,.117*j1)",
      "for j1 in range(1+(j+k*3+int(s>0))%6):\n                        g.roughblock(*p(j+.133+.156*(j1%3),.136+.077*sin(j*3+k),z1+.128+.258*(j1//3)),.296,.321,.241,.011,white0() if j1%2 else PAS,.0047,.086*sin(.491*j1+j))"
    ],
    [
      "                    play(cat,pos,pi*.581+.22*s+.438*sin(4.961*j+k),role",
      "                    handled,record=play(cat,pos,pi*.581+.22*s+.438*sin(4.961*j+k),role"
    ]
  ]
}
''')
fixes['paret'].append(['costume=(k+j+int(s>0)*3)%6)', '''costume=(k+j+int(s>0)*3)%6)
                    if role=='clift':
                        from performance import pailbridge
                        pailbridge(cat,handled,record,a-(j*5+int(s>0)*3)%11,period+((k+j)%4)-2,a+2,min(a+period+2,f0))'''])
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preAS07")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
