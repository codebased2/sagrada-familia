"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "vora": [
    [
      "top=156.227 if i%2==0 else 155.192",
      "top=155.568 if i%2==0 else 154.773"
    ],
    [
      "depth=.644 if not first else .606",
      "depth=.647-.157*n/len(rows) if not first else .587"
    ],
    [
      "hw=.543 if first else .52",
      "hw=.519 if first else .472"
    ],
    [
      "if len(txt)>1:hw=.584",
      "if len(txt)>1:hw=.531"
    ],
    [
      "return F(x*1.203,y*1.16+H*.114,-depth-1.021)",
      "return F(x*1.203,y*1.16+H*.114,-depth-(.173 if n==0 and not i%2 else .734))"
    ],
    [
      "def slope(x,y):return F(x*1.051,y*1.049+H*.129,-.316)",
      "def slope(x,y):return F(x*1.069,y*1.049+H*.214,-.381)"
    ],
    [
      "s*(top+h*.649-z)*.661,z,.346",
      "s*(top+h*.649-z)*.684,z,.296"
    ],
    [
      "g.beam(end(u),end(v),.145,.166,rng.choice(clays))",
      "g.beam(end(u),end(v),.142,.158,rng.choice(clays))"
    ]
  ],
  "creu": [
    [
      "e1,.041,nickel",
      "e1,.032,nickel"
    ],
    [
      "e1+B*.024,.025,gasket",
      "e1+B*.021,.019,gasket"
    ],
    [
      ".018),.027,gasket",
      ".018),.021,gasket"
    ],
    [
      "1.,t,.027),.03,gasket",
      "1.,t,.027),.024,gasket"
    ],
    [
      "1.,t,.088),.042,nickel",
      "1.,t,.088),.037,nickel"
    ],
    [
      "if j in (1,3) or (not foot and j==2):",
      "if j in (1,3) and foot:"
    ],
    [
      "g.panel([t,r,center],glass[1]);g.rod(t,r,.017,nickel,8)",
      "g.panel([t,r,center],glass[1]);g.rod(t,r,.014,nickel,8)"
    ],
    [
      "z=HALF+H-.164-e*w+.052*sin(pi*u)",
      "z=HALF+H-.175-e*w+.019*sin(pi*u)"
    ],
    [
      "A+B*.187,rng,1,8)",
      "A+B*.187,rng,1,7)"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preUC13")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
