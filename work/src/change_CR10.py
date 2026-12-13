"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "claraboia": [
    [
      "if late:\n        newdrum=",
      "if late:\n        # Underside of the pitched cantoria and window trim rebuilt from sections.\n        sides&=~((X>15.921)&(z<16.847))\n        newdrum="
    ]
  ],
  "vidre": [
    [
      "def lampglass(name,file=None,tint='efe7cc',power=2.1,saturation=1.04,trans=.754,phase=0):",
      "def lampglass(name,file=None,tint='efe7cc',power=2.1,saturation=1.04,trans=.754,phase=0,hue=.5,rich=False):"
    ],
    [
      "hs.inputs['Value'].default_value=1.287\n        col=hs.outputs[0]",
      "hs.inputs['Value'].default_value=1.011 if rich else 1.287\n        hs.inputs['Hue'].default_value=hue\n        col=hs.outputs[0]\n        if rich:\n            gam=nd(nt,'ShaderNodeGamma',-742,-134)\n            gam.inputs['Gamma'].default_value=1.224\n            edge(nt,col,gam.inputs[0]);col=gam.outputs[0]"
    ],
    [
      "edge(nt,path.outputs['Is Camera Ray'],comb.inputs[0])",
      "ray=path.outputs['Is Camera Ray']\n    if rich:\n        w=nd(nt,'ShaderNodeMath',-142,741);w.operation='MAXIMUM'\n        edge(nt,ray,w.inputs[0]);edge(nt,path.outputs['Is Glossy Ray'],w.inputs[1])\n        ray=w.outputs[0]\n    edge(nt,ray,comb.inputs[0])"
    ],
    [
      "def baymesh(sign,variant=0,subset=0):",
      "def baymesh(sign,variant=0,subset=0,relief=False):"
    ],
    [
      "A=np.load(BASE/'photography'/f'{key}_lights.npz')\n    glass=lampglass",
      "A=np.load(BASE/'photography'/(key+('_relief.npz' if relief else '_lights.npz')))\n    if relief:\n        off=([.496,.478,.502,.543,.598] if not cold else [.5,.531,.491,.476,.416])[variant]\n        glass=lampglass(key+' • encaix '+str(variant),BASE/'photography/raw'/('197452338.jpg' if cold else '197452848.jpg'),\n                   power=(1.612 if cold else 1.224)*[1.246,.882,1.,1.352,1.153][variant],trans=.729,phase=857+((4-variant)%4)*15+(0 if cold else 11),saturation=1.114,hue=off,rich=True)\n    else:glass=lampglass"
    ],
    [
      "for m in [M('Ochre'),M('Bronze'),glass,glass]:me.materials.append(m)",
      "from porfir import ivori\n    for m in [ivori() if relief else M('Ochre'),M('Bronze'),glass,glass]:me.materials.append(m)"
    ],
    [
      "def stained(cat,point,angle,sign,index=0,begin=1,subset=0):",
      "def stained(cat,point,angle,sign,index=0,begin=1,subset=0,relief=False):"
    ],
    [
      "baymesh(sign,index%3,subset),cat)",
      "baymesh(sign,index if relief else index%3,subset,relief),cat)"
    ],
    [
      "            windowframe(g,False)\n            g=c(altell(s,j),base,rot)\n            choir(g,depth=-6.791)\n            g.box((0.,-3.486,14.578),(7.5,6.626,.823),LIT)\n            point=(base[0],y,1.621)",
      "            if inside:\n                from rosetons import SILL,interiorframe,pendentive\n                interiorframe(g,j,s)\n                g=c(altell(s,j),base,rot)\n                pendentive(g,j)\n            else:\n                windowframe(g,False)\n                g=c(altell(s,j),base,rot)\n                choir(g,depth=-6.791)\n                g.box((0.,-3.486,14.578),(7.5,6.626,.823),LIT)\n            point=(base[0],y,SILL if inside else 1.621)"
    ],
    [
      "else:stained(WINDOWS,point,rot,s,j,1,0)",
      "else:stained(WINDOWS,point,rot,s,j,1,0,inside)"
    ]
  ],
  "colors": [
    [
      "219. if s<0 else 185.,'ff773a' if s<0 else '325fc3'",
      "62. if s<0 else 127.,'ffae62' if s<0 else '325fc3'"
    ],
    [
      "331.379,'ffdab8' if s<0 else 'e2edff'",
      "411.379,'cbd7ff' if s<0 else 'b5d3ff'"
    ],
    [
      "1424.117,'e6ebff'",
      "2314.117,'a1bafd'"
    ],
    [
      ".exposure=.639",
      ".exposure=.018"
    ],
    [
      "27.433,'ffe6c3'",
      "19.313,'fff0d4'"
    ],
    [
      "27.423,'ffe6c3'",
      "19.309,'fff0d4'"
    ],
    [
      "atmosphere(glow=.173,interior=True)",
      "atmosphere(glow=.076,interior=True)"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preCR10")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
