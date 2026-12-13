"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "guests/peo.py": [
    [
      "out+=corr[:,None]*rot[:,0]",
      "for a,b in [(0,len(out)//2),(len(out)//2,len(out))]:\n            # Treat each hand as a rigid palm, avoid shearing the fingertips to achieve contact.\n            rigid=np.clip(np.quantile(corr[a:b],.991),0,.145)\n            blend0=np.ones((b-a,))\n            blend0[:7*24]=np.repeat([.02,.087,.209,.441,.76,.94,.991],24)\n            corr[a:b]=blend0*(.77*rigid+.23*corr[a:b])\n        out+=corr[:,None]*rot[:,0]"
    ]
  ],
  "early": [
    [
      "finish('AbsisS'",
      "finish('AbsisS' if 'abside' in args else 'CriptaU'"
    ]
  ],
  "pedrera": [
    [
      "g.rod((p[0]-.07,p[1],.51),(p[0]+.07,p[1],.51),.026,iron,9)\n            g.cyl(p[0],p[1],.452,.486,.075,iron,11)",
      "from tascos import clevis\n            clevis(g,p,a,j,iron)"
    ],
    [
      "        g.cyl(p[0],p[1],.437,.558,.05,iron,8)",
      "        if hero:continue\n        g.cyl(p[0],p[1],.437,.558,.05,iron,8)"
    ],
    [
      "for j in range(7):g.hoop(0,0,1.562+j*.014,.049-.0014*j,.013,'695239',16,6)",
      "from tascos import binding\n        binding(g,(0,0,1.554),.05,.0096,6,17)"
    ],
    [
      "ropes=g.make('Gafes i eslingues',cat,start,contact+13)",
      "ropes=g.make('Gafes i eslingues',cat,start,contact+(8 if hero else 13))\n    if hero:\n        from tascos import ease_load\n        ease_load(ropes,contact)"
    ],
    [
      "p0=(p[0],p[1],z)",
      "if hero:release=prop(u0,[(0,0),(1,-.078),(2,-.118),(3,-.115),(4,-.124),(5,-.121),(6,.018),(7,.473),(10,1.854),(13,2.338),(16,1.852)])\n        p0=(p[0],p[1],z)"
    ],
    [
      "sling_pos.append((k,(p[0]",
      "if hero:shift,sway,lift,down,away=0.,0.,0.,1.,1.\n        sling_pos.append((k,(p[0]"
    ],
    [
      "a0[2]-.133*ease((dt-3)/8.)",
      "a0[2] if hero else a0[2]-.133*ease((dt-3)/8.)"
    ],
    [
      "disp=-lane*ease((frame_-contact-2.)/6.)",
      "disp=-lane*ease((frame_-contact-(5. if hero else 2.))/6.)"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preU02")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
