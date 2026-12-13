"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "cota": [
    [
      "    finish(option('take','CotaA')",
      "    from pols import speed,MAP12\n    speed(MAP12,1145,1218)\n    finish(option('take','CotaA')"
    ],
    [
      "railcam,stop=7.331",
      "railcam,stop=11.049"
    ],
    [
      "(1180,2.73),(1189,2.667),(1195,2.669),(1200,2.636)",
      "(1180,2.462),(1189,2.437),(1195,2.411),(1200,2.424)"
    ],
    [
      "(1206,1,-68.921,51.739",
      "(1206,1,-52.421,46.739"
    ],
    [
      "(1211,2,-125.71,41.117,6.313",
      "(1211,2,-96.31,46.117,6.113"
    ],
    [
      "(1211,2,-96.31,46.117,6.113,'ffecd0',.85,.267)",
      "(1211,2,-96.31,46.117,6.113,'ffecd0',.85,.317),\n (1215,2,-142.31,28.217,5.713,'ffdfac',.868,.267)"
    ]
  ],
  "ajust": [
    [
      "    return rows\n@lru_cache",
      "    from peanca import liftarc\n    arc=liftarc()\n    return [q for q in rows if q[0]<=1200]+[(1200.17,*rows[next(i for i,q in enumerate(rows) if q[0]==1200)][1:])]+arc\n@lru_cache"
    ],
    [
      "    platform()\n    from factotum",
      "    from peanca import upper\n    upper(rig)\n    platform()\n    from factotum"
    ],
    [
      "XWORK,1177,1203,parent=rig",
      "XWORK,1177,1201,parent=rig"
    ]
  ],
  "peanca": [
    [
      "(1218,8.103,-8.173,17.448,-.412),(1219,6.583,-7.516,17.24,-.429)",
      "(1218,4.812,-7.728,17.824,-.473),(1219,3.682,-6.727,17.24,-.429)"
    ]
  ],
  "vora": [
    [
      "        for i in range(12):\n            g=Geo((x,y,.0));rng=Random(14512+13*l+i)",
      "        for i in range(12):\n            if first==1162 and l==1 and i==11:continue\n            g=Geo((x,y,.0));rng=Random(14512+13*l+i)"
    ],
    [
      "            publish(g,'Coronació %d.%d'%(l+1,i+1),1200.336+l*2.992+((5*i+l)%12)*.214,first,last,.693)",
      "            # Each pair follows the bearing course below. The one complete\n            # lift is tracked separately on the 710 in peanca.upper.\n            lod=[1200.86,1203.61,1207.274][l]+((i+5-l*2)%12)*[.197,.254,.248][l]+.171*cos(i*2.913+l)\n            if i==11 and l==2:lod=1209.286\n            publish(g,'Coronació %d.%d'%(l+1,i+1),lod,first,last,.084)"
    ],
    [
      "    if at>=first:\n        anim(o,",
      "    if at>=first:\n        if tag.startswith('Coronació'):\n            show(o,round(at))\n            return o\n        anim(o,"
    ],
    [
      "1208.428+(i*5%8)*.366",
      "1209.614+(i*5%8)*.341"
    ],
    [
      "1210.616+(i*5%8)*.537",
      "1211.417+(i*5%8)*.437"
    ]
  ],
  "cimboris": [
    [
      ".141 if k%3==1 else .219,.00281,.671,.237,.00157",
      ".259 if k%3==1 else .347,.00447,.711,.332,.00249"
    ],
    [
      "(2.51,2.3,16.414+.719*k)",
      "(4.33,4.57,9.671+.37*k)"
    ],
    [
      "edge(nt,mix(nt,base,tint,'MULTIPLY',.477,694,216),ps.inputs['Base Color'])",
      "veins=mix(nt,base,tint,'MULTIPLY',.232,587,216)\n        flecks=noise(nt,co,142.73,-669,-1001,2.6,.692,.277)\n        fossil=ramp(nt,flecks,[(.211,(.17,.135,.12)),(.316,(.32,.28,.24)),(.422,(.987,.91,.86)),(.637,(1.14,1.09,1.06)),(.771,(1.982,1.919,1.81))],-447,-1046)\n        pore=nd(nt,'ShaderNodeBump',671,-318)\n        pore.inputs['Strength'].default_value=.713\n        pore.inputs['Distance'].default_value=.00253\n        edge(nt,fossil,pore.inputs['Height'])\n        edge(nt,ps.inputs['Normal'].links[0].from_socket,pore.inputs['Normal'])\n        edge(nt,pore.outputs['Normal'],ps.inputs['Normal'])\n        edge(nt,mix(nt,veins,fossil,'MULTIPLY',.683,712,386),ps.inputs['Base Color'])"
    ],
    [
      "slip=min(.0039/dz,(t-b)*.11)",
      "slip=min((.00396+.0017*sin(count*2.677+j*.771) if heroBack else .0039)/dz,(t-b)*.11)"
    ],
    [
      "rng.choice(mats) if rng.random()<.28 else m",
      "rng.choice(mats) if rng.random()<(.717 if heroBack else .28) else m"
    ]
  ],
  "rustic": [
    [
      "hero=(k=='M' and j==6 and i==2)",
      "hero=(k=='M' and j==6 and i==2) or (k=='X' and j in (10,11) and i in (7,8,9) and detail)"
    ],
    [
      "back.append(pt(u,t,depth-rng.uniform(.0001,.0016)))",
      "worn=rng.uniform(.0005,.0024)+(.0 if rng.random()<.921 else rng.uniform(.0025,.0081))\n            back.append(pt(u+rng.uniform(-.0014,.0014),t+rng.uniform(-.00043,.00043),depth-worn))"
    ],
    [
      "p=V(v).lerp(centre,.043)",
      "p=V(v).lerp(centre,rng.uniform(.009,.026))"
    ],
    [
      "p.y+=rng.uniform(.0003,.0012)",
      "p.y+=rng.uniform(.0014,.0031)"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preAncora12")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
