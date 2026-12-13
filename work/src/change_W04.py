"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "registre": [
    [
      "selection=self.f[pick];m0=self.m[pick]",
      "detail=getattr(self,'fitted',None)\n        if detail is None:\n            selection=self.f[pick];m0=self.m[pick]\n        else:\n            selection=detail['f'][pick].reshape(-1,3);m0=np.repeat(self.m[pick],4)\n            v=detail['v']"
    ],
    [
      "uv=self.uv[selection.reshape(-1)]",
      "uv=(self.uv if detail is None else detail['uv'])[selection.reshape(-1)]"
    ],
    [
      "ul.data.foreach_set('uv',np.ascontiguousarray(uv,dtype='f').ravel())",
      "ul.data.foreach_set('uv',np.ascontiguousarray(uv,dtype='f').ravel())\n            if detail is not None:\n                for channel in ('high','low'):\n                    tex=detail[channel][p]\n                    u2=me.uv_layers.new(name='Pedra '+channel,do_init=False)\n                    u2.data.foreach_set('uv',np.ascontiguousarray(tex[f,:2],dtype='f').ravel())\n                    attr=me.attributes.new('Relleu '+channel,'FLOAT','POINT')\n                    attr.data.foreach_set('value',np.ascontiguousarray(tex[:,2],dtype='f'))\n                me.uv_layers.active_index=0\n                me.uv_layers[0].active_render=True"
    ]
  ],
  "campanes": [
    [
      "j-.294,z+4.823,-.768",
      "j-.392,z+4.823,-.687"
    ],
    [
      "j+.292,z+4.823,-.768",
      "j+.393,z+4.823,-.686"
    ],
    [
      "z+4.824,-.767",
      "z+4.841,-.687"
    ],
    [
      "inner=max(.416,outer-1.37)",
      "inner=max(.341,outer-1.37)"
    ],
    [
      "a,a+self.step*.257,inner,outer,z-.187,z+.028",
      "a,a+self.step*.267,inner,outer+.183,z-.194,z+.028"
    ],
    [
      "if self.quick:continue\n            tip=polar",
      "if i%4==0:\n                # Cantilever the stair off the central pier and bury a toe in the jamb.\n                p=polar(0,0,z-.149,.204,a)\n                q=polar(0,0,z-.109,outer-.051,a)\n                g.beam(p,q,.176,.169,OCC)\n            if self.quick:continue\n            tip=polar"
    ]
  ],
  "nascut": [
    [
      "from registre import Survey",
      "from registre import Survey\nfrom rosassa import sgraffito"
    ],
    [
      "r=Survey('natal')",
      "r=Survey('natal')\n    r.fitted=dict(np.load(BASE/'surf/portals/fitted.npz'))"
    ],
    [
      "mortar(mm,frame)",
      "mortar(mm,frame)\n    sgraffito(mm)"
    ]
  ],
  "portview": [
    [
      "finish('PortV',",
      "finish('PortW',"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preW04")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
