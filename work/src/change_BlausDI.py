"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "finish/aspecte.py": [
    [
      "p[19,1]=.411+.064*ease(74.,76.175,t)-.349*ease(76.7,77.726,t)",
      "p[19,1]=.984-.517*ease(68.45,71.6,t)-.349*ease(76.7,77.726,t)"
    ],
    [
      "p[14,2]=1.",
      "p[14,2]=1.\n        p[14,3]=ease(74.414,75.69,t)*(1.-.726*ease(77.193,78.87,t))"
    ]
  ],
  "finish/llum.metal": [
    [
      "        float above=smoothstep(-.017f,.028f,alt);",
      "        float above=smoothstep(-.017f,.028f,alt);"
    ],
    [
      "    if(p.credits.y>.0f && d>227.f && d<4600.f){",
      "    if(p.credits.w>.001f && sky>.01f && alt>-.008f){\n        float3 re=normalize(float3(dir.xy,alt*.902f+.061f));\n        float3 flow=pow(max(float3(.005f),sphere(sunA,re,p.envA)),float3(.583f));\n        float energy=saturate((Y(flow)-.658f)*1.79f);\n        float k=p.credits.w*sky*smoothstep(-.008f,.048f,alt);\n        c+=mix(float3(-.065f,-.052f,-.036f),float3(.107f,.066f,.034f),energy)*k;\n    }\n    if(p.credits.y>.0f && d>227.f && d<4600.f){"
    ],
    [
      "        c+=float3(.0078f,.009f,.011f)*city*smoothstep(276.f,1981.f,d);",
      "        c+=float3(.0078f,.009f,.011f)*city*smoothstep(276.f,1981.f,d);\n        float violet=smoothstep(.065f,.178f,c.b-c.g)*smoothstep(.091f,.192f,c.b-c.r);\n        if(violet>.001f && sky<.5f){\n           float3 ceil=float3(c.g*.81f,c.g*.996f,c.g+.052f);\n           c=mix(c,min(ceil,float3(.077f,.091f,.151f)),violet*city);\n        }"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preBlausDI")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
