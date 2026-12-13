"""Western transept. Blade-edged, raking piers and a hollow gable."""
from cranes import *
RIBS='06 • Passió/03   Muntatge'
def raker(g,p,q,r1,r2,m,shift=0,t0=0,t1=1,rounder=0):
    p=V(p);q=V(q);v=q-p
    z=v.normalized();u=V((1.,0.,0.) if abs(z.x)<.985 else (0.,1.,0.)).cross(z).normalized();w=z.cross(u)
    ring=[]
    for t in [blend(t0,t1,i/5) for i in range(6)]:
        r=blend(r1,r2,t)*(1.0-.204*sin(t*pi)+.154*ease((t-.821)/.181))
        center=p+v*t+u*shift*sin(t*pi)
        ring.append([tuple(center+r*(u*(cos(a)*b)+w*(sin(a)*b))) for j,a in enumerate(circle(16,t*.231)) for b in [1 if j%4==0 else .744 if j%4==2 else .811]])
    g.strip(ring,m,smooth=rounder)
def passion(frame=0,simple=False):
    c=Course('Relleus de ponent',PP,frame)
    base,rot=portframe('P')
    inner_front(c,'P',frame>715)
    c.build()
    # X spans the west elevation, front is local -Y. Splayed feet registered in the plan.
    from paret import paret
    paret(c,base,rot,frame)
    for j in range(10):
        g=c(676.5+j*2.792,base,rot,drop=.047)
        for i in range(23):
            W=(43.173-j*.118)/23
            g=c(669.5+j*2.743+abs(i-11)*.686,base,rot,drop=.067)
            g.box(((i-11)*W,-12.431+j*.298,.076+j*.162),(W-.012,10.528,.171),PAS)
    for x in [-11.377,0,11.377]:
        w=4.6 if x else 6.414;h=4.918 if x else 6.016
        for j in range(2):
            g=c(794+round(x*.427)+j,base,rot)
            dx=x+(j-.5)*.492*w
            g.box((dx,-5.446,h*.482+1.425),(.48*w,.237,h),'Bronze')
            patch(c,795+round(x*.427)+j,base,rot,'gospel',dx,-5.589,1.566,w*.474,h-.142,.033,23 if simple else 44)
    from ponent import angled,gallery
    angled(c,base,rot)
    gallery(c,base,rot)
    c.build()
    # The sculpture campaign came after the bare 1970s narthex.
    g=c(753,base,rot)
    for j,x in enumerate([-11.374,0,11.374]):
        g=c(741+j*8,base,rot)
        z=7.559 if x!=0 else 8.41
        g.box((x,-5.485,z),(7.27,2.311,.557),PAS)
        if x:
            patch(c,759+j*9,base,rot,'right' if x>0 else 'ledge',x,-5.327,z+.119,6.328,3.492,1.305,47 if simple else 84,.12,.066)
        else:
            patch(c,785,base,rot,'cross',x,-5.179,z+.687,8.29,10.114,1.608,63 if simple else 105,.062,.081)
            patch(c,761,base,rot,'ledge',x,-5.359,z-.015,6.112,2.111,1.19,37)
    c.build()
def rampwest():
    # Sunken workstage on Sardenya. The surrounding grade is cut out before laying piers.
    cat=RIBS
    g=Geo()
    for side in [-1,1]:
        for i in range(12):
            u=-20.821+i*3.773
            g.frame((-35.,u,.0))
            if i%2==1:
                g.box((8.641*side,0,.161),(1.846,2.126,.321),'Basalt')
                for j in range(7):
                    g.cyl(8.641*side+.688*cos(j*T/7),.688*sin(j*T/7),.048,3.23,.024,'Wrought',6)
                for j in range(6):g.hoop(8.641*side,0,.335+j*.509,.765,.027,'Wrought',10,5)
        g.frame()
        for j in range(12):
            x=-35.+rng_global.uniform(-6.,6.);y=side*rng_global.uniform(4.,23.87)
            mound(g,x,y,2.674,1.884,rng_global.uniform(.3,1.29),rng_global.random()*T,'Loam')
    g.make('Substructure • cages and spoil',cat,576,621)
    for s in (-1,1):
        for j in range(5):
            g=Geo()
            z=.27+j*.417;w=1.374-j*.062
            for i in range(7):
                x=-37+(i-3)*3.477
                g.box((x,16.12*s,z),(3.425,w,.427),'Mortar')
                if j<4:
                    g.box((x,16.12*s+w/2,z),(3.536,.134,.433),'Formwork')
            g.make('Bancada • western footings',cat,582+3*j+s,641)
    rim(576,704)
    for i in range(4):
        shed(cat,17.11-i*13.263,-32.635,10.342,7.194,4.138,576,703,.179-i*.143)
    for i in range(2):
        scaffold(cat,(-43.116,-11.819+23.244*i,0.),-pi/2,22.263,21.306,607,663,671,2.371,True,True)
        scaffold(cat,(-35.784,21.25*(-1 if not i else 1),0.),0 if not i else pi,14.511,29.842,604,664,668,2.671,True,True)
        derrick(cat,-45.891,(-1 if not i else 1)*20.813,.017,9.618,10.639,576,635,(-1 if i else 1)*1.21,.669,True,28,1.366,6.67,'Polispast')
    for i in range(4):sangla('P',i,cat,True)
    # Inside the western tower line, the first tower-crane rises with its working floors.
    for j,(top,a,b) in enumerate([(42.91,658,668),(72.25,668,683),(97.66,683,694),(125.18,694,704)]):
        tower_crane(cat,(-22.72,-.51,0.),top,34.421,a,b,az=pi+.11*j,span=.782,period=14,old=True,install=4 if not j else 0)
    for j in range(28):
        x=rng_global.uniform(-53.259,-47.77);y=rng_global.uniform(-30.454,25.88)
        if x>-50 and abs(y)<16:continue
        a=rng_global.randint(565,666)
        transit(cat,(x,y,.051),(x+.221,y+10.851,.04),a,a+37,rng_global.choice([GREEN,SAPPER,WORK,'factory-worker-character']),1.726,'walk')
    for j in range(8):
        a=577+j*14
        transport='beige-vintage-pickup-truck' if j<5 else 'flatbed-truck'
        travel(cat,transport,(-51.13,-42.771,.021),(-51.834,42.334,.021),a,a+34,5.224 if j<5 else 6.326)
rng_global=Random(1988)

