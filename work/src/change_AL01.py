"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "detail": [
    [
      "    edge=.021",
      "    edge=.0085"
    ],
    [
      "tool-.94*nicks",
      "tool-.443*nicks"
    ],
    [
      "    g=Geo()\n    limestone(g,(0,0,.308),(1.37,.78,.616),m,.0065)\n    lifted=empty('Sling and ashlar • 1882',cat)\n    stone=g.make('Footing ashlar • hand-broken arrises',cat,parent=lifted)\n",
      "    from daurat import llosa\n    lifted=empty('Sling and ashlar • 1882',cat)\n    stone=llosa(cat,lifted,m)\n"
    ],
    [
      "(53,(0,0,.096)),(55,(0,0,.099)),(60,(0,0,.096))",
      "(51,(.0002,.0004,.1019)),(53,(0,0,.09666)),(55,(0,0,.09641)),(60,(0,0,.096))"
    ],
    [
      "(49,(0,.0017,.004)),(53,(0,0,0))",
      "(49,(-.0019,.0024,.004)),(52,(-.00095,.00112,.00065)),(54,(.0,-.00018,.00026)),(57,(0,0,0))"
    ]
  ],
  "cordage": [
    [
      "    timber=pbr('Roures • worn wedges','775b41','medieval_wood',.267,.547,.00368,.846,.851,.0017)\n    nt=timber.node_tree;bs=nt.nodes.get('Principled BSDF')\n    co=next(n for n in nt.nodes if n.type=='TEX_COORD').outputs['Object']\n    s=nd(nt,'ShaderNodeVectorMath',-852,1281);s.operation='MULTIPLY'\n    s.inputs[1].default_value=(11.21,.486,8.54);edge(nt,co,s.inputs[0])\n    dents=noise(nt,s.outputs[0],9.467,-612,1243,5,.614,.21)\n    med=ramp(nt,dents,[(.277,(.137,.119,.078)),(.447,(.676,.577,.491)),(.681,(1.471,1.255,1.033))],-384,1180)\n    orig=bs.inputs['Base Color'].links[0].from_socket\n    edge(nt,mix(nt,orig,med,'MULTIPLY',.881,161,1288),bs.inputs['Base Color'])\n    ring=pbr('End grain • checked','826045','medieval_wood',.253,.432,.003,.912,.6,.001)\n    nt=ring.node_tree;bs=nt.nodes.get('Principled BSDF')\n    co=next(n for n in nt.nodes if n.type=='TEX_COORD').outputs['Object']\n    sep=nd(nt,'ShaderNodeVectorMath',-1042,1527);sep.operation='MULTIPLY';sep.inputs[1].default_value=(1,0,1.)\n    edge(nt,co,sep.inputs[0]);wave=nd(nt,'ShaderNodeTexWave',-754,1439)\n    wave.wave_type='RINGS';wave.rings_direction='Y';wave.inputs['Scale'].default_value=16.127\n    wave.inputs['Distortion'].default_value=3.138;wave.inputs['Detail'].default_value=5\n    wave.inputs['Detail Scale'].default_value=1.249\n    absolute=nd(nt,'ShaderNodeVectorMath',-1032,1745);absolute.operation='ABSOLUTE'\n    edge(nt,sep.outputs[0],absolute.inputs[0])\n    off=nd(nt,'ShaderNodeVectorMath',-825,1791);off.operation='ADD'\n    off.inputs[1].default_value=(-.515,0,.058);edge(nt,absolute.outputs[0],off.inputs[0])\n    edge(nt,off.outputs[0],wave.inputs[0])\n    val=ramp(nt,wave.outputs['Fac'],[(.054,(.479,.372,.317)),(.263,(.806,.691,.591)),(.711,(1.151,1.038,.962))],-455,1452)\n    orig=bs.inputs['Base Color'].links[0].from_socket\n    edge(nt,mix(nt,orig,val,'MULTIPLY',.73,338,1258),bs.inputs['Base Color'])\n    for j in [-1,1]:\n",
      "    from daurat import board,check\n    for j in [-1,1]:\n        timber=ring=board(j)\n"
    ],
    [
      "        g.strip(run,timber,caps=False)",
      "        check(g,timber,j)\n        g.strip(run,timber,caps=False)"
    ],
    [
      ".default_value=.172",
      ".default_value=.096"
    ],
    [
      ".default_value=.075",
      ".default_value=.043"
    ],
    [
      ".default_value=.821",
      ".default_value=.891"
    ],
    [
      ".505+.021*sin(75*d+s)",
      ".493+.034*sin(75*d+s)+.014*cos(23.81*d+3.22*s)"
    ],
    [
      ".392+.014*sin(139.6*d+2*k)+rng.uniform(-.008,.008)",
      ".394+.027*sin(139.6*d+2*k)+.013*sin(52.11*d+k)+rng.uniform(-.014,.014)"
    ],
    [
      ".962+.062*sin(63.5*d+k)+rng.random()*.049",
      ".968+.113*sin(63.5*d+k)+.061*cos(23.56*d+phase)+rng.random()*.056"
    ],
    [
      "if rng.random()<.037 and",
      "if rng.random()<.054 and"
    ],
    [
      "ease((.032-z)/.064)*ease((.414-abs(y))/.078)",
      "ease((.053-z)/.099)*ease((.449-abs(y))/.077)"
    ],
    [
      "(1+.133*g0),y,z-(z+.026)*g0*.201",
      "(1+.272*g0),y,z-(z+.022)*g0*.337"
    ],
    [
      "        edge(nt,mix(nt,grit,srgb(col),'MULTIPLY',1.,68,506),p.inputs['Base Color'])",
      "        fiber=mix(nt,grit,srgb(col),'MULTIPLY',1.,68,506)\n        sep=nd(nt,'ShaderNodeSeparateXYZ',-1035,-837)\n        edge(nt,co,sep.inputs[0])\n        salt=ramp(nt,sep.outputs['Z'],[(.001,(.431,.431,.431)),(.091,(.0,.0,.0)),(.547,(0.,0.,0.)),(.606,(.28,.28,.28)),(.657,(.0,.0,.0))],-774,-857)\n        loose=mix(nt,salt,hi,'MULTIPLY',.723,-294,-791)\n        edge(nt,mix(nt,fiber,srgb('c9b49c'),'MIX',loose,347,418),p.inputs['Base Color'])"
    ]
  ],
  "joint": [
    [
      "    me.materials.append(m)\n    me.polygons",
      "    nt=m.node_tree;bs=nt.nodes['Principled BSDF']\n    bs.inputs['Specular IOR Level'].default_value=.431\n    damp=nd(nt,'ShaderNodeAttribute',-744,1264);damp.attribute_name='Water'\n    col=bs.inputs['Base Color'].links[0].from_socket\n    tone=ramp(nt,damp.outputs['Fac'],[(0.,(.95,.936,.903)),(.42,(.82,.763,.721)),(1.,(.532,.512,.487))],-435,1174)\n    edge(nt,mix(nt,col,tone,'MULTIPLY',.925,142,1141),bs.inputs['Base Color'])\n    edge(nt,ramp(nt,damp.outputs['Fac'],[(0.,(.536,)*3),(1.,(.268,)*3)],-342,1491),bs.inputs['Roughness'])\n    x,y,z=v.copy().T\n    wet=soft(-y,.318,.471)*soft(z,.019,.084)*(.676+.204*np.sin(x*74)+.112*np.sin(117.*z-21.*x))\n    me.attributes.new('Water','FLOAT','POINT').data.foreach_set('value',wet.astype('f'))\n    me.materials.append(m)\n    me.polygons"
    ],
    [
      "    key.data.foreach_set('co',v.ravel())",
      "    # Let the tongue of lime onto the two removals, then roll its front over\n    # under its own weight. The close end remains irregularly patched.\n    tongue=soft(-y,.318,.421)*soft(z,.026,.112)*soft(abs(x),.362,.501)\n    v[:,1]-=(.008+.012*np.sin(x*37+z*46.)**2)*tongue\n    v[:,2]-=(.0117+.011*np.sin(x*73+2.41)**2)*tongue\n    key.data.foreach_set('co',v.ravel())",
      1
    ],
    [
      "def release(ob,amount=1):",
      "    lip=o.shape_key_add(name='Última caiguda del morter')\n    lip.relative_key=key\n    fall=soft(-y,.299,.432)*np.exp(-((x-.493)/.035)**2-((z-.069)/.053)**2)\n    v[:,0]+=.015*fall\n    v[:,1]-=.029*fall\n    v[:,2]-=.019*fall\n    lip.data.foreach_set('co',v.ravel())\n    anim(lip,'value',[(1,0),(51,0),(53,.146),(55,.629),(58,.989),(67,1.)])\ndef release(ob,amount=1):"
    ],
    [
      "scale_vector=scale",
      "    # At the second pendular half cycle the fore falls have gone slack.\n    # The iron pins remain on the previous track, the offset is in the fibres.\n    tail=ob.shape_key_add(name='Joc del cànem')\n    tail.relative_key=key\n    low=soft(z,.039,.216)*(1.-soft(z,.533,.967))\n    v[:,0]+=.0217*low*np.sin(5.973*z+.822)*np.sign(x)\n    v[:,1]+=.0136*low*np.cos(8.236*z+.681)*np.sign(y)\n    v[:,2]-=.0079*low\n    tail.data.foreach_set('co',v.astype('f').ravel())\n    anim(tail,'value',[(1,0),(52,0),(57,.073),(62,.914),(66,.757),(70,.836)])\nscale_vector=scale"
    ]
  ],
  "lift_j": [
    [
      "finish('Lloses'",
      "finish('LlosesL'"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preAL01")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
