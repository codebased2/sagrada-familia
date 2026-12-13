"""CMU 18_08 and 19_08 are a recorded dialogue. Use the same time samples
for both bodies. Give nearby listeners an independent resting pose."""
from retarget import *
def make(label,name,take,a,b,N=23,lock=.745,ang=0.,raise0=0.):
    ids=np.rint(np.linspace(a,b,N)).astype(int)
    data=solve(name,take,ids)
    v,f=body(name)
    co=data['co']
    head=data['head']
    feet=[data[k] for k in ['lankle','rankle','ltoe','rtoe']]
    mean=np.mean([np.median(d[1:-1,:2],axis=0) for d in feet],axis=0)
    for k in ['co','lankle','rankle','ltoe','rtoe','lhand','rhand','lwrist','rwrist','head']:
        data[k][...,:2]-=mean
    # The standing visitors stay on their marks. Preserve shoes, ankle
    # rotation and the planted foot throughout a shift of weight.
    w=(1.-bias(v[:,2],.125,.486))*lock
    for k in range(len(co)):
        mid=np.median(co[:5],axis=0)
        co[k]=co[k]*(1.-w[:,None])+w[:,None]*mid
        co[k,:,2]-=co[k,:,2].min()
    # Damp spine-driven head turns, then look back toward the guide.
    sh=.5*(data['lshoulder']+data['rshoulder'])
    for i in range(len(co)):
        shift=(co[i]-head[i]);t=i/(len(co)-1)
        rot=R.from_euler('zx',[ang*(.24+.76*bias(t,.574,.911)),-raise0*(1.-bias(t,.593,.861))])
        q=rot.apply(shift)
        w=bias(v[:,2],.804,.92)*(1.-bias(abs(v[:,0]),.096,.143))
        co[i]+=(q-shift)*w[:,None]
    # Measure the posed height, normalize just once across the sequence.
    ht=np.percentile(co[:,:,2].max(axis=1),98)
    data['co']/=ht
    np.savez(output/(label+'.npz'),**data)
    print(label,name,take,np.round(co.min(axis=(0,1)),3),np.round(co.max(axis=(0,1)),3))
if __name__=='__main__':
    make('guia','woman-in-sweater','19_08',782,1167,31,.978,-.032,.013)
    make('escolta','middle-aged-man','18_08',782,1167,31,.994,-.206,.282)
    make('reposa','chinese-woman-in-casual-clothes','111_28',195,549,25,.937,.241,.081)
    make('parella','man-in-winter-coat','113_21',332,637,25,.975,-.339,.362)
    make('retorn','woman-in-winter-coat','18_08',297,657,23,.974,.298,.194)
