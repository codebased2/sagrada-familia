"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "palmes": [
    [
      "m.cycles.emission_sampling='NONE'\n    return bronze",
      "m.cycles.emission_sampling='NONE'\n    return bronze"
    ],
    [
      "'ff9c18',.231,.368,2.676",
      "'ee8709',.224,.528,.817"
    ],
    [
      "'ffbf48',.231,.216,16.856",
      "'ff940f',.236,.223,6.217"
    ],
    [
      "'ffea9e',.194,.18,31.",
      "'ffd063',.193,.18,14.046"
    ],
    [
      "'fff2c7',.391,.051,2.847",
      "'fff1c1',.416,.061,1.524"
    ],
    [
      ".126,(r-l).length-.052",
      ".122,(r-l).length-.068"
    ],
    [
      "'a64325',.577,.079,.426",
      "'ad351f',.603,.118,.212"
    ],
    [
      "1.191 if mode else .167",
      ".412 if mode else .107"
    ],
    [
      "rng.uniform(.91,1.12)",
      "rng.uniform(.747,1.186)"
    ],
    [
      "root=p-V((0,0,.091))",
      "root=p-V((0,0,rng.uniform(.066,.149)))"
    ],
    [
      "    count=len(g.v)\n    widths",
      "    count=len(g.v)\n    accents={k:a for k,a in enumerate(string) if a in 'ÒÈÉ'}\n    string=string.translate(str.maketrans('ÒÈÉ','OEE'))\n    widths"
    ],
    [
      "    carved(g,string,0,-.008,-.38*height,height,letter,.003,.048,sx)",
      "    carved(g,string,0,-.008,0.,height,letter,.004,.048,sx)\n    for k,accent in accents.items():\n        dx=sum(ALFA.get(b,[.5])[0] for b in string[:k])+.5*ALFA[string[k]][0]-.5*widths\n        a=(dx*sx+.048*(k-.5*(len(string)-1)))*height\n        sign=1. if accent=='É' else -1.\n        g.rod((a-sign*.047*height,-.009,.558*height),(a+sign*.156*height,-.009,.728*height),height*.048,letter,5,height*.071)"
    ],
    [
      "            text=['GLORIA','IN','EXCELSIS','DEO','ET IN TERRA','PAX','GLORIA'][j]\n            gift=['TEMOR DE DEU','ENTENIMENT','SAVIESA','CIENCIA','CONSELL','PIETAT','FORTITUD'][j]\n            for t0,t1,lab in [(0.,.332,text),(.332,.666,gift),(.666,1.,['A DEU','ELS HOMES','EXCELSIS','DEO','PAX','PAU','GLORIA'][j])]:",
      "            front=[('A DALT','DEL CEL'),('I A LA','TERRA'),('PAU','ALS HOMES'),('QUE','ESTIMA'),('EL','SENYOR'),('X','P'),('GLÒRIA','A DÉU')]\n            names=['SAVIESA','ENTENIMENT','CONSELL','FORTALESA','CIÈNCIA','PIETAT','TEMOR DE DÉU']\n            l0,l1=front[j]\n            gift=names[j]\n            if back:\n                # Visible from the nave through the ring. The distant face reads right to left in the geometry.\n                l1,l0=front[{5:1,4:2,3:3,2:4,1:5,0:6,6:0}[j]]\n                gift=['IHS','SS','SS','SS','SS','IHS','IHS'][j]\n            for t0,t1,lab in [(0.,.332,l0),(.332,.666,gift),(.666,1.,l1)]:"
    ],
    [
      "s=lab.split(' ')",
      "s=[lab[:8],lab[9:]] if lab.startswith('TEMOR DE') else lab.split(' ')"
    ],
    [
      "(.201 if .332<tt<.666 else .113)",
      ".084"
    ],
    [
      "14.672,'ffcf7d'",
      "6.179,'ffd28a'"
    ],
    [
      "13.607,'ffc568'",
      "8.273,'ffcf8e'"
    ],
    [
      ".301+dt*1.265+.083*sin(pi*t)",
      ".324+dt*1.299+.067*sin(pi*t)"
    ]
  ],
  "oratori": [
    [
      "(.065,15.08,9.207),102.",
      "(.065,15.08,9.207),81.3"
    ],
    [
      ".66\ncamera",
      ".412\ncamera"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".prePA09")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
