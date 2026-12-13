from pathlib import Path
import os
os.chdir(Path(__file__).parent)
def openb(n):
    p=Path(n+'.py');b=p.with_suffix('.preE')
    if not b.exists():b.write_bytes(p.read_bytes())
    return b.read_text()
def write(n,s):Path(n+'.py').write_text(s)
p=openb('crypt')
p=p.replace("from dressing import *","from dressing import *\nfrom furrows import berms")
p=p[:p.index('    berm=[]')]+'''    berms(g,angles,edge,outer)
'''+p[p.index("    g.make('Excavated strata"):]
p=p[:p.index('    for i in range(128):')]+'''    for i in range(36):
        a=.19+i*1.132;u=cos(a);v=sin(a)
        x,y,z=aps_xy((27.748 if v>=0 else min(26.4/max(abs(u),.001),18.38/max(-v,.001)))+rng.uniform(.04,.991),a,.059)
        if y<49 and abs(x)>2.71:g.rod((x,y,-.141),(x+.043,y+.058,rng.uniform(.41,1.21)),.049,'Timber',7)
'''+p[p.index("    g.make('Access, trench"):]
p=p.replace('for i in range(64):','for i in range(33):')
p=p.replace('    for j,(x,y,ang) in','    for j,(x,y,ang) in')
p=p.replace("'Terracotta' if (i+j)%9 else 'Mortar'","R.choice(['Gres rosat','Gres fumat','Rajola','Gres fumat','Rajola','Rajola']) if (i+j)%9 else 'Ochre'")
p=p.replace('    g=c(laid+2,drop=.172)\n    low=key[2]+.22','''    low=key[2]+.216
    # Masonry haunches built from the edges towards the key.
    # The vault surface carries these wedges. Unequal working faces are visible until the paving is laid.
    for j,left in enumerate(outline):
        right=outline[(j+1)%len(outline)]
        span=(right-left).length
        n=max(3,round(span/.796))
        for ii in range(n):
            u=ii/n
            m=left.lerp(right,(ii+.5)/n)
            rise=(1-(2*(ii+.5)/n-1)**2)**.638
            hh=blend(m.z,key[2],.716*rise)
            a0=left.lerp(right,u);a1=left.lerp(right,u+1./n)
            g=c(t+2+round(.79*dt*rise)+j%3,drop=.073)
            g.prism([(a0.x,a0.y,min(low-.223,hh-.11)),(a1.x,a1.y,min(low-.223,hh-.11)),(a1.x,a1.y,low+.023),(a0.x,a0.y,low+.023)],(k-m)*.067,R.choice(['Terracotta','Gres fumat','Rajola','Ochre']))
            for m1 in range(5):
                f1=m1/5.;f2=(m1+1)/5.
                if f1>.738 and not main:continue
                pts=[p.lerp(k,f) for f,p in [(f1,a0),(f1,a1),(f2,a1),(f2,a0)]]
                baseheight=blend(hh,k.z,min(1.,(f1+.04)**.542))
                h=low-baseheight-.124
                if h>.08:
                    g=c(t+1+round((dt+2)*(.73*f1+.27*rise))+j%3,drop=.079)
                    g.prism([(p.x,p.y,baseheight+.04) for p in pts],(0.,0.,h+.124),R.choice(['Gres fumat','Ochre','Gres rosat','Rajola']))
                g=c(laid+1+round(f1*3.249)+j%2,drop=.125)
                g.prism([(p.x,p.y,low-.029) for p in pts],(0.,0.,.168),R.choice([EARLY,CUT,'Mortar','Ochre']))
        g=c(laid+5+j%2,drop=.06)
    g=c(laid+6,drop=.053)''')
p=p.replace("g.prism([(p.x,p.y,low),(q.x,q.y,low),(k.x,k.y,low)],(0.,0.,.127),'Mortar')","g.prism([(p.x,p.y,low+.111),(q.x,q.y,low+.111),(k.x,k.y,low+.111)],(0.,0.,.045),'Mortar')")
p=p.replace('    R.seed(1883);trench()',"""    for tag,col in [('Gres rosat','ae775e'),('Gres fumat','846452'),('Rajola','b07853')]:
        SURF[tag]=(col,'church_bricks_03',2.217,.517,.029,.804,.616,.005)
    R.seed(1883);trench()""")
