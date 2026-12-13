"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "geo/entall.py": [
    [
      "Blank('Leon',.0091",
      "Blank('LeonG',.0083"
    ],
    [
      "    m.done(701832,.637)",
      "        # Rough pitching left around the carved radiating leaves of hair.\n        # Thassos side study in 05.jpg, pitched face sloping toward the chin.\n        for j in range(3):\n            dy=.017+.041*j\n            r=.031-.004*j\n            m.line([(s*1.368,.718+dy,3.792,.018),(s*1.147,.934+dy,3.513,.034),\n                   (s*1.019,1.267+dy,3.373,.037),(s*.937,1.483+dy,3.218,.047),\n                   (s*.823,1.567+dy,3.053,r),(s*.776,1.71+dy,2.876,.013)],.021,True,n=41)\n        for k in range(4):\n            row=[(s*1.271,-.17,3.702-k*.438,.064),(s*1.439,.138,3.547-k*.459,.095),\n               (s*1.501,.377,3.394-k*.443,.087),(s*1.428,.681,3.111-k*.413,.083),\n               (s*1.278,.906,2.916-k*.369,.048),(s*1.149,1.121,2.768-k*.368,.013)]\n            for j in range(2):\n                m.line([(x+s*t*.493*j,y+.031*j,h-.051*j,t*(.76-.219*j)) for x,y,h,t in row],.019,True,n=26)\n        # Folds running back from the eyebrows. The whisker plane curves\n        # over the mouth with a downward turn at the outer corners.\n        for i in range(5):\n            k=i/4.\n            m.line([(s*(.243+.181*k),1.916,2.546+.031*k,.063),\n               (s*(.401+.126*k),1.891,2.514+.012*k,.051),\n               (s*(.557+.074*k),1.786,2.468+.017*k,.048),\n               (s*(.624+.091*k),1.661,2.433+.036*k,.047)],.031,n=29)\n        for i in range(3):\n            k=i*.048\n            m.line([(s*.103,1.629,3.62+k,.006),(s*.211,1.673,3.762+k,.019),\n                 (s*.281,1.671,3.869+k,.016),(s*.409,1.474,4.077+k,.013)],.014,True,n=18)\n        for i in range(7):\n            x=.323*i/7.\n            m.line([(x*s,1.607,2.061,.016),((x+.027)*s,1.734,1.927-.047*i/7,.012),\n                ((x*.429+.019)*s,1.865,1.729,.017),(.123*x*s,1.914,1.621,.009)],.011,True,n=19)\n        # Subtle lids on the unpainted stone.\n        m.line([(.283*s,1.546,3.489,.013),(.393*s,1.563,3.459,.031),(.493*s,1.547,3.441,.036),(.611*s,1.512,3.464,.027),(.713*s,1.434,3.518,.016)],.023,n=26)\n        m.line([(.251*s,1.609,3.462,.01),(.396*s,1.593,3.414,.017),(.582*s,1.569,3.439,.019),(.789*s,1.411,3.543,.011)],.014,True,n=24)\n    m.done(983712,.573)"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preTasso11")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
