"""Seat the palms on a moulded shaft in the trench. SI units. Two asymmetrical contacts."""
from sastre import *
import sastre
from scipy.ndimage import gaussian_filter1d,maximum_filter,map_coordinates,gaussian_filter
sastre.H=H=1.741
def solve():
 m=np.load(root/'cast/mesh/mestre.npz');v=m['v'];v/=v[:,2].max();f=m['f']
 a=np.load(root/'guests/poses/creceive.npz')
 seq,F,ma,mark,v,arms=cut_body(v,f,a['co'])
 # Spread the weight forward through the near knee, rear heel turned outward.
 x,y,z=v.T
 L=ease((x+.027)/.054);R=1.-L
 footz=ease((.431-z)/.38)*~arms;knee=gauss((z-.266)/.106)
 lower=ease((.52-z)/.35)*~arms
 seat=gauss((z-.486)/.154)*(~arms)
 sleeve=gauss((z-.664)/.058)*arms
 for i,q in enumerate(seq):
    p=i/31.
    t=ease((p-.214)/.416)-.628*ease((p-.744)/.22)
    q[:,1]+=footz*(.091*R-.044*L)+seat*(-.023*t+.013)+knee*(-.036*t-.027*L)
    q[:,0]+=(.029*L-.047*R)*lower+.034*t*seat+.008*knee*np.sign(x)
    q[:,2]-=gauss((z-.435)/.192)*(.019*t+.009)*~arms
    q[:,0]+=(y-.019)*(.27*R-.053*L)*ease((.116-z)/.064)
    q[:,1]-=(x+.062)*R*.227*ease((.116-z)/.064)
    # Compensate skin collapse on the inside of the elbow under flexion.
    for side,lab in [(-1,'r'),(1,'l')]:
        t0=a[lab+'elbow'][i]
        offset=(q-t0)
        take=gauss((z-.676)/.051)*(np.sign(x)==side)*arms
        q+=take[:,None]*unit(offset)*.0058
        q[:,0]+=.006*side*take*np.sin(p*6-.3)
    q[:,1]+=(.014*R-.023*L)*gauss((z-.617)/.128)*~arms*(t+.36)
 # Surface buffer in YZ for the actual worn stone. Interpolate with a millimetre of palm compression.
 rock=np.load(root/'surf/dovella.npz')['v']
 rock=rock[rock[:,0]>.36]
 lut=np.zeros((331,261),'f')
 np.maximum.at(lut,(np.clip(np.rint((rock[:,1]+.66)/.004),0,330).astype(int),np.clip(np.rint((rock[:,2]+.11)/.003),0,260).astype(int)),rock[:,0])
 lut=gaussian_filter(maximum_filter(lut,size=(5,6)),(2.02,1.77))-.008
 hand=[];angle=-1.524
 rot=np.array([[np.cos(angle),np.sin(angle),0],[-np.sin(angle),np.cos(angle),0],[0,0,1]])
 for i in range(len(seq)):
    frame=72+26*i/31
    surf=Hand()
    for j,side in [('r',-1),('l',1)]:
        edge0=seq[i,(arms&(side*v[:,0]>0.)&(v[:,2]<.566))].mean(0)
        f=frame-.249*(side+1)
        relax=np.interp(f,[72,78,84,86,87.1,88.34,91,94,98],[.87,.72,.51,.267,.09,.018,.043,.434,.923])
        phi=np.interp(f,[72,75,82,85,86.9,88,89.1,91,94,98],[-.72,-.37,.079,.32,.334,.177,-.092,-.211,-.484,-.72])-.053*side
        wrist=a[j+'wrist'][i].copy();kn=a[j+'hand'][i].copy()
        dd=np.interp(f,[72,80,86,87.55,89.34,91,94,98],[0,0,.001,.025,-.006,-.018,-.021,0])
        delta=np.array([-.029*side,-.011,dd+(-.019 if side>0 else .012)])/H
        surf.geom(frame,side,kn+delta,wrist+delta,a[j+'elbow'][i],edge0,relax,-.453+.008*side,phi)
    out=np.array(surf.verts)
    if frame>85.7:
        lift=np.interp(frame,[85,86,87,88,89],[1.047,.717,.387,.127,.001])
        xyz=out@rot+np.array([1.359,.052,.003-.869-lift])
        bound=map_coordinates(lut,[(xyz[:,1]+.66)/.004,(xyz[:,2]+.11)/.003],order=1,mode='constant')
        diff=xyz[:,0]-bound
        k=np.minimum(diff-.0015,0)
        corr=(np.sqrt(k*k+.000056)-k)*.5
        # A slight inward curl of the index and ring fingers when gripping a curved support.
        corr-=np.maximum(.0,diff-.006)*gauss(diff/.081)*.36
        for lo,b in [(0,len(out)//2),(len(out)//2,len(out))]:
            # Treat each hand as a rigid palm, avoid shearing the fingertips to achieve contact.
            rigid=np.clip(np.quantile(corr[lo:b],.991),0,.145)
            blend0=np.ones((b-lo,))
            blend0[:7*24]=np.repeat([.02,.087,.209,.441,.76,.94,.991],24)
            corr[lo:b]=blend0*(.77*rigid+.23*corr[lo:b])
        out+=corr[:,None]*rot[:,0]
        if 86.5<frame<93:print(i,'near pad',diff.min(),np.mean(corr),np.max(corr))
    hand.append(out.astype('f')/H)
 ff=np.array(surf.faces,dtype='i')+seq.shape[1];F=np.vstack((F,ff));co=np.concatenate((seq,np.array(hand)),1)
 ma=np.r_[ma,np.array(surf.ma,dtype='i')];mark=np.r_[mark,np.ones(len(hand[0]),dtype='f')]
 assert np.isfinite(co).all()
 print('integration',co.shape,F.shape,len(ma),np.bincount(ma))
 np.savez(root/'guests/peo.npz',co=co,f=F,m=ma,t=mark)
if __name__=='__main__':solve()
