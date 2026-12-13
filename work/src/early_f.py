from pathlib import Path
import os
os.chdir(Path(__file__).parent)
def take(tag):
    p=Path(tag+'.py');b=p.with_suffix('.preF')
    if not b.exists():b.write_bytes(p.read_bytes())
    return b.read_text()
def save(tag,s):
    compile(s,tag,'exec')
    Path(tag+'.py').write_text(s)
p=take('early').replace('from terrace import terrace','from terrace import terrace\nfrom milieu import activework,roughground')
p=p.replace('terrace()\nrenew_trees()',"""terrace()
activework('03 • 1883 — 1889/07   Jornals')
roughground('03 • 1883 — 1889/08   Entre les fustes')
renew_trees()""")
p=p.replace('2.39+31.76*v','3.22+30.342*v').replace('28.253-6.418*t','29.288-6.274*t')
p=p.replace("35.77-6.39*f","35.37-6.07*f").replace("-.4","-.4")
p=p.replace("18,5.613,'ffd598',1.234,.292","16.71,5.624,'ffdeaa',1.069,.287").replace("39,6.19,'ffe5cf',1.41,.348","32,5.83,'ffe6ce',1.473,.318").replace("51,2.278,'fff4e9',4.75,.643","41,2.809,'ffe9cb',5.71,.471").replace("35,6.33,'ffd9ab',1.71,.277","27,5.983,'ffe4bc',1.61,.244").replace("33,5.743,'ffebda',1.517,.332","28,5.86,'ffe8d1',1.126,.303")
p=p.replace('atmosphere(haze=1.57,glow=.114)','''atmosphere(haze=1.57,glow=.114)
from air import veil
veil(sc,1.492,(.583,.614,.679,1))
sc.render.motion_blur_shutter=.277
sc.view_settings.exposure=-.126
sc.cycles.diffuse_bounces=2''')
save('early',p)
p=take('dressing')
p=p[:p.index('def packed_earth')]+'''def packed_earth(g,x,y,rx,ry,swivel,col,rng,level=0):
    # Chips and mule-drawn wear, layered in the actual earth shader.
    g.frame((x,y,level),swivel)
    for i in range(41):
        xx=rng.uniform(-rx,rx)
        yy=rng.gauss(0,ry*.328)
        h=rng.uniform(.008,.087)
        g.sphere((xx,yy,.007),(h*1.651,h*.881,h*.613),rng.choice([EARLY,'Loam','Site soil','Quarry floor']),5,3,.33,rng.random()*T)
    g.frame()
''' + p[p.index('def works('):]
p=p.replace('for i,(p,q,a,b) in enumerate','for i,(p,q,a,b) in enumerate')
save('dressing',p)
p=take('furrows')
p=p.replace('    n=len(angles)\n    noise','''    from milieu import dusty
    kinds=[dusty(c) for c in ('Site soil','Loam','Quarry floor')]
    n=len(angles)
    noise''').replace("m='Site soil' if v<.465 else 'Loam'","m=kinds[0]").replace("m='Cut' if v>-.311 else 'Loam'","m=kinds[1]").replace("m='Quarry floor' if v<.241 else 'Site soil'","m=kinds[2] if v<.241 else kinds[0]")
p=p.replace("g.sphere((u,v,level(u,v)+.131),(1.68,.86,rng.uniform(.495,1.48)),garden_mat(rng.choice([0,1,2,3,5]),True),9,5,.38)","""grow(cat,u,v,level(u,v)-.27,rng.uniform(1.69,3.412),rng.choice([0,1,2,3]),1,318+i,True,rng.random()*T,1.073+rng.random()*.961,.83+rng.random()*.857)""")
p=p.replace('elif i%4==1:','elif i%4==1 and i%3:')
save('furrows',p)
p=take('crypt').replace("g.cyl(0,Y0,-10.65,-10,31.58,'Quarry floor',72)","from milieu import dusty\n    g.cyl(0,Y0,-10.65,-10,31.58,dusty('Quarry floor'),72)")
p=p.replace("for k in range(17):","for k in range(13):").replace("x=side*rng.uniform(31,53);y=rng.uniform(-30,38);w=rng.randint(3,6)","x=side*rng.uniform(32,49);y=rng.uniform(-32,32);w=rng.randint(3,5)")
p=p.replace("g.roughblock(x+j%w*1.318,y,z,1.25,.803,.401,.027,rng.choice(DRESSED),.013,rng.uniform(-.04,.04))","""u=x+j%w*1.293
                v=y+.119*cos(.513*j)+.187*(j%w)
                g.roughblock(u,v,z,rng.uniform(1.151,1.268),rng.uniform(.683,.891),.401,.04,rng.choice(DRESSED+['Rough • 1',EARLY]),.023,rng.uniform(-.07,.07))""")
