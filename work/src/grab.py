"""Pull native resolved unscaled stills from any verified 4:4:4 edit segment."""
import sys,subprocess as sp,hashlib,json,os
from pathlib import Path
os.chdir(Path(__file__).resolve().parents[1])
def grab(take,frame,out=None):
 folder=Path('edit')/take
 frame=int(frame)
 files=sorted(folder.glob('????-????.mp4'))
 for f in files:
    a,b=map(int,f.stem.split('-'))
    if not a<=frame<=b:continue
    status=json.loads(f.with_suffix('.json').read_text())
    with f.open('rb') as fp:assert hashlib.file_digest(fp,'sha256').hexdigest()==status['sha256']
    out=Path(out) if out else Path('qa/film')/f'{take}-{frame:04d}.png'
    out.parent.mkdir(exist_ok=True,parents=True)
    sp.run(['ffmpeg','-loglevel','error','-y','-threads','4','-i',str(f),'-frames:v','1','-filter_threads','3','-vf',f'select=eq(n\\,{frame-a}),scale=in_color_matrix=bt709:in_range=limited:out_range=full:flags=accurate_rnd+full_chroma_int,format=rgb24','-compression_level','4',str(out)],check=True)
    print(out,flush=True)
    return
 raise ValueError(f'No verified clip for {take} · {frame}')
if __name__=='__main__':grab(*sys.argv[1:])
