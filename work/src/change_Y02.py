"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "crypt": [
    [
      "        for s in (.254,.68):\n            top=left.lerp(k,1.-cos(1.165*s))\n            top.z=blend(left.z,k.z,sin(1.165*s)/sin(1.165))-.32\n            g.rod((top.x,top.y,-10.),top,.081,'Timber',6)\n            g.beam(top- V((.6,0,.1)),top+V((.6,0,-.11)),.123,.148,'Timber')\n        rib(g,left-V((0,0,.232)),k-V((0,0,.232)),.108,'Formwork',segments=10)\n",
      "        from cindria import grade\n        grade(c,start,laid,left,right,k,main,index)\n"
    ],
    [
      "        for v in range(3):\n            g=c(start-2+v*2,drop=.103)\n            rib(g,left,k,.18 if not main else .293,CUT,v/3,(v+1)/3,7,radius2=.082)\n",
      ""
    ],
    [
      "        for j in range(5):\n            v0=j/5;v1=(j+1)/5",
      "        pieces=12 if main else 6\n        for j in range(pieces):\n            v0=j/pieces;v1=(j+1)/pieces"
    ],
    [
      "g=c(start+round(j*dt/5)",
      "g=c(start+round(j*dt/pieces)"
    ],
    [
      "    radial_roof(c,points,(0,23.5,.885),146,15,0,True)",
      "    from cindria import cierres,finished\n    cierres(cl,points)\n    radial_roof(c,points,(0,23.5,.885),146,15,0,True)"
    ],
    [
      "    for i in range(28):\n        g=c(163+(27-i)*.33,drop=.071)\n        g.sector(0,Y0,i*pi/28,(i+1)*pi/28,.001,8.46,-.014,1.504,CUT,1)\n",
      "    finished(c,cl)\n"
    ],
    [
      "    scaffold(cl,(-.13,23.5,-10),0,11.,8.367,125,144,164,2.117,False,True)",
      "    # cindria.cierres erects the centre from the crypt floor."
    ],
    [
      "    for i in range(4):\n        a=169+i*2",
      "    for i in range(2):\n        a=173+i*5"
    ],
    [
      "(-10.73,15.1+.52*i,.298),(10.13,15.134+.559*i,.292)",
      "(-8.294,15.304+.882*i,.298),(8.168,15.306+.888*i,.292)"
    ],
    [
      "9.334,3.004,.431,157",
      "9.334,3.004,.431,189"
    ],
    [
      "lo=-3.986 if up<110 else -1.77,hi=4.282",
      "lo=-3.986 if up<110 else (.897 if up>157 else -1.77),hi=4.282"
    ],
    [
      "g.make('Access, trench revetments and spoil',ci,71,184)",
      "g.make('Access, trench revetments and spoil',ci,71,187)"
    ]
  ],
  "fill": [
    [
      "    for i,(area,h) in enumerate([((-26.73,26.67,1.57,12.861),.113),((-12.726,12.69,10.97,13.063),.101),((-27.99,-20.731,11.3,23.78),.093),((20.761,27.45,11.28,23.96),.103),((12.61,23.46,11.25,14.96),.099),((-23.54,-12.61,11.28,14.96),.098)]):\n        g=Geo()\n        lift(g,area,i,.082,dusty('Site soil'),h)\n        g.make('Compact the upper surface',cat,177,187)\n",
      "    # All compaction is integral to the backfill mesh.\n"
    ],
    [
      "        g.make('Scattered fill and grit',cat,176+i%4,189+round(i*.717))",
      "        arrive=170+i%9\n        ob=g.make('Scattered fill and grit',cat,arrive,189+round(i*.717))\n        anim(ob,'location',[(arrive,(0,0,-1.19)),(arrive+2,(.046,-.044,-.087)),(arrive+3,(.058,-.097,.023))])"
    ],
    [
      "        g=Geo(at)\n        for k in range(4):\n            a=pi*(1.194+.2*k) if j==-1 else pi*(1.646+.207*k)\n            p,q=[polar(0,0,0,r,a) for r in (3.873,5.414)]\n            for x,y,z in (p,q):\n                g.rod((x,y,-8.532),(x+.043,y+.015,4.138),.099,'Timber',8)\n                g.rod((x,y,-8.451),(x,y,.514),.142,'Timber',9)\n            for level0 in range(4):\n                z=-3.31+2.072*level0\n                g.rod((p[0],p[1],z),(q[0],q[1],z+.01),.091,'Timber',7)\n                if k:\n                    for r in (3.981,4.421,4.813,5.223):\n                        g.beam(polar(0,0,z+.172,r,a-.201*pi),polar(0,0,z+.173,r,a),.374,.116,'Formwork')\n                    for r in (3.869,5.414):g.rod(polar(0,0,z,r,a-.201*pi),polar(0,0,z+2.083,r,a),.081,'Timber',7)\n                    if level0==3:\n                        g.rod(polar(0,0,z+.97,5.413,a-.201*pi),polar(0,0,z+.971,5.413,a),.055,'Timber',7)\n        g.make('Receiving deck • stair',cat,146,191)\n",
      "        from reblert import castells\n        castells(cat,at,j)\n        g=Geo(at)\n"
    ],
    [
      "    # Fill any daylight below the uneven top surface during the last two compacting passes.\n    g=Geo()\n    g.box((0,6.817,-.447),(52.846,11.325,.939),dusty('Site soil'))\n    for s in [-1,1]:\n        g.box((s*18.458,13.246,-.453),(12.077,3.105,.954),dusty('Loam'))\n        g.box((s*23.777,18.09,-.441),(5.791,11.336,.976),dusty('Site soil'))\n    g.make('Final lift • compaction',cat,178,187)\n",
      ""
    ],
    [
      "    # The toe of the earth shawl runs downhill from the edge. Vary the tipping\n    # points along the southern edge, first at the stairs then the central strip.\n    rng=np.random.default_rng(6022)\n    for idx,(x0,x1,y0,y1) in enumerate([(-27.476,27.416,1.991,12.913),(-23.51,-13.351,10.581,14.483),(13.348,23.364,10.447,14.41),(-25.875,-21.184,11.072,23.721),(21.157,25.93,11.327,23.55)]):\n        nx=round((x1-x0)*4)+1;ny=round((y1-y0)*4)+1\n        u,v=np.meshgrid(np.linspace(0,1,nx),np.linspace(0,1,ny))\n        x=x0+(x1-x0)*u\n        y=y0+(y1-y0)*v\n        hill=rough_field(x-3.184,y+7.61)\n        if idx in [0,1,2]:edge=1-v\n        else:edge=u if idx==4 else (1-u)\n        depth=np.minimum(np.minimum(u,1-u)*(x1-x0),np.minimum(v,1-v)*(y1-y0))\n        def pts(f):\n            # Sloping face settles into the trampling layer as the pit fills.\n            pct=(f-148)/29\n            t=np.minimum(1,np.maximum(0,pct))\n            inflow=np.sin(np.pi*t)**.822\n            h=rough_field(x+f*.147,y+f*.096)\n            width=.735*inflow*(.6+.47*np.sin(.42*x+.167*y+.273*f)+.291*h)\n            z=np.maximum(-10.04,np.minimum(.055,-10.24+10.31*pct+inflow*(1.921+5.215*(edge-.351)+width+1.071*hill+1.415*np.abs(x/25))))\n            z+=.183*inflow*(h+.25*hill)+.053*hill\n            return np.stack((x,y,z),-1).reshape(-1,3)\n        first=145\n        g=Geo()\n        g.verts(pts(first).tolist())\n        col=dusty('Site soil')\n        for k in range(ny-1):\n            for i in range(nx-1):\n                a=k*nx+i;g.fc((a,a+1,a+nx+1,a+nx),col,True)\n        o=g.make('Compaction and tipped earth',cat,first,187)\n        o.shape_key_add(name='Trench floor',from_mix=False)\n        for f in range(first+3,179,3):\n            key=o.shape_key_add(name='Spread %03d'%f,from_mix=False)\n            key.data.foreach_set('co',np.float32(pts(f)).ravel())\n            for tick,weight in [(f-3,0.),(f,1.)]+([(f+3,0.)] if f<178 else []):\n                key.value=weight;key.keyframe_insert(data_path='value',frame=tick)\n        for fc in o.data.shape_keys.animation_data.action.fcurves:\n            for k in fc.keyframe_points:k.interpolation='LINEAR'\n",
      "    from reblert import terra\n    terra(cat)\n"
    ]
  ],
  "milieu": [
    [
      "g.sector(0,Y0,ang0,ang0+.0485,rr0,rr1,z-.397,z+.081,'Loam',2)",
      "g.sector(0,Y0,ang0,ang0+.0485,rr0,rr1,z-.397,z+.081,dusty('Site soil'),2)"
    ],
    [
      "    # A packed path through the gate",
      "    g=Geo()\n    n=392\n    ang=np.linspace(-.071,pi+.071,n)[None,:]\n    rr=np.linspace(0.,1.,21)[:,None]\n    r=22.936+rr*(5.553+.492*np.sin(13.*ang)+.291*np.sin(29*ang))\n    x=r*np.cos(ang);y=Y0+r*np.sin(ang)\n    from furrows import rough_field\n    z=.064+.077*rough_field(x,y)+.039*rough_field(x*2.1,y*1.65)-.883*rr**8\n    g.verts(np.stack((x,y,z),-1).reshape(-1,3).tolist())\n    col=dusty('Site soil')\n    for j in range(20):\n        for i in range(n-1):\n            k=j*n+i;g.fc((k,k+n,k+n+1,k+1),col,True)\n    o=g.make('Camí • talús exterior',cat,157,187)\n    anim(o,'location',[(157,(0,0,-.415)),(165,(0,0,0))])\n    # A packed path through the gate"
    ]
  ],
  "early": [
    [
      "finish('AbsisX' if 'abside' in args else 'CriptaX'",
      "finish('AbsisY' if 'abside' in args else 'CriptaY'"
    ],
    [
      "sunlight(schedule)",
      "else:\n    from canals import marginal\n    marginal('01 • Barcelona/05   Horts particulars')\n    from brisa import breeze,silhouette\n    breeze(sc,117,185);silhouette(sc)\n    for j in [-1,1]:\n        for k in range(5):\n            g=Geo((j*7.19,26.45,0))\n            g.box((0.,(k-2)*.68,1.678),(5.33,.646,.341),'Timber')\n            g.make('Travesses per a la grua',cl,178+(j+1)+k,220,arrival=.266)\nsunlight(schedule)"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preY02")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
