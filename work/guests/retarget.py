"""Transfer motion-capture and constrained hand contacts to clothed extras.
Resolve arms by surface distance. Alternate support and swing with heel and toe pinning.
This is an offline rig, and only the visible skin poses go into the Cycles scene."""
from bind import *
from scipy.sparse import coo_matrix,csgraph
from scipy.spatial import cKDTree
from scipy.signal import find_peaks
output=here.parent/'poses'
output.mkdir(exist_ok=True)
def norm(a):return np.linalg.norm(a,axis=-1,keepdims=True)
def unitv(a):return a/np.maximum(1e-8,norm(a))
def cross(a,b):return unitv(np.cross(a,b))
def dot(a,b):return np.sum(a*b,axis=-1)
def frame(x,z):
 z=unitv(z)
 y=cross(z,x)
 return np.stack([cross(y,z),y,z],-1)
def turn(a,b,roll=None):
 # shortest arc, replace near-opposite with a stable band offset
 a=unitv(a);b=unitv(b)
 p=np.cross(a,b);th=np.arctan2(norm(p),np.sum(a*b,axis=-1,keepdims=True))
 return R.from_rotvec(unitv(p)*th).as_matrix()
def bias(x,a,b):
 u=np.clip((x-a)/(b-a),0,1);return u*u*(3.-2.*u)
def skeleton(name):
 isold=name=='carpenter-character'
 hw=(name=='man-in-waistcoat')
 biasY=.021 if isold else .007
 pts={'hips':[0,biasY,.516],'chest':[0,biasY,.649],'throat':[0,biasY,.81],'neck':[0,biasY-.001,.848],'head':[0,biasY-.015,.931]}
 for side,sign in [('l',1.),('r',-1.)]:
    def point(k,x,y,z):pts[side+k]=[sign*x,y+biasY,z]
    point('hip',.063,.006,.509);point('knee',.073,-.003,.263);point('ankle',.085,.03,.059)
    point('toe',.099,-.078,.027)
    point('shoulder',.102,.009,.785)
    point('elbow',.151 if not hw else .137,.023,.631 if not hw else .608)
    point('wrist',.17 if not hw else .042,-.022 if not hw else -.069,.482 if not hw else .592)
    point('hand',.174 if not hw else .012,-.042 if not hw else -.083,.439 if not hw else .591)
 return {k:np.array(v) for k,v in pts.items()}
