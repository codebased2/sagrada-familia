"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "ferrada": [
    [
      "t0=1084.641+i*.871;t1=1099.217+i*1.268",
      "t0=1070.891+i*.832;t1=1094.618+i*2.479"
    ],
    [
      "g.make('Cinta • coronament %d'%i,OBRES,1086,1116)",
      "g.make('Cinta • coronament %d'%i,OBRES,1069,1116)"
    ],
    [
      "start=1086;end=1116",
      "start=1070;end=1116"
    ],
    [
      "return 1.618*(1.-ease((t-t0)/7.714))+3.821*ease((t-t1)/7.631)",
      "return -.014+.019*(1.-ease((t-t0)/3.14))+.059*sin(pi*ease((t-t1)/2.627))+5.78*ease((t-t1-3.01)/10.568)\n        def offdeck(t):\n            # Move beyond the grating, turn over the edge, then lower on the line.\n            lean=ease((t-t1)/2.918)\n            turn=ease((t-t1-1.47)/5.624)\n            return X*(.617*lean-.092*turn)+Y*(-k*.512*turn)-Z*descend(t)"
    ],
    [
      "at=palm[t]-Z*descend(t)",
      "at=palm[t]+offdeck(t)"
    ],
    [
      "h=p+X*.181-Y*.064*k+Z*(.929-descend(t))",
      "h=p+X*.181-Y*.064*k+Z*.929+offdeck(t)"
    ],
    [
      "(t,pier-Z*descend(t))",
      "(t,pier+offdeck(t))"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preFerrada")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
