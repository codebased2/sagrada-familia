"""High-resolution dressing of the receiving mason, driven by the existing performance.
Rest topology is stitched at UV seams so micro-folds are continuous even on the elbows.
A separately articulated pair of hands rolls onto the front face of the incoming load."""
from pathlib import Path
import numpy as np
from scipy.sparse import coo_matrix,csgraph
from scipy.interpolate import PchipInterpolator
from math import pi
root=Path(__file__).resolve().parents[1]
def unit(u):return u/np.maximum(1e-9,np.linalg.norm(u,axis=-1,keepdims=True))
def ease(t):
 t=np.clip(t,0,1)
 return t*t*(3.-2.*t)
def gauss(x):return np.exp(-np.square(x))
def trans(v,f):
 u,indices,rev=np.unique(np.round(v,5),axis=0,return_index=True,return_inverse=True)
 rev=rev.ravel()
 a=rev[f.ravel()];b=np.roll(a.reshape(-1,3),-1,axis=1).ravel()
 def groups(z):
    take=(np.maximum(u[a,2],u[b,2])<z)
    n,l=csgraph.connected_components(coo_matrix((np.ones_like(a[take]),(a[take],b[take])),shape=(len(u),len(u))),directed=False)
    return np.isin(l[rev],np.argsort(-np.bincount(l))[1:3])
 return groups(.674),indices,rev
def cut_body(V,tri,seq,levels=2):
 arms,idx,inv=trans(V,tri)
 remove=((V[:,2]>.8716)|(arms&(V[:,2]<.548)))
 good=~remove[tri].any(-1)
 f=inv[tri[good]]
 id0,rev=np.unique(f.ravel(),return_inverse=True);f=rev.ravel().reshape(-1,3)
 keep=idx[id0]
 v=V[keep];A=arms[keep].astype(float)
 seq=seq[:,keep,:]
 for _ in range(levels):
    pairs=np.stack((f,np.roll(f,-1,axis=1)),-1)
    edges,map0=np.unique(np.sort(pairs.reshape(-1,2),axis=1),axis=0,return_inverse=True)
    a,b,c=f.T;d,e,h=map0.ravel().reshape(-1,3).T+len(v)
    f=np.vstack([np.stack(t,-1) for t in ((a,d,h),(d,b,e),(h,e,c),(d,e,h))])
    v=np.concatenate((v,v[edges].mean(1)))
    A=np.concatenate((A,A[edges].mean(1)))
    seq=np.concatenate((seq,(seq[:,edges[:,0],:]+seq[:,edges[:,1],:])*.5),1)
 # Flat panels between the original retargeted points become curved.
 adj=coo_matrix((np.ones(f.size,dtype='f'),(f.ravel(),np.roll(f,-1,axis=1).ravel())),shape=(len(v),)*2).tocsr()
 adj=adj+adj.T;adj=adj.multiply(1./np.maximum(1.,adj.sum(1))).tocsr().astype('f')
 x,y,z=v.T
 w=np.abs(x)
 old=v.copy()
 for n in range(3):v=.7*v+.3*(adj@v)
 x,y,z=v.T
 U=np.arctan2(x,y-.019)
 side=np.sign(x)
 # A series of asymmetric diagonal compression folds. Negative ease at the elbow,
 # trouser hems, under the belt and at the back of both knees.
 bell=gauss((z-.117)/.052)
 knee=gauss((z-.292)/.056)
 seat=gauss((z-.485)/.079)
 waist=gauss((z-.581)/.071)
 sleeve=gauss((z-.688)/.067)*np.maximum(A,ease((w-.098)/.047))
 angle=np.arctan2(y-.025,x-.063*side)
 fold=2*pi*(z*17.11+x*3.9+.144*np.sin(angle+z*21.16)+.313*np.cos(12*y-3*x+z*14))
 f2=2*pi*(z*29.32-3.861*x+2.99*y+.299*np.sin(13*y+z*21.9))
 leg=(bell+.634*knee+.27*seat)*ease((.527-z)/.034)
 rumple=.0029*np.sin(fold)+.00182*np.sin(f2)+.0017*np.sin(fold*1.884-.417*f2)
 # Cloth bunches around the seam, but is pulled flat over the patella.
 trough=gauss(np.sin(fold*.5)*3.27)
 vest=ease((z-.532)/.015)*ease((.83-z)/.058)*ease((.145-w)/.026)
 roll=gauss((z-.612)/.019)*A
 back=ease((y+.002)/.056)
 crease=.0034*gauss((z-.531)/.008)
 rough0=(.00031*np.sin(156*z-39*x+91*y)+.00028*np.cos(223*y+147*z-218*x))
 delta=(rumple-.0014*trough)*((.578+.749*back)*leg+.741*waist+1.013*sleeve)
 delta+=.00127*vest*np.sin(76*x+4.678*np.sin(6*z)+4.75*y)+.0017*np.sin(96*U+26*z)*roll+.0051*roll+crease+.00091+rough0
 mask=ease((z-.06)/.029)*ease((.859-z)/.016)
 delta*=mask
 # The trouser seam, a welt above the boot and the buttoned rolled sleeve.
 drape=gauss((y-.027-.008*np.sin(34*z))/.0023)*ease((w-.087)/.021)
 delta+=drape*.00122*ease((z-.06)/.027)*ease((.5-z)/.051)
 delta+=.0031*gauss((z-.084)/.006)+.0025*gauss((z-.602)/.008)*A
 distance=gauss((z-.274)/.062)+gauss((z-.09)/.041)
 # Garment IDs per face, no vertex-colour bleeding at the hem.
 z1=z+.0032*np.cos(U*4.21)+.0053*x
 arms=A>.433
 M=np.where(z1<.527,0,1)
 M=np.where((z1<.083)&(z1>.016),3,M)
 M=np.where(z1<.019,4,M)
 M=np.where((z1>.52)&(z1<.546)&(w<.146),3,M)
 M=np.where((z1>.54)&(z1<.866)&~arms&(w<.11)&((y>.012)|(z1<.692+1.73*w)),2,M)
 M=np.where(((z>.845)&(w<.059))|(arms&(z<.6)),5,M)
 M=np.where((z1>.51)&(z1<.615)&(w>=.104)&~arms,2,M)
 M=np.where((z>.466)&(z<.56)&(w>.107)&(w<.152)&~arms,3,M)
 M=np.where((z>.846)&(w<.048),5,M)
 M=np.where((z>.843)&(z<.861)&(w<.052)&(y>.015),1,M)
 cover=np.take_along_axis(M[f],np.zeros((len(f),1),int),1)[:,0]
 ids=np.where((M[f[:,1]]==M[f[:,2]]),M[f[:,1]],cover).astype('i')
 # A diffuse shadow in the cloth hollows helps retain the millimetre creases on a wide shot.
 mark=np.clip(1.-.25*trough*(leg+.72*sleeve+.24*vest)+.19*distance+.125*np.sin(U*11+187*y+53*z)*leg,.39,1.45)
 seq=seq.astype('f')
 print('body',v.shape,f.shape,seq.shape,'materials',np.bincount(ids))
 for i,p in enumerate(seq):
    for _ in range(3):p=.68*p+.32*(adj@p)
    n=np.cross(p[f[:,1]]-p[f[:,0]],p[f[:,2]]-p[f[:,0]])
    normal=np.stack([np.bincount(f.ravel(),np.repeat(c,3),minlength=len(v)) for c in n.T],1)
    D=delta+(.00082*gauss((z-.674)/.051)+.00064*waist)*np.sin(fold+.194*i)
    seq[i]=p+unit(normal)*D[:,None]
 return seq,f.astype('i'),ids,mark.astype('f'),v,arms
