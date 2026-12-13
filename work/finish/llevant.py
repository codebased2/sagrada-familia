"""Conform the extended dolly shots, keeping the physical year, sun, lens and
weather from the original timebase. The mix is conformed in audio/taulaG.py.
All extra samples are actual camera negatives from the farm."""
from vol import *
from positiu import Lab,compressor,plate,design,unroll,filehash,check
from dates import anchors
from pathlib import Path
import subprocess as sp,os,time,math
out=root/'finish'/'Llevant'
old=root/'finish'/'Coure'
out.mkdir(exist_ok=True)
edit=extended()
def reuse(key):
    assert key not in cuts
    src=old/(key+'.mp4')
    meta=json.loads(src.with_suffix('.json').read_bytes())
    assert meta['sha256']==filehash(src) and meta['scene']==key
    assert meta['last']==len(edit[key]['points'])
    target=out/src.name
    temp=target.with_suffix('.copy.mp4')
    temp.unlink(missing_ok=True)
    os.link(src,temp)
    temp.replace(target)
    meta.update(original_start=edit[key]['start'])
    target.with_suffix('.json').write_text(json.dumps(meta,indent=2))
    for suffix in ['.cut.json','.ffconcat']:
        f=src.with_suffix(suffix)
        if f.exists():(out/f.name).write_bytes(f.read_bytes())
    print('CUT',key,meta['last'],flush=True)
def readroll(code,a,b,stem,m):
    w,h=m.w,m.h
    cmd=unroll(code,a,b,stem,w,h)
    proc=sp.Popen(cmd,stdout=sp.PIPE,bufsize=524288)
    try:
        for j in range(a,b+1):
            got=proc.stdout.readinto(m.src)
            assert got==m.src.nbytes,(code,j,got)
            yield j
        assert proc.stdout.read(1)==b''
        proc.stdout.close()
        assert proc.wait()==0
    finally:
        if proc.poll() is None:proc.kill();proc.wait()
def advance(lab,k,f,q,n):
    x=edit[k]['points'][n-1][0]
    p,z=plate(k,n,f)
    p[4,:3]=[(q+locked[k]['start']-1)/FPS,x,q+locked[k]['start']]
    sky=design(p,k,q)
    year=int(math.floor(.5+np.interp(x,*zip(*anchors[k]))))
    lab.letters.set(p,k,q,year)
    p[4,2]=n+edit[k]['start']
    return lab.m.expose(p,z,sky)
def revised(lab,k):
    assert k in cuts
    w,h=lab.m.w,lab.m.h
    lo,hi,ex,*_=cuts[k]
    virtual=np.load(root/'finish'/('virtual_'+k+'.npy'))
    target=out/(k+'.mp4')
    partial=target.with_suffix('.tmp.mp4')
    cmd=compressor(w,h,partial)
    encoder=sp.Popen(cmd,stdin=sp.PIPE,bufsize=0)
    print('PRESS',k,time.ctime(),flush=True)
    cutlist=[]
    num=0
    t=time.monotonic()
    try:
        for alternate,a,b in part(k):
            name=alternate or k
            temp=out/(k+'_'+name+'_%04d'%a+'.mp4')
            for j in readroll(name,a,b,temp,lab.m):
                num+=1
                if alternate:
                    assert j==num
                    q=virtual[j-lo]
                    image=advance(lab,k,name,q,j)
                else:
                    assert (j if j<lo else j+ex)==num
                    assert locked[k]['points'][j-1]==edit[k]['points'][num-1]
                    image=lab.print(k,j)
                assert encoder.stdin.write(image)==image.nbytes
                if num%24==0:print(k,num,'%0.2f fps'%(num/(time.monotonic()-t)),flush=True)
            cutlist.append(json.loads(temp.with_suffix('.cut.json').read_text()))
        encoder.stdin.close()
        assert encoder.wait()==0 and num==len(edit[k]['points'])
    finally:
        if encoder.poll() is None:encoder.kill();encoder.wait()
    info=check(partial,num)
    assert info['width']==3840 and info['height']==2160
    info.update(sha256=filehash(partial),first=1,last=num,scene=k,original_start=edit[k]['start'])
    partial.replace(target)
    target.with_suffix('.json').write_text(json.dumps(info,indent=2))
    target.with_suffix('.cut.json').write_text(json.dumps(cutlist,indent=2))
if __name__=='__main__':
    lab=None
    for k in sys.argv[1:]:
        if k=='link':
            for key in timeline:
                if key not in cuts:reuse(key)
        elif k in cuts:
            if lab is None:lab=Lab()
            revised(lab,k)
        else:reuse(k)

