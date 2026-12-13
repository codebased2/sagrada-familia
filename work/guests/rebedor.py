"""A single continuous CMU take for two catches at the first loading gallery.
The receiver stands at the narrow end of the stone. Hand orientation and
separation are tied to its cross-section, with a separate release on each run.
"""
from refit import *
from sastre import Hand,ease,cut_body,root
import sastre
from scipy.interpolate import PchipInterpolator
sastre.H=H=1.701
# The stone is .991 by .641 and the gin arm is aligned to local +x. The
# receiver's local -Y is the incident ray. 1.038 m from origin to ankles.
D=.5425
f=np.arange(270,332)
def curve(seq):
 keys,values=zip(*seq)
 return PchipInterpolator(keys,values)(np.clip(f,keys[0],keys[-1]))
times=curve([(270,370),(275,391),(280,403),(283,377),(285,353),
(286,339),(288,301),(290,273),(291,265),(293,273),(297,351),(301,398),
(304,402),(306,376),(309,370),(313,395),(315,366),(316,348),(317,327),
(319,304),(321,278),(323,269),(324,281),(326,309),(329,369),(331,389)]).round().astype(int)
# Both catches are finished as the block touches down, then the arms
# retreat before the timber rollers begin turning.
arrival=curve([(270,.0),(280,.01),(284,.188),(285,.484),(286,.792),(287,1.),
(290,1.),(291,.731),(292,.343),(294,.0),(311,.0),(314,.217),(315,.376),(316,.843),
(317,1.),(322,1.),(323,.9),(324,.431),(325,.219),(327,.0)])
z0=curve([(270,.87),(279,.877),(283,1.002),(285,1.177),(286,1.124),
(287,.946),(288,.695),(289,.554),(290,.484),(291,.434),(292,.389),(294,.527),
(299,.941),(305,.879),(308,.903),(312,.998),(314,1.107),(315,1.114),(316,.983),
(317,.838),(318,.731),(319,.663),(320,.591),(321,.518),(322,.477),(323,.424),
(324,.427),(326,.614),(330,.913)])
dx=curve([(270,.029),(279,-.017),(285,.125),(286,.061),(287,.03),(288,.0),(291,.0),
(294,-.033),(299,.048),(307,.026),(313,.005),(315,.113),(316,.055),(318,.0),(324,.0),(329,-.027)])
def body():
 adjust()
 base=solve('carpenter-character','26_11',times)
 def meet(q):
    # Shift in the direction of the outside palm on the approach.
    n=len(times)
    for part in ['hips','neck','head','chest','throat','lshoulder','rshoulder']:
        q[part][:,0]+=(.237 if part=='hips' else .356)*dx/H
        q[part][:,1]+=.0122*arrival/H
    # Keep the back foot braced. Hip weight travels through the near knee.
    for lab,side in [('l',1),('r',-1)]:
        q[lab+'ankle'][:,1]+=(.013 if side==1 else -.061)/H
        q[lab+'toe'][:,1]+=(.013 if side==1 else -.061)/H
        q[lab+'knee'][:,1]+=(.011 if side==1 else -.033)/H
        q[lab+'knee'][:,0]+=side*.036/H
        q[lab+'shoulder'][:,1]-=(.055-.021*side)*arrival/H
        s=q[lab+'shoulder']
        pole=unitv(np.broadcast_to(np.array([.881*side,.713,-.291]),s.shape))
        g=arrival
        wrist=q[lab+'wrist']
        dz=(q[lab+'hand']-base[lab+'hand'])[:,2]
        target=np.stack([dx+.241*side+side*.059*(1.-g),
            -(D-.075)*g-(.197+.034*np.sin(f*.514))* (1.-g),
            z0+side*(.031+.019*g)],1)/H
        target[:,2]+=dz
        q[lab+'wrist']=target
        q[lab+'hand']=target+np.stack([-.045*side*g,-.051*g-.032*(1.-g),-.066*g-.104*(1.-g)],1)/H
        axis=unitv(target-s)
        a=target-s
        plane=unitv(pole-dot(pole,axis)[:,None]*axis)
        length=norm(a)
        u=(length**2+.197**2-.165**2)/np.maximum(1.e-5,2.*length)
        q[lab+'elbow']=s+u*axis+np.sqrt(np.maximum(.0001,.195**2-u**2))*plane
 data=solve('carpenter-character','26_11',times,constraint=meet)
 np.savez(output/'crebedor.npz',**data)
 return data
def dress(data):
 m=np.load(root/'cast/mesh/mestre.npz');v=m['v'];v/=v[:,2].max();f0=m['f']
 seq,F,ma,mark,v,arms=cut_body(v,f0,data['co'])
 hands=[]
 for i,frame in enumerate(f):
    hand=Hand()
    for lab,side in [('r',-1),('l',1)]:
        edge0=seq[i,(arms&(side*v[:,0]>0.)&(v[:,2]<.566))].mean(0)
        hand.geom(frame,side,data[lab+'hand'][i],data[lab+'wrist'][i],data[lab+'elbow'][i],edge0,
          1.-arrival[i],wall=-D+.055,ang=-.428-.45*arrival[i])
    hv=np.array(hand.verts,dtype='f')
    hv[:,1]=np.maximum(-D-.004,hv[:,1])
    if arrival[i]>.9: print(frame,round(float(hv[:,1].min())+D,4),round(float(hv[:,2].min()),3),round(z0[i],3))
    hands.append(hv/H)
 ff=np.array(hand.faces,dtype='i')+seq.shape[1];F=np.vstack((F,ff));co=np.concatenate((seq,np.array(hands)),1)
 ma=np.r_[ma,np.array(hand.ma,dtype='i')];mark=np.r_[mark,np.ones(len(hands[0]),dtype='f')]
 assert np.isfinite(co).all()
 np.savez(root/'guests/rebedor.npz',co=co,f=F,m=ma,t=mark)
 print('integration',co.shape,F.shape,len(ma),np.bincount(ma))
if __name__=='__main__':dress(body())

