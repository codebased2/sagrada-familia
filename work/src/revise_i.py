from pathlib import Path
for name in ['fill','early','crypt','terrace']:
    f=Path('src',name+'.py');bk=f.with_suffix('.fromH')
    if not bk.exists():bk.write_bytes(f.read_bytes())
    s=bk.read_text()
    if name=='early':
        s=s.replace('from fill import closecut,allotments,foundations','from fill import closecut,allotments,foundations,closing_soil\nclosing_soil("03 • 1883 — 1889/09   Reblert")')
    if name=='fill':
        s=s.replace('(26.81,40.22),(30.81,43.87),(44.13,50.28)','(22.54,49.967),(27.31,50.934),(40.13,50.811)')
        s=s.replace("rng.uniform(4.641,9.378),[2,3,4][j%3],1,313+j","rng.uniform(3.041,5.253) if x>0 else rng.uniform(4.017,8.214),[2,3,4][j%3],1,313+j")
        s=s.replace("'Final lift • compaction',cat,175,187","'Final lift • compaction',cat,178,187")
        s=s.replace("z+=.246*inflow","z+=.183*inflow")
        s=s.replace('(-25.276,25.216,2.083,12.54)','(-27.476,27.416,1.991,12.913)')
    if name=='terrace':
        s=s[:s.index('    # Backfill')] + '''
    for j in (-1,1):
        start=131+4*j
        c=Course('Temporary bridge • inclined',cat,finish=186)
        local=(j*9.742,11.541,.005)
        for i in range(4):
            g=c(start+i,local,drop=0)
            for s in [-1,1]:
                y0=-9.29+i*3.365;y1=y0+3.39
                z=.112+i*.038
                g.beam((s*.713,y0,z),(s*.713,y1,z+.041),.201,.188,'Timber')
                if i in (1,2,3):
                    g.rod((.72*s,y0,-9.938),(.72*s,y0,z+.163),.115,'Timber',8)
                    g.rod((.72*s,y0,-3.874),(-.73*s,y0,z-.027),.079,'Timber',7)
                g=c(start+6+i,local,drop=0)
                g.rod((s*.917,y0,z+.871),(s*.917,y1,z+.912),.046,'Timber',6)
                g=c(start+i,local,drop=0)
        for k in range(47):
            g=c(start+3+round(k/6.),local,drop=.108)
            y=-9.18+.281*k;z=.219+.00361*k
            g.box((.018,y,z),(2.033,.273,.089),'Formwork',rng.uniform(-.017,.018))
            if k%9==0:
                for s in (-1,1):g.rod((s*.874,y,z-.281),(s*.874,y,z+.88),.061,'Timber',7)
        p=g.local((0,-8.71,.287));q=g.local((0,3.92,.436))
        c.build()
        for k in range(2):
            a=start+10+k*22
            transit(cat,p,q,a,a+19,[GREEN,SAPPER][k] if j==1 else [VEST,'factory-worker-character'][k],1.703,'walk',period=6+k)
'''
    if name=='crypt':
        s=s.replace('start=t+index%2+flip',"""start=t+index%2+flip
        if main:start=t+[-7,-10,-12,-9,-11,-8,-4,-3,0,-2,-1,-3,-2][index%13]""")
        s=s.replace('g=c(start+round(j*dt/5),drop=.053)','g=c(start+round(j*dt/5)+(round(1.46*sin(i*.92+j*.116)) if main else 0),drop=.053)').replace('            g=c(start+round(j*dt/5)+(round(1.46*sin(i*.92+j*.116)) if main else 0),drop=.053)\n            for i in range(9):','            for i in range(9):\n                g=c(start+round(j*dt/5)+(round(1.46*sin(i*.92+j*.116)) if main else 0),drop=.053)')
        s=s.replace('        span=(right-left).length','        offset=([-7,-10,-12,-9,-11,-8,-4,-3,0,-2,-1,-3,-2][j%13] if main else 0)\n        span=(right-left).length')
        for old,new in [('g=c(t+2+round(.79','g=c(t+offset+2+round(.79'),('g=c(t+1+round((dt+1)','g=c(t+offset+1+round((dt+1)'),('g=c(laid+1+round(f1*3.249)+j%2','g=c(laid+1+round(f1*3.249)+j%2+round(offset*.577)')]:s=s.replace(old,new)
        s=s.replace('        g.prism([(p.x,p.y,low+.111)','        if main:g=c(laid+6-round(5.6*abs(i-10)/10),drop=.053)\n        g.prism([(p.x,p.y,low+.111)')
        a=s.index('    g=Geo()\n    for r in range(12):');b=s.index('    roof_fit()',a)
        s=s[:a]+'''    c=Course('Sanctuary above the keystone • steps and podia',ck)
    for r in range(12):
        dx=r*.312;g=c(169+r*.52,drop=.037)
        g.box((0,18.2+dx,.037+r*.119),(14.47,.349,.148),CUT)
    for j in range(16):
        g=c(163+.47*j,drop=.051)
        g.box(((j-7.5)*1.027,21.74,.311),(1.028,8.916,2.205),'Mortar')
        g=c(159+j*.413,drop=.032)
        g.box(((j-7.5)*1.667,15.819,-.396),(1.669,6.13,.902),EARLY)
    for side in (-1,1):
        g=c(158+side,drop=.066)
        g.box((10.533*side,21.627,-.383),(5.426,7.003,.923),EARLY)
        g.box((10.52*side,22.816,.187),(5.59,4.973,.226),'Mortar')
    for i in range(28):
        g=c(163+(27-i)*.33,drop=.071)
        g.sector(0,Y0,i*pi/28,(i+1)*pi/28,.001,8.46,-.014,1.504,CUT,1)
    for j in range(11):
        for k in range(5):
            g=c(163+j*.721+k*.67,drop=.079)
            g.roughblock((j-5)*1.443,14.516+.651*k,.169,1.439,.638,.226,.008,R.choice(DRESSED),.001)
    c.build()
''' +s[b:]
        s=s.replace('69,94,VEST','69,94,VEST')
        s=s.replace('for k in range(1+(i>3)):','for k in range(2+(i>3)):').replace('k*61;span=round((V(p)-V(q)).length*2.23)+9','k*31;span=round((V(p)-V(q)).length*1.22)+2').replace("1.73,'walk',period=11","1.73,'walk',period=6")
    f.write_text(s)

