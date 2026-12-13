"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "brillant": [
    [
      "if age<4.971 and r.random()>.692",
      "if r.random()>.692 and age<4.971"
    ],
    [
      "tur*.174",
      "tur*.149"
    ],
    [
      ".69+.217*age",
      ".476+.122*age"
    ],
    [
      ".164,.479",
      ".278,.691"
    ],
    [
      ".149):",
      ".124):"
    ],
    [
      ".086*exp(-age*.079)",
      ".043*exp(-age*.117)"
    ],
    [
      ".217,.237,.13",
      "1.013,.637,.19"
    ],
    [
      "            den=r.uniform(.278,.691)*exp(-.119*age)",
      "            den=r.uniform(.278,.691)*exp(-.147*age)"
    ],
    [
      "# Patch of lingering dust near the sources.",
      "# More volatile curls around the white point of each sparkling trail.\n        for p,old,d,seed in glowcloud(s,t):\n            for k in range(5):\n                a=p - d*(.224*k) + curls(old*.39,p,k+seed)*(.76+old*.377)*k*.736\n                yield a,(1.231+.772*old)*(1.-.128*k),.469*exp(-old*.237)\n        # Patch of lingering dust near the sources."
    ],
    [
      "def matter(t):",
      "def glowcloud(s,t):\n    # These are nonphysical artistic beats in the optics of the June shot.\n    if s['key']%3==2:return\n    when=s['t']+s['duration']*(.79+.16*(.5+.5*cos(s['key']*1.617)))\n    a=t-when\n    if a<.0 or a>6.2:return\n    d=path(s,when)-path(s,when-1.)\n    p=path(s,when)+d*(1.-exp(-.49*a))*.843+np.array([-.36,.482,-.113*a])*a\n    yield p,a,d,7190+s['key']\ndef matter(t):"
    ],
    [
      "'llum2'",
      "'llum3'"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preBorrallo13")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
