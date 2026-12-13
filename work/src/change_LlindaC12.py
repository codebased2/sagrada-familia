"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "cimboris": [
    [
      "def stonework(k,j,i,detail=False):",
      "@lru_cache(None)\ndef backs():\n    # Honed inside face. A complete texture with small fossils has no other\n    # blocks, stones or joints printed on it. The unit selection, dip and\n    # bedding differ from course to course.\n    skins=[]\n    for k,c in enumerate(['c7b297','b7a087','b8a68e','c1af9c','d3c6ae','ad9982','cbb191','baa28a','b4a895','bb9f83','b19a84','d4be9f']):\n        mp=['rock_face_03','sandstone_cracks','grey_plaster_02'][k%3]\n        m=pbr('Revers • pedra serra %02d'%k,c,mp,1.058+.0893*(k%5),.141 if k%3==1 else .219,.00281,.671,.237,.00157)\n        nt=m.node_tree;ps=nt.nodes.get('Principled BSDF')\n        co=nd(nt,'ShaderNodeTexCoord',-2185,771).outputs['Object']\n        sediment=nd(nt,'ShaderNodeMapping',-1996,774);edge(nt,co,sediment.inputs[0])\n        sediment.inputs['Location'].default_value=(k*.218,k*.712,k*.362)\n        sediment.inputs['Rotation'].default_value=(.041,.037*(k%7-3),.0)\n        sediment.inputs['Scale'].default_value=(2.51,2.3,16.414+.719*k)\n        vein=noise(nt,sediment.outputs['Vector'],1.36,-1751,703,4.33,.68,.216)\n        tint=ramp(nt,vein,[(.134,(.291,.216,.136)),(.364,(.636,.559,.443)),(.491,(.818,.777,.723)),(.53,(1.135,1.065,1.001)),(.701,(.674,.62,.6)),(.818,(.473,.347,.291))],-1506,736)\n        base=ps.inputs['Base Color'].links[0].from_socket\n        edge(nt,mix(nt,base,tint,'MULTIPLY',.477,694,216),ps.inputs['Base Color'])\n        skins.append(m)\n    return tuple(skins)\ndef stonework(k,j,i,detail=False):"
    ],
    [
      "    mats=stones();cols=arris(k)",
      "    heroBack=(k=='X' and j>=9 and detail)\n    mats=backs() if heroBack else stones();cols=arris(k)"
    ],
    [
      "            front=g0+rng.uniform(-.0018,.0018)",
      "            front=g0+rng.uniform(-.0018,.0018)\n            if heroBack:\n                # Inset pointing behind vertical joints and just inside the\n                # dressed reveal. Bridge every longitudinal slit. The interior\n                # is opaque at all angles, even along the tangent of the stone.\n                margin=.0043\n                a=max(.0,b-.0021);u=min(1.,t+.0021)\n                g.panel([pt(x0-margin,a,depth-.0284),pt(x1+margin,a,depth-.0284),\n                    pt(y1+margin,u,depth-.0284),pt(y0-margin,u,depth-.0284)],'796a58')\n                if part in [0,3]:\n                    sign=1 if part else -1\n                    g.panel([pt(v*sign,w,depth-.074)for v,w in [(.864,a),(1.018,a),(1.018,u),(.864,u)]],'7c5540')"
    ],
    [
      ".009,.012),pt(y,b-.009,.012),pt(y,b+.009,.012),pt(h,b+.009,.012)",
      ".009,.012),pt(y,b-.009,.012),pt(y,b+.009,.012),pt(h,b+.009,.012)"
    ]
  ],
  "rustic": [
    [
      "    back=[(x,y+depth-.013,z) for x,y,z in border]",
      "    if k=='X' and j>=9 and detail:\n        # Back of a panel is sawn flat. The face has a shallow fall into\n        # the perimeter, with millimetre chisel nicks along the joint.\n        back=[]\n        for x,y,z in border:\n            t=1.+z/dz\n            W=radial(k,HEIGHT[k][j]+dz*t)[2]\n            u=x/W\n            back.append(pt(u,t,depth-rng.uniform(.0001,.0016)))\n        centre=V(pt(.25*(x0+x1+y0+y1),.5*(t+b) if False else\n                    1.+.5*(border[0][2]+border[iz+ix][2])/dz,depth))\n        centre.z=.5*(min(q[2] for q in back)+max(q[2] for q in back))\n        inner=[]\n        for v in back:\n            p=V(v).lerp(centre,.043)\n            p.y+=rng.uniform(.0003,.0012)\n            inner.append(p)\n        for a,b,c in zip(back[-1:]+back[:-1],back,range(len(back))):\n            g.panel([b,a,inner[c-1],inner[c]],m)\n            g.panel([inner[c],inner[c-1],centre],m)\n    else:back=[(x,y+depth-.013,z) for x,y,z in border]"
    ],
    [
      ".5*(t+b) if False else\n                    1.+.5*(border[0][2]+border[iz+ix][2])/dz",
      "1.+.5*(border[0][2]+border[iz+ix][2])/dz"
    ],
    [
      "    g.panel(back[::-1],m)",
      "    if not(k=='X' and j>=9 and detail):g.panel(back[::-1],m)"
    ]
  ],
  "ajust": [
    [
      "'293544' if blue else '343a3c','252a31' if blue else '1e2427','232d39' if blue else '292829'",
      "'283544' if blue else '63574e','25303a' if blue else '373537','2b3947' if blue else '565457'"
    ],
    [
      "'c5362b' if blue else 'ce5419'",
      "'bd3124' if blue else 'e87423'"
    ],
    [
      "(.151,'151520'),(.467,tint),(.629,tint),(.823,'c0bdb3')",
      "(.167,'151520'),(.429,tint),(.565,tint),(.723,'b09e87')"
    ],
    [
      "hat(g,False,sign)",
      "hat(g,sign<0,sign)"
    ],
    [
      ".00718,'Steel'",
      ".00518,'Steel'"
    ],
    [
      "'d59c63',.61",
      "'b89051',.67"
    ],
    [
      "            look=Matrix",
      "            if sign<0:\n                yaw+=prop(frame,[(1179,.213),(1185,.317),(1188,-.313),(1192,-.427),(1197,.093),(1202,.182)])\n                gaze+=prop(frame,[(1179,-.113),(1189,-.196),(1193,-.056),(1197,.168),(1201,-.127)])\n            look=Matrix"
    ],
    [
      "(.091,.146,.011),white if j in (0,4) else iron",
      "(.073,.141,.009),rail if j in (0,4) else iron"
    ],
    [
      "g.box((xx,.134,.99)",
      "g.box((xx,.077,.991)"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preLlindaC12")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
