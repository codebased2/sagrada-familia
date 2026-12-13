"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "finish/aspecte.py": [
    [
      "    if not stage:",
      "    # At sea level a strip of salt haze has to bridge the horizon and distant land.\n    if key in ('DA03','DR04','DT05','DV07'):\n        p[19,1]=1. if key=='DA03' else .641\n        p[19,2]=1. if key=='DA03' else .771\n    if key=='DS11':\n        p[19,1]=.34+.596*ease(74.,76.175,t)-.828*ease(76.7,77.726,t)\n        amber=ease(74.017,75.734,t)*(1.-ease(76.45,77.538,t))\n        p[8,:3]+=np.array([.039,.013,.025])*amber\n        p[7,:3]+=np.array([.004,.003,.007])*amber\n        p[10,:3]=mix(p[10,:3],[.266,.234,.311],amber*.91)\n        p[11,1]-=.078*amber\n    if key=='DL11':\n        p[19,3]=.866*(1.-ease(79.71,81.43,t))\n        p[19,1]=.658\n    if key=='DH14':\n        p[19,1]=.52*(1.-.75*night)\n        p[19,3]=.974*(1.-ease(99.613,101.527,t))\n    if not stage:"
    ]
  ],
  "finish/llum.metal": [
    [
      "    c=mix(c,p.airbody.rgb,p.wind.w*band);",
      "    c=mix(c,p.airbody.rgb,p.wind.w*band);\n    if(p.raw.y>.001f){\n        // Let the sea keep its direction and its ripple of sun, but carry\n        // the air column continuously across the end of the city mesh.\n        float2 b=normalize(dir.xy+float2(0.00001f));\n        float contour=alt+.0045f+.0021f*sin(9.f*b.x+4.2f*b.y);\n        float tail=1.f-smoothstep(.011f,.082f,abs(contour));\n        float distant=smoothstep(1040.f,2943.f,d)*tail;\n        float g=dot(b,normalize(p.sun.xy+float2(.000001f)));\n        float h=.5f+.5f*sin(12.31f*b.x+19.97f*b.y+.12f*p.time.x);\n        float3 layer=p.airbody.rgb*(.919f+.032f*h+.054f*saturate(g)+.76f*contour);\n        float3 disk=clamp(c-layer,0.f,1.f);\n        layer+=disk*.11f*saturate(p.sun.w*.41f);\n        c=mix(c,layer,p.raw.y*distant);\n    }\n    if(p.raw.z>.01f&&d>137.f&&d<1460.f&&alt<.03f){\n        // Shear off a blue specular spike on the unlit brick chimneys.\n        // Estimate the patch colour on a ring at constant angular size.\n        float range=smoothstep(137.f,251.f,d)*(1.f-smoothstep(972.f,1460.f,d));\n        float oddity=max(smoothstep(.674f,.838f,Y(c)),smoothstep(.014f,.096f,c.b-c.g));\n        if(oddity*range>.001f){\n            float3 neighbourhood=0.f;\n            float weights=.0001f;\n            for(int j=0;j<14;j++){\n                float angle=(float(j)+.3f)*2.3999632f;\n                float2 o=float2(cos(angle),sin(angle))*(.0036f+float(j)*.00089f);\n                float3 a=value(tex,uv+o*float2(1,1.778f));\n                float w=1.f-smoothstep(.675f,.828f,Y(a));\n                w*=1.f-smoothstep(.018f,.11f,a.b-a.g);\n                neighbourhood+=a*w;\n                weights+=w;\n            }\n            if(weights>1.2f){\n                float3 contour=neighbourhood/weights;\n                float y=Y(c);\n                float limit=Y(contour)+.086f;\n                float3 warm=contour+(min(y,limit)-Y(contour));\n                float cold=smoothstep(.014f,.116f,c.b-c.g);\n                float lighter=smoothstep(.061f,.261f,y-Y(contour));\n                float active=max(.944f*cold,lighter*oddity);\n                c=mix(c,warm,range*saturate(active)*p.raw.z);\n            }\n        }\n    }\n    if(p.raw.w>.001f){\n        // Dawn after the dedication and the star. Transform into the same\n        // blue hour as the outgoing shot before the first direct light arrives.\n        float k=p.raw.w;\n        float y=Y(c);\n        float3 hue=float3(.47f,.608f,.861f);\n        float3 predawn=mix(vec3(y),c,.568f)*hue*.594f+float3(.006f,.016f,.044f);\n        float sunward=saturate(dot(normalize(dir.xy+.000001f),normalize(p.sun.xy+.00001f)));\n        float rim=pow(sunward,3.51f)*smoothstep(63.f,1033.f,d)*exp(-abs(alt)*15.4f);\n        predawn+=float3(.107f,.047f,.011f)*rim;\n        predawn+=float3(.144f,.069f,.011f)*smoothstep(.69f,.92f,max(0.f,c.r))*(1.f-sky);\n        c=mix(c,predawn,k);\n    }"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preGarbiDI")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
