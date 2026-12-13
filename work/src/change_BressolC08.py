"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "passarelles": [
    [
      "for f,x,y,alt,yaw in points+[(lands-.12",
      "for f,x,y,alt,yaw in sorted(points+[(lands-.12"
    ],
    [
      "(lands+.49,0.,8.873,z+sling,0.)]:",
      "(lands+.49,0.,8.873,z+sling,0.)]):"
    ],
    [
      "q=unwrap(atan2(y-y0,x-x0),a[1])",
      "q=unwrap(atan2(y-y0,x-x0),knots[-1][1])"
    ],
    [
      "knots.append((f,q,r,alt-h,unwrap(yaw-q,a[4])))",
      "mast=prop(f,[(785.,52.313),(787.,63.195),(790.,76.72),(792.,81.832)]) if crane=='005' else h\n        knots.append((f,q,r,alt-mast,unwrap(yaw-q,knots[-1][4])))"
    ],
    [
      "    frames=[j*.125",
      "    for l,r in zip(knots,knots[1:]):assert max(abs(r[1]-l[1]),abs(r[4]-l[4]))<1.723,(l,r)\n    frames=[j*.125"
    ],
    [
      "save('PasseresR',809)",
      "save('PasseresS',809)"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preBressolC08")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
