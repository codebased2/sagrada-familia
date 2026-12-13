"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "finish/camera.py": [
    [
      "        params[0,3]=meta['lens']",
      "        params[0,3]=meta['lens']\n        params[13,3]=meta['view'][2][3]"
    ]
  ],
  "finish/llum.metal": [
    [
      "    if(p.raw.z>.01f&&d>137.f",
      "    if(p.paint.z>.001f && d>1300.f && d<32000.f){\n        // Recover the contour from the survey and the camera, in metres.\n        // A cooler layer of oblique light reaches the top of the range\n        // above the marine inversion, with some extinction by distance.\n        float h=p.paint.w+alt*d;\n        float profile=smoothstep(32.f,291.f,h);\n        float trans=smoothstep(1430.f,3230.f,d)*(1.f-smoothstep(5660.f,12800.f,d));\n        float skimming=smoothstep(.004f,.051f,alt);\n        float3 layer=p.airbody.rgb*(.863f+.053f*smoothstep(5200.f,8300.f,d));\n        layer-=float3(.211,.133,.054)*(.73*profile+.27*skimming);\n        float3 tint=mix(c,layer,.223f+.275f*profile);\n        tint-=float3(.063,.045,.024)*(.44f+.56f*profile);\n        c=mix(c,tint,p.paint.z*trans*(1.f-sky*.86f));\n    }\n    if(p.raw.z>.01f&&d>137.f"
    ]
  ],
  "finish/aspecte.py": [
    [
      "    if key=='DV07':\n        p[19,1]+",
      "    if key in ('DR04','DT05'):\n        p[13,2]=.83*ease(20.1,22.9,t)\n        p[19,2]=.944\n        p[11,0]+=.137*ease(20.11,21.59,t)*(1.-ease(22.64,24.21,t))\n        p[19,1]-=.128*ease(24.3,27.89,t)\n        p[8,3]=.103-.026*ease(27.88,31.98,t)\n        p[11,0]+=.162*ease(31.52,32.8,t)\n        p[11,1]+=.115*ease(31.54,33.23,t)\n    if key in ('DS11','DL11'):\n        p[13,2]=.71*(1.-ease(72.,73.521,t)) if key=='DS11' else .62*ease(80.3,81.341,t)\n    if key=='DV07':\n        p[19,1]+"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".premassif")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
