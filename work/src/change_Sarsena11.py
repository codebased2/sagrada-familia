"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "cimboris": [
    [
      "120.14,125.01,129.87",
      "120.14,125.85,129.87"
    ],
    [
      "    if k=='X' and j==11:\n        if i==8:",
      "    if k=='X' and j==8:return 1144.916+.0068*((i+3)%12)\n    if k=='X' and j==11:\n        if i==8:"
    ]
  ],
  "manto": [
    [
      "'Estel • perfil plegat','28383e',.286,.737",
      "'Estel • perfil plegat','849397',.219,.829"
    ],
    [
      ".044,.048,frame",
      ".031,.037,frame"
    ],
    [
      "g.rod(a,b,.036,frame,9)",
      "g.rod(a,b,.027,frame,9)"
    ],
    [
      "(.161,'768d9e'),(.443,tints[j]),(.866,'f2ffff')",
      "(.274,'293846'),(.521,tints[j]),(.731,'f2ffff')"
    ],
    [
      "edge(nt,diffuse,bs.inputs['Emission Color'])",
      "spot=nd(nt,'ShaderNodeVectorMath',-732,-518)\n        spot.operation='LENGTH';edge(nt,tex.outputs['Object'],spot.inputs[0])\n        # Light from the internal projectors falls away toward every tip.\n        driver=nd(nt,'ShaderNodeMapRange',-523,-617)\n        edge(nt,spot.outputs['Value'],driver.inputs['Value'])\n        for key,val in [('From Min',.779),('From Max',3.632),('To Min',1.899+.129*j),('To Max',.293+.033*j)]:\n            driver.inputs[key].default_value=val\n        colour=mix(nt,diffuse,driver.outputs['Result'],'MULTIPLY',1.,-277,-588)\n        edge(nt,colour,bs.inputs['Emission Color'])\n        pits=nd(nt,'ShaderNodeBump',-245,-773)\n        pits.inputs['Distance'].default_value=.00049\n        pits.inputs['Strength'].default_value=.346\n        edge(nt,grain,pits.inputs['Height']);edge(nt,pits.outputs[0],bs.inputs['Normal'])"
    ],
    [
      "(1075,.034),(1094,.121+j*.008),(1102,.049),(1103,.084),(1104,.381+j*.064),(1105,.632+j*.173),(1106,.882+j*.204),(1115,.984+j*.211)",
      "(1075,.036),(1094,.044+j*.007),(1101,.018),(1104,.006),(1105,.013),(1106,.142+j*.018),(1107,.344+j*.038),(1109,.524+j*.077),(1115,.646+j*.098)"
    ],
    [
      "(1102,0.),(1104,12.),(1106,47.44),(1115,49.31)",
      "(1105,0.),(1106,7.),(1108,28.61),(1115,40.39)"
    ],
    [
      "OBRES,1087,1107,parent=hook",
      "OBRES,1087,1105,parent=hook"
    ],
    [
      "            fragments(g,surface,end-start,2.384 if lower else 1.279,xy,k+10*int(lower))",
      "            if lower:\n                # The ten-metre reinforcement and formwork went up first.\n                # Prefabricated curved backing, visible ties, two crews and\n                # trencadís sheets arrive in successive lifts during summer.\n                zinc=mat('Fust • acer de lligam','665449',.496,.617)\n                ply=mat('Fust • encofrat','906f45',.864)\n                for n in range(10):\n                    u=(n+.5)/10.\n                    g.pipe([surface(u,j/18.,.101) for j in range(19)],.024,zinc,8)\n                for n in range(36):\n                    g.pipe([surface(j/10.,(n+.5)/36.,.129) for j in range(11)],.016,zinc,7)\n                for n in range(8):\n                    for r in range(6):\n                        g.panel([surface(u,v,.156) for u,v in [(r/6.,n/8.),((r+1.)/6.,n/8.),((r+1.)/6.,(n+1.)/8.),(r/6.,(n+1.)/8.)]],ply if (n+2*r)%3 else stone)\n                for band in range(3):\n                    h=Geo(P)\n                    def skin(u,v,d):return surface(u,(v+band)/3.,d)\n                    fragments(h,skin,(end-start)/3.,2.384,lambda u,v:xy(u,(v+band)/3.),k+10+band*173)\n                    showAt=1080+band+int(k==2)\n                    h.make('Fust • trencadís %s.%s'%(k+1,band+1),AX,None if first>=showAt else showAt)\n            else:\n                fragments(g,surface,end-start,1.279,xy,k)"
    ],
    [
      "g.cyl(0,0,low-.168,low+.092,2.351,stone,28,2.328)",
      "g.hoop(0.,0.,low+.041,2.326,.089,metal,32,7)"
    ],
    [
      "v=1074 if lower else 1081",
      "v=1075 if lower else 1081"
    ],
    [
      "            w=half(low);t=half(top)",
      "            if j==4:\n                baseAt=1074.116+.095*((i*5)%12)\n                g.make('Corona • arrencada %02d'%(i+1),AX,None if first>=baseAt else baseAt)\n                g=Geo(P)\n            w=half(low);t=half(top)"
    ],
    [
      "f=1074.4+.193*((i*5)%12)",
      "f=1085.521+.118*((i*5)%12)"
    ],
    [
      "at=1085.0+((i*3)%13)*.131",
      "at=1087.721+((i*3)%13)*.149"
    ],
    [
      "b=113.34+.621*abs(k)",
      "b=115.681+.391*abs(k)"
    ],
    [
      "u=dx+side*.084",
      "u=dx+side*.044"
    ],
    [
      "mk(u,b+1.893*phi",
      "mk(u,b+.757*phi"
    ]
  ],
  "viatge": [
    [
      "(1087,10.563,18.908,-5.446,.613),\n      (1089,7.958,15.231,-1.33,.457),(1091,5.525,10.054,1.652,.281)",
      "(1086.34,2.888,30.612,-7.879,.521),(1087,4.391,27.894,-6.153,.486),\n      (1088,5.911,23.129,-4.281,.438),(1089,6.771,18.715,-1.986,.389),(1090,6.614,14.339,.104,.33),(1091,5.525,10.254,1.662,.271)"
    ],
    [
      "(1103,.0,.0,.411,.0),(1104,.0,.0,1.667,.027),(1106,-.141,.324,4.572,.054)",
      "(1103,.0,.0,1.317,.0),(1104,.0,.0,4.716,.027),(1105,-.091,.073,5.112,.041),(1106,-.141,.324,5.163,.054)"
    ],
    [
      "        play(cat,off(p,a,u,v,bottom-.168),a+turn,role,h,1027,1051,start,duration)",
      "        # Walk out before the loaded panel enters the guide forks. The crew\n        # at the upper margins handles the final set and signal.\n        sign=1. if u>0. else -1.\n        play(cat,off(p,a,.091*sign,v,bottom-.168),a+turn,\n             'vwalk' if sign<0 else 'wwalk',h,1029,1041,walk=off(p,a,2.297*sign,1.087,bottom-.168))"
    ]
  ],
  "estel": [
    [
      "(1075,.163),(1094,.17)",
      "(1075,.151),(1085,.132),(1087,.083),(1091,.098),(1094,.166)"
    ],
    [
      "37.93,-25.,4.97,69.618,38.317",
      "50.231,-25.,4.97,77.166,34.918"
    ],
    [
      "59.621,-18.9,5.862,65.937,35.611",
      "65.621,-18.9,5.862,76.399,33.691"
    ],
    [
      "83.791,-11.36,7.357,61.671,34.052",
      "78.791,-11.36,7.357,73.927,32.646"
    ],
    [
      "98.613,-5.567,12.453,58.761,38.914",
      "89.143,-5.567,12.453,69.092,35.617"
    ],
    [
      "104.786,-2.267,14.167,57.967,41.772",
      "96.196,-2.267,14.167,66.374,38.941"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preSarsena11")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
