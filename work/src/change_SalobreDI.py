"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "finish/temps.py": [
    [
      "28.991,30.539,.27",
      "28.99,30.432,.255"
    ],
    [
      "        if opacity>0.:",
      "        if k=='DS11' and t>73.64:\n            opacity*=1.-ease(73.674,74.353,t)\n        if k=='DL11':\n            opacity*=ease(79.788,80.263,t)\n        if opacity>0.:"
    ]
  ],
  "finish/aspecte.py": [
    [
      "        p[19,1]=.34+.596*ease(74.,76.175,t)-.828*ease(76.7,77.726,t)",
      "        p[19,1]=.411+.064*ease(74.,76.175,t)-.349*ease(76.7,77.726,t)\n        p[19,2]=.974*(1.-ease(73.41,74.692,t))"
    ],
    [
      "        p[10,:3]=mix(p[10,:3],[.266,.234,.311],amber*.91)\n        p[11,1]-=.078*amber",
      "        p[10,:3]=mix(p[10,:3],[.437,.359,.356],amber*.92)\n        p[11,1]-=.040*amber\n        p[14,0]=amber\n        p[14,1]=ease(75.176,77.129,t)\n        p[14,2]=1.\n        p[7,:3]+=np.array([.021,.012,.01])*amber"
    ],
    [
      "        p[19,3]=.866*(1.-ease(79.71,81.43,t))\n        p[19,1]=.658",
      "        blue=1.-ease(79.795,81.445,t)\n        p[19,1]=.613-.411*blue\n        p[7,:3]=mix(p[7,:3],[.008,.022,.061],blue)\n        p[8,:3]=mix(p[8,:3],[.021,.041,.099],blue)\n        p[10,:3]=mix(p[10,:3],[.124,.155,.294],blue)\n        p[10,3]=.162-.12*blue\n        p[3,3]=max(0.,p[3,3]*(1.-blue))\n        p[9,0]=.919-.264*blue\n        p[11,0]=.053-.086*blue\n        p[12,2]=1.089\n        p[17,1:]=[-.010*blue,.0,.014*blue]"
    ]
  ],
  "finish/llum.metal": [
    [
      "    if(p.raw.w>.001f){",
      "    if(p.credits.x>.001f && d>671.f){\n        // The last red band behind the city is interrupted by high cloud.\n        // Bend the cloud deck down to the sea. Preserve the actual\n        // reflection and let it bloom in the camera's vertical field.\n        float3 offset=normalize(float3(dir.xy,max(.01f,alt+.093f)));\n        float3 airy=sphere(sunB,offset,p.envB);\n        float patch=clamp(log2(max(.02f,Y(airy))),-2.91f,2.9f);\n        float maritime=1.f-smoothstep(.001f,.054f,abs(alt+.011f));\n        float above=smoothstep(-.017f,.028f,alt);\n        float band=exp(-abs(alt-.013f)*17.3f);\n        float r=(1.f-smoothstep(.0f,.93f,uv.x))*.74f+.12f;\n        float gain=p.credits.x*smoothstep(727.f,3200.f,d);\n        c+=gain*band*mix(float3(.027f,.002f,-.009f),float3(.161f,.055f,-.007f),r)*(.947f+patch*.26f);\n        c+=gain*sky*float3(.061f,.049f,.033f)*patch*above;\n        c-=gain*sky*(1.f-band)*float3(.028f,.039f,.024f);\n    }\n    if(p.credits.y>.0f && d>227.f && d<4600.f){\n        float city=p.credits.y*smoothstep(147.f,427.f,d);\n        float light=smoothstep(.119f,.453f,Y(c));\n        c=mix(c,c*float3(1.04f,.99f,.896f),light*city);\n        c+=float3(.0078f,.009f,.011f)*city*smoothstep(276.f,1981.f,d);\n    }\n    if(p.raw.w>.001f){"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preSalobreDI")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