p=p.replace("g.box((0,-8,-.218),(122.5,122.6,.441),'Site soil')","g.box((0,-8,-.218),(122.5,122.6,.441),dusty('Site soil'))")
p=p.replace("t+1+round((dt+2)*(.73*f1+.27*rise))","t+1+round((dt+1)*(.63*f1+.37*rise))")
p=p.replace("R.choice([EARLY,CUT,'Mortar','Ochre'])","R.choice([EARLY,'Mortar','Mortar','Ochre'])")
p=p.replace("heights=[(f,-5.57+2.221*sin((f-a)*T/21+i))", "heights=[(f,-5.613+2.327*sin((f-a)*T/(31+5*i)+i-.794))")
save('crypt',p)
p=take('yard')
p=p.replace("""        for j in range(int(w/.223)):
            xx=-w/2+j*.223
            g.rod((xx,0,h+1.56),(xx,side*(d*.5+.42),h+.123),.062,'a55b3e',6)""","""        tile=['984931','8a4937','964d31','a45b3e','914b33','965033','a65431','9b5437']
        rng=Random(int(abs(x*1463+y*719)))
        N=ceil((w+.71)/.212);K=ceil((d*.5+.55)/.512)
        for j in range(N):
            xx=-w/2-.283+j*.212
            for k in range(K):
                q1=k/K;q2=(k+1)/K
                g.rod((xx,q1*side*(d*.5+.458),h+1.558-q1*1.382),(xx,q2*side*(d*.5+.46),h+1.558-q2*1.382),.079,rng.choice(tile),6,.091)
        if side>0:
            g.cyl(w*.203,-d*.137,h+.316,h+2.443,.194,'Terracotta',10,.179)
            g.cyl(w*.203,-d*.137,h+2.41,h+2.603,.235,'Terracotta',10)
            g.cyl(w*.203,-d*.137,h+2.598,h+2.608,.151,'Recess',10)""")
save('yard',p)
p=take('apse')
a=p.index('        for i in range(6):\n            a=pi/7*(i+1); g=Geo')
b=p.index('def apse_engine',a)
p=p[:a]+'''        # Successive timber lifts and diagonal braces at the height of each pinnacle.
        rng=Random(1892)
        for i in range(6):
            a=pi/7*(i+1);origin=aps_xy(17.275,a,0)
            offset=abs(2-i)*1.16
            for k in range(11):
                g=Geo(origin,a+pi/2)
                z=23.811+.019*i+k*2.543
                installed=round(222+offset+1.531*k)
                struck=round(251.9+(i%3)*2.071+.73*(10-k))
                for side in (-1,1):
                    for off in (-1,1):
                        x=side*(1.782+.024*cos(i));y=off*1.823
                        g.rod((x,y,z-.436),(x,y,z+2.851),.078,'Timber',8,.068)
                        g.cyl(x,y,z+.04,z+.245,.1,'Rope',8)
                    g.rod((1.81*side,-2.336,z),(1.797*side,2.411,z+.058),.079,'Timber',7)
                    y=1.837*side
                    g.rod((1.884,y,z),(-2.16,y,z+.063),.083,'Timber',6)
                    g.rod((-1.761,y,z+.221),(1.734,y,z+2.531),.056,'Timber',7)
                    if k%3==i%3 or k==10:
                        for j in range(4):
                            g.box((.01*j,side*(1.161+j*.269),z+.177),(4.193,.261,.088),'Formwork',.011*sin(j))
                        g.rod((-1.996,y,z+1.019),(1.892,y,z+1.064),.033,'Timber',7)
                g.make('High staging • braces',A3,installed,struck)
                if k%3==i%3 or k==10:
                    x=rng.uniform(-1.17,1.17)
                    player(A3,g.local((x,-1.514,z+.231)),a-pi*.5+rng.uniform(-.54,.54),'tend' if k%2 else 'stone',[VEST,GREEN,SAPPER][(k+i)%3],rng.uniform(1.641,1.785),installed+1,min(struck,installed+11),12+k)
            # Connecting the four lifting platforms over the polygon.
        for i in range(5):
            a=pi/7*(i+1);b=pi/7*(i+2)
            for j,z in enumerate((31.377,36.594,41.657,46.761)):
                p=aps_xy(17.48,a,z);q=aps_xy(17.48,b,z)
                origin,theta,L=along(p,q)
                g=Geo(origin,theta)
                for k in (-1,1):
                    g.rod((-L/2,k*.624,.081),(L/2,k*.624,.082),.096,'Timber',7)
                    for s in (-1,1):g.rod((s*.281*L,k*.631,-.011),(s*.281*L,k*.628,1.122),.056,'Timber',6)
                    g.rod((-.512*L,k*.637,1.082),(.511*L,k*.637,1.104),.047,'Timber',6)
                for k in range(5):
                    g.box((.03*k,(k-2)*.259,.222),(L+.139,.249,.078),'Formwork')
                g.rod((-L*.5,-.597,.05),(L*.5,-.584,-3.551),.067,'Timber',6)
                start=round(231+i*.896+j*3.281)
                end=round(252+i%2+j*.18)
                g.make('Upper walkways • pinacles',A3,start,end)
                if i%2==j%2 and j<3:
                    transit(A3,g.local((-L*.334,.047,.269)),g.local((.334*L,.042,.269)),start+1,end-1,VEST if j%2 else SAPPER,1.713,'walk',period=9)
''' + p[b:]
p=p.replace("16.14,6.817,'ffd39b',1.19,.319","12.814,6.314,'ffd39b',.984,.263")
p=p.replace("(.285,1.776,k)","(.30,1.873,k)").replace("101.835,k","108.635,k").replace("19.154*k","19.836*k")
p=p.replace("if j==5:","if j==5:")
save('apse',p)

