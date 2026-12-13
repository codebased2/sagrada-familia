"""Shared construction grammar. All coordinates metres. The outward normal to a face is local -Y."""
from yard import *
from barcelona import *
Y0=23.5
Y1=14.95
def aps_xy(r,a,z):return polar(0,Y0,z,r,a)
def circleXY(a):return (cos(a),sin(a))
def section_xy(a,r,theta):return r*cos(a)*cos(theta),r*sin(a)*sin(theta)
def along(p,q):
    x,y,z=p;u,v,w=q
    return ((x+u)*.5,(y+v)*.5,(z+w)*.5),atan2(v-y,u-x),hypot(u-x,v-y)
def aim(g,p,q):
    origin,a,L=along(p,q)
    g.frame(origin,a)
    return L
def front(g,center,angle):
    return g.frame(center,angle+pi/2)
def at(x,y,ang,xx,yy,z=0):return points2(x,y,ang,(xx,yy,z))
def rib(g,p,q,thickness,color,t0=0,t1=1,segments=12,point=.65,radius2=0,rise=None):
    # One springing to one key. The rise is circular in the vertical plane.
    p,q=V(p),V(q);d=q-p;span=V((d.x,d.y,0))
    start=math.acos(point/(1+point))
    def foot(t):
        f=(1-cos(t*start))*(1+point)
        h=sin(t*start)/sin(start)
        return p+span*f+V((0,0,d.z*h))
    path=[foot(blend(t0,t1,j/segments)) for j in range(segments+1)]
    g.pipe(path,thickness,color,7)
    if radius2:
        n=V((-d.y,d.x,0)).normalized()*thickness*.862
        for s in (-1,1):g.pipe([i+n*s for i in path],radius2,color,6)
class Course:
    def __init__(self,name,cat,frame=0,persist=0,finish=None):
        self.name=name;self.cat=cat;self.bins={};self.frame=frame;self.persist=persist;self.finish=finish
    def __call__(self,start,offset=None,angle=0,struck=None,drop=.135):
        if self.frame and start<=self.frame:
            if struck is not None and struck<=self.frame:return Geo(offset,angle)
            start=1;drop=0
        if self.frame>=1296:drop=0  # Coping blocks in this rapid sequence are seated by the open shutter.
        key=(int(round(start)),struck,drop if start>1 else 0)
        if key not in self.bins:self.bins[key]=Geo()
        return self.bins[key].frame(offset,angle)
    def build(self,bevel=0):
        items=[]
        for i,((a,b,d),g) in enumerate(self.bins.items()):
            if not g.f:continue
            o=g.make(self.name+' • %03d'%i,self.cat,a,b or self.finish,arrival=d,bevel=bevel)
            items.append(o)
        self.bins={};return items
def ellipse_rose(g,x,y,z,r,ry,n,mat,trim,bar=.042,glass=True):
    if glass:vdisc(g,x,y+.05,z,r-.012,mat,16,ry/r)
    ringfv(g,x,y,z,r,bar,trim,24,ry/r)
    for i,a in enumerate(circle(n)):
        g.rod((x+.21*r*cos(a),y-.02,z+.21*ry*sin(a)),(x+.95*r*cos(a),y-.02,z+.95*ry*sin(a)),bar*.355,trim,5)
    ringfv(g,x,y-.019,z,r*.24,bar*.63,trim,12,ry/r)
def turned(g,x,y,z,profile,m,steps=14,angle=0,smooth=False):
    g.strip([[(x+cos(a)*r,y+sin(a)*r,z+h) for a in circle(steps,angle)] for h,r in profile],m,smooth=smooth)
DRESSED=['Quarried • '+str(i) for i in range(7)]
for i,(name,c) in enumerate(zip(DRESSED,['b89672','b8a58d','c5ad8d','ab8769','c9b49e','b39879','ae977c'])):
    SURF[name]=(c,'sandstone_cracks',1.27+.29*i,.351,.0161,.807,.76,.0029)
def slurry(g,x,y,z,dx,dy,h,m,jitter=.023,amount=1.51):
    n=max(1,int(round(dx/amount)))
    ax=x-dx/2
    for i in range(n):
        bx=x+dx/2 if i==n-1 else x-dx*.5+dx*(i+1)/n+R.uniform(-.175,.175)
        col=m if m is not None else R.choice(DRESSED)
        g.roughblock((ax+bx)*.5,y,z,bx-ax-.008,dy,h-.018,.018,col,jitter)
        ax=bx
def infill(g,x,y,z0,z1,dx,dy,m=None,course=.391):
    n=max(1,round((z1-z0)/course));dz=(z1-z0)/n
    g.box((x,y,(z0+z1)/2),(dx*.994,dy-.06,z1-z0-.019),'Mortar')
    for i in range(n):slurry(g,x,y,z0+dz*(i+.5),dx,dy,dz,m,.009)

