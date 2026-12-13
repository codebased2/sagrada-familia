from pathlib import Path
p=Path('src/machina.py')
s=p.read_text();p.with_suffix('.prevE').write_text(s)
s=s[:s.index("    steel=pbr('Track")]+"""    from farga import patinated,wheel,sideboard
    steel=patinated('Track • polished steel',1.)
    iron=patinated('Track • cast')
""" + s[s.index("    wood=pbr("):]
s=s.replace("g.box((0,y,.647),(1.814,.066,.135),wood)","g.box((0,y,.647),(1.814,.066,.135),wood)\n        sideboard(g,(.473+.0474)*side,umber,iron,rng)")
s=s.replace("    for k in range(8):\n        g.roughblock(-.783","    saddle=pbr('Crossing timber • resin','9c7a52','medieval_wood',1.611,.407,.0061,.68,.84,.0019)\n    for k in range(8):\n        g.roughblock(-.783")
s=s.replace(".223,1.145,.101,.004,'Formwork',.003)",".223,1.145,.101,.005,saddle,.003)")
a=s.index('            g.rod((0,y-.037')
b=s.index("        g.rod((0,-.572,0)",a)
s=s[:a]+"            wheel(g,y,s,iron,steel)\n"+s[b:]
s=s.replace("g.rod((x+u,y-.047,.127),(x+u,y+.046,.127),.014,iron,7)","g.rod((x+u,y-.047,.127),(x+u,y+.046,.127),.014,iron,7,smooth=False)")
s=s.replace("-.713,.101","-.713,.101")
s=s.replace("    transit(cat,(44.972,-14.717,-.008),(44.984,-22.063,-.017),271,293,'man-in-gray-suit',1.76,'walk',period=12)","    transit(cat,(44.934,-6.317,.011),(44.921,-15.623,.018),283,319,VEST,1.732,'walk',period=9,cap='52473a')")
s=s.replace("    player(cat,(42.69,-15.481,.578),1.881,'watch',VEST,1.684,270,325,19,cap='6a675d')","    player(cat,(42.69,-15.481,.571),-1.734,'stone',VEST,1.684,285,325,19,cap='716254')")
s=s.replace("    player(cat,(44.294,-18.621,.251),.787,'stoop',SAPPER,1.75,263,303,13)","    player(cat,(43.196,-18.771,.444),.154,'chisel',SAPPER,1.718,268,306,13)")
s=s.replace("46.635","46.635").replace('24.043,25.941','24.905,24.677').replace('20.368,27.71','20.761,26.882')
s=s.replace('[397,45.325,-35.39,40.576,33.69,-13.176,43.3,34.926],\n     [411,48.658,-34.56,48.225,33.539,-13.002,49.773,36.91],','''[397,44.833,-21.642,48.091,37.649,-15.876,49.677,42.151],
     [403,45.67,-25.119,51.649,36.247,-15.165,52.117,42.338],
     [412,48.658,-30.092,54.121,34.596,-14.581,54.723,41.916],''')
s=s.replace('58.838,-30.466','56.838,-30.466')
s=s.replace("g.sphere((x,y,-.023+r*.44),(r*1.2,r*.775,r),rng.choice(['Loam',DARK,EARLY,'Cut','Rough • 1','Quarry floor']),6,3,.37,rng.random()*T)","g.sphere((x,y,-.023+r*.44),(r*1.2,r*.775,r*.817),rng.choice(['Loam',DARK,EARLY,'Cut','Rough • 1','Quarry floor']),7,4,.387,rng.random()*T)")
p.write_text(s)
p=Path('src/nadal.py');s=p.read_text()
s=s.replace("270,0,15.7,13.6,6.461,'ffd09b',1.06,.329","270,0,21.1,14.056,5.819,'ffdbb7',1.16,.373")
s=s.replace("397,1,-21,34,5.361,'ffe7c0',1.14,.284","397,1,-28,34,5.718,'ffe7c0',1.05,.329")
s=s.replace("(397,.096),(430,.142)","(397,.103),(405,.085),(430,.096)")
p.write_text(s)

