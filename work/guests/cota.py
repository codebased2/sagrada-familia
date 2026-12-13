"""Panel set on tower of Christ. Motion transfer with fixed foot contacts,
forearm IK, individually moving fingers, tensioned straps stitched to the torso.
The poses and exact hand movements are artistic interpretation."""
import json
from refit import *
from corda import ropehand,seam
from sastre import cut_body,Hand,unit,root,H
config=json.loads((root/'guests/cota.json').read_text())
frames=np.arange(1179,1203)
path=np.asarray(config['camins'])
def rp(z):
    r=np.interp(z,[135,140,142.5],[5.625,4.93,4.55])
    d=np.interp(z,[91,145],[.301,.204])
    R=r-d
    W=(r+d)*np.sin(np.pi/12.)
    return R,W,(r+d)*np.cos(np.pi/12.)-R
def table(*t):return np.interp(frames,*np.array(t).T)
def behind(x,z,dt):
    # Inverse of the section of the installed inclined W-shaped panel.
    x0,y0,h,a=(np.interp(min(dt,1198),path[:,0],arr) for arr in path.T[1:])
    R,W,w=rp(np.clip(z+138.504-h,139.5,142.5))
    u=np.clip(abs((x-x0)/W),0.,1.)
    y=4.55-R-w*u**1.967+.452
    return y+y0+(x-x0)*np.sin(a)