p=p.replace("        g.make('Shear legs • hand power',cl,a,b)","""        g.make('Shear legs • hand power',cl,a,b)
        g=Geo()
        g.rod((x-3.75,y-1.743,-8.621),(x-3.75,y-1.993,-8.621),.093,'Wrought',8)
        g.rod((x-3.75,y-1.993,-8.621),(x-3.433,y-1.992,-8.563),.039,'Wrought',6)
        g.rod((x-3.433,y-1.992,-8.563),(x-3.433,y-2.312,-8.563),.038,'Timber',7)
        g.make('Windlass • crank',cl,a,b)
        player(cl,(x-4.323,y-1.952,-9.997),1.376,'tend',SAPPER,1.707,a,b,12)
        player(cl,(x+.996,y-.528,-9.997),-2.058,'guide',GREEN,1.67,a,b,19)
        player(cl,(x-.794,y+.764,-9.99),.548,'stoop','farmer-in-overalls',1.782,a+3,b-4,16)
""")
write('crypt',p)
p=openb('dressing')
p=p[:p.index("def mound")]+"""from furrows import spoil as mound
"""+p[p.index('def age_period'):]
p=p.replace('for i in range(88):','for i in range(67):').replace("if i%3==0:\n            h=rng.uniform(.405,1.74)","if i%4==0 and y<-7:\n            h=rng.uniform(.406,1.084)").replace("rng.choice(['Quarry floor','Loam','Cut','Mortar','Field'])","rng.choice(['Quarry floor','Loam','Cut','Quarry floor','Site soil'])")
a=p.index('    for i,(px,py,dx,dy)');b=p.index('    for i,(p,q,a,b)',a)
p=p[:a]+p[b:]
write('dressing',p)
p=openb('terrace')
a=p.index("    for j,name in enumerate([VEST,'man-in-black-suit'")
b=p.index('    g=Geo()\n    for j in range(21):',a)
p=p[:a]+"""    for j,name in enumerate([VEST,'man-in-black-suit','man-in-gray-suit']):
        a=1.664+j*.034
        x,y,z=aps_xy(22.81-j%2*.483,a,.052)
        player(cat,(x,y,z),a-pi*.5+rng.uniform(-.644,.897),'watch' if j%2==0 else 'talk',name,1.614+.177*rng.random(),55,86+j*4,24+j*2)
    for k,(x,y,name) in enumerate([(-9.96,21.08,'man-in-black-suit'),(-8.712,20.657,VEST),(-10.296,20.312,'man-in-gray-suit')]):
        player(cat,(x,y,-9.975),[.935,-1.981,2.61][k],'talk' if k%3==0 else 'survey',name,1.692+.124*rng.random(),60+k,89+k*2,19+k*2)
    transit(cat,(-9.06,20.047,-9.976),(-7.481,13.682,-9.979),69,94,VEST,1.718,'walk',9)
    transit(cat,(.36,46.26,.051),(9.771,44.14,.053),61,98,GREEN,1.736,'walk',11)
"""+p[b:]
write('terrace',p)
p=openb('early')
p=p.replace('from terrace import terrace','from terrace import terrace\nfrom furrows import braids').replace('crypt()\n','    braids(\'01 • Barcelona/05   Horts particulars\')\ncrypt()\n')
p=p.replace('4.36+34.91*v','2.39+31.76*v').replace('30.33+29.08*f','29.31+26.07*f').replace('32.69-4.38*f','35.77-6.39*f').replace('27.122-5.877','28.253-6.418')
p=p.replace("26,6.1,'ffdea8',1.347,.337","18,5.613,'ffd598',1.234,.292").replace("47,6.424,'fff4e9',1.29,.406","39,6.19,'ffe5cf',1.41,.348").replace("47,5.874,'fff0dc',1.231,.326","33,5.743,'ffebda',1.517,.332")
write('early',p)

