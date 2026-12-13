"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "bell": [
    [
      "            is_slit=i%10",
      "            if code=='P' and j in (1,2,5,6) and i<41:\n                # The two inward-facing facets of the diamond plinth. Vertical\n                # lancets coupled below the gallery. SF186A1F275, 1989.\n                k0=next((l for l in [7,17,27,37] if 0<=i-l<=4),-1)\n                dr=rng.uniform(-.032,.027)\n                opening=(j%4==1 or k0==37 or k0==7 or (k+j)%3!=0)\n                if k0>=0 and opening:\n                    mid=a+pi/16.\n                    phi=.116 if k0!=7 else .147\n                    widen=lambda t:phi*(1.-.59*max(0.,t-k0-4.))\n                    l0=mid-widen(i);r0=mid+widen(i)\n                    l1=mid-widen(i+1);r1=mid+widen(i+1)\n                    for A,B in [(a,l0),(r0,a+pi/8)]:\n                        A1=r1 if A==r0 else A\n                        B1=l1 if B==l0 else B\n                        cols=[[(u,v,zz) for u,v,zz in (foo(t0,za,-.872),foo(t1,zb-.009,-.872),foo(t1,zb-.009,dr+.023),foo(t0,za,dr))] for t0,t1 in [(A,A1),(B,B1)]]\n                        g.strip(cols,rng.choice(palette))\n                    # Deep reveals and inner screen.\n                    g.panel([foo(l0,za,-.657),foo(l1,zb,-.641),foo(r1,zb,-.638),foo(r0,za,-.657)],'Recess')\n                    if i==k0:\n                        g.strip(poly(za-.149,za+.064,.117,.247,a+.013,a+pi/8-.013,trim,.486,3),trim)\n                        g.strip(poly(za-.539,za-.192,.076,.091,a+.081,a+pi/8-.081,trim,.462,3),body)\n                    if k0==37 and i==41:g.strip(poly(zb-.123,zb+.021,.137,.083,a+.04,a+pi/8-.04,trim,.35),trim)\n                    continue\n                if i in (6,16,26,36):\n                    g.strip(poly(zb-.186,zb-.072,.171,.227,a,a+pi/8,trim,.414),trim)\n                    g.strip(poly(zb-.411,zb-.196,.031,.178,a,a+pi/8,body,.411),body)\n            is_slit=i%10"
    ],
    [
      "j in (1,2,5,6) and i<41",
      "j in (1,2,5,6) and i<42"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".prePC02")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
