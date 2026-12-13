"""Fit CMU 07_01 to a pushing walk and close the fingers around a 66 mm handrail.
Chair coordinates are normalised by stature in the offline samples. The rig is left
in a single stride parametrised by distance travelled, with a slight side-to-side lean."""
from refit import *
from sastre import cut_body,Hand,unit,root
from math import pi
H=1.781
reach=.915
bar=1.042-.012
def stride():
 adjust()
 t=np.rint(np.linspace(71,201,29)).astype(int)
 ar=np.linspace(0,2*pi,len(t))
 base=solve('carpenter-character','07_01',t,True,'travel')
 def grasp(q):
    centre=q['hips'][:,:2].mean(0)
    for pt in q.values():pt[:,:2]-=centre
    # Subtle stagger and a rearward heel on the pushing side. Both hands follow
    # the rail while the scapulae travel around the upper spine.
    for k,amt,dz in [('hips',.061,.042),('chest',.299,.122),('throat',.415,.181),('neck',.455,.189),('head',.551,.226)]:
        q[k][:,1]-=(amt+.024*np.sin(2*ar-.33))/H
        q[k][:,2]-=(dz-.0157*np.sin(2*ar+.23))/H
    for s,side in [('r',-1),('l',1)]:
        q[s+'hip'][:,1]-=.061/H
        q[s+'hip'][:,2]-=.042/H
        q[s+'knee'][:,1]-=.107/H
        q[s+'knee'][:,0]+=.033*side/H
        q[s+'ankle'][:,0]+=.029*side/H;q[s+'toe'][:,0]+=.029*side/H
        q[s+'shoulder'][:,1]-=(.417+.028*np.sin(2*ar-.33)+.0345*side*np.sin(ar+.279))/H
        q[s+'shoulder'][:,2]-=(.165-.023*np.sin(2*ar+.29)-.011*side*np.sin(ar-.32))/H
        for i,frame in enumerate(t):
            x=side*(.263 if s=='l' else .284)
            dz0=(q[s+'wrist'][i,2]-base[s+'wrist'][i,2])*H
            shoulder=q[s+'shoulder'][i]*H
            knuckle=np.array([x,-reach-.003,bar+.057+dz0])
            wrist=knuckle+[.006*side,.098,.006]
            # Resolve humerus and radius with the arm slightly splayed when flexed.
            vec=wrist-shoulder;d=np.linalg.norm(vec);axis=vec/d
            q0=np.array([side*( .413+.025*np.sin(ar[i])),.224,-.892])
            elbow_dir=unitv(q0-np.dot(axis,q0)*axis)
            la,lb=.341,.296
            u=(d*d+la**2-lb**2)/(2*d)
            elbow=shoulder+u*axis+np.sqrt(max(.00014,la*la-u*u))*elbow_dir
            q[s+'elbow'][i]=elbow/H;q[s+'wrist'][i]=wrist/H;q[s+'hand'][i]=knuckle/H
 A=solve('carpenter-character','07_01',t,True,'travel',grasp)
 for key in ['rhand','rwrist','relbow','rshoulder','rankle']:
    print(key,(A[key][::5]*H).round(3).tolist())
 np.savez(output/'cpushD.npz',**A)
 return A
def fist(hand,side,w0,e):
    # Grip in a vertical plane around the transverse handle. Start at the exposed
    # sleeve edge and finish on the polished topside of the handle.
    x=side*(.263 if side==1 else .284)
    origin=np.array([x,-reach,bar])
    ph=np.linspace(0,2*pi,18,endpoint=False)
    co=np.cos(ph[:,None]);si=np.sin(ph[:,None])
    u=np.array([1.,.0,.0]);v=np.array([0.,1.,0.]);k=np.array([0.,0.,1.])
    wrist=origin+v*.091+k*.048+u*.007*side
    c=unit(wrist-e);b=unit(np.cross(k,c));a=np.cross(c,b)
    # Single wrist skin. Pronated radius, thumb pad and four extensor ridges
    # break the silhouette without an intersection seam between the two pieces.
    tube=[]
    for f,r,t in [(-.362,.042,.039),(-.204,.047,.041),(-.082,.049,.042),(.037,.048,.041),(.149,.048,.04),(.266,.047,.039),(.413,.043,.037),(.521,.04,.035),(.667,.037,.033),(.752,.036,.03),(.793,.0355,.029),(.878,.034,.027),(.924,.034,.025),(.967,.0349,.025),(.992,.035,.024)]:
        k1=min(1.,max(.0,(f-.6)*2.5))
        rr=co*(r+.002*np.sin(2*ph[:,None])*side)
        yy=si*t*(1.+.055*side*co)
        pt=e+(wrist-e)*f+(b*(1-k1)+u*k1)*rr+(a*(1-k1)+k*k1)*yy
        pt[:,2]+=.0013*k1*np.cos(11*ph)*np.maximum(0.,si[:,0])
        tube.append(pt)
    for off,h,w,d,x0 in [(.085,.047,.036,.024,.007),(.074,.046,.039,.023,.006),(.062,.045,.043,.023,.004),(.05,.046,.046,.022,.002),(.035,.049,.047,.021,.001),(.021,.051,.048,.02,.0001),(.012,.053,.046,.018,0.),(.003,.054,.045,.017,0.),(-.008,.052,.043,.014,0.),(-.016,.048,.034,.008,0.)]:
        p=origin+v*off+k*h+u*(co*w+x0*side)+k*si*d
        p[:,2]+=.002*(1+.377*np.cos(6*ph))*np.cos(12.42*ph-.14)*np.maximum(0.,si[:,0])
        tube.append(p)
    hand.ring(np.array(tube),5,False)
    for j,dx in enumerate([-.033,-.011,.011,.031]):
        # Intermediate phalanges follow the shaft, with the middle finger longest.
        r=[.0113,.0122,.0114,.0102][j];loops=[]
        for i,f in enumerate(np.linspace(0.,1.,18)):
            angle=-.006-f*[2.892,2.991,2.88,2.632][j]
            d=v*np.sin(angle)+k*np.cos(angle)
            p=origin+side*dx*u*(1.-.08*f)+d*(.0446+.0124*(1.-f)**4+.003*np.exp(-((f-.43)/.09)**2))
            w=r*(.939+.123*np.cos(5.*np.pi*f))*min(1.,.12+7.71*(1.-f))
            loops.append(p+u*co*w+d*si*w*.956)
        hand.ring(np.array(loops),5,False)
    loops=[]
    for side0,off,h,d in [(-.021,.077,.032,.016),(-.032,.062,.021,.018),(-.047,.049,.012,.017),(-.056,.045,-.006,.015),(-.057,.039,-.022,.014),(-.053,.033,-.033,.011),(-.047,.012,-.043,.002)]:
        loops.append(origin+u*side*side0+v*off+k*h+d*(co*u+si*(v*.883-k*.433)))
    hand.ring(np.array(loops),5,side>0)
