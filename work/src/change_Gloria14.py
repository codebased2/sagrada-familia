"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "bell": [
    [
      "('Andreu',-15,-56,112.2),('Pere',-7.5,-56,120.),('Pau',7.5,-56,120.),('Jaume el Major',15,-56,112.2)",
      "('Andreu',-16.541,-55.961,107.947),('Pere',-7.515,-55.863,120.),('Pau',7.515,-55.863,120.),('Jaume el Major',16.541,-55.961,107.947)"
    ],
    [
      "    return prop(z,[(-1,1200),(14,1261),(24,1276),(40,1290),(70,1305),(h,1347)])+[-1.3,2.14,1.1,-3.81][k]",
      "    # Projected front elevation (SF08, p. 4). Inner half of each bell\n    # tower continues into the walls of the nave. The exterior half is\n    # carried by eight columns that rise to the 30 m vault of the porch.\n    high=k in (1,2);bias=[-1.11,1.31,-.861,.721][k]\n    return prop(z,[(-1,1019),(14,1089),(29.288,1291),(30.21,1323),\n         (37.262,1327),(48.84,1332),(73.,1346 if high else 1344),\n         (h-24.5,1353 if high else 1349),(h-9.,1359 if high else 1354),(h,1365 if high else 1360)])+bias"
    ],
    [
      "    return ((rx+dr)*cos(a),(ry+dr)*sin(a),z)",
      "    # Every other fluting runs along the ridgeline of the decagonal envelope.\n    f=cos(pi*.1)/cos((a%(pi*.2))-pi*.1) if code=='G' else 1.\n    return ((rx*f+dr)*cos(a),(ry*f+dr)*sin(a),z)"
    ],
    [
      "        for j,a in enumerate(circle(16)):\n            g=get(zb,j)",
      "        if code=='G' and zb<29.835:continue\n        for j,a in enumerate(circle(16)):\n            g=get(zb,j)"
    ],
    [
      "        for j in range(min(24,floor(z0/1.106))):",
      "        if code=='G':continue\n        for j in range(min(24,floor(z0/1.106))):"
    ],
    [
      "    seat=z0-(6.077 if k in (1,2) else 8.417)",
      "    seat=z0-(3.317 if code=='G' else 6.077 if k in (1,2) else 8.417)"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preGloria14")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