def poses(label):
    X,Y,height,sign,no=config['crew'][label]
    adjust()
    times=table((1179,468),(1182,448),(1186,417),(1189,402),(1193,383),(1195,378),(1198,365),(1200,366),(1202,375))
    if sign<0:times=np.rint(times*.713+118+np.sin(frames*.411)*6.)
    times=np.rint(times).astype('i')
    v0=solve('carpenter-character','26_11',times)
    def fix(q):
        q['hips'][:,0]+=.007*sign
        toe=table((1179,.0),(1183,.016),(1189,.043),(1194,.07),(1198,.089),(1202,.048))
        if sign<0:toe+=table((1179,.0),(1183,.006),(1188,.041),(1193,.081),(1199,.019),(1202,-.039))
        dr=table((1179,.003),(1185,.056),(1189,.122),(1191,.107),(1194,.124),(1198,.168),(1202,.078))
        if sign<0:dr+=table((1179,-.035),(1186,-.019),(1190,.032),(1194,.046),(1198,-.006),(1202,-.066))
        for key,f in [('chest',.451),('neck',.92),('throat',.885),('head',1.)]:
            q[key][:,1]-=dr*f/height
            q[key][:,0]+=sign*toe*f/height
            q[key][:,2]-=toe*f*.35/height
        for i,side in [('l',1),('r',-1)]:
            for name in ('ankle','toe','knee','hip'):
                j=i+name
                w=1. if name not in ('knee','hip') else .4 if name=='knee' else 0.
                q[j][:,1]+=(-.016-.066*side*sign)*w/height
                q[j][:,0]+=side*.042*w/height
                if w>.98:
                    q[j][:,:2]=np.median(q[j][:,:2],axis=0)
            q[i+'shoulder'][:,1]-=dr*.852/height
            q[i+'shoulder'][:,0]+=sign*toe*.822/height
            q[i+'shoulder'][:,2]-=toe*.271/height
            # One hand reaches the arris first. The other trails and steadies
            # the lower block as the tendon plates are brought into alignment.
            inner=side==sign
            age=(frames-(1180.401+int(sign>0)*.64+(.0 if inner else 2.732)))/7.611
            u=bias(age,.0,1.)
            free=bias(frames,1197.055+(not inner)*1.441+1.241*(sign>0),1199.783+.971*(sign>0)+1.11*(not inner))
            reach=u*(1.-free*.817)
            z=table((1179,1.084),(1184,1.194),(1188,1.468),(1191,1.602),(1193,1.586),(1195,1.423),(1198,1.262),(1202,1.164))
            if not inner:z-=table((1179,.107),(1189,.173),(1193,.061),(1200,.157))
            if sign<0 and inner:z-=table((1179,.317),(1186,.357),(1192,.119),(1194,.079),(1198,-.071))
            z+=sign*.038
            # From contact until release the palm follows one particular
            # point on the descending stone. The second hand finds it later.
            tContact=(1192. if sign<0 else 1189.49)+float(not inner)*.93
            track=np.interp(np.minimum(frames,1198.),path[:,0],path[:,3])
            grip=(1.212 if sign<0 else 1.274)-(.108 if not inner else .0)
            if sign>0 and inner:
                # The forearm reaches high once and folds with the load. Free
                # motion joins at the actual material point with no earlier swipe.
                z=table((1179,1.192),(1182,1.347),(1184,1.532),(1186,1.642),(1188,1.754),(1189,1.751),
                        (1190,1.669),(1191,1.609),(1192,1.519),(1202,1.274))
                z=z+(track+grip-z)*bias(frames,1188.53,tContact)
            else:z=(track+grip-z)*bias(frames,tContact-2.87,tContact)+z
            z+=(.126 if sign<0 else .018)*free
            dy=table((1179,.329),(1187,.241),(1190,.158),(1192,.084),(1193,.033),(1194,.0),(1199,.0),(1202,.192))
            if not inner:dy+=table((1179,.111),(1193,.083),(1195,.0),(1202,.16))
            if sign>0 and inner:dy=table((1179,.356),(1184,.295),(1186,.175),(1188,.079),(1189,.013),(1190,.0),(1202,.0))+.134*free
            else:dy=dy*(1.-bias(frames,tContact-2.8,tContact))+.107*free
            x=side*((.224 if sign<0 else .188) if inner else .157)
            # The shorter worker hauls the line instead of mirroring the
            # palm contact. The other hand stays inboard during the lift.
            if sign<0 and inner:
                hx=table((1179,-.262),(1183,-.349),(1186,-.433),(1189,-.405),(1191,-.361),(1194,-.431),(1197,-.394),(1200,-.345),(1202,-.312))
                hy=table((1179,.426),(1182,.459),(1186,.387),(1189,.338),(1192,.476),(1194,.441),(1197,.363),(1200,.432),(1202,.511))
                hz=table((1179,1.12),(1182,1.284),(1186,1.413),(1188,1.386),(1192,1.203),(1194,1.187),(1197,1.079),(1200,1.017),(1202,1.031))
                u[:]=1.
            if not inner:
                u=bias(frames,1182.,1187.)
                reach=.88*u
            for j,f in enumerate(frames):
                a=q[i+'shoulder'][j]*height
                old=q[i+'wrist'][j]*height
                wall=behind(X+x,z[j],max(f,1187)) if f>=1186 else .069
                w=np.array([x,wall-Y+.056+dy[j],z[j]-.067])
                w=old*(1.-reach[j])+w*reach[j]
                if sign<0 and inner:
                    w=np.array([hx[j],hy[j]-Y,hz[j]])
                if not inner:
                    # Elbow bent beside the torso, on the standing rail.
                    wt=np.array([x*1.336,.373-.032*sign-Y,1.073+.023*np.cos(.517*f+sign)])
                    w=(1.-u[j])*old+u[j]*wt
                if f>=1188 and f<=1199:
                    w[1]=max(w[1],behind(X+w[0],w[2]+.103,f)-Y+.056)
                axis=unit(w-a)
                length=np.linalg.norm(w-a)
                L1=.192*height;L2=.159*height
                length=min(L1+L2-.007,length)
                w=a+axis*length
                # The elbow passes outside and slightly below the hand.
                outer=unit(np.array([side*(.511 if inner and sign>0 else .286 if inner else .616),.06,-1.117]))
                outer=unit(outer-axis*(axis@outer))
                u0=(L1*L1-L2*L2+length**2)/(2*length)
                p=a+axis*u0+outer*np.sqrt(max(.000001,L1**2-u0**2))
                pts=q[i+'elbow'][j]
                q[i+'elbow'][j]=pts*(1.-u[j])+p*u[j]/height
                q[i+'wrist'][j]=w/height
                q[i+'hand'][j]=(w+.078*unit(axis*.54+np.array([-.09*side,0.,.794])))/height
    a=solve('carpenter-character','26_11',times,constraint=fix)
    np.savez(output/(label+'.npz'),**a)
    for name,side in [('r',-1),('l',1)]:
        z=a[name+'wrist']*height
        print(label,name,'target delta at contact, cm',np.round([100*(z[j,1]+Y-.058-behind(X+z[j,0],z[j,2]+.103,f)) for j,f in enumerate(frames) if 1194<=f<=1199],1),flush=True)
    return a
