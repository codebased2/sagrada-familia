"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "guests/cota.json": [
    [
      "{\n \"height\": 142.5,\n \"support\": 139.5,\n \"floor\": 138.504,\n \"i\": 8,\n \"j\": 11,\n \"hook\": 4.293,\n \"land\": 1198,\n \"camins\": [\n  [\n   1173,\n   25.448,\n   -6.641,\n   -43.821,\n   -0.491\n  ],\n  [\n   1176,\n   18.311,\n   -10.722,\n   -9.917,\n   -0.453\n  ],\n  [\n   1178,\n   4.681,\n   -8.615,\n   3.672,\n   -0.562\n  ],\n  [\n   1180,\n   2.99,\n   -4.146,\n   5.169,\n   -0.31\n  ],\n  [\n   1183,\n   1.472,\n   -2.45,\n   4.019,\n   -0.211\n  ],\n  [\n   1186,\n   0.354,\n   -0.316,\n   2.431,\n   -0.106\n  ],\n  [\n   1188,\n   0.141,\n   -0.162,\n   1.454,\n   -0.048\n  ],\n  [\n   1190,\n   0.037,\n   -0.061,\n   0.861,\n   -0.024\n  ],\n  [\n   1192,\n   0.018,\n   -0.021,\n   0.437,\n   -0.017\n  ],\n  [\n   1194,\n   0.003,\n   -0.004,\n   0.172,\n   -0.001\n  ],\n  [\n   1195,\n   0.002,\n   -0.001,\n   0.084,\n   -0.001\n  ],\n  [\n   1196,\n   0.001,\n   0,\n   0.032,\n   0\n  ],\n  [\n   1197,\n   0,\n   0,\n   0.008,\n   0\n  ],\n  [\n   1198,\n   0,\n   0,\n   0,\n   0\n  ],\n  [\n   1199,\n   0,\n   0,\n   0,\n   0\n  ],\n  [\n   1200,\n   0,\n   0,\n   0.563,\n   0\n  ],\n  [\n   1202,\n   -1.819,\n   -3.258,\n   4.318,\n   -0.264\n  ],\n  [\n   1204,\n   3.645,\n   -2.729,\n   8.529,\n   0.38\n  ],\n  [\n   1208,\n   7.311,\n   2.726,\n   12.993,\n   0.496\n  ],\n  [\n   1212,\n   -4.271,\n   -1.542,\n   14.811,\n   1.614\n  ],\n  [\n   1218,\n   -6.048,\n   -6.117,\n   17.311,\n   1.972\n  ]\n ],\n \"crew\": {\n  \"ajustador\": [\n   -0.988,\n   0.751,\n   1.81,\n   1,\n   3\n  ],\n  \"oficial\": [\n   1.007,\n   0.724,\n   1.743,\n   -1,\n   0\n  ]\n }\n}",
      "{\n \"height\": 142.5,\n \"support\": 139.5,\n \"floor\": 138.504,\n \"i\": 8,\n \"j\": 11,\n \"hook\": 4.293,\n \"land\": 1198,\n \"camins\": [\n  [\n   1167,\n   19.471,\n   -7.528,\n   -77.671,\n   -0.107\n  ],\n  [\n   1169,\n   16.479,\n   -8.342,\n   -72.491,\n   -0.319\n  ],\n  [\n   1171,\n   21.384,\n   -8.727,\n   -57.481,\n   -0.376\n  ],\n  [\n   1173,\n   25.448,\n   -6.641,\n   -43.821,\n   -0.491\n  ],\n  [\n   1176,\n   18.311,\n   -10.722,\n   -9.917,\n   -0.453\n  ],\n  [\n   1178,\n   4.411,\n   -7.595,\n   4.619,\n   -0.479\n  ],\n  [\n   1180,\n   2.368,\n   -3.928,\n   4.106,\n   -0.291\n  ],\n  [\n   1183,\n   0.873,\n   -1.026,\n   2.973,\n   -0.162\n  ],\n  [\n   1186,\n   0.248,\n   -0.314,\n   1.849,\n   -0.074\n  ],\n  [\n   1188,\n   0.087,\n   -0.116,\n   1.175,\n   -0.031\n  ],\n  [\n   1190,\n   0.027,\n   -0.042,\n   0.675,\n   -0.017\n  ],\n  [\n   1192,\n   0.011,\n   -0.015,\n   0.371,\n   -0.008\n  ],\n  [\n   1194,\n   0.003,\n   -0.004,\n   0.168,\n   -0.001\n  ],\n  [\n   1195,\n   0.002,\n   -0.001,\n   0.091,\n   -0.001\n  ],\n  [\n   1196,\n   0.001,\n   0,\n   0.041,\n   0\n  ],\n  [\n   1197,\n   0,\n   0,\n   0.011,\n   0\n  ],\n  [\n   1198,\n   0,\n   0,\n   0,\n   0\n  ],\n  [\n   1199,\n   0,\n   0,\n   0,\n   0\n  ],\n  [\n   1200,\n   0,\n   0,\n   0.563,\n   0\n  ],\n  [\n   1202,\n   -1.819,\n   -3.258,\n   4.318,\n   -0.264\n  ],\n  [\n   1204,\n   3.645,\n   -2.729,\n   8.529,\n   0.38\n  ],\n  [\n   1208,\n   7.311,\n   2.726,\n   12.993,\n   0.496\n  ],\n  [\n   1212,\n   -4.271,\n   -1.542,\n   14.811,\n   1.614\n  ],\n  [\n   1218,\n   -6.048,\n   -6.117,\n   17.311,\n   1.972\n  ]\n ],\n \"crew\": {\n  \"ajustador\": [\n   -0.988,\n   0.751,\n   1.81,\n   1,\n   3\n  ],\n  \"oficial\": [\n   1.007,\n   0.724,\n   1.743,\n   -1,\n   0\n  ]\n }\n}"
    ]
  ],
  "guests/cota.py": [
    [
      "(1192. if sign<0 else 1193.)",
      "(1192. if sign<0 else 1191.97)"
    ],
    [
      "grip=(1.212 if sign<0 else 1.342)",
      "grip=(1.212 if sign<0 else 1.274)"
    ],
    [
      "z=(track+grip-z)*bias(frames,tContact-2.87,tContact)+z",
      "if sign>0 and inner:\n                # The forearm reaches high once and folds with the load. Free\n                # motion joins at the actual material point with no earlier swipe.\n                z=table((1179,1.093),(1183,1.204),(1187,1.509),(1189,1.663),\n                        (1190,1.722),(1191,1.731),(1192,1.645),(1202,1.274))\n                z=z+(track+grip-z)*bias(frames,1191.2,tContact)\n            else:z=(track+grip-z)*bias(frames,tContact-2.87,tContact)+z"
    ],
    [
      "dy=dy*(1.-bias(frames,tContact-2.8,tContact))+.107*free",
      "if sign>0 and inner:dy=table((1179,.313),(1187,.238),(1190,.193),(1191,.108),(1192,.0),(1202,.0))+.134*free\n            else:dy=dy*(1.-bias(frames,tContact-2.8,tContact))+.107*free"
    ],
    [
      "x=side*((.224 if sign<0 else .144) if inner else .157)",
      "x=side*((.224 if sign<0 else .188) if inner else .157)"
    ]
  ],
  "ajust": [
    [
      "(1188,-.313),(1192,-.427),(1197,.093),(1202,.182)",
      "(1188,-.313),(1191,-.513),(1193,.203),(1195,.956),(1197,1.074),(1199,.604),(1202,.467)"
    ],
    [
      "(1189,-.196),(1193,-.056),(1197,.168),(1201,-.127)",
      "(1189,-.196),(1192,-.086),(1194,-.191),(1197,-.377),(1200,-.063),(1201,-.074)"
    ]
  ],
  "elevador": [
    [
      "ERECT=1173",
      "ERECT=1168"
    ],
    [
      "    return prop(t,[(1170,77.994),(1171,89.394),(1172,100.794),(1173,112.194),(1174,123.594),\n                   (1175,134.994),(1176,146.394),",
      "    return prop(t,[(1164,54.924),(1165,66.114),(1166,77.394),(1167,88.794),\n                   (1168,100.794),(1169,106.494),(1170,112.194),(1171,117.894),\n                   (1172,123.594),(1173,129.294),(1174,134.994),(1175,140.694),(1176,146.394),"
    ],
    [
      "YARD,1167,FAR+1",
      "YARD,1164,FAR"
    ],
    [
      "range(1169,1177)",
      "range(1166,1177)"
    ],
    [
      "k>=4 else 1168+k//2",
      "k>=4 else 1165+k//2"
    ],
    [
      "planta 130',YARD,1176",
      "planta 130',YARD,1174"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preProteccio12")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
