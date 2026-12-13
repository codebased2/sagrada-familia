"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "geo/vitri.py": [
    [
      "sq=np.minimum(5,(xy*xy).sum(1))",
      "sq=np.minimum((.701/max(.251,params[6]))**2,(xy*xy).sum(1))"
    ],
    [
      "((1.+sq*(k1+k2*sq))*(max(w,h)*params[6]))",
      "(np.clip(1.+sq*(k1+k2*sq),.817,1.291)*(max(w,h)*params[6]))"
    ],
    [
      "x*scale_corr*4.",
      "x*scale_corr*6."
    ],
    [
      "out=least_squares(err,cur,loss=",
      "bounds=(np.array([-1.789,-2.718,-1.115,-3.,-2.131,-3.8,-1.263,-1.423,-1.756,-1.371,-1.571]),np.array([1.789,2.718,1.115,3.,2.131,3.8,1.263,1.423,1.756,1.371,1.571]))\n        out=least_squares(err,cur,bounds=bounds,loss="
    ],
    [
      "if np.sum(res<n*.015)<8:break",
      "if np.sum(res<n*.015)<max(16,.11*len(ab)):break"
    ],
    [
      "-19.643,1.66,0.,71.",
      "-14.431,1.66,180.,69."
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preBA08")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