def harness(v,arms,co):
    # Follow the back of the vest with a grid of weighted sampled cloth points.
    # Work in unposed spatial coordinates. Subdivide the width into a folded
    # and reflective central band plus the two selvages and seam binding.
    ix=np.flatnonzero((~arms)&(v[:,2]>.365)&(v[:,2]<.86)&(abs(v[:,0])<.151))
    vv=v[ix];n=len(co);surf=[];faces=[];mats=[]
    mask=vv[:,1]>.004
    trees=[cKDTree(q[:,[0,2]]) for q in [vv[~mask],vv[mask]]]
    indices=[ix[~mask],ix[mask]]
    def sample(pos,side,pad):
        d,nbr=trees[side].query(pos,k=17)
        ks=indices[side][nbr]
        w=np.exp(-(d*d-d[:,:1]**2)/.000042)
        y=v[ks,1]
        w*=np.exp(np.clip((y-y.mean(-1,keepdims=True))*(122 if side else -122),-12.,12.))
        w=w/np.maximum(w.sum(-1,keepdims=True),1.e-25)
        ret=np.einsum('fabc,ab->fac',co[:,ks],w)
        ret[:,:,1]+=pad*(1 if side else -1)
        return ret
    def strip(line,side,width,pad,band=False):
        grad=np.gradient(line,axis=0)
        u=unit(np.column_stack((grad[:,1],-grad[:,0])))
        div=np.array([-.5,-.451,-.29,-.228,.22,.29,.451,.5])
        points=line[:,None,:]+u[:,None,:]*width*div[None,:,None]
        cell=sample(points.reshape(-1,2),side,pad)
        cell[:,:,1]+=np.tile((.0016*(1.-div**2*4)),len(line))*(1 if side else -1)
        # Relax high-frequency ripples in the woven tape.
        for _ in range(2):
            cell[:,8:-8]=.61*cell[:,8:-8]+.195*(cell[:,:-16]+cell[:,16:])
        lo=sum(a.shape[1] for a in surf);surf.append(cell)
        for j in range(len(line)-1):
            for k in range(7):
                a=lo+j*8+k
                col=8 if k in (0,6) else (9 if k in (2,4) and j%3!=2 else 7)
                if band:col=8 if k!=3 else 10
                faces.extend([(a,a+1,a+9),(a,a+9,a+8)]);mats.extend([col,col])
    for sgn in [-1.,1.]:
        z=np.linspace(.516,.801,49)
        x=np.interp(z,[.515,.637,.682,.744,.8],[.091,.028,-.011,-.041,-.074])*sgn
        strip(np.column_stack((x,z)),1,.028,.0071+sgn*.0017)
        strip(np.column_stack((sgn*np.interp(z,[.516,.676,.8],[.076,.042,.081]),z)),0,.031,.0061)
        # Up and over the shoulder cap. The far end joins the front strap
        # of the opposite sign. Interpolate the sampled vest across its top.
        a=sample(np.column_stack((-sgn*.074+np.linspace(-.0135,.0135,8),np.full(8,.801))),1,.0082)
        b=sample(np.column_stack((-sgn*.081+np.linspace(-.0145,.0145,8),np.full(8,.801))),0,.0099)
        arc=[]
        for j in range(13):
            t=j/12.
            m=a*(1-t)+b*t
            m[:,:,2]+=(.035+.002*np.cos(t*3.+sgn))*np.sin(t*np.pi)**.642
            m[:,:,0]+=.0021*np.sin(t*np.pi)
            arc.append(m)
        off=sum(a.shape[1] for a in surf);surf.append(np.concatenate(arc,axis=1))
        for j in range(12):
            for k in range(7):
                m=off+j*8+k
                faces.extend([(m,m+1,m+9),(m,m+9,m+8)])
                c=7 if k not in (0,6) else 8
                mats.extend([c,c])
    for d in [0,1]:
        x=np.linspace(-.115,.115,33)
        strip(np.column_stack((x,.523+.003*np.sin(x*13))),d,.035,.0084,True)
        strip(np.column_stack((x,.683+.007*np.sin(x*7))),d,.017,.0083,True)
    ring=sample(np.array([[0.,.662],[.0,.713]]),1,.019)
    return np.concatenate(surf,axis=1),np.array(faces,dtype=np.int32),np.array(mats,dtype=np.int32),ring
