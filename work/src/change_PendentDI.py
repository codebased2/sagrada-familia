"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "finish/llum.metal": [
    [
      "float3 nearh=p.air.xyz;\n float t=smoothstep(-.006f,p.air.w,h);",
      "// Amber Mie lobe about the projected sun azimuth. Below a shallow\n // cloud base the transition is governed by scattering, not the plate.\n float angle=dot(normalize(ray.xy+float2(.00001f)),normalize(p.sun.xy+float2(.00001f)));\n float towards=pow(saturate(angle),6.f);\n float energy=smoothstep(.01f,3.7f,p.sun.w);\n float setting=1.f-smoothstep(.047f,.34f,p.sun.z);\n float3 nearh=p.air.xyz*(1.f-.121f*(1.f-towards));\n nearh+=energy*towards*mix(float3(.157,.154,.147),float3(.63,.291,.091),setting);\n float horizon=smoothstep(-.023f,p.air.w,h);\n float t=horizon*(.80f+.2f*smoothstep(.016f,.33f,h));\n float lobe=pow(saturate(dot(ray,p.sun.xyz)),31.f)*energy;\n cloud+=lobe*mix(float3(.296,.238,.189),float3(.661,.299,.119),setting);\n cloud*=1.f+.19f*setting*energy*float3(.69f,.05f,-.24f);"
    ],
    [
      "p.theory.x>0.f && alt>-.026f",
      "p.theory.x>0.f && alt>-.054f"
    ],
    [
      "smoothstep(-.023f,.063f,alt)",
      "smoothstep(-.052f,.024f,alt)"
    ],
    [
      "c+=p.wind.xyz*tr*(1.f-sky);",
      "c+=p.wind.xyz*tr*(1.f-sky);\n    // Turbulent light at the boundary of sea and sky. Avoid a hard line\n    // where the world shader begins behind the distant terrain mesh.\n    float band=(1.f-smoothstep(0.f,.044f,abs(alt+.0035f)))*smoothstep(970.f,3000.f,d);\n    c=mix(c,p.airbody.rgb,p.wind.w*band);"
    ]
  ],
  "finish/aspecte.py": [
    [
      "skyA='evening_road_01';skyB='sunflowers'\n        y1=-76.;y2=11.;wind=[.42*(t-14.),-.209*(t-14.)]\n        sw=ease(12.82,15.57,t)*(.913-.473*ease(16.747,18.1,t))",
      "skyA='sunflowers';skyB='farm_field'\n        y1=-42.;y2=-63.;wind=[.438*(t-15.08),-.327*(t-15.08)]\n        sw=.051+.912*ease(12.63,13.93,t)*(1.-ease(14.626,15.997,t))+.906*ease(16.093,17.77,t)"
    ],
    [
      "rise=1.43;chroma=1.43;cloud=1.26\n        haze=[.599,.634,.712];gain=[.496,.612,.836];spread=.121;top=.122",
      "rise=1.348;chroma=1.377;cloud=1.38\n        haze=[.794,.756,.709];gain=[.266,.361,.524];spread=.106;top=.131\n        gain=np.array(gain)*(.986+.435*ease(15.19,16.15,t))"
    ],
    [
      "look=[.06,1.118,.134,1.21]",
      "look=[.067,1.132,.159,1.151]"
    ],
    [
      "strength=.212;alpha=.976",
      "strength=.084;alpha=.98"
    ],
    [
      "strength=.183;alpha=.971",
      "strength=.121;alpha=.975"
    ],
    [
      "gain=[.436,.545,.801]",
      "gain=[.271,.343,.501]"
    ],
    [
      "haze=[.58,.603,.637]",
      "haze=[.756,.691,.678]"
    ],
    [
      "strength=.207;alpha=.966",
      "strength=.117;alpha=.967"
    ],
    [
      "haze=[.557,.612,.712];gain=[.494,.623,.82]",
      "haze=[.741,.72,.728];gain=[.291,.383,.557]"
    ],
    [
      "gain=[.606,.719,.928]",
      "gain=[.486,.581,.793]"
    ],
    [
      "skyA='kloppenheim_06';skyB='industrial_sunset'",
      "skyA='farm_field';skyB='belfast_sunset'"
    ],
    [
      "y1=-75.;y2=-143.;wind=[-.206*(t-74.),-.211*(t-73.42)]",
      "y1=-57.;y2=-146.;wind=[-.358*(t-72.31),-.177*(t-73.5)]"
    ],
    [
      "sw=ease(72.24,74.419,t)",
      "sw=ease(72.186,75.244,t)"
    ],
    [
      "haze=mix([.593,.592,.631],[.056,.071,.111],.49*fade+.51*gloom)\n        gain=mix([.666,.742,.851],[.039,.071,.168],.37*fade+.63*gloom)",
      "haze=mix([.711,.694,.762],[.046,.053,.109],.49*fade+.51*gloom)+np.array([.347,.055,.01])*fade*(1.-gloom)\n        gain=mix([.316,.419,.59],[.006,.014,.051],.624*fade+.376*gloom)\n        gain+=np.array([.149,-.023,-.049])*fade*(1.-gloom)"
    ],
    [
      "strength=.168-.142*gloom",
      "strength=.117-.105*gloom"
    ],
    [
      "gain=[.529,.617,.824]",
      "gain=[.339,.439,.679]"
    ],
    [
      "gain=[.599,.661,.831]",
      "gain=[.447,.494,.698]"
    ],
    [
      "alpha=.735-.31*night",
      "alpha=.918-.437*night"
    ],
    [
      "skyA='industrial_sunset';skyB='evening_road_01'\n        y1=51.;y2=41.;wind=[.248*(t-108.),-.188*(t-108.)];sw=dawn",
      "skyA='sunflowers';skyB='evening_road_01'\n        y1=-47.;y2=-82.;wind=[.439*(t-104.5),-.166*(t-104.5)];sw=ease(103.37,106.88,t)"
    ],
    [
      "haze=mix([.674,.687,.71],[.023,.035,.086],night)+np.array([.18,-.071,-.081])*warmth\n        gain=mix([.55,.671,.902],[.034,.055,.126],night)",
      "haze=mix([.76,.707,.698],[.017,.023,.054],night)+np.array([.38,-.079,-.129])*warmth\n        gain=mix([.284,.347,.562],[.009,.016,.043],night)"
    ],
    [
      "strength=.167-.117*night",
      "strength=.113-.089*night"
    ],
    [
      "p[18]=[*wash,0.]",
      "p[18]=[*wash,.397 if alpha>.4 else .397*max(0.,alpha/.4)]"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".prePendentDI")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
