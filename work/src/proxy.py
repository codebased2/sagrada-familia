"""Verify the film's takes, concatenate segments precisely and build small review copies."""
from pathlib import Path
import os,sys,hashlib,json,subprocess as sp
os.chdir(Path(__file__).resolve().parent.parent)
def footage(take,l=None,h=None,force=False):
 root=Path('edit',take);base=json.loads((root/'take.json').read_bytes())
 if l is None:l=base['first']
 if h is None:h=base['last']
 paths=[];current=l
 for clip in sorted(root.glob('????-????.mp4')):
    a,b=map(int,clip.stem.split('-'))
    if a<l or a>h:continue
    if current!=a:raise RuntimeError((current,a))
    data=json.loads(clip.with_suffix('.json').read_bytes())
    with clip.open('rb') as f:assert data['sha256']==hashlib.file_digest(f,'sha256').hexdigest()
    paths.append(clip.resolve());current=b+1
 if not force:assert current-1==h,(l,h,current)
 return paths
def proxy(out,terms,w=1152,force=False):
 a=[]
 for t in terms:
    parts=t.split(':')
    a+=footage(parts[0],*map(int,parts[1:]),force=force)
 tl=Path('qa',out+'.txt')
 tl.write_text(''.join(['file '+str(p)+'\n' for p in a]))
 sp.run(['ffmpeg','-v','error','-y','-threads','4','-f','concat','-safe','0','-i',str(tl),'-vf','scale='+str(w)+':-2:flags=lanczos+accurate_rnd,format=yuv420p','-r','24','-c:v','libx264','-crf','14','-preset','fast','-threads','6','-movflags','+faststart',str(tl.with_suffix('.mp4'))],check=True)
 sp.run(['ffprobe','-v','error','-show_entries','stream=avg_frame_rate,width,height,duration,nb_frames','-of','compact',str(tl.with_suffix('.mp4'))],check=True)
if __name__=='__main__':proxy(sys.argv[1],sys.argv[2:],1440)
