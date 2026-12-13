"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "oest": [
    [
      "finish('PassioES' if 'void' in args else 'PassioE'",
      "finish(option('take','PassioFS' if 'void' in args else 'PassioF')"
    ]
  ],
  "parvis": [
    [
      "    g=Geo((x,y,.077),ang);steps=120",
      "    from teulades import local\n    tiles,plaster,bricks,zinc,oak=local()\n    bed=pbr('Teulada • esquena de les Escoles','806758','grey_plaster_02',2.227,.577,.015,.637,.321)\n    lime=pbr('Teulada • antiga maó','765b45','brick_wall_001',1.976,.587,.013,.784,.55)\n    g=Geo((x,y,.077),ang);steps=120\n    rng=Random(1909)"
    ],
    [
      "            g.panel([p0,p1,q1,q0],'Terracotta')",
      "            g.panel([p0,p1,q1,q0],bricks[3])"
    ],
    [
      "            g.rod(q0,q1,.119,'994731',6)",
      "            g.rod(q0,q1,.084,tiles[6],6)"
    ],
    [
      "            g.panel([q0,q1,gn,gm],'Terracotta')\n            g.rod(q0,gm,.028,'ac603f',5)",
      "            g.panel([q0,q1,gn,gm],lime if sign>0 else bed)\n            if sign>0:g.rod(gm,gn,.052,tiles[2],6)\n            if j%2==0:g.rod(q0,gm,.012,bed,5)\n            for i in range(17):\n                u=i/17.\n                a0=V(q0).lerp(V(gm),u);a1=V(q1).lerp(V(gn),u)\n                b0=V(q0).lerp(V(gm),u+.0546);b1=V(q1).lerp(V(gn),u+.0546)\n                if rng.random()<.19:\n                    v=V((0,0,.006))\n                    g.panel([a0+v,a1+v,b1+v,b0+v],rng.choice([bed,lime,'987960','a07e63','94694d']))"
    ],
    [
      "    escola(-30.1,-46.21",
      "    if 1954<=year<=2009:\n        from coberts import pati as schoolyard\n        schoolyard(COURT)\n    escola(-30.1,-46.21"
    ]
  ],
  "entramat": [
    [
      "p=(-18.11-6.126*(i%3)+rng.uniform(-.516,.643),-36.63-2.383*(i//3),.053)",
      "p=(-2.717-5.987*(i%3)+rng.uniform(-.293,.291),-36.63-2.383*(i//3),.053)"
    ]
  ],
  "altures": [
    [
      "x=-18.11-6.126*(i%3)+rng.uniform(-.516,.643)",
      "x=-2.717-5.987*(i%3)+rng.uniform(-.293,.291)"
    ]
  ],
  "coberts": [
    [
      "    for s in [-1,1]:\n        for y in [-40.076,-52.131]:\n            for i in range(20):",
      "    for y in [-40.076,-52.131]:\n        for i in range(20):"
    ],
    [
      "                x=-40.281+i*1.012\n                a=rng.random()*T\n                g.sphere((x,y,.594),(.645,.54,.754),rng.choice(['40402a','464829','534e29','605e31','45462d']),7,4,.293,a)",
      "            x=-40.281+i*1.012\n            if min(abs(x-q) for q in (-36.977,-30.1,-23.221))<.976:continue\n            for _ in range(18):\n                q=rng.random()*.231+.17\n                g.sphere((x+rng.uniform(-.471,.451),y+rng.uniform(-.174,.185),rng.uniform(.121,.911)),(q,q,q*.91),rng.choice(['40402a','464829','534e29','605e31','45462d']),7,4,.218,rng.random()*T)"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preCO07")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
