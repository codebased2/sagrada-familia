"""Crop held tools off the rest pose. Guide hand separation to the two handles at the top of the lift."""
from retarget import *
def pail(q):
    l=q['lhand'];r=q['rhand'];c=(l+r)*.5
    diff=l-r
    weights=bias(c[:,2],.328,.146)
    j=int(np.argmin(c[:,2]))
    weights[j:]=1.
    c[j:,2]=np.maximum(.081,c[j:,2])
    diff=unitv(diff*np.array([1.,1.,.5]))*.348
    for i,sg in [('l',1.),('r',-1.)]:
        target=c+sg*.5*diff
        # Both knuckles clasp the handles, forearms trail the hands.
        d=(target-q[i+'hand'])*weights[:,None]
        q[i+'hand']+=d
        q[i+'wrist']+=d*.853
        q[i+'elbow']+=d*.267
def adjust():
    v,f,B,W=rig('carpenter-character')
    x,y,z=v.T
    for s,i in [('r',-1),('l',1)]:
        B[s+'wrist'][:]=[i*.174,.021,.504]
        B[s+'hand'][:]=[i*.171,.004,.454]
def mirror(label):
    a=dict(np.load(output/(label+'.npz')))
    for k in ['co','times','head','headrot','lhand','rhand','lelbow','relbow','lankle','rankle','lwrist','rwrist','lshoulder','rshoulder','ltoe','rtoe']:
        a[k]=np.concatenate((a[k],a[k][-2::-1]))
    np.savez(output/(label+'cycle.npz'),**a)
if __name__=='__main__':
 adjust()
 for n,prefix in [('carpenter-character','c')]:
    dump(prefix+'lift',n,'26_11',43,452,21,False,'face',pail);mirror(prefix+'lift')
    dump(prefix+'look',n,'77_01',10,239,19);mirror(prefix+'look')
    dump(prefix+'walk',n,'07_01',71,201,17,True,'travel')
    dump(prefix+'hammer',n,'62_07',363,557,19);mirror(prefix+'hammer')
    dump(prefix+'sweep',n,'79_55',146,484,26);mirror(prefix+'sweep')
    dump(prefix+'signal',n,'02_06',553,878,18);mirror(prefix+'signal')
    dump(prefix+'duck',n,'26_10',170,492,18);mirror(prefix+'duck')
    dump(prefix+'carry',n,'70_03',334,546,18);mirror(prefix+'carry')
    dump(prefix+'sight',n,'139_03',55,421,21);mirror(prefix+'sight')
