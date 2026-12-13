"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "bancs": [
    [
      "       ('leisure',(-10.617,5.745,.004),1.543,1.824,None,.711,17.72),",
      ""
    ],
    [
      "    gathering()",
      "    gathering()\n    from performance import play\n    # At frame 920 both are on the aisle marks in their own directions.\n    play(PEOPLE,(-10.544,5.667,.0019),1.654,'retirat',1.821,859,951,888.8,46.8)\n    play(PEOPLE,(12.412,9.967,.0018),-1.764,'veure',1.81,859,951,888.8,46.8)\n    from fulles import items\n    items()"
    ]
  ],
  "silenci": [
    [
      "        ('parella',12.825,8.897,2.566,1.857,868,934),",
      ""
    ],
    [
      "14.228,11.372,-2.191",
      "15.602,11.582,-1.894"
    ]
  ],
  "porfir": [
    [
      "    edge(nt,src,b.inputs['Emission Color'])",
      "    # Preserve the dark outline in the enamel, including at extreme angles.\n    if not early:\n        gamma=nd(nt,'ShaderNodeGamma',-318,-329)\n        gamma.inputs['Gamma'].default_value=1.769\n        edge(nt,src,gamma.inputs[0])\n        src=gamma.outputs[0]\n    edge(nt,src,b.inputs['Emission Color'])"
    ],
    [
      "else:e.default_value=2.491",
      "else:anim(e,'default_value',[(844,2.491),(856,1.394),(864,.976),(889,.889)])"
    ]
  ],
  "marbre": [
    [
      "    return m",
      "    if 'visit' in args:\n        # Keep grazing contact shadows at polished floor level.\n        ao=nd(nt,'ShaderNodeAmbientOcclusion',-386,-861)\n        ao.samples=4\n        ao.inputs['Distance'].default_value=.487\n        col=ps.inputs['Base Color'].links[0].from_socket\n        edge(nt,mix(nt,col,ao.outputs['Color'],'MULTIPLY',.754,596,-841),ps.inputs['Base Color'])\n    return m",
      1
    ]
  ],
  "claraboia": [
    [
      "        if late:anim(strength,'default_value',[(844,.42),(849,.446),(854,.566),(859,.812),(865,.974)])",
      "        if late and key=='Presbiteri' and 'visit' in args:\n            anim(strength,'default_value',[(844,.42),(849,.44),(854,.478),(859,.557),(865,.649),(879,.597),(897,.82)])\n        elif late:anim(strength,'default_value',[(844,.42),(849,.446),(854,.566),(859,.812),(865,.974)])"
    ]
  ],
  "dedicacio": [
    [
      "(864,.241),(875,.291),(889,.322)",
      "(864,.201),(875,.193),(889,.264)"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preFG09")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
