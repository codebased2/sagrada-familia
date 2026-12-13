"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "ajust": [
    [
      "    edge(nt,dye,bs.inputs['Base Color'])",
      "    # Low-order measured irradiance for fibres, high-frequency illumination\n    # and shadow from live Cycles transport. A fold remains dark at the seam.\n    if label in PAIR:\n        ax=nd(nt,'ShaderNodeAttribute',-523,151);ax.attribute_name='Pols · SH'\n        sh=nd(nt,'ShaderNodeAttribute',-542,-297);sh.attribute_name='Fibra · SH'\n        notch=nd(nt,'ShaderNodeAttribute',-544,861);notch.attribute_name='Visibilitat · SH'\n        exposed=mix(nt,dye,ax.outputs['Fac'],'MULTIPLY',.934,-84,677)\n        dye=mix(nt,exposed,notch.outputs['Fac'],'MULTIPLY',.612,161,573)\n        facing=nd(nt,'ShaderNodeLayerWeight',-472,1117)\n        raking=ramp(nt,facing.outputs['Facing'],[(.0,(.05,.05,.05)),(.51,(.18,.18,.18)),(.817,(.471,.471,.471)),(1.,(.742,.742,.742))],-147,1126)\n        scatter=mix(nt,sh.outputs['Color'],raking,'MULTIPLY',1.,69,893)\n        fibre=mix(nt,scatter,dye,'MULTIPLY',.729,328,863)\n        bs.inputs['Emission Strength'].default_value=.369 if i in (0,1,2,7) else .118 if i in (3,5) else .047\n        edge(nt,fibre,bs.inputs['Emission Color'])\n        bs.location=(681,213);nt.nodes.get('Material Output').location=(984,324)\n        m.cycles.emission_sampling='NONE'\n    edge(nt,dye,bs.inputs['Base Color'])"
    ],
    [
      "        me.attributes.new('Plec','FLOAT','POINT').data.foreach_set('value',np.ascontiguousarray(t,dtype='f'))",
      "        me.attributes.new('Plec','FLOAT','POINT').data.foreach_set('value',np.ascontiguousarray(t,dtype='f'))\n        if name in PAIR:\n            cols=np.load(BASE/'qa'/'irradiance'/(name+'_bake.npz'))\n            mat=np.ones((len(t),4),dtype='f')\n            mat[:,:3]=cols['fibre']\n            me.attributes.new('Fibra · SH','FLOAT_COLOR','POINT').data.foreach_set('color',mat.ravel())\n            for key,tag in [('shadow','Visibilitat · SH'),('dust','Pols · SH')]:\n                me.attributes.new(tag,'FLOAT','POINT').data.foreach_set('value',np.ascontiguousarray(cols[key],dtype='f'))\n            me['environment SH']=[float(n) for n in cols['sh'].ravel()]"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preTeler12")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
