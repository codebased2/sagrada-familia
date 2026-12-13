"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "geo/medina.py": [
    [
      "m=Blank('K',.0146",
      "m=Blank('K',.0125"
    ],
    [
      "(.413*s,1.518,3.627),(.279,.232,.184),.058",
      "(.411*s,1.511,3.609),(.294,.279,.194),.052"
    ],
    [
      "(.413*s,1.358,3.599),(.143,.132,.128),.034",
      "(.419*s,1.336,3.586),(.159,.168,.124),.029"
    ],
    [
      ".391*s,1.49,3.627),(.043,.037,.061)",
      ".393*s,1.502,3.599),(.052,.056,.067)"
    ],
    [
      "(.321,.221,.198),.041,exp=2.474",
      "(.347,.21,.184),.032,exp=2.817"
    ],
    [
      "(.528,.43,.314),.11",
      "(.537,.46,.294),.097"
    ],
    [
      "(.0,2.066,2.666,.019),(.149*side,2.058,2.589,.027),(.317*side,2.014,2.54,.029),(.506*side,1.834,2.553,.036)",
      "(.0,2.032,2.655,.037),(.149*side,2.016,2.589,.052),(.317*side,1.968,2.54,.054),(.506*side,1.832,2.553,.041)"
    ],
    [
      "    m.done(112000,.763)",
      "    # More pronounced relief. The pattern is directed down and inward, varied\n    # at each level to follow the carving seen on the November hoist.\n    rng=Random(976)\n    for s in SIDES:\n        for j in range(8):\n            z=3.783-j*.303+rng.uniform(-.074,.07)\n            x0=1.232+.288*sin(j*.531)\n            delta=.079*s*sin(j*.673)\n            lock=[((x0-.269)*s,.071,z+.236,.166),\n                  ((x0+.039)*s,.383,z+.031,.161),\n                  ((x0+.116)*s,.536,z-.124,.072),\n                  ((x0-.044)*s,.874,z-.379,.133),\n                  ((x0-.193)*s,1.026+.14*cos(j*1.614),z-.493,.114),\n                  ((x0-.467)*s,1.281,z-.692+delta,.106),\n                  ((x0-.718)*s,1.384,z-.711+delta,.084),\n                  ((x0-.969)*s,1.414,z-.832,.052),\n                  ((x0-1.079)*s,1.368,z-1.09,.011)]\n            if j>4:lock=lock[:6]\n            m.line(lock,.041,n=25)\n            m.line([(x*1.039,y+.093,z+.119,r*.542) for x,y,z,r in lock[1:]],.026,True,n=26)\n            m.line([(x*.917,y+.026,z+.182,r*.349) for x,y,z,r in lock[1:]],.024,True,n=21)\n        for j in range(5):\n            r=(j+.55)*.17\n            dz=rng.uniform(-.121,.097)-.31*r*r\n            m.line([(r*s,1.249,4.036+dz,.116),((r+.021)*s,.947,4.338+dz,.109),((r+.065)*s,.678,4.541+dz,.081),\n                    ((r+.008)*s,.548,4.696+dz,.013)],.042,n=11)\n            m.line([(r*s,1.173,4.106+dz,.033),((r-.077)*s,1.036,4.374+dz,.052),((r-.053)*s,.801,4.581+dz,.04)],.016,True,n=10)\n        m.ell((s*1.167,.422,3.932),(.371,.177,.311),.106,ry=-.419*s)\n        m.ell((s*1.19,.542,3.953),(.306,.173,.232),.034,True,ry=-.381*s)\n        m.ell((s*1.22,.57,3.953),(.242,.214,.17),.031,True,ry=-.397*s)\n        m.line([(.514*s,1.671,2.607,.047),(.429*s,1.79,2.551,.049),(.233*s,1.931,2.578,.042),(.071*s,2.04,2.641,.029)],.023,True,n=11)\n        # Cut the short bronze socket at the foot of the marble.\n    m.ell((0.,1.124,.041),(.612,.967,.417),.086,True)\n    m.done(139800,.812)"
    ]
  ],
  "tetramorf": [
    [
      "    g.add(p.tolist(),f.tolist(),tassos(),True)",
      "    if k=='K':\n        # Tool ridges move the outer mane in the plane of the veining.\n        x,y,z=p.T.copy()\n        w=.0061*np.minimum(1.,np.maximum(.17,(np.abs(x)-.76)*3.68))\n        p[:,1]+=w*(np.sin(55.311*x+9.*y)*np.cos(33.835*z+7.117*x)+.541*np.cos(69.675*z-9.21*y))\n    g.add(p.tolist(),f.tolist(),tassos(),True)"
    ],
    [
      "        (1134,-2.093,-3.226,6.733,.143),(1135,-1.316,-1.697,5.314,.083)",
      "        (1134,-1.315,-1.796,6.733,.107),(1135,-.771,-.977,5.314,.069)"
    ],
    [
      "(1136,-.582,-.775,4.129,.049)",
      "(1136,-.381,-.572,4.129,.049)"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preSC11")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
