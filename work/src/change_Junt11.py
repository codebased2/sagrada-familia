"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "cimboris": [
    [
      "TIME['A'][11:]=[1117.,1122.,1128.,1131.,1138.,1144.]",
      "TIME['A'][10:]=[1114.,1117.,1122.,1128.,1131.,1138.,1144.]"
    ],
    [
      "TIME['J'][11:]=[1119.,1125.,1131.,1135.,1141.,1145.]",
      "TIME['J'][10:]=[1116.,1119.,1125.,1131.,1135.,1141.,1145.]"
    ],
    [
      "None if not on else round(when-.394)",
      "None if not on else ceil(when-.00001)"
    ],
    [
      "anim(ob,'location',[(when-.944,V(p)+z*.706+drift*.040),(when-.438,V(p)+z*.241),(when-.087,V(p)+z*.023),(when,V(p))])",
      "at=ceil(when-.00001)\n                    # Masons adjust the small bedding shims off-shutter. Cells in\n                    # the wide timelapse are photographed after the crane leaves.\n                    # Hero loads remain connected to their winch on every frame.\n                    anim(ob,'location',[(at-.595,V(p)+z*.074+drift*.003),(at-.336,V(p)+z*.012),(at-.211,V(p))])"
    ]
  ],
  "manto": [
    [
      "(1104,.006),(1105,.013),(1106,.142+j*.018),(1107,.344+j*.038),(1109,.524+j*.077),(1115,.646+j*.098)",
      "(1104,.006),(1107,.016),(1108,.083+j*.009),(1109,.236+j*.024),(1111,.512+j*.049),(1115,.662+j*.078)"
    ]
  ],
  "estel": [
    [
      "1100,2,-170.,10.137,3.646,'ffa356',1.289,.169",
      "1100,2,-170.,11.637,3.961,'ffa65b',1.289,.191"
    ],
    [
      "1104,4,-175.,2.226,.131,'f78458',2.001,.047",
      "1104,2,-174.,6.726,1.431,'f7915b',1.473,.128"
    ],
    [
      "1106,4,-176.,.843,.015,'eb6840',2.439,.013",
      "1108,4,-176.,1.643,.043,'ef7f4b',2.282,.045"
    ],
    [
      "1115,4,-177.,.219,.008,'ec673d',2.463,.009",
      "1115,4,-177.,.561,.013,'ec673d',2.463,.024"
    ]
  ],
  "llums": [
    [
      "(1101,.107),(1103,.463),(1105,.887),(1106,.966),(1115,1.)",
      "(1101,.037),(1103,.109),(1105,.392),(1107,.677),(1110,.938),(1115,1.)"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preJunt11")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
