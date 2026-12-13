"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "vivian": [
    [
      "    edge(nt,diffuse,bs.inputs['Base Color'])",
      "    # Dye the weave surviving along the untinted seams. The plate is\n    # neutral-blue in unbleached regions, warmer than red on skin.\n    rgb=nd(nt,'ShaderNodeSeparateColor',-352,674)\n    edge(nt,diffuse,rgb.inputs[0])\n    def fmath(op,a,b,x,y,limit=False):\n        h=nd(nt,'ShaderNodeMath',x,y);h.operation=op;h.use_clamp=limit\n        edge(nt,a,h.inputs[0])\n        if isinstance(b,bpy.types.NodeSocket):edge(nt,b,h.inputs[1])\n        else:h.inputs[1].default_value=b\n        return h.outputs[0]\n    cool=fmath('MULTIPLY',rgb.outputs['Red'],.67,-117,851)\n    blue=fmath('SUBTRACT',rgb.outputs['Blue'],cool,-13,697)\n    border=fmath('SUBTRACT',blue,.051,194,693)\n    edge_mask=fmath('MULTIPLY',border,21.,406,693,True)\n    dye=mix(nt,diffuse,srgb('405557'),'MULTIPLY',edge_mask,615,672)\n    edge(nt,dye,bs.inputs['Base Color'])\n    bs.inputs['Subsurface Scale'].default_value=.00089\n    ss=fmath('MULTIPLY',skin,.438,111,-63)\n    edge(nt,ss,bs.inputs['Subsurface Weight'])"
    ],
    [
      "def camera_phone(root):",
      "def topknot(rig):\n    letters=np.load(BASE/'qa/interior/cabells.npz')\n    coordinates,radii=letters['p'],letters['r']\n    n,l=coordinates.shape[:2]\n    h=D.hair_curves.new('Pèls solts')\n    h.add_curves([l]*n)\n    h.attributes['position'].data.foreach_set('vector',coordinates.ravel())\n    a=h.attributes.get('radius') or h.attributes.new('radius','FLOAT','POINT')\n    a.data.foreach_set('value',radii.ravel())\n    ob=D.objects.new('Reflex de coure',h)\n    group(CATEGORY).objects.link(ob)\n    ob.parent=rig;ob.parent_type='BONE';ob.parent_bone='Head'\n    bpy.context.view_layer.update()\n    ob.matrix_parent_inverse=ob.matrix_world.inverted()\n    m=mat('Castany • reflexos','502313',.416)\n    nt=m.node_tree\n    sh=nd(nt,'ShaderNodeBsdfHairPrincipled',-441,60)\n    sh.parametrization='MELANIN'\n    for name,v in [('Melanin',.79),('Melanin Redness',.46),('Random Color',.197),('Random Roughness',.124),('Roughness',.353),('Radial Roughness',.37),('IOR',1.55)]:\n        if name in sh.inputs:sh.inputs[name].default_value=v\n    edge(nt,sh.outputs[0],nt.nodes['Material Output'].inputs['Surface'])\n    h.materials.append(m)\n    return ob\n\ndef camera_phone(root):"
    ],
    [
      "    phone=camera_phone(root)",
      "    hair=topknot(rig)\n    phone=camera_phone(root)"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preVA10")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
