"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "performance": [
    [
      "            if real:q=rostres.aim(label,j,len(a['head']),q)",
      "            if real:\n                before=q.copy()\n                q=rostres.aim(label,j,len(a['head']),q)\n                pivot=V((-.0015,-.003,-.063))\n                pt=V(pt)+(before@pivot)-(q@pivot)"
    ]
  ],
  "rostres": [
    [
      "(0,1.214),(.172,1.042),(.267,.594)",
      "(0,.951),(.172,.841),(.267,.513)"
    ],
    [
      "(0,-.699),(.232,-.839),(.362,-.77)",
      "(0,-.579),(.232,-.626),(.362,-.588)"
    ]
  ],
  "guests/sastre.py": [
    [
      "M=np.where((z>.46)&(z<.574)&(w>.087)&(w<.154)&(y<-.056)&~arms,3,M)",
      "M=np.where((z1>.51)&(z1<.615)&(w>=.104)&~arms,2,M)\n M=np.where((z>.466)&(z<.56)&(w>.107)&(w<.152)&~arms,3,M)"
    ],
    [
      "M=np.where((z>.852)&(w<.014),5,M)",
      "M=np.where((z>.846)&(w<.048),5,M)\n M=np.where((z>.843)&(z<.861)&(w<.052)&(y>.015),1,M)"
    ],
    [
      ".0037*np.sin(fold)+.00198*np.sin(f2)",
      ".0029*np.sin(fold)+.00182*np.sin(f2)"
    ],
    [
      "leg=(bell+.575*knee+.347*seat)",
      "leg=(bell+.634*knee+.27*seat)"
    ],
    [
      "(.0,.032,.023,.004)",
      "(.0,.034,.025,.004)"
    ],
    [
      "(.033,.044,.026,.014)",
      "(.033,.045,.027,.014)"
    ],
    [
      "[-.6,-.19,.11,-.217,-.764,-.596,-.422,-.921]",
      "[-.67,-.44,-.21,-.43,-.938,-1.03,-.685,-.967]"
    ],
    [
      ".977,.688,.294,.008,.018,.792,.969",
      ".967,.785,.607,.128,.051,.85,.974"
    ],
    [
      "(.11,.043,.041),(.39,.039,.035)",
      "(.11,.041,.039),(.39,.038,.035)"
    ],
    [
      "E=edge*H",
      "E=edge*H\n    W+=(E-W)*.071"
    ],
    [
      ".0338+.019*t",
      ".0345+.0171*t"
    ],
    [
      "W[1]*relax+(-.478-.002*side)",
      "W[1]*relax+(-.479-.001*side)"
    ]
  ],
  "indians": [
    [
      "('Armilla','65523e')",
      "('Armilla','5b4c39')"
    ],
    [
      "('Mans','ab785e')",
      "('Mans','a77962')"
    ]
  ],
  "rebre": [
    [
      "finish('RebreD' if 'detail' in args else 'Rebre'",
      "finish('RebreUD' if 'detail' in args else 'RebreU'"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preU04")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
