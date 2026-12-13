"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "bastida_alta": [
    [
      "STEP=2.024",
      "STEP=1.963"
    ],
    [
      "j in (3,4,5) and",
      "j in (3,4,5) and"
    ]
  ],
  "culminacio": [
    [
      "        lo=4.578*axis-2.307*up",
      "        lo=4.578*axis-3.254*up"
    ],
    [
      "2.392*right",
      "3.236*right"
    ],
    [
      "2.467*right",
      "3.306*right"
    ],
    [
      "side*2.331*right",
      "side*3.259*right"
    ],
    [
      "side*2.202*right",
      "side*3.291*right"
    ],
    [
      "2.209*right",
      "3.291*right"
    ],
    [
      "side*right*2.211",
      "side*right*3.293"
    ],
    [
      "        for side in [-1.,1.]:\n            a=lo+side*right*1.196",
      "        for d,h in [(2.761,1.382),(6.426,.201)]:\n            b=lo+axis*(d-4.578)\n            for side in [-1.,1.]:\n                g.beam(b+right*side*1.936,b+right*side*.211+ZZ*h,.193,.171,rust)\n                g.beam(b+right*side*.211,b+right*side*.211+ZZ*h,.155,.138,zinc)\n        for side in [-1.,1.]:\n            a=lo+side*right*1.196"
    ],
    [
      "        g=Geo(SEAT);z=HALF+.087",
      "        from muntadors import crew,rails,stair\n        g=Geo(SEAT);z=3.147"
    ],
    [
      "        start=SCHEDULE[k]+1",
      "        start=max(SCHEDULE[k]+1,1247+j%3)"
    ],
    [
      "                g.rod(p,p-ZZ*(z-R+.467),.053,iron,9)",
      "                g.rod(p,p-ZZ*(z-L*sqrt(2.)+1.271),.053,iron,9)"
    ],
    [
      "                g.beam(p,p-.656*A-ZZ*(z-R+.317),.034,.033,zinc)",
      "                g.beam(p,p-.656*A-ZZ*(z-L*sqrt(2.)+1.621),.034,.033,zinc)"
    ],
    [
      "            for dz in (.483,1.027):",
      "            rails(g,A,X,z,1.388,2.176,6.112,sgn)\n            for dz in (.483,1.027):"
    ],
    [
      "        for i in range(17):",
      "        if j in (0,1,3):stair(g,A,X,3.342,z,6.613,Random(1995+j))\n        for i in range(17):"
    ],
    [
      "        g.make('Passera • '+NOMS[k],QUADRILLA,start,off)",
      "        g.make('Passera • '+NOMS[k],QUADRILLA,start,off)"
    ],
    [
      "        for i,(u,d) in enumerate([(-.82,2.601),(.151,2.539),(.912,3.124),(-.361,3.588),(.536,4.442),(-.626,5.146)]):\n            if i==5 and j==3 or i==2 and j==1:continue\n            p=SEAT+ZZ*z+A*d+X*u\n            role=['wduck','vsignal','vsight','vlook','whammer','wlook','vhammer'][(i+j)%7]\n            a=atan2(A.y,A.x)-pi*.5+.194*sin(i*1.41+j)\n            arrival=max(start+1,1245+j+int((i+j)%5))\n            play(QUADRILLA,p,a,role,1.634+.037*((i+3*j)%6),arrival,off-1-((i+j)%3),\n                 arrival-.812*(i+3*j),14.412+(i*1.737+j)%8,loop=True)\n",
      "        for i,(u,d) in enumerate([(-.736,2.703),(.241,2.728),(.879,3.435),(-.617,3.756),(.418,4.594),(-.463,5.393)]):\n            if i==5 and j!=2 or i==2 and j in (1,2) or i==0 and j==3:continue\n            p=SEAT+ZZ*z+A*(d+sin(i*2.37+j)*.136)+X*(u+.121*cos(i*7.57+j))\n            role=[('duck','lift','signal','hammer','carry','sight'),\n                ('look','duck','sight','hammer','carry','lift'),('lift','hammer','look','signal','carry','look'),\n                ('sight','look','hammer','duck','signal','carry')][j][i]\n            a=atan2(A.y,A.x)-pi*.5+.294*sin(i*1.41+j)\n            arrival=max(start+1,1247+int((i+j)%4))\n            crew(p,a,role,1.635+.042*((i+3*j)%6),arrival,off-1-((i+j)%3),6*j+i)\n"
    ],
    [
      "1250,-31.339,-1.284,169.511,-12.021,-7.132,173.817,31.831",
      "1250,-37.213,.051,165.613,-11.416,-6.617,174.023,28.137"
    ],
    [
      "1253,-30.349,-4.883,170.134,-8.043,-5.929,173.229,32.977",
      "1253,-35.336,-4.341,166.538,-7.647,-5.419,172.699,29.684"
    ],
    [
      "1258,-26.334,-9.742,171.78,-3.073,-2.109,171.947,35.671",
      "1258,-30.638,-8.896,169.179,-3.017,-2.107,171.611,33.139"
    ],
    [
      "1263,-22.439,-12.787,173.476,-.386,-.424,170.86,38.983",
      "1263,-25.139,-12.184,171.874,-.386,-.424,170.612,37.864"
    ],
    [
      "1268,-18.163,-15.024,175.885,.0,.0,169.22,41.63",
      "1268,-20.674,-14.756,173.938,.0,.0,169.498,40.217"
    ],
    [
      "1273,-14.463,-16.483,177.439,.0,.0,168.922,42.701",
      "1273,-16.363,-16.334,175.639,.0,.0,169.153,42.442"
    ],
    [
      "1277,-10.981,-17.671,178.109,.0,.0,168.861,43.269",
      "1277,-13.346,-17.451,177.574,.0,.0,168.974,43.556"
    ],
    [
      ".032,164.719,37.873",
      ".032,164.719,37.873"
    ],
    [
      "(1250,.269),(1259,.198)",
      "(1250,.097),(1259,.137)"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preLlanca13")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
