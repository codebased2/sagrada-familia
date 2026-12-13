"""Copy only completed, hash-verified intermediate rolls and return the contiguous length."""
from pathlib import Path
import sys,os,json,subprocess as sp,re,hashlib,time,datetime
root=Path(__file__).resolve().parents[1]
os.chdir(root)
def sha(path):
    with path.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def pull(host):
    assert host in ('llum','tram','taller')
    command=['rsync','--exclude=*.part.mp4','-rlt','--timeout=140','-e','ssh -F secure/connection',host+':/opt/llum/edit/','edit/']
    sp.run(command,check=True,timeout=400)
def verify(t,strict=False):
    info=json.loads((t/'take.json').read_text())
    assert t.name==info['stem']
    plan=root/'farm'/str(t.name+'.json')
    if info['plan']!=sha(plan):raise Exception('PLAN CHANGED '+str(t))
    start=info['first']
    for seg in sorted(t.glob('????-????.mp4')):
        a,b=map(int,seg.stem.split('-'))
        if not seg.with_suffix('.json').exists():break
        if a!=start:break
        m=json.loads(seg.with_suffix('.json').read_text())
        assert sha(seg)==m['sha256'] and seg.stat().st_size==m['bytes'],seg
        assert int(m['nb_read_frames'])==b-a+1 and m['width']==3840 and m['height']==2160 and m['pix_fmt']=='yuv444p10le' and m['r_frame_rate']=='24/1',seg
        start=b+1
    if strict:
        assert start==info['last']+1, (start,info)
        assert sha(root/'3d'/(info['scene']+'.blend'))==info['sha256']
    return (start-1, info['last'])
def inspect():
    for t in sorted(Path('edit').glob('[DE]???*')):
        if not (t/'take.json').exists() or not (root/'farm'/(t.name+'.json')).exists():continue
        a,b=verify(t)
        print(f'{t.name} {a}/{b}',end='   ')
    print('',flush=True)
if __name__=='__main__':
    for host in sys.argv[1:]:
        if host=='stats':continue
        if host.startswith('check='):
            for t in host.split('=')[1].split(','):print(t,verify(Path('edit')/t,True))
        else:pull(host)
    inspect()
