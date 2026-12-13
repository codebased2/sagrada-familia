"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "soltaW": [
    [
      "('N',1242,1248),('P',1251,1257),('M',1260,1266)",
      "('N',1242,1248),('P',1251,1256.35),('M',1258.65,1265.45)"
    ],
    [
      "for n,*row in data:track.append((a+n,*approach(*row)))",
      "if k=='P':\n                data=[(0,5.94,-3.18,5.29,-.194),(1,4.036,-2.145,4.516,-.145),(2,1.995,-.912,3.081,-.08),(3,.673,-.345,1.382,-.045),(4,.258,-.116,.452,-.019),(5,.065,-.021,.088,-.009),(6,0,0,0,0)]\n            if k=='M':\n                data=[(0,distance,2.489,4.87,.165),(1,5.437,1.094,4.28,.105),(2,3.559,.386,3.242,.046),(3,1.497,.183,1.928,.023),(4,.518,.056,.774,.01),(5,.156,.023,.166,.004),(6,0,0,0,0)]\n            for n,*row in data:track.append((a+n*(b-a)/6.,*approach(*row)))\n        if k=='M':\n            for dt,z in [(.265,0.),(.763,-.071),(1.26,-.277),(1.623,-.335),(1.734,-.331)]:\n                track.append((b+dt,c.x,c.y,c.z+z,0.))\n            return track"
    ],
    [
      "active(tie,a-.216,b+.24)",
      "active(tie,a-.216,b+(1.619 if k=='M' else .24))\n        if k=='M':\n            import bmesh\n            m=tie.data\n            bm=bmesh.new();bm.from_mesh(m)\n            edges=[e for e in bm.edges if e.calc_length()>5.]\n            assert len(edges)>12\n            bmesh.ops.subdivide_edges(bm,edges=edges,cuts=12,use_grid_fill=True)\n            bm.to_mesh(m);bm.free()\n            base=tie.shape_key_add(name='Sota càrrega')\n            relax=tie.shape_key_add(name='Eslingues alliberades')\n            axis,right,_,_=AXES[k]\n            # Each pair of studs stays on the ceramic skin as the tackle pays out.\n            for v in relax.data:\n                r=v.co.dot(right)\n                h=max(0.,min(1.,(-v.co.z-.24)/7.18))\n                direction=1. if r>.0 else -1.\n                v.co+=ZZ*(.335*h)+right*(direction*.832*sin(pi*h))\n            anim(relax,'value',[(b+.265,0.),(b+.763,.21194),(b+1.26,.826866),(b+1.623,1.)])\n            print('Webbing',len(m.vertices),'vertices',len(edges),'strips')"
    ],
    [
      "finish(option('take','CreuU'),",
      "assert 'norender' in args\nfinish(option('take','CreuW'),"
    ]
  ],
  "farm/harvest.py": [
    [
      "FQ05 FJ05'.split()",
      "FQ05 FJ05 FX13'.split()"
    ],
    [
      "FL08 FC05 FP04'.split()",
      "FL08 FC05 FP04 FG14 FK14'.split()"
    ],
    [
      "FJ05 EN08",
      "FJ05 FX13 EN08"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preSoltaW")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
