"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "horts": [
    [
      "r.uniform(3.791,5.365)",
      "r.uniform(5.756,7.961)"
    ],
    [
      ".075,bark,7,.049",
      ".106,bark,9,.071"
    ],
    [
      ".326,.895",
      ".789,1.593"
    ],
    [
      "[.042,.033,.012]",
      "[.061,.046,.015]"
    ],
    [
      "    slots=json.loads",
      "    from placeta import riera\n    riera()\n    slots=json.loads"
    ]
  ],
  "teixit": [
    [
      "                        if r<272:",
      "                        if r<283 and (i+j+int(x1*3.336))%5<3:\n                            shades=['554735','484f41','575141','705649','676958','755b3f','8c8365','534835']\n                            m=shades[(int(x1+y2)+i+3*j)%len(shades)]\n                            v=1.+cos(x1*.91-i*2.657+j*.836)\n                            h3=(z2-z1)*(.132+.376*v)\n                            g.box((xx,-.117,z2-h3*.5),(w-.039,.057,h3),m)\n                            g.box((xx,-.139,z2-h3),(w+.022,.083,.097),'694e36')\n                            if v<1.754:\n                                g.box((xx,-.078,z1+.43*(z2-z1-h3)),(.048,.071,z2-z1-h3),m)\n                                g.box((xx+.181*w,-.078,z2-h3-.133),(.281*w,.061,.251),'817967')\n                        if r<272:",
      1
    ]
  ],
  "machina": [
    [
      "32.512,.201,25.865,23.568",
      "32.512,.201,24.971,22.891"
    ]
  ],
  "nadal": [
    [
      "NaixementAF",
      "NaixementAG"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preAG04")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