def bake(A):
 m=np.load(root/'cast/mesh/mestre.npz');v=m['v'];v/=v[:,2].max();f=m['f']
 seq,F,ma,mark,v,arms=cut_body(v,f,A['co'])
 # Smaller sleeve ease. Wrinkles bunch on the inside of the flexed elbow.
 smooth=lambda x:np.clip(x,0.,1.)**2*(3.-2.*np.clip(x,0.,1.))
 for i,q in enumerate(seq):
    for s,side in [('l',1),('r',-1)]:
        k=A[s+'shoulder'][i]
        elbow=A[s+'elbow'][i]
        rot=elbow-k
        param=np.clip(((q-k)@rot)/(np.dot(rot,rot)+1e-9),0.,1.)
        arm=arms&(np.sign(v[:,0])==side)
        blend=smooth((v[:,2]-.49)/.096)*smooth((.866-v[:,2])/.141)*arm
        d=q-(k+param[:,None]*rot)
        phase=2*pi*i/(len(seq)-1)
        angle=2*np.pi*param*4.693+np.sin(phase+v[:,1]*49.)*.271+v[:,0]*67.
        g=(.117+.033*np.sin(angle)+.042*np.sin(.621*angle+1.12))*blend
        q-=d*g[:,None]
    # The waist cloth stretches, with several folds at the back of the vest.
    x,y,z=v.T
    sign=np.sign(x)
    base=smooth((z-.506)/.042)*smooth((.865-z)/.051)*(~arms)
    h1=2*np.pi*(14.7*z-2.9*x+.232*np.cos(27.*y+13.*x-22.*z+.227*np.sin(phase*2)))
    q[:,1]+=np.sign(y-.02)*base*(.00223*np.cos(h1)+.00136*np.cos(1.621*h1+4.2*x))
    q[:,0]+=sign*base*(.00224*np.cos(.893*h1+48.*y)-.00119*np.sin(h1*2.177))
    for s,side in [('l',1),('r',-1)]:
        blend=smooth((v[:,2]-.49)/.096)*smooth((.866-v[:,2])/.141)*arms*(np.sign(v[:,0])==side)
        q[:,1]+=.0037*blend*np.sin(2*phase+v[:,1]*27.161)
 hands=[]
 for i in range(len(seq)):
    surface=Hand()
    for j,side in [('r',-1),('l',1)]:
        edge0=seq[i,(arms&(side*v[:,0]>0.)&(v[:,2]<.566))].mean(0)
        if i==0:print(j,'cuff',edge0*H)
        fist(surface,side,A[j+'wrist'][i]*H,edge0*H)
    hands.append(np.array(surface.verts,dtype='f')/H)
 ff=np.array(surface.faces,dtype='i')+seq.shape[1];F=np.vstack((F,ff));co=np.concatenate((seq,np.array(hands)),1)
 ma=np.r_[ma,np.array(surface.ma,dtype='i')];mark=np.r_[mark,np.ones(len(hands[0]),dtype='f')]
 co[-1]=co[0]
 assert np.isfinite(co).all()
 print('integration',co.shape,F.shape,len(ma),np.bincount(ma))
 np.savez(root/'guests/empotrar.npz',co=co,f=F,m=ma,t=mark)
if __name__=='__main__':bake(stride())