H=1.758
class Hand:
 def __init__(self):
    self.verts=[];self.faces=[];self.ma=[]
 def ring(self,array,ma,norm=False):
    offset=len(self.verts);m,n=array.shape[:2]
    self.verts.extend(array.reshape(-1,3))
    for j in range(m-1):
        k=offset+n*j
        for i in range(n):
            l=k+i;r=k+(i+1)%n
            for row in [(l,r,l+n),(l+n,r,r+n)]:
                self.faces.append(row[::-1] if norm else row);self.ma.append(ma)
    for j in range(1,n-1):
        self.faces.extend([(offset,offset+j+1,offset+j),(offset+(m-1)*n,offset+(m-1)*n+j,offset+(m-1)*n+j+1)]);self.ma.extend([ma,ma])
 def geom(self,frame,side,knuckle,wrist,elbow,edge,relax,wall=-.479,ang=None,tailored=False):
    # Work in metres local to the actor. Inward palm normal is -Y.
    key=np.array([0.,-1.,0.])
    W=wrist*H
    length=unit((knuckle-wrist)*H)
    side0=np.array([1.,0.,0.])
    fold=np.interp(frame,[392,397,402,404,407,410,413,418],[-.67,-.44,-.21,-.43,-.938,-1.03,-.685,-.967])
    if ang is not None:fold=ang
    long=unit(np.array([-side*np.cos(fold),0.,np.sin(fold)]))
    direction=unit((1.-relax)*long+relax*length)
    up=np.array([side*np.sin(fold),0.,np.cos(fold)])
    up=unit(up-np.dot(up,direction)*direction)
    if tailored:up=-up
    palm=unit(np.cross(direction,up))*float(-side)
    if palm[1]>.0:palm=-palm
    # A continuous cuff flare bridges the bone to the palm.
    E=edge*H
    W+=(E-W)*.071
    W[1]=W[1]*relax+(wall-.001*side)*(1.-relax)
    ph=np.arange(24)*(2*pi/24)
    co,si=np.cos(ph)[:,None],np.sin(ph)[:,None]
    axis=unit(W-E);span=unit(up-np.dot(axis,up)*axis);b=unit(np.cross(axis,span))
    if b@palm<0:b=-b
    loops=[]
    for u,ru,rv in [(-.44,.046,.046),(-.14,.046,.041),(.11,.041,.039),(.39,.038,.035),(.76,.035,.032),(.946,.031,.025),(1.06,.032,.026)]:
        P=E+(W-E)*u
        loops.append(P+co*span*ru+si*b*rv)
    self.ring(np.array(loops),5,side>0)
    if tailored:
        rim=[]
        for u,r in [(-.322,.046),(-.301,.047),(-.244,.048),(-.197,.047),(-.162,.0478),(-.141,.0467),(.031,.0466),(.085,.043),(.093,.041)]:
            rim.append(E+(W-E)*u+(co*span+.986*si*b)*(r+.0011*np.cos(ph*9)[:,None]))
        self.ring(np.array(rim),6,side>0)
    def at(x,y,z):
        return W+direction*x+up*y+palm*z
    pose=[]
    for x,r,d,depth in [(-.023,.025,.018,.002),(.0,.034,.025,.004),(.016,.037,.026,.009),(.033,.045,.027,.014),(.057,.047,.024,.020),(.076,.047,.021,.028),(.091,.044,.016,.034),(.099,.038,.011,.037)]:
        P=at(x,.001,depth*(1.-relax*.923))
        pose.append(P+co*up*r+si*palm*d-.0014*co**2*direction)
    self.ring(np.array(pose),5,side>0)
    for j in range(4):
        y0=[.0326,.0108,-.0108,-.0306][j]
        l=[.075,.084,.08,.065][j];rad=[.0107,.0114,.0106,.0089][j]
        x0=[.0836,.087,.085,.078][j]
        lines=[]
        def pt(t):
            # Pads flatten at the bearing face, knuckles flex independently on withdrawal.
            x=x0+l*(t-.217*t*t*relax)
            y=y0+y0*(.31*t)+(.0018+.0051*relax)*np.sin((t+j*.12)*pi)
            if tailored:
                y+=.0017*np.sin(j*1.617+t**2)+.013*t*np.cos(j*.941+1.937)*relax
                x-=.0081*max(0.,t)**1.74*(j%3*.41+relax)
            d=.0345+.0171*t-.0015*np.sin(2*np.pi*t)
            d=d*(1.-relax)+(.001+.039*t*t+.005*t*np.cos(j))*relax
            if tailored:d+=.0032*np.sin(j*1.287-.7)*np.sin(t*pi)+.0116*t*t*relax
            return at(x,y,d)
        for t,th in [(.0,.92),(.08,1.05),(.22,1.013),(.36,.923),(.413,1.),(.473,1.021),(.508,.92),(.64,.864),(.708,.931),(.78,.838),(.913,.842),(.96,.734),(.994,.488),(1.013,.026)]:
            dp=unit(pt(t+.03)-pt(t-.03))
            d=unit(palm-np.dot(palm,dp)*dp)
            lines.append(pt(t)+th*rad*(co*up+si*d*.884))
        self.ring(np.array(lines),5,side>0)
        nail=np.array([pt(.884)+palm*(-.0068+np.cos(a)*.0017)+up*np.sin(a)*.0054+direction*.009*cos0 for cos0 in [-.6,.64] for a in np.linspace(0.,2*pi,12,endpoint=False)]).reshape(2,-1,3)
        self.ring(nail,6,side>0)
    loops=[]
    for x,y,d,r in [(.012,.024,.0,.014),(.023,.036,.012,.018),(.039,.048,.024,.016),(.051,.059,.035,.0131),(.068,.067,.043,.0117),(.082,.073,.048,.0115),(.094,.075,.051,.0081),(.099,.076,.051,.002)]:
        loops.append(at(x,y-(relax*x*.31),d)+r*(co*unit(up-.629*direction)+si*palm))
    self.ring(np.array(loops),5,side>0)
