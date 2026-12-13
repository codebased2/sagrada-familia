"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "finish/llum.metal": [
    [
      "c=mix(c,layer,p.raw.y*distant);",
      "c=mix(c,layer,p.raw.y*distant);\n        sky=mix(sky,smoothstep(-.048f,.099f,alt),p.raw.y*distant);"
    ],
    [
      ".0036f+float(j)*.00089f",
      ".0073f+float(j)*.00231f"
    ],
    [
      "smoothstep(.675f,.828f,Y(a))",
      "smoothstep(.703f,.861f,Y(a))"
    ],
    [
      "smoothstep(.018f,.11f,a.b-a.g)",
      "smoothstep(.024f,.097f,a.b-a.g)"
    ],
    [
      "weights>1.2f",
      "weights>.012f"
    ],
    [
      "float limit=Y(contour)+.086f;",
      "float limit=Y(contour)+.055f;"
    ],
    [
      "float cold=smoothstep(.014f,.116f,c.b-c.g);",
      "float cold=smoothstep(.012f,.094f,c.b-c.g);"
    ],
    [
      "float active=max(.944f*cold,lighter*oddity);",
      "float active=max(max(.973f*cold,lighter*oddity),smoothstep(.739f,.882f,y));"
    ],
    [
      "float3 hue=float3(.47f,.608f,.861f);",
      "float3 hue=float3(.661f,.711f,.87f);"
    ],
    [
      "hue*.594f",
      "hue*.649f"
    ],
    [
      "float3(.006f,.016f,.044f)",
      "float3(.004f,.012f,.027f)"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preBrisaDI")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
