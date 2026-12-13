from pathlib import Path
def rev(name,mods):
 q=Path('src/'+name+'.py');b=Path('src/'+name+'_b.bak')
 if not b.exists():b.write_text(q.read_text())
 s=b.read_text()
 for a,h in mods:
  assert a in s,a
  s=s.replace(a,h)
 q.write_text(s)
rev('barcelona',[("put(rng.choice(['olive-tree','tall-poplar-tree','prickly-pear-cactus']),cat,(x,y,level(x,y)-.04),rng.random()*T,rng.uniform(2.2,4.65),1,rng.randrange(220,378))","put(rng.choice(['olive-tree','tall-poplar-tree','olive-tree']),cat,(x,y,level(x,y)-.149),rng.random()*T,rng.uniform(2.35,5.65),1,rng.randrange(220,378))"),("for j in range(4):put('prickly-pear-cactus'","for j in range(4):put('olive-tree'"),("h=nh*3.55","h=nh*3.37"),("g.beam((-w*.0,0,h+1.24),(0,d*.51*s,h+.02),w+.43,.21,'Terracotta')","""g.beam((-w*.0,0,h+1.24),(0,d*.51*s,h+.02),w+.43,.21,'Terracotta')
            g.box((s*w*.34,0,h+1.197),(.614,.626,1.538),'Terracotta')
            g.box((s*w*.34,0,h+2.057),(.819,.811,.184),CUT)
            for j in range(nh):
                x=s*w*.5
                for k in range(3):
                    g.box((x,(k-1)*d*.261,1.6+j*3.375),(.18,.926,1.876),'423a32')
                    g.box((x,(k-1)*d*.261,2.556+j*3.375),(.293,1.193,.162),EARLY)"""),("if r<315 and year<1894 and n>=5:year=max(1896,year)","if r<749 and year<1894 and n>=4:year=max(1898+rng.randrange(11),year)"),
("if r>240 and (-x*uy+y*ux)<-.18*r:continue","if r>466 and (-x*uy+y*ux)<-.27*r:continue"),
("h=rng.uniform(24,49)","h=rng.uniform(24,49)"),
("if era!='late':farms()","if era!='late':farms()")])
rev('early',[
('from crypt import *','from crypt import *\nfrom groves import fields'),
("    avenues('historic',False)","    avenues('historic',False)\n    fields('01 • Barcelona/05   Horts particulars')"),
("radius=29.08+22.1*f","radius=30.33+29.08*f"),
('z=4.391+32.6*v','z=4.957+34.91*v'),
("27.498-3.404*t,-5.578+7.012*f","27.122-5.877*t,-4.345+4.732*f"),
("33.13-2.216*f","31.52-3.236*f"),
("169,1,-48.4,61,7.811,'fff0dc',1.131,.421","169,1,-68.4,47,5.874,'fff0dc',1.231,.326"),
("185,1,-17,36,6.432,'ffe6bf',1.184,.355","185,1,-27,27,6.251,'ffe6bf',1.394,.313"),
("atmosphere()","atmosphere(haze=1.57,glow=.114)")])
rev('stage',[
("world.mist_settings.start=35;world.mist_settings.depth=14000","world.mist_settings.start=18;world.mist_settings.depth=32000"),
("def atmosphere(interior=False,glow=.089)","def atmosphere(interior=False,glow=.089,haze=1.)"),
("mn.inputs[1].default_value=8.26","mn.inputs[1].default_value=15.537*haze"),
("fog.inputs[2].default_value=(.465,.53,.63,1)","fog.inputs[2].default_value=(.442,.505,.578,1)")])
rev('apse',[
("x=side*17.876;y=18.384","x=side*18.718;y=18.892"),
("r=4.879;n=14","r=4.484;n=14"),
("for i in range(22):\n        z=i*1.697","for i in range(22):\n        z=i*1.697"),
("dx=.286 if (j%2==0 or i%3==0) and i>1 else 0","dx=.474 if i%3!=2 and i>1 else 0"),
("if dx:g.box((0,.272,.883),(.58,.09,1.697),'Recess')","""if dx:
                g.cyl(0,-.36,0,1.697,.084,CUT,7)
                g.box((0,.108,1.58),(1.02,.397,.214),EARLY)
                if i%3==1:g.arch(0,-.46,1.12,.471,.528,CUT,.078,.296,12)"""),
("g.cyl(0,0,37.13,38.258,5.428,CUT,14,5.158)","g.cyl(0,0,37.13,38.258,4.982,CUT,14,4.796)"),
("g.cyl(0,0,38.258,39.271,5.046,EARLY,14,4.41)","g.cyl(0,0,38.258,39.271,4.795,EARLY,14,4.16)"),
("g.cyl(0,0,39.171,41.737,4.599,EARLY,14,3.297)","""g.cyl(0,0,39.171,41.737,4.261,EARLY,14,3.692)
    for a in circle(8):
        px,py,_=polar(0,0,0,3.655,a)
        g.cyl(px,py,40.247,43.161,.478,CUT,7,.352)
        sprig_pinnacle(g,px,py,42.232,46.835,.566,int(a*13))"""),
("g=c(t+54,(x,y,0))","g=c(799+(1 if side==1 else 0),(x,y,0))"),
("[(0,3.36),(.477,3.82),(.766,3.74),(4.014,2.28),(4.828,2.279),(5.371,1.978),(7.113,1.08)]","[(0,3.79),(.477,3.975),(.766,3.77),(4.023,2.914),(5.51,2.027),(7.415,1.664),(11.918,.584)]"),
("polar(0,0,48.82,1.021,a)","polar(0,0,53.47,.613,a)"),
("g=c(t+57,(x,y,0),drop=.122)","g=c(805+(1 if side==1 else 3),(x,y,0),drop=.122)"),
("crown_of_leaves(g,0,0,48.182,1.42,3.375,3 if side==1 else 2,True)","crown_of_leaves(g,0,0,53.23,.961,3.375,3 if side==1 else 2,True)"),
("t-6,t+20,t+37,2.658","t-7,t+20,t+26,2.658"),
("15.389,a2,0","15.411,a2,0"),
("18.973,a2,23.642","18.923,a2,23.642"),
("t+31,t+54,t+59,2.684","t+27,t+53,t+57,2.684"),
("t-7,t+42,t+55,2.468","t-7,t+42,t+48,2.468"),
("t-4,t+41,t+53,2.661","t-4,t+41,t+48,2.661"),
("g=c(t+47,center,angle,drop=.111)","g=c(t+47,center,angle,drop=.111)"),
("g=c(t+31,center,theta)","g=c(t+31,center,theta)"),
("g=c(t+60,center,angle,drop=.295)","g=c(t+60,center,angle,drop=.295)"),
("r=1.561-j*.162","r=1.474-j*.1474"),
("a=blend(.574,1.813,k)","a=blend(.433,1.947,k)"),
("r=blend(44.13,98.44,k)","r=blend(46.31,104.74,k)+6.521*sin(k*pi)"),
("z=8.31+20.97*k","z=7.115+11.21*k"),
("h=4.89+19.045*k","h=4.91+19.241*k+3.317*sin(k*pi)"),
("34.732-6.08*k","33.068-3.137*k-3.011*sin(pi*k)"),
("220,3,-39,58,2.06,'f5f5fa',4.041,.575","220,1,-27.33,38,4.264,'f9edda',2.441,.501"),
("233,3,-126,45,4.35,'ffe8c3',1.44,.444","233,1,-136,38,5.53,'fff4dd',1.44,.426"),
("249,2,-161,28,6.866,'ffddac',1.04,.327","249,2,-172,26,6.163,'ffebcf',1.04,.382"),
("269,2,-179.4,17,7.288,'ffcb85',1.16,.236","269,2,-194.4,16.14,6.817,'ffd39b',1.19,.319")])