def solve():
 m=np.load(root/'cast/mesh/mestre.npz');v=m['v'];v/=v[:,2].max();f=m['f']
 a=np.load(root/'guests/poses/cseat.npz')
 seq,F,ma,mark,v,arms=cut_body(v,f,a['co'])
 hand=[]
 for i,frame in enumerate(range(392,419)):
    surf=Hand()
    release=np.interp(frame,[392,399,402,404,411,415,418],[.967,.785,.607,.128,.051,.85,.974])
    for j,side in [('r',-1),('l',1)]:
        edge0=seq[i,(arms&(side*v[:,0]>0.)&(v[:,2]<.566))].mean(0)
        surf.geom(frame,side,a[j+'hand'][i],a[j+'wrist'][i],a[j+'elbow'][i],edge0,max(release,np.interp(frame,[410,413],[.0,.998])) if j=='r' else release,wall=-.464)
    hand.append(np.array(surf.verts,dtype='f')/H)
 ff=np.array(surf.faces,dtype='i')+seq.shape[1];F=np.vstack((F,ff));co=np.concatenate((seq,np.array(hand)),1)
 ma=np.r_[ma,np.array(surf.ma,dtype='i')];mark=np.r_[mark,np.ones(len(hand[0]),dtype='f')]
 assert np.isfinite(co).all()
 print('integration',co.shape,F.shape,len(ma),np.bincount(ma))
 np.savez(root/'guests/sastre.npz',co=co,f=F,m=ma,t=mark)
if __name__=='__main__':solve()
