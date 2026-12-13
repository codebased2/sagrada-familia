from pathlib import Path
p=Path('src')
s=(p/'lime.py').read_text().replace("upper=.1174+np.sin(62*x+6*y+.71*np.cos(22*x-18*y))*.003","upper=.119+np.sin(49*x+15*y+.71*np.cos(28*x-6*y))*.0065+.0098*np.cos(14*x+9*y)+.0037*np.sin(y*37.)+.0031*noise([.046,.073,.038])")
s=s.replace("edge=.395+.008*n-.009*np.cos(24*x+y)+.009*np.sin(41*x+24*z)+.024*np.square((.093-z)/.135)","""edge=.383+.014*n-.014*np.cos(24*x+y)+.013*np.sin(41*x+24*z)+.029*np.square((.093-z)/.135)
edge+=.024*np.cos(x*14.63-1.378*z)*np.sin(8*y)+.0096*np.sin(52*x+4*y)
edge+=.039*np.exp(-np.square((x-.151)/.093))-.023*np.exp(-np.square((x+.145)/.061))""")
s=s.replace("width=np.maximum(abs(x)-.527,.042-abs(abs(x)-.341))","""width=np.maximum(abs(x)-.519+.016*n+.0073*np.sin(23.*y+7*z),.046-abs(abs(x)-.341)+.0052*n-.017*np.sin(y*7.21+x*.277)**4)
width+=.0041*np.cos(29.*y+3.*x+14.*z)
# Heel of the comb at the far wall, small loose ribbons to one side.
width=np.minimum(width,np.maximum(.287-y,abs(x)-.528))""")
s=s.replace("D=D+rough-.0022*n","""for i in range(14):
 px=rng.uniform(-.512,.521);py=rng.uniform(-.439,-.386);pz=rng.uniform(.008,.061)
 if abs(abs(px)-.341)<.056:continue
 dist=np.sqrt(((x-px)*.738)**2+((y-py)*1.1)**2+((z-pz)*.91)**2)-rng.uniform(.021,.047)
 D=unite(D,dist,.026)
D=D+rough-.0031*n""")
s=s.replace("surf/lime.npz","surf/lime2.npz").replace("(-.478,.464)","(-.55,.524)")
(p/'lime2.py').write_text(s)
s=(p/'handling.py').read_text().replace('surf/lime.npz','surf/lime2.npz')
s=s.replace("gravel_ground_01',.29,.61,.014,.569,.82,.0023","gravel_ground_01',.192,.58,.0067,.452,.739,.0019")
s=s.replace('v[:,1]+=near*(.033+.015','v[:,1]+=near*(.035+.023').replace('+.007*np.cos(x*26.)','+.013*np.cos(x*26.)')
s=s.replace("for i in range(13):\n        g=Geo()\n        for k in range(200):","for i in range(11):\n        g=Geo()\n        for k in range(155):")
s=s.replace("v=r.uniform(.00021,.00129)","v=r.uniform(.00021,.00116)").replace("g.sphere((x,y,z),v,r.choice(['dfc9a6','bdb59f','f1dec6','9d927e']),4,3,.173)","g.sphere((x,y,z),(v*1.306,v*.89,v*.533),r.choice(['bca78a','978a76','d0bc9f','9d907a']),5,3,.366)")
s=s.replace("r.uniform(.034,.085)","r.uniform(.022,.057)").replace("r.uniform(-.214,-.028)","r.uniform(-.152,-.025)")
(p/'joint.py').write_text(s)
s=(p/'stone.py').read_text().replace("from handling import *","from joint import *\nfrom cordage import rigged,wedging")
s=s.replace('    g=Geo()\n    for j in (-1,1):g.roughblock(.567*j,-.01,.06,.147,.835,.095,.004,\'Formwork\',.002)\n    g.make(\'Worn sleepers\',cat)',"""    wedging(cat)
    # Preserve the distribution of unrelated background boards.
    orig=Geo()
    for j in (-1,1):orig.roughblock(.567*j,-.01,.06,.147,.835,.095,.004,'Formwork',.002)""")
s=s.replace('hemp(g,path,.0272)','rigged(g,path,.0272,seed=27+s*17)')
s=s.replace('z=R.uniform(.012,.607);a=R.random()*T','z=R.uniform(.012,.607);a=R.random()*T').replace('g.rod(p,(p[0]+R.uniform(.001,.007)*cos(a),p[1]+R.uniform(.001,.006)*sin(a),z+R.uniform(-.026,.028)),.00025','g.rod(p,(p[0]+R.uniform(.001,.005)*cos(a),p[1]+R.uniform(.001,.004)*sin(a),z+R.uniform(-.018,.025)),.00015')
s=s.replace("g.rod((.89,-.86,.034),(1.149,-.728,.037),.018,'Steel'","g.rod((1.19,-1.216,.034),(1.449,-1.161,.037),.018,'Steel'")
s=s.replace('1.12,1.72,5.21','1.287,1.72,4.108')
s=s.replace('dust(team,(.0,-.42,.079),122,.65,.025,52,72,True)',"""# Individual grit follows gravity and remains at rest after contact.
    rng=Random(45818)
    for i in range(77):
        g=Geo();r=rng.uniform(.00057,.0038)
        g.sphere((0,0,0),(r*.878,r*1.48,r*.692),rng.choice(['a69683','b7a48b','9e805e','8e7555','d0c2a7']),6,4,.246,rng.uniform(0,T))
        t0=52+rng.randrange(5);p0=np.array([rng.uniform(-.568,.572),-.434+rng.uniform(-.051,.053),rng.uniform(.029,.086)])
        o=g.make('Grains of sand • resting',team,t0,74)
        vx=rng.uniform(-.133,.245);vy=rng.uniform(-.262,-.079);vz=rng.uniform(.196,.889)
        keys=[];bounce=0;dt=1/24
        z0=.01658+r*.751
        for f in range(t0,72):
            keys.append((f,tuple(p0)))
            p0+=np.array([vx,vy,vz])*dt
            p0[2]-=.5*9.81*dt*dt
            vz-=9.81*dt
            if p0[2]<z0:
                bounce+=1;p0[2]=z0
                vx*=.43;vy*=.431;vz*=-.283
                if bounce==2:
                    keys.append((f+1,tuple(p0)));break
        anim(o,'location',keys)
        anim(o,'rotation_euler',[(t0,(0,0,0)),(keys[-1][0],(rng.uniform(-4,4),rng.uniform(-4,4),rng.uniform(-3.1,3.1)))])""")
s=s.replace("(-.056+.116*t,-.203,.692-.393*ease(t*1.05+.045))","(-.056+.116*t,-.203,.692-.388*ease(t*1.05+.045))")
(p/'detail.py').write_text(s)
(p/'lift_j.py').write_text((p/'first.py').read_text().replace('from stone import *','from detail import *').replace("'Pedra'","'Lloses'"))