def weights(name,v,f,B):
 # Edges span UV seam splits on the true vertex domains.
 u,rev=np.unique(np.round(v,4),axis=0,return_inverse=True)
 rev=rev.ravel();p=rev[f.ravel()];q=np.roll(p.reshape(-1,3),-1,axis=1).ravel()
 d=norm(u[p]-u[q]).ravel()
 mat=coo_matrix((np.maximum(.001,d),(p,q)),shape=(len(u),len(u))).tocsr()
 mat=mat.maximum(mat.T)
 x,y,z=u.T;w=abs(x)
 # Heat seed on the two sleeves and at the front of the waist.
 tor=(w<.089)&(z>.355)&(z<.824)
 hips=(z>.412)&(z<.568)&(w>.093)&(w<.142)&(y<-.054)
 arms=(z>.398)&(z<.748)&(w>(.172-.031*bias(z,.585,.765)))
 if name=='carpenter-character':
    arms|=(x<-.144)&(z>.348)&(z<.439)
    arms|=(abs(x)>.154)&(z>.411)&(z<.536)&(y>-.062)
    hips|=(w<.138)&(z>.402)&(z<.47)&(y<.075)
 if name=='man-in-waistcoat':
    arms|=(z>.56)&(z<.617)&(y<-.071)
    arms|=(w>.142)&(z>.575)&(z<.671)
    tor=(w<.087)&(z>.356)&(z<.823)&((y>-.021)|(z>.643)|(z<.555))
 def heat(src):
    return csgraph.dijkstra(mat,indices=np.flatnonzero(src),min_only=True,directed=False)
 d0=heat(tor|hips)
 d1=heat(arms)
 T=bias(w,.095,.154)
 reach=bias(d0-d1,.0,.054)
 # Rein in the armpit and bind fingertips directly to the wrist, avoiding thin links to the belt.
 if name=='man-in-waistcoat':T=np.maximum(T,bias(-y,.046,.08)*bias(z,.552,.584)*bias(z,.649,.61))
 m=np.where(d0<1.,.866*reach+.134*T,T)
 m=np.maximum(m,bias(w,.145,.16)*bias(z,.363,.431)*bias(z,.802,.73))
 m*=bias(z,.83,.717)*bias(z,.344,.409)
 m=np.clip((m-.085)/.83,0,1)
 if name=='carpenter-character':m=np.maximum(m,((w>.145)&(z>.353)&(z<=.547)).astype(float))
 a=mat.copy();a.data=np.exp(-a.data/.027)
 from scipy.sparse import diags
 a=diags(1/np.maximum(1e-6,np.asarray(a.sum(axis=1)).ravel()))@a
 for _ in range(4):m=(a@m)*.47+m*.53
 m=bias(m,.118,.869)
 W={}
 if name=='woman-in-casual-clothes':
    # Separate scan of both forearms. Connected UV islands keep each
    # dangling sleeve entirely under the control of the arm to which it belongs.
    ij=(z[p]<.708)&(z[q]<.708)
    sub=coo_matrix((np.ones(ij.sum()),(p[ij],q[ij])),shape=mat.shape)
    ns,ids=csgraph.connected_components(sub,directed=False)
    for i,cnt in enumerate(np.bincount(ids)):
        if cnt<=45:continue
        ix=ids==i
        if np.max(z[ix])>.632:
            val=float(abs(np.median(x[ix]))>.11)
            factor=bias(z[ix],.708,.656)
            m[ix]=val*factor+(1.-factor)*m[ix]
 # Bend predominantly around the elbows, thighs and knees. Preserve the soles as rigid islands.
 foot=bias(z,.105,.058)
 shin=bias(z,.328,.206)-foot
 leg=bias(z,.563,.426)-shin-foot
 low=bias(z,.576,.439)
 leg=np.maximum(leg,.0)
 chest=bias(z,.547,.716)
 head=bias(z,.786,.878)
 W['hips']=(1-m)*np.maximum(0.,1-leg-shin-foot-chest)
 W['chest']=(1-m)*(chest-head)
 W['head']=(1-m)*head
 for side,sign in [('l',1.),('r',-1.)]:
    l=bias(x*sign,-.014,.014)
    W[side+'hip']=leg*(1-m)*l;W[side+'knee']=shin*(1-m)*l;W[side+'ankle']=foot*(1-m)*l
    if name=='man-in-waistcoat':
        fore=bias(.951*abs(x)+.65*(z-.574),.198,.101)
        palm=bias(w,.064,.027)
        hr=bias(x*sign,-.013,.013)
    else:
        fore=bias(z,.687,.568)
        palm=bias(z,.524,.461)
        hr=l
    W[side+'shoulder']=m*hr*(1.-fore)
    W[side+'elbow']=m*hr*np.maximum(0,fore-palm)
    W[side+'wrist']=m*hr*palm
 # Relax the borders of the heat field and renormalise after diffusion.
 w=np.stack(list(W.values()),axis=-1)
 for _ in range(3):w=(a@w)*.72+w*.28
 w=np.where(w<.002,0.,w)
 w/=np.maximum(1e-6,w.sum(-1,keepdims=True))
 return dict(zip(W,w[rev].T))
@lru_cache(10)
def rig(name):
 v,f=body('mestre' if name=='carpenter-character' else name)
 B=skeleton(name)
 W=weights(name,v,f,B)
 return v,f,B,W
