"""Pull completed negatives, camera data and manifests from this film's two renderers.
Never remove remote files. Check both ends independently before decommissioning."""
import os,sys,shutil,hashlib,time,json,zlib,subprocess as sp
from pathlib import Path
from pull import root,sha,verify
todo={
 'llum':'DH14 DS11 DW12 DX13 EL11 EM10 ES11 ET11 FV07 FH07 FQ05 FJ05 FX13 FA11 FB04 FT04'.split(),
 'tram':'DA03 DC02 DD09 DE13 DG06 DN08 DP01 DP02 DR04 DT05 DV07 EA03 EC02 EF13 EG06 EJ08 EO14 EP02 EV14 EN08 FN08 FL08 FC05 FP04 FG14 FK14 FM11'.split()
}
machine={name:os.environ.get("CASA_HOST_"+name.upper(),"") for name in todo}
depth=set('ES11 ET11 FV07 FH07 FQ05 FJ05 FX13 FA11 FB04 FT04 EN08 FN08 FL08 FC05 FP04 FG14 FK14 FM11'.split())
ssh=['ssh','-F','secure/connection']
audit=Path('logs/depot')
audit.mkdir(exist_ok=True)
def remote(host,cmd):
    if not machine.get(host) or not all(c.isalnum() or c in '.-' for c in machine[host]):
        raise ValueError('Set CASA_HOST_'+host.upper()+' to the expected remote hostname')
    return sp.check_output(ssh+[host,'test "$(hostname)" = "'+machine[host]+'" && cd /opt/llum && '+cmd],text=True,timeout=155)
def fetch(host,path,target,only=()):
    target=Path(target);target.mkdir(exist_ok=True,parents=True)
    sp.run(['rsync','-rlt','--timeout=120','--exclude=*.part.mp4','--exclude=*.tmp','--exclude=*.exr',*only,'-e',' '.join(ssh),host+':/opt/llum/'+path+'/',str(target)+'/'],timeout=260,check=True)
def checksum(host,key):
    ledger=remote(host,"sha256sum z2880/"+key+"/*.{z,json}")
    files={s.split()[1]:s.split()[0] for s in ledger.splitlines()}
    for name,h in files.items():assert sha(Path('finish')/name)==h,name
    (audit/(key+'.sha256')).write_text(ledger)
    return len(files)
def inspect(host,key):
    folder=Path('edit')/key
    if not (folder/'take.json').exists():return '-'
    checked=audit/(key+'.json')
    if checked.exists():
        if '--verify' in sys.argv:verify(folder,True)
        return 'ok'
    ready,b=verify(folder)
    state=str(max(0,ready))+'/'+str(b)
    if ready!=b:return state
    info=json.loads((folder/'take.json').read_bytes())
    a=info['first']
    assert key==info['stem']
    plan=json.loads(Path('farm',key+'.json').read_bytes())
    if key in depth:
        base=Path('finish/z2880')/key
        for i in range(a,b+1):
            if not (base/f'{i}.json').exists() or not (base/f'{i}.z').exists():return state+'?Z'
            m=json.loads((base/f'{i}.json').read_bytes())
            assert m['frame']==i and abs(m['sourceTime']-plan[str(i)][0])<.001 and m['scene']==info['scene']
            assert len(zlib.decompress((base/f'{i}.z').read_bytes()))==9331200,(key,i)
        assert checksum(host,key)==2*(b-a+1),key
    verify(folder,True)
    raw=remote(host,'cat render/'+key+'/frames.jsonl')
    f={f['frame']:f for f in map(json.loads,raw.splitlines())}
    for i in range(a,b+1):
        assert f[i]['dimensions']==[3840,2160] and abs(f[i]['time']-plan[str(i)][0])<.001,(key,i)
    g=Path('render')/key
    g.mkdir(exist_ok=True,parents=True)
    (g/'frames.jsonl').write_text(raw)
    checked.write_text(json.dumps(dict(key=key,first=a,last=b,filmed=len(f),exposure=round(sum(v['seconds'] for v in f.values()),2),device=host,info=info),indent=2))
    print('LOCAL VERIFIED',host,key,a,b,flush=True)
    return 'ok'
def run(host):
    free=shutil.disk_usage(root).free/2**30
    if free<4:raise RuntimeError('disk space low')
    print(time.strftime('%T'),host,'disk %.1f GiB'%free,flush=True)
    keys=todo[host]
    slots=remote(host,'ls -1 edit/').split()
    assert set(slots).issubset(keys),slots
    fetch(host,'edit','edit')
    if set(slots)&depth:
        only=[f'--include={k}/***' for k in keys if k in depth and not (audit/(k+'.json')).exists()]
        if only:fetch(host,'z2880','finish/z2880',[*only,'--exclude=*'])
    fetch(host,'logs','logs/'+host,['--include=run*','--exclude=*'])
    status={k:inspect(host,k) for k in keys}
    print(time.strftime('%T'),host,'remaining',' '.join(k+' '+v for k,v in status.items() if v!='ok'),flush=True)
    return all(v=='ok' for v in status.values())
if __name__=='__main__':
    names=[x for x in sys.argv[1:] if x in todo] or list(todo)
    for i in range(66 if '--watch' in sys.argv else 1):
        for k in names.copy():
            try:
                if run(k):
                    print('COMPLETE',k,flush=True)
                    names.remove(k)
            except (sp.SubprocessError,TimeoutError,ConnectionError) as e:
                print('Retry transfer',str(e)[:140],flush=True)
                if '--watch' not in sys.argv:raise
        if not names:break
        if '--watch' in sys.argv:time.sleep(48)
