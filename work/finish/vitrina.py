"""Select frames from the graded picture without modifying the master."""
from vol import extended
from guio import root,timeline
from pathlib import Path
import sys,subprocess as sp,json,math
dest=root.parent/'outputs'/'Stills'
dest.mkdir(exist_ok=True)
cuts=extended()
def extract(path,n,target,w=None):
    filt='scale='+str(w)+':-2:flags=lanczos:in_color_matrix=bt709:out_color_matrix=bt601' if w else 'scale=iw:ih:in_color_matrix=bt709:out_color_matrix=bt601'
    sp.run(['ffmpeg','-y','-v','error','-nostdin','-threads','4','-ss','%.7f'%((n-1)/24),'-i',str(path),'-filter_threads','3','-vf',filt+',format=yuvj444p','-pix_fmt','yuvj444p','-frames:v','1','-q:v','1','-threads','2',str(target)],check=True)
    assert target.stat().st_size>1000
def sheet(keys,out,width=380,cols=3):
    pp=root/'qa'/'di'
    rows=[]
    for part in keys.split():
        k,li=part.split('/')
        path=root/'finish'/'Llevant'/(k+'.mp4')
        if not path.exists():path=root/'finish'/'Coure'/(k+'.mp4')
        for n in map(int,li.split(',')):
            target=pp/('idx%03d.jpg'%(len(rows)+1));rows.append(target)
            extract(path,n,target,width)
    sp.run(['ffmpeg','-v','error','-y','-i',str(pp/'idx%03d.jpg'),'-filter_threads','3','-vf','tile=%dx%d'%(cols,math.ceil(len(rows)/cols)),'-frames:v','1','-q:v','2',str(pp/(out+'.jpg'))],check=True)
    for f in rows:f.unlink()
if __name__=='__main__':
    sheet(sys.argv[2],sys.argv[1],int(sys.argv[3]),int(sys.argv[4]))