def build(label):
    a=poses(label)
    X,Y,height,sign,no=config['crew'][label]
    m=np.load(root/'cast/mesh/mestre.npz')
    v=m['v'];v/=v[:,2].max()
    seq,F,ma,mark,v,arms=cut_body(v,m['f'],a['co'])
    seam(seq,v,arms,F,ma,mark,sign)
    straps,ff,mm,points=harness(v,arms,seq)
    ff+=seq.shape[1]
    F=np.vstack((F,ff))
    seq=np.concatenate((seq,straps),axis=1)
    ma=np.r_[ma,mm]
    mark=np.r_[mark,np.ones(straps.shape[1],dtype='f')]
    hands=[];guide=[]
    for i,f in enumerate(frames):
        surf=Hand()
        for j,side in [('r',-1),('l',1)]:
            inner=side==sign
            edge=seq[i,:len(v)][arms&(side*v[:,0]>.0)&(v[:,2]<.566)].mean(0)
            ang=(1.368 if sign<0 else 1.039)+(.14 if inner else -.08)+.127*np.cos(f*.389+side*.718)
            relax=max(1.-bias(f,1185.43+(not inner)*1.58,1191.711+(sign>0)*1.68),bias(f,1197.14+(not inner)*.87+1.143*(sign>0),1200.19+(sign>0)))
            if sign<0 and inner:
                guide.append(ropehand(surf,f,a[j+'wrist'][i],a[j+'elbow'][i],edge))
            else:
                if inner:
                    # Gloves turn and spread as the pads meet the same ashlar. 
                    ang=np.interp(f,[1179,1185,1188,1189,1192,1196,1198,1201],[.676,1.008,1.318,1.416,1.433,1.453,1.396,.866])
                    relax=max(1.-bias(f,1183.61,1189.22),bias(f,1198.411,1200.647))
                else:relax=max(.712,relax)
                surf.geom(f,side,a[j+'hand'][i],a[j+'wrist'][i],a[j+'elbow'][i],edge,relax,a[j+'wrist'][i,1]*H,ang,tailored=True)
        hands.append(np.array(surf.verts,dtype='f')/H)
    F=np.vstack((F,np.array(surf.faces,dtype=np.int32)+seq.shape[1]))
    seq=np.concatenate((seq,np.array(hands)),1)
    ma=np.r_[ma,np.array(surf.ma,dtype='i')]
    mark=np.r_[mark,np.ones(len(hands[0]),dtype='f')]
    assert np.isfinite(seq).all()
    print(label,seq.shape,F.shape,seq[:,:,:].min((0,1)),seq.max((0,1)))
    np.savez(root/'guests'/(label+'.npz'),co=seq,f=F,m=ma,t=mark,ring=points,guide=np.asarray(guide))
if __name__=='__main__':
    for label in config['crew']:build(label)
