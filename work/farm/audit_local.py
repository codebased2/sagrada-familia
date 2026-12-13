"""Check the native rolls, Blender sources and depth exposures at the destination."""
from harvest import *
import csv
def audit_local(host,partial=False):
    rows=[];need=[];blends={};count=0
    for key in todo[host]:
        final=audit/(key+'.json')
        if not final.exists() and partial:
            need.append(key);continue
        entry=json.loads(final.read_bytes())
        info=entry['info']
        clip=Path('edit')/key
        meta=json.loads((clip/'take.json').read_bytes())
        assert info==meta and meta['stem']==key and host==entry['device']
        assert verify(clip)==(info['last'],info['last'])
        name=info['scene']
        if name not in blends:blends[name]=sha(root/'3d'/(name+'.blend'))
        assert blends[name]==info['sha256'],name
        count+=info['last']-info['first']+1
        for path in sorted(clip.glob('????-????.mp4')):
            rows.append([host,key,str(path),path.stat().st_size,json.loads(path.with_suffix('.json').read_text())['sha256'],name,blends[name]])
        if key in depth:
            led=(audit/(key+'.sha256')).read_text().splitlines()
            assert len(led)==2*(info['last']-info['first']+1)
            for x in led:
                digest,p=x.split()
                assert sha(root/'finish'/p)==digest,p
    print(host,'verified',len(rows),'camera files',count,'exposures',len(blends),'Blender scenes. Awaiting',need,flush=True)
    if not need:
        with open('logs/depot/'+host+'-proof.csv','w') as f:
            w=csv.writer(f)
            w.writerow(['Farm','Roll','Video','Bytes','SHA256','Scene','Scene SHA256'])
            w.writerows(rows)
if __name__=='__main__':
    for name in ([k for k in todo if k in sys.argv] or list(todo)):
        audit_local(name,'--partial' in sys.argv)
    local=Path('edit/DM10')
    assert verify(local)==(60,145)
    assert sha(root/'3d/10_Vitralls.blend')==json.loads((local/'take.json').read_bytes())['sha256']
    print('Local opening of the window shot verified')