def solve(name,take,times,cycle=False,mode='face',constraint=None):
 v,f,B,W=rig(name)
 p=sample(take,mode)
 raw=p
 ids=np.asarray(times,dtype=int)
 total=len(ids);repeat=lambda x:np.broadcast_to(x,(total,3))
 height=np.percentile(p['head'][:,2],99)/.934
 if take in ['26_11','26_10']:height=1.814
 if take.startswith('62'):height=1.744
 if take.startswith('77'):height=1.676
 p={k:q[ids]/height for k,q in p.items()}
 # Remove the constant forward progression for a repeatable walk cycle.
 if cycle:
    d=p['root'][-1]-p['root'][0];d[2]=0
    drift=d*np.linspace(0.,1.,total)[:,None]
    p={k:q-drift for k,q in p.items()}
    period=np.linalg.norm(d[:2])
 else:period=0.
 x0=p['lhipjoint']-p['rhipjoint'];xc=p['lclavicle']-p['rclavicle']
 z0=p['lowerback']-p['root']
 origin=(p['lhipjoint']+p['rhipjoint'])*.5
 R0=frame(x0,.517*unitv(z0)+.483*np.array([0,0,1.]))
 Rc=frame(xc,p['lowerneck']-p['lowerback'])
 yaw=R0.copy()
 Ret={'hips':.09*p['root']+.91*origin,'chest':.612*p['lowerback']+.388*p['upperback']}
 Ret['throat']=p['lowerneck']
 Ret['neck']=p['lowerneck']*.715+p['upperneck']*.285
 Et=unitv(p['head']-p['lowerneck'])
 Ret['head']=Ret['neck']+Et*.083
 T={'hips':R0,'chest':Rc,'head':frame(xc,Et)}
 for side,sign in [('l',1.),('r',-1.)]:
    get=lambda key:p[side+key]
    def put(k,val):Ret[side+k]=val
    put('hip',get('hipjoint')+sign*.012*R0[:,:,0])
    put('knee',get('femur')+sign*.0115*R0[:,:,0])
    foot0=get('tibia')
    put('ankle',foot0+sign*.009*R0[:,:,0]+[0,0,.008])
    put('toe',get('toes')+sign*.009*R0[:,:,0])
    put('shoulder',get('clavicle')-.013*Rc[:,:,2])
    put('elbow',get('humerus'))
    put('wrist',get('wrist'))
    put('hand',get('hand')*.223+get('fingers')*.777)
 if constraint:constraint(Ret)
 for s in ['l','r']:
    for a,b,rot0 in [('hip','knee',R0),('knee','ankle',R0),('ankle','toe',R0),('shoulder','elbow',Rc),('elbow','wrist',Rc),('wrist','hand',Rc)]:
        k=s+a;target=Ret[s+b]-Ret[k];src=B[s+b]-B[k]
        if a=='ankle':
            line=unitv(target)
            line[:,2]=line[:,2]*.816-.118
            target=line
            rot0=frame(R0[:,:,0],repeat([0.,0.,1.]))
        if a=='wrist' and not constraint:
            target=.625*unitv(target)+.375*unitv(Ret[k]-Ret[s+'elbow'])
        T[k]=turn(rot0@src,target)@rot0
 # LBS blend with axial correction splits at both joint heads.
 out=np.zeros((total,len(v),3),dtype='f')
 for k,w in W.items():
    ix=w>0
    start=Ret[k]
    end={'hip':'knee','knee':'ankle','shoulder':'elbow','elbow':'wrist'}.get(k[1:],'')
    Rk=T[k]
    if end:
        src=B[k[0]+end]-B[k];dst=Ret[k[0]+end]-start
        a=unitv(src);A=.68*Rk+.32*(Rk+(dst-Rk@src)[:,:,None]*a[None,None,:]/np.linalg.norm(src))
    else:A=Rk
    out[:,ix]+=((v[ix]-B[k])@A.transpose(0,2,1)+start[:,None,:])*w[None,ix,None]
 # Vertical correction keeps lowest shoe on the ground throughout a stride.
 dz=out[:,:,2].min(-1)
 dz=.75*dz+.25*gaussian_filter1d(dz,.57)
 out[:,:,2]-=dz[:,None]
 for q in Ret.values():q[:,2]-=dz
 if cycle:
    # Join a very small mismatch in stride shape over 2 exposure samples.
    for k0 in [out,*Ret.values()]:
        err=(k0[0]-k0[-1])*.5
        for j,scale in enumerate([1.,.516,.176,.029]):
            k0[j]-=err*scale;k0[-1-j]+=err*scale
 data={'co':out,'period':np.float32(period),'times':ids,'actor':'mestre' if name=='carpenter-character' else name,'take':take}
 for key in ['hand','elbow','ankle','wrist','shoulder','toe']:
    for s in sides:data[s+key]=Ret[s+key].astype('f')
 data['head']=Ret['head'].astype('f');data['headrot']=T['head'].astype('f')
 return data
def dump(label,name,take,start,end,N,cycle=False,mode='face',constraint=None):
 data=solve(name,take,np.rint(np.linspace(start,end,N+1)).astype(int),cycle,mode,constraint)
 np.savez(output/(label+'.npz'),**data)
 print(label,take,round(float(data['period']),3),np.round(data['co'][:,:,2].max(1).min(),3),np.round(data['co'][:,:,2].max(1).max(),3))
 return data
if __name__=='__main__':
 for n,prefix in [('carpenter-character','c'),('construction-worker-character','v'),('man-in-waistcoat','b')]:
    dump(prefix+'lift',n,'26_11',53,453,24)
    dump(prefix+'look',n,'77_01',464,736,18)
    dump(prefix+'walk',n,'07_01',71,201,15,True,'travel')
    dump(prefix+'hammer',n,'62_07',262,610,24)
    dump(prefix+'sweep',n,'79_55',113,513,30)
