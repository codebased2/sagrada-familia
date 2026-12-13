"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "estel": [
    [
      "    spine(first,last);lanterns(first,last)",
      "    spine(first,last)\n    hook=lanterns(first,last)\n    from manto import de_deu\n    de_deu(first,last,hook)"
    ]
  ],
  "viatge": [
    [
      "(1074,12.814,32.749,129.716,2.023),(1077,14.622,33.683,132.789,2.139),\n        (1080,12.89,38.863,133.859,2.282),(1083,13.117,44.013,131.949,2.195)",
      "(1073,12.814,32.749,129.716,2.023),(1074,10.417,30.478,131.916,1.238),\n        (1075,7.89,28.672,134.986,.633),(1076,3.267,26.066,134.117,.26),\n        (1077,.517,24.134,132.527,.064),(1078,.133,23.578,129.716,.001),\n        (1079,.121,23.555,128.314,.0),(1079.5,.121,23.555,128.314,.0),\n        (1080,.181,23.607,132.638,.026),(1081,1.736,25.064,141.337,.211),\n        (1082,.567,23.933,140.274,.037),(1083,.131,23.564,138.962,.001),\n        (1084,.121,23.555,137.333,.0),(1084.5,.121,23.555,137.333,.0),\n        (1085,.126,23.564,138.259,.014),(1086,5.237,31.463,142.371,.621)"
    ],
    [
      "(1085,12.634,21.58,-11.885,.852),(1087,10.563,18.908,-5.446,.613)",
      "(1087,10.563,18.908,-5.446,.613)"
    ]
  ],
  "manto": [
    [
      "f=1079 if lower else 1085",
      "f=1080 if lower else 1085"
    ],
    [
      "        o.location=P\n    return",
      "        o.location=P\n        if first<1077 and last>=1081:\n            v=1074 if lower else 1081\n            d=4.34 if lower else 3.6\n            fly=o.copy();group(OBRES).objects.link(fly)\n            fly.animation_data_clear()\n            fly.parent=hook;fly.name=title+' • muntatge'\n            fly.location=(0.,0.,-d-z)\n            show(fly,v,f)\n            g=Geo()\n            for a in circle(3,.281):\n                p=V(polar(0,0,-d,1.16 if lower else .926,a))\n                g.rod(p,(.0,.0,-.74),.023,'Cable',7)\n                g.rod(p,p+V((0,0,.171)),.056,'Steel',8,.038)\n                g.rod(p,p-V((0,0,.083)),.052,'Steel',8)\n            g.make('Eslinga • '+title,OBRES,v,f+1,parent=hook)\n    return"
    ],
    [
      "make('Cadenes de l’estel',OBRES,1085,1109",
      "make('Cadenes de l’estel',OBRES,1087,1109"
    ],
    [
      "show(flight,1085,1102)",
      "show(flight,1087,1102)"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preMG11")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
