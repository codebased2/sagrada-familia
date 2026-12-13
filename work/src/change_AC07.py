"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "oest": [
    [
      "parc(1977)",
      "from ponent import stone\nfrom pedres import llevant\nfrom machina import frenet\nllevant();stone()\nparc(1977)"
    ],
    [
      "rampwest()\ndef west(t):\n    f=.279*t+.721*ease(t)\n    h=ease((t-.271)/.74)\n    a=pi+.831-.939*f\n    r=42.681+81.567*h\n    z=8.248+52.484*(1.-cos(1.761*h))+.763*sin(4.331*t)\n    return ((-35.59+r*cos(a),r*sin(a),z),(-33.789,-2.742*(1-f),4.17+17.361*f+25.774*ease((t-.543)/.431)),31.86-11.431*h)\n",
      "from rasants import reinforced\nfrom entramat import equips,taller\nreinforced(RIBS)\nequips(RIBS)\ntaller(RIBS)\nfrom treball import patina\npatina()\nWEST=[\n(576,-189.161,-94.381,74.571,-56.712,-10.941,16.061,23.915),\n(582,-165.241,-77.151,61.516,-50.752,-10.221,10.531,24.274),\n(592,-104.518,-49.997,35.453,-39.835,-5.316,2.867,27.716),\n(600,-75.521,-37.946,20.483,-36.617,-4.371,.196,32.64),\n(609,-63.811,-23.964,12.323,-37.576,-3.235,2.161,33.772),\n(622,-61.696,-8.886,8.528,-38.112,-.76,7.891,31.687),\n(635,-70.199,10.418,13.913,-38.766,2.667,12.716,28.13),\n(649,-78.632,26.786,20.567,-37.722,3.016,19.453,26.773),\n(662,-84.378,39.171,31.407,-36.814,4.021,26.885,24.285),\n(673,-88.961,49.552,49.321,-35.894,4.498,42.156,22.566),\n(684,-112.839,65.422,76.531,-32.31,3.711,49.337,21.363),\n(693,-157.236,79.371,99.857,-18.594,1.736,47.633,22.313),\n(701,-207.974,94.383,123.437,-6.514,.824,38.268,23.776),\n(703,-216.842,96.933,126.112,-5.174,.776,37.183,24.572)]\ndef west(t):return frenet(WEST,t)\n"
    ],
    [
      "sunlight([(576,3,-102,12,2.71,'ffdeaf',4.133,.43),(594,1,-108,42,5.173,'fff0dd',1.741,.419),(607,2,-159,21,6.301,'ffce93',1.177,.293),(619,0,-172,8,4.627,'ffaf6a',1.421,.269),(632,1,-113,32,6.31,'ffe4be',1.366,.398),(651,1,-79,46,6.517,'fff2e3',1.495,.318),(666,3,-123,36,2.097,'fff1db',6.31,.596),(680,2,-151,29,6.811,'ffdeae',1.116,.314),(695,2,-168,18,6.198,'ffc381',1.162,.261),(703,2,-179,12,4.832,'ffb26f',1.084,.284)])\natmosphere(glow=.113,haze=1.172)\n",
      "sunlight([\n (576,0,-165.615,17.533,6.461,'ffc786',1.17,.298),\n (589,2,-137,27,6.346,'ffe5b4',1.266,.344),\n (598,1,-107,38,5.661,'ffedcf',1.345,.342),\n (608,3,-121,43,3.779,'ffe9c8',4.796,.447),\n (620,1,-149,36,6.681,'ffedd3',1.225,.268),\n (631,1,-166,21,6.303,'ffda9e',1.064,.295),\n (638,0,-167,14,4.69,'ffc07d',.859,.285),\n (650,3,-101,39,3.087,'fff5e1',5.711,.578),\n (663,1,-128,36,6.779,'ffedce',1.111,.268),\n (673,2,-151,24,6.216,'ffd29e',1.316,.302),\n (683,3,-118,42,3.271,'fff7ec',5.766,.523),\n (696,2,-121,26,6.189,'ffdcac',1.36,.291),\n (703,2,-142,20,5.915,'ffcc97',1.142,.281)])\natmosphere(glow=.107,haze=1.147)\nfrom air import veil,horizon\nfrom brisa import breeze,silhouette\nbreeze(sc,576,703);silhouette(sc)\nsc.cycles.diffuse_bounces=2\nveil(sc,.889,(.493,.588,.736,1))\nhorizon(sc,(.493,.588,.736,1),.213)\nsc.view_settings.exposure=-.216\nanim(sc.render,'motion_blur_shutter',[(576,.177),(602,.134),(622,.171),(659,.178),(681,.184),(694,.143),(703,.143)])\n"
    ],
    [
      "finish('Passio',",
      "finish('PassioAS' if 'void' in args else 'PassioA',"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preAC07")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
