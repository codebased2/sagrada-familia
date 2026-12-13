"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "teixit": [
    [
      "sweep(s-1.676,s+1.676,ii-.221,ii+.221,floor+.018,'d4d2be')",
      "b=abs((int(abs(q)*38)+ii*11+23*k)%7)\n                            paint=['a19d8c','c2bcb2','a9a698','b9b4a1','aba594','999489','bdb6ae'][b]\n                            sweep(s-1.655,s-.217,ii-.216,ii+.211,floor+.018,paint)\n                            sweep(s-.206,s+.371,ii-.217,ii+.212,floor+.018,'9d998f' if b%3==1 else paint)\n                            sweep(s+.381,s+1.641,ii-.216,ii+.212,floor+.018,paint)"
    ]
  ],
  "barcelona": [
    [
      "sign=1 if (k+lane)%2==0 else -1",
      "sign=1 if (k+lane)%2==0 else -1\n                if charted and a>=576:sign=(1 if k<2 else -1)*(-1 if lane else 1)"
    ],
    [
      "if charted and k==2 and a<676:shift=offset(k)+(-3.71 if lane else 3.51)",
      "if charted and k==2 and a<576:shift=offset(k)+(-3.71 if lane else 3.51)\n                if charted and a>=576:shift=offset(k)+(-1.957 if lane else 1.951)"
    ],
    [
      "vehicles=max(1,round((b-a)/(34 if a<540 else 29)))",
      "vehicles=max(1,round((b-a)/(34 if a<540 else 29)))\n                if charted and a>=576:vehicles=5 if a<643 else 8 if a<770 else 10"
    ],
    [
      "a1=min(f+rng.randint(47,89),b+24)",
      "a1=min(f+rng.randint(47,89),b+24)\n                    if charted and a>=576:\n                        # A consistent headway keeps following vehicles apart. Each\n                        # road has two signals with complementary green phases.\n                        f=a+int((i+.5)*(b-a)/vehicles)-25+((5*k+8*lane)%11-5)\n                        a1=f+65"
    ],
    [
      "anim(car,'location',[(blend(f,a1,t/32),pos(blend(start,end,t/32))) for t in range(33)])",
      "def phase(u):\n                            if a<576:return u\n                            # All cars in a lane brake on the same approach.\n                            return u-.022*sin(3*T*u)\n                        anim(car,'location',[(blend(f,a1,t/52),pos(blend(start,end,phase(t/52)))) for t in range(53)])"
    ],
    [
      "(.253 if a<643 else .387 if a<760 else .511)",
      "(.288 if a<643 else .598 if a<760 else .653)"
    ]
  ],
  "traceria": [
    [
      "g=at(from_f-1.734,0,round(to_f+3.796))\n                for l in range(2):",
      "g=at(from_f-1.734,0,round(to_f+3.796))\n                for l in range(2):"
    ],
    [
      "for k in range(13):\n                        g.beam(point(s,k/13,-.068,v)",
      "for k in range(13):\n                        g=at(from_f-2.34+.311*l+1.76*k/12.,0,round(to_f+3.796))\n                        g.beam(point(s,k/13,-.068,v)"
    ],
    [
      "for j in range(5):\n                        p=point(s,(j+.5)/5.",
      "for j in range(5):\n                        g=at(from_f-2.871+.337*l+1.34*j/4.,0,round(to_f+3.89))\n                        p=point(s,(j+.5)/5."
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preCM07")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
