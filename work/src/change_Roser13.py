"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "creu": [
    [
      "    for j,a in enumerate(circle(8)):\n        b=a+T/8.\n        g.beam(p(a,1.69)",
      "    if k=='G':\n        from descarrega import flange_g\n        flange_g(g,A,X,Y,D,H,p)\n    for j,a in enumerate(circle(8)):\n        b=a+T/8.\n        if k=='G':continue\n        g.beam(p(a,1.69)"
    ],
    [
      "'aaa7a3',.638",
      "'a3a3a4',.638"
    ],
    [
      "near=[x.lerp(centre,.026)",
      "near=[x.lerp(centre,.034)"
    ],
    [
      "inner=[x.lerp(centre,.069)+n*.0024",
      "inner=[x.lerp(centre,.077)+n*.0047"
    ]
  ],
  "bastida_alta": [
    [
      "(16,1232,1278,11)",
      "(16,1250,1278,9)"
    ]
  ],
  "culminacio": [
    [
      "    receiving(first,last)\n    for k,at in SCHEDULE.items():",
      "    receiving(first,last)\n    from descarrega import arrival\n    arrival(portion('G'),pick('G'))\n    for k,at in SCHEDULE.items():"
    ],
    [
      "            q=axis*(HALF+.208)+right*sign*1.821",
      "            if k=='G':continue\n            q=axis*(HALF+.208)+right*sign*1.821"
    ],
    [
      "for d in (.071,.494):",
      "for d in ((.056,.523) if k=='G' else (.071,.494)):"
    ],
    [
      " (1232,1,-142.213,19.834,5.431,'ffde94',.817,.233),\n (1240,1,-147.638,18.128,5.224,'ffd594',.791,.219),\n (1249,1,-153.192,16.317,5.017,'ffcf88',.764,.206),\n",
      " (1232,0,-116.213,30.834,7.431,'fff6ec',.669,.162),\n (1240,0,-122.638,30.128,7.224,'fff4eb',.671,.163),\n (1249,0,-126.192,29.317,7.017,'fff3e8',.664,.171),\n"
    ],
    [
      "    move('13b   A Glòria',[\n        (1232,-25.536,-7.152,168.368,.0,-6.721,165.031,32.021),\n        (1237,-24.327,-8.611,169.541,.0,-5.223,165.029,34.684),\n        (1242,-23.116,-10.042,170.878,.0,-3.912,165.091,37.287),\n        (1246,-21.973,-11.227,171.731,.0,-3.361,165.117,39.151),\n        (1249,-21.151,-12.012,172.376,.0,-3.022,165.147,40.312)],6.347)\n",
      "    move('13b   A Glòria',[\n        (1232,-7.271,-2.591,166.373,-.171,-6.441,165.271,16.426),\n        (1237,-6.886,-2.543,166.721,-.277,-5.726,165.197,17.774),\n        (1242,-6.271,-2.497,167.061,-.393,-4.268,164.976,19.47),\n        (1246,-5.946,-2.531,167.254,-.521,-3.793,164.801,19.991),\n        (1249,-5.711,-2.628,167.378,-.619,-3.611,164.704,20.461)],6.263)\n"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preRoser13")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
