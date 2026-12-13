from pathlib import Path
import shutil
def opened(name):
 p=Path('src/'+name+'.py')
 b=p.with_suffix('.beforeK')
 if not b.exists():shutil.copy2(p,b)
 return p,b.read_text()
def between(s,start,end,t):
 i=s.index(start);j=s.index(end,i)
 return s[:i]+t+s[j:]
p,s=opened('barcelona')
s=s.replace("    note('Urban fabric',era,limit)","    from heretat import limit_height\n    note('Urban fabric',era,limit)")
s=s.replace("        g=bs[a];ele=level(x,y);h=n*", "        n=limit_height(era,idx,year,n,r,x,y)\n        g=bs[a];ele=level(x,y);h=n*")
s=s.replace("        if r>145 or year>=1978:", "        if era=='late' and (r>145 or year>=1978) or year>=1978:")
p.write_text(s)
p,s=opened('groves')
s=between(s,"    g=Geo()\n    for i in range(20):","    for j in range(16):","""    from heretat import terrassa,costa
    terrassa(cat)
    costa(cat)
    """.rstrip()+"\n")
s=s.replace("    for i in range(759):","    for i in range(243):").replace('ht=rng.uniform(4.286,16.14)','ht=rng.uniform(4.286,10.14)')
p.write_text(s)
p,s=opened('furrows')
s=s.replace("        if abs(x)<35 and y<74:continue","        if y<66 or abs(x)<35 and y<78:continue")
p.write_text(s)
p,s=opened('yard')
s=s.replace('        for i,x in enumerate(xs):','''        up=Geo(origin,rotation)
        support=Geo(origin,rotation)
        for i,x in enumerate(xs):''',1)
s=s.replace("g.rod((x,y,z-.035)","up.rod((x,y,z-.035)").replace("if k==0 and not modern:g.box","if k==0 and not modern:up.box")
s=s.replace('g.rod((x,-dp*.69','support.rod((x,-dp*.69').replace('g.rod((x,-dp*.522','support.rod((x,-dp*.522').replace('g.rod((end,-dp*.548','support.rod((end,-dp*.548').replace('g.rod((xs[0]-.32','support.rod((xs[0]-.32')
s=s.replace("        g.make(('Tube and coupler'","""        up.make('Muntants • %02d'%(k+1),cat,a-2,b+2)
        support.make('Riostes • %02d'%(k+1),cat,a-1,b+1)
        g.make(('Tube and coupler'""",1)
p.write_text(s)
p,s=opened('pedrera')
s=s.replace('[(4,57,85,102,-1),(1,73,98,118,1),(6,82,104,127,-1)]','[(4,57,85,99,-1),(1,61,98,113,1),(6,59,89,108,-1)]').replace('a,t,e,s,k==4','a,t,e,s,k==6')
s=s.replace('g.make(\'Tambor • col·locat al seu peu\',cat,start,189','g.make(\'Tambor • col·locat al seu peu\',cat,min(67,start-4),189')
s=s.replace("play(cat,(x,y+r*1.297+.483,-9.997),.0,'cguide',1.748,contact-14,contact+10,contact-17,26,False,'685840',costume=0 if hero else 3)","""play(cat,(x+.863 if hero else x,y+.971 if hero else y+r*1.297+.483,-9.997),-.724 if hero else .0,'cguide',1.741,contact-23,contact+11,contact-17,26,False,'685840',costume=2 if hero else 3)""")
s=s.replace("        dy=-lane*(1.-ease((k+11)/7))","        dy=-lane*(1.-ease((k+(14 if hero else 11))/(10 if hero else 7)))")
s=s.replace('for k in range(-26,end-contact+3)','for k in range(-36,end-contact+3)')
s=s.replace("(-2.593,24.494,5.13,22.36,82,23)","(-5.746,21.598,4.931,21.891,61,37)").replace("(-8.089,19.575,-1.75,23.491,57,37)","(-6.742,19.177,-10.944,19.121,51,18)").replace("(-11.071,28.814,-10.674,17.882,86,31)","(-10.636,29.524,-11.22,20.837,94,21)").replace("(8.678,22.497,1.719,21.441,101,21)","(7.341,20.613,2.941,21.404,98,18)").replace("(-2.152,21.376,-9.104,22.571,102,22)","(-2.219,19.277,-7.961,19.583,105,16)")
s=s.replace("(-12.771,19.237,1.43,67,112)","(-13.271,19.237,1.43,63,107)")
s=s.replace("(-12.713,15.783,.462,78,119)","(-13.412,14.379,.462,64,111)").replace("(5.86,15.833,-.43,79,127)","(5.86,15.833,-.43,65,127)")
p.write_text(s)
p,s=opened('crypt')
s=s.replace("else 104 if abs(x+7.352)","else 89 if abs(x+7.352)").replace("    g=c(a,p,0,drop=.112)","""    if joint:
        a=min(a,joint-20)
        b=joint+22
    g=c(a,p,0,drop=.112)""")
s=s.replace("(-20.61,40.66,0,12.16,8.474,-.932,1.495,128),(17.92,4,0,14.21,10.413,2.146,.959,165)","(-20.61,40.66,0,12.16,8.474,-.932,1.495,128),(21.776,2.817,0,11.284,9.334,3.004,.431,157)")
s=s.replace("    g=Geo();ladder(g,-3.17,31.86,-9.995,5.629,-.274,.535);ladder(g,3.09,31.66,-9.995,6.21,-.291,.586);g.make('Leaning ladders',cl,89,129)","""    for j in [-1,1]:
        g=Geo();ladder(g,3.37*j,32.527,-9.996,5.68+.16*j,-.29,.533)
        g.make('Escala de fusta',cl,91+j*5,127+4*j)""")
p.write_text(s)
p,s=opened('milieu')
s=s.replace('(-1.83,24.236)','(-4.671,24.417)').replace('if j in [1,4]:continue','if j in [1,2,4]:continue')
p.write_text(s)
p,s=opened('early')
s=between(s,'def ascent(t):','schedule=[','''from machina import frenet
PULL=[(71,-7.518,18.934,-6.293,-7.28,24.683,-8.037,49.293),
      (78,-7.997,17.32,-5.017,-7.287,25.048,-7.556,48.717),
      (84,-9.113,15.539,-3.959,-7.127,26.122,-7.727,47.48),
      (89,-10.707,13.468,-2.28,-6.721,26.668,-7.896,45.92),
      (97,-13.365,8.761,1.836,-5.38,27.292,-7.23,41.614),
      (106,-14.57,3.083,7.439,-2.743,27.81,-5.617,36.451),
      (122,-9.32,-9.648,16.829,.461,26.041,-2.678,32.983),
      (141,8.17,-19.116,26.18,.569,24.717,-1.36,30.058),
      (165,31.858,-18.837,32.096,.289,23.654,.116,29.488),
      (185,44.579,-9.363,33.562,.106,23.014,.397,29.316)]
def ascent(t):return frenet(PULL,t)
cranecam=camera('02   La cripta   •   1883 — 1889',71,185,ascent,stop=8.147)
anim(cranecam.data.dof,'aperture_fstop',[(71,4.729),(81,5.408),(89,5.944),(107,7.147),(128,8.141)])
''')
s=s.replace("(71,1,-36,16.71,5.624,'ffdeaa',1.069,.287)","(71,1,-68,31.641,5.794,'ffdca5',.867,.327)").replace("(96,1,-88,32,5.83","(96,1,-93,36.712,6.23")
s=s.replace("finish('CriptaJ'","sc.cycles.filter_width=1.12\nfinish('CriptaK'")
p.write_text(s)

