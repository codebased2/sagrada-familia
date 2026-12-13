"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "culminacio": [
    [
      "    move('13b   A Glòria',[\n        (1232,-7.271,-2.591,166.373,-.171,-6.441,165.271,16.426),\n        (1237,-6.886,-2.543,166.721,-.277,-5.726,165.197,17.774),\n        (1242,-6.271,-2.497,167.061,-.393,-4.268,164.976,19.47),\n        (1246,-5.946,-2.531,167.254,-.521,-3.793,164.801,19.991),\n        (1249,-5.711,-2.628,167.378,-.619,-3.611,164.704,20.461)],6.263)\n",
      "    move('13b   A Glòria',[\n        (1232,-6.924,-2.317,166.757,-.118,-7.219,165.793,16.491),\n        (1237,-6.464,-1.984,166.991,-.171,-5.936,165.277,17.712),\n        (1242,-5.714,-1.683,167.254,-.309,-4.576,164.957,18.463),\n        (1246,-5.117,-1.793,167.421,-.451,-3.614,164.629,18.372),\n        (1249,-4.875,-1.912,167.497,-.593,-3.381,164.439,18.131)],6.833)\n"
    ],
    [
      "    blue_hour(sc)",
      "    blue_hour(sc)\n    # Clear January air on the arm close-up. Keep the sea horizon soft.\n    tau=next(n for n in sc.node_tree.nodes if n.type=='MATH' and n.operation=='MULTIPLY' and n.inputs[1].default_value<-2.)\n    anim(tau.inputs[1],'default_value',[(1218,-2.703),(1226,-1.974),(1231,-1.884),\n        (1232,-1.034),(1249,-1.073),(1250,-1.652),(1277,-1.685),(1278,-2.373)])"
    ]
  ],
  "descarrega": [
    [
      "        if i%5==0:continue",
      "        if i%5==0:continue"
    ],
    [
      "else cement,3)",
      "else rail,3)"
    ],
    [
      "Perforated temporary steel sheets",
      "Temporary steel sheets with studs"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preTel13")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
