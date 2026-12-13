"""Two minute version. Smooth the screen distance travelled by the scaffolds
and nave. Use the original timeline as a stable timebase for our weather and
score cues. Film every new time with a correctly centred physical shutter."""
from guio import root,takes as locked,FPS,timeline
import json, numpy as np,sys
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import gaussian_filter1d
import copy
cuts={'DV07':(22,96,30,'FV07','FH07',86,.363),
      'DN08':(29,117,66,'FN08','FL08',108,.354)}
def timing(k):
    from trajet import roll
    lo,hi,extra,a,b,partition,angle=cuts[k]
    v=roll(k)
    vis=v[:,6]*.42+v[:,7]*.194+v[:,9]*.386
    # Dampen the two brief whip pans between the guide ropes and columns.
    # Weight the eye's path more than the extreme peripheral speed.
    vis=gaussian_filter1d(vis,sigma=3.73)
    q=np.arange(lo-1,hi+1)
    speed=vis[q-1]
    mask=np.clip(np.minimum((q+1.-lo)/13,(hi-q)/13),0.,1.)
    mask=mask**2*(3.-2.*mask)
    if k=='DV07':
        # Give more of the passage to the men on the planks.
        weight=mask*(np.maximum(1.,speed-29.)+.81*speed*np.exp(-((q-69.62)/15.71)**2))
    else:weight=mask*(np.maximum(5.,speed-34.)+.16*speed)
    step=1.+extra*weight/weight.sum()
    old=np.arange(lo-1,hi+2)
    new=np.r_[0.,np.cumsum(step)]+(lo-1)
    back=PchipInterpolator(new,old)
    idx=np.arange(lo,hi+extra+1)
    virtual=back(idx)
    points=np.array(locked[k]['points'])
    data=PchipInterpolator(np.arange(1,len(points)+1),points[:,0])
    exposure=angle*data.derivative()(virtual)*back.derivative()(idx)
    small={a:{},b:{}}
    for n,t,source,d in zip(idx,virtual,data(virtual),exposure):
        small[a if n<=partition else b][int(n)]=[round(float(source),5),round(float(np.clip(d,.05,.44)),4)]
    for sec,vv in small.items():
        path=root/'farm'/(sec+'.json')
        text=json.dumps(vv)
        if path.exists():assert path.read_text()==text,sec
        else:path.write_text(text)
        print(sec,len(vv),min(vv),max(vv),vv[min(vv)],vv[max(vv)])
    print('dolly speed in px/frame',np.round(np.percentile(speed,[25,50,75,99]),2),'to',np.round(np.percentile(speed/step,[25,50,75,99]),2))
    np.save(root/'finish'/('virtual_'+k+'.npy'),virtual)
def extended():
    t=copy.deepcopy(locked)
    start=0
    for k in timeline:
        data=t[k]
        data['start']=start
        if k in cuts:
            lo,hi,ex,a,b,part,_=cuts[k]
            orig=data['points']
            p={int(n):pt for code in [a,b] for n,pt in json.loads((root/'farm'/(code+'.json')).read_text()).items()}
            data['points']=orig[:lo-1]+[p[n] for n in range(lo,hi+ex+1)]+orig[hi:]
            assert min(np.diff(np.array(data['points'])[:,0]))>0
            assert len(data['points'])==len(orig)+ex
        start+=len(data['points'])
        data['stop']=start
    assert start==120*FPS
    return t
def part(k):
    lo,hi,ex,a,b,m,_=cuts[k]
    return [(None,1,lo-1),(a,lo,m),(b,m+1,hi+ex),(None,hi+1,len(locked[k]['points']))]
def warp():
    src=[];dest=[];o=0
    for k in timeline:
        n=len(locked[k]['points'])
        if k in cuts:
            lo,hi,ex,*_=cuts[k]
            idx=np.r_[np.arange(1,lo),np.load(root/'finish'/('virtual_'+k+'.npy')),np.arange(hi+1,n+1)]
        else:idx=np.arange(1,n+1)
        src.extend((idx+locked[k]['start']-1)/FPS)
        dest.extend(np.arange(o,o+len(idx))/FPS)
        o+=len(idx)
    assert o==120*FPS and np.min(np.diff(src))>0.
    return PchipInterpolator(src+[116.],dest+[120.])
if __name__=='__main__':
    for k in cuts:timing(k)
    t=extended()
    print([part(k) for k in cuts])
    conv=warp()
    for a in [0.,37.,40.,42.13,43.12,45.96,48.42,52.14,55.44,62.,98.,116.]:print(a,'-',round(float(conv(a)),3))

