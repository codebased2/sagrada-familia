from pathlib import Path
def rev(name,mods):
 q=Path('src/'+name+'.py');b=Path('src/'+name+'_a.bak')
 if not b.exists():b.write_text(q.read_text())
 s=b.read_text()
 for a,h in mods:
  assert a in s,a
  s=s.replace(a,h)
 q.write_text(s)
rev('crypt',[
('from assembly import *','from assembly import *\nfrom dressing import *'),
('d=(24.1 if v>=0','d=(25.78 if v>=0'),
("g.sphere((x,y,-.136),(rng.uniform(1.147,2.68),1.39,h),'Loam',11,5,.2,a)","mound(g,x,y,rng.uniform(1.84,3.08),1.91,h,a,'Loam')"),
("g.sphere((x+rng.uniform(-2.,2.),y+rng.uniform(-1.9,1.91),-.077),(r,r*.866,r*.6),rng.choice(['Cut','Loam','Field']),8,4,.375)","mound(g,x+rng.uniform(-2.,2.),y+rng.uniform(-1.9,1.91),r*2,r*1.687,r*.64,j+.185,rng.choice(['Cut','Loam','Field']))"),
("g.cyl(xx,yy,z1,z2-.0069,rad,tone,9,smooth=True)","g.cyl(xx,yy,z1,z2-.0031,rad,tone,13,smooth=False)"),
(",.228,CUT,9,smooth=True",",.228,CUT,12,smooth=False"),
(",.238,CUT,9,smooth=True",",.238,CUT,12,smooth=False"),
("for i in range(25):\n        a=rng.random()*pi;r=rng.uniform(3,19)","for i in range(3):\n        a=rng.random()*pi;r=rng.uniform(3,19)"),
("ladder(g,-6.38,29.13,-9.999,6.518,.265,.613);ladder(g,3.09,32.26,-9.992,7.116,.291,.586);g.make('Leaning ladders',cl,71,129)","ladder(g,-3.17,31.86,-9.995,5.629,-.274,.535);ladder(g,3.09,31.66,-9.995,6.21,-.291,.586);g.make('Leaning ladders',cl,89,129)"),
("R.seed(1883);trench();crypt_walls();closure();ground_crew()","R.seed(1883);trench();crypt_walls();closure();ground_crew();floorwork(cl);works(cm)"),
('g.roughblock(0,25.57,.736,16.32,8.078,1.483,.078,\'Mortar\',.01)','''g.box((0,21.74,.311),(16.445,8.916,2.205),'Mortar')
    g.box((0,15.819,-.396),(26.67,6.13,.902),EARLY)
    for side in (-1,1):
        g.box((10.533*side,21.627,-.383),(5.426,7.003,.923),EARLY)
        g.box((10.52*side,22.816,.187),(5.59,4.973,.226),'Mortar')'''),
('g.sector(0,Y0,0,pi,.021,8.46,1.01,1.496,CUT,28)','''g.sector(0,Y0,0,pi,.001,8.46,-.014,1.504,CUT,28)
    for j in range(11):
        for k in range(5):
            g.roughblock((j-5)*1.443,14.516+.651*k,.169,1.439,.638,.226,.008,R.choice(DRESSED),.001)'''),
("g.make('Raised platform • over the keystone',ck,171)","g.make('Raised platform • over the keystone',ck,170)\n    roof_fit()"),
('def ground_crew():','''def roof_fit():
    # A fenced walk along the finished cover. Leave the light well beyond the window line open.
    for i in range(7):
        g=Geo()
        a=pi*(i+.5)/7
        front(g,aps_xy(17.645,a,.068),a)
        for j in (-1,1):g.rod((2.4*j,0,.011),(2.4*j,.04,.979),.047,'Timber',7)
        for z in (.465,.926):g.rod((-2.7,0,z),(2.77,.04,z),.046,'Timber',7)
        for k in range(8):
            x=-2.3+.62*k
            g.roughblock(x,1.647,.19,.588,.614,.393,.011,R.choice(DRESSED),.004)
        g.make('Curb and guard rail',ck,143+round(abs(i-3)*10.15),199+abs(i-3)*2)
        if i%2:
            player(cl,g.local((1.2,.886,.035)),a+2.08,'tend',VEST,1.661,143+abs(i-3)*11,204,18,0,cap='554c3f')
    for j in (-1,1):
        g=Geo((j*17.361,18.634,0))
        for k in range(13):
            z=.371*k-.151
            for i in range(15):
                a=i*T/15
                if 2<i<5 and k<8:continue
                g.sector(0,0,a,a+T/15-.002,2.798,3.665,z,z+.368,R.choice(DRESSED),2)
        for i in range(30):
            a=i*pi*.057
            g.sector(0,0,a,a+.183,.31,2.83,.146*i-.031,.14*i+.142,CUT,2)
        g.cyl(0,0,0,4.92,.369,EARLY,12)
        g.make('Upper stair • drums',ck,177,195)
    for i in range(4):
        a=169+i*2
        transit(cl,(-10.73,15.1+.52*i,.298),(10.13,15.134+.559*i,.292),a,201+i*4,[VEST,GREEN,SAPPER,'farmer-in-overalls'][i],1.69,'walk',period=8)
def ground_crew():'''),
("g.rod((0,.106,8.985),(-3.74,-1.237,1.378),.035,'Rope')","""g.rod((0,.106,8.985),(-3.74,-1.237,1.378),.035,'Rope')
        for off in (-.4,.4):g.beam((-3.74,-1.237+off,0.),(-3.74,-1.237+off,1.42),.182,.192,'Timber')
        g.rod((-3.74,-1.731,1.378),(-3.74,-.717,1.378),.289,'Wrought',8)""")])
rev('early',[
('x=.71-26.941*f\n    y=11.837-.23*t-20.652*f\n    z=-5.648+42.6*v\n    return ((x,y,z),(.68-.844*t,28.218-2.803*t,-6.113+5.117*f),26.86+.07*t+3.528*f)','''a=-2.324+1.688*(.42*t+.58*f)
    radius=29.08+22.1*f
    x=radius*cos(a)
    y=Y0+radius*sin(a)
    z=4.391+32.6*v
    return ((x,y,z),(.88-.771*t,27.498-3.404*t,-5.578+7.012*f),33.13-2.216*f)'''),
("71,1,-31,41,6.31,'fff0da',1.55,.383","71,1,-36,26,6.1,'ffdea8',1.347,.337"),
("(96,1,-88,60,7.264,'fff4e9',1.32,.523)","(96,1,-88,47,6.424,'fff4e9',1.29,.406)")])

