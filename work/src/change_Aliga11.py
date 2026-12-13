"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "tetramorf": [
    [
      "def tassos():",
      "def recesses(m,d,amount):\n    # Cavity effect in the light concrete, strongest in tooling and joints.\n    n=m.node_tree\n    if n.nodes.get('Tall de les ales'):return m\n    bs=n.nodes.get('Principled BSDF')\n    occ=nd(n,'ShaderNodeAmbientOcclusion',474,918)\n    occ.name='Tall de les ales';occ.inputs['Distance'].default_value=d;occ.samples=5\n    occ.only_local=True\n    base=bs.inputs['Base Color'].links[0].from_socket\n    col=mix(n,base,occ.outputs['Color'],'MULTIPLY',amount,689,735)\n    edge(n,col,bs.inputs['Base Color'])\n    return m\n@lru_cache(None)\ndef tassos():"
    ],
    [
      "'f0eeee','grey_plaster_02',1.651,.176,.0032,.428,.137,.00071",
      "'e8e7e4','grey_plaster_02',1.371,.298,.0054,.462,.23,.0011"
    ],
    [
      ".default_value=.063\n    return m",
      ".default_value=.038\n    return recesses(m,.417,.549)"
    ],
    [
      "'efeeea','grey_plaster_02',1.394,.126,.002,.548,.13,.00051)",
      "'eae9e3','grey_plaster_02',1.394,.274,.004,.562,.213,.001)\n    recesses(white,.302,.376)"
    ],
    [
      "'A':(1146,1149,1151,1154,1156,1161),'J':(1147,1152,1153,1155,1158,1162)",
      "'A':(1145,1145,1145,1145,1145,1159),'J':(1145,1145,1145,1145,1154,1162)"
    ],
    [
      "    start=CAL[k][0]-4;end=CAL[k][-1]",
      "    start=CAL[k][0]-4;end=CAL[k][-1]"
    ],
    [
      "        g=Geo((x,y,z),a)\n        frame=start+j-1\n        finish=end-j//2",
      "        frame=start+j-1\n        finish=end-j//2"
    ],
    [
      "            c=b+T/12\n            clip=.006",
      "            g=Geo((x,y,z),a)\n            c=b+T/12\n            clip=.006"
    ],
    [
      "        g.make(PARTS[k]+' • cistella %d'%(j+1),DECK,frame,finish)",
      "            # A drum is struck in four staggered sections. Clear access\n            # below the last figure before taking down the lower decks.\n            bay=(i+3+int(k=='A')*5)%12\n            leave=end-j-(bay//4)\n            if k=='J':leave=max(1157,leave)\n            if k=='K':leave=max(1145,leave)\n            if k=='L':leave=max(1128,leave)\n            g.make(PARTS[k]+' • cistella %d.%d'%(j+1,i+1),DECK,frame,leave)"
    ],
    [
      "        x,y=XY[k];a=azimuth(k)\n        for t,kind,h",
      "        if k in 'AJ':continue\n        x,y=XY[k];a=azimuth(k)\n        for t,kind,h"
    ],
    [
      "    life=span(at) if tag!='Al·leluia' else 1",
      "    # This cut skips July to 27 September, including Matthew's figure.\n    if k in 'AJ':\n        o=g.make(PARTS[k]+' • '+tag,cat,None if first>=1145 else 1145)\n        o.location=(x,y,BASE_EV);o.rotation_euler.z=a\n        return o\n    life=span(at) if tag!='Al·leluia' else 1"
    ],
    [
      "s*1.552,d*1.242,3.31-.218*d",
      "s*1.371,d*1.307,3.39-.218*d"
    ],
    [
      ".351*fall*s,.471*fall*d,.016*fall",
      ".218*fall*s,.322*fall*d,-.073*fall"
    ],
    [
      ".274*s,.591*d,.931",
      ".191*s,.507*d,.412"
    ],
    [
      ".291*fall*s,-.257*fall*d,.318*slip",
      ".177*fall*s,-.213*fall*d,.119*slip"
    ],
    [
      "(1142,-.362,1.,.0),(1143,.739,.861,.721)",
      "(1142,-.362,.856,.169),(1143,.739,.523,.823)"
    ],
    [
      "        if k=='K':lion(g,hook,first,last)\n        else:staged",
      "        if k=='K':lion(g,hook,first,last)\n        elif k=='J':\n            from aliga import wingload\n            wingload(g,hook,first,last)\n        else:staged"
    ]
  ],
  "viatge": [
    [
      "    from tetramorf import lio,petites",
      "    from tetramorf import lio,petites\n    from aliga import traj"
    ],
    [
      "(1158,10.916,-11.41,141.226,6.314),(1159,5.793,-4.693,141.448,6.412),(1160,1.892,-5.548,139.28,6.511),(1161,-4.448,-3.522,138.87,6.605),(1162,-6.225,-1.292,141.804,6.717)",
      "(1159,5.793,-4.693,141.448,.412),(1160,1.892,-5.548,139.28,.511),(1161,-4.448,-3.522,138.87,.605),(1162,-6.225,-1.292,141.804,.717)"
    ],
    [
      "path=sorted(path+petites()+[q for q in lio() if q[0]>1131]+[(1132.43,-21.789,9.884,145.141,3.671)])",
      "path=sorted(path+petites()+[q for q in lio() if q[0]>1131]+[(1132.43,-21.789,9.884,145.141,3.671),(1144.227,*lio()[-1][1:])]+traj())"
    ]
  ],
  "cimboris": [
    [
      "    if k=='X' and j==11:",
      "    if k=='X' and j==9:return 1155.08+.523*((i-1)%12)\n    if k=='X' and j==11:",
      1
    ]
  ],
  "estel": [
    [
      "1145,-53.492,-51.687,139.712,-3.668,-6.732,121.123,32.287",
      "1145,38.236,-58.339,139.292,7.617,-9.927,127.376,34.415"
    ],
    [
      "1150,-37.716,-61.271,137.851,-2.347,-6.681,122.313,33.982",
      "1150,28.792,-63.741,136.313,5.271,-9.311,126.216,35.916"
    ],
    [
      "1156,-12.783,-71.214,130.584,-.312,-7.381,123.863,36.116",
      "1156,13.847,-70.246,131.937,1.748,-7.813,123.936,36.781"
    ],
    [
      "1161,11.616,-76.116,123.83,.419,-6.894,123.798,37.73",
      "1161,2.113,-75.013,128.113,.312,-6.894,123.798,37.172"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preAliga11")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
