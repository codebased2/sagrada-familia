#!/usr/bin/env python
"""Render consecutive UHD frames, make modest high fidelity intermediates and verify before cleaning scratch."""
from pathlib import Path
import sys,json,hashlib,shutil,os,subprocess as sp,time,datetime,re
from contextlib import contextmanager
from concurrent.futures import ThreadPoolExecutor
ROOT=Path(__file__).resolve().parents[1]
os.chdir(ROOT)
def run(argv,**kw):return sp.run([str(x) for x in argv],check=True,**kw)
def report(*info):
 print(datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds'),*info,'%.1f GiB free'%(shutil.disk_usage('.').free/2**30),flush=True)
def sha(p):
 with p.open('rb') as stream:return hashlib.file_digest(stream,'sha256').hexdigest()
def validate(target,n):
 out=run(['ffprobe','-v','error','-count_frames','-show_entries','stream=codec_name,width,height,r_frame_rate,pix_fmt,nb_read_frames','-of','json',target],stdout=sp.PIPE,stderr=sp.PIPE)
 if out.stderr.strip():raise ValueError(out.stderr.decode()[:250])
 meta=json.loads(out.stdout)['streams'][0]
 if (meta['width'],meta['height'],meta['r_frame_rate'],int(meta['nb_read_frames']),meta['pix_fmt'])!=(3840,2160,'24/1',n,'yuv444p10le'):raise ValueError(meta)
 return meta
def encode(folder,start,end,stem):
 import zlib
 count=end-start+1
 tmp=stem.with_suffix('.part.mp4')
 target=stem.with_suffix('.mp4')
 files=[folder/f'{i:04d}.png' for i in range(start,end+1)]
 for p in files:
  with p.open('rb') as f:
   if f.read(8)!=bytes.fromhex('89504e470d0a1a0a'):raise ValueError('Invalid frame '+str(p))
   f.seek(-8,2)
   if f.read(4)!=b'IEND':raise ValueError('Incomplete frame '+str(p))
 run(['ffmpeg','-hide_banner','-loglevel','error','-xerror','-y','-threads','5','-framerate',24,'-start_number',start,'-i',folder/'%04d.png',
 '-frames:v',count,'-filter_threads','4','-vf','scale=out_color_matrix=bt709:in_range=full:out_range=limited:flags=lanczos+accurate_rnd+full_chroma_int,format=yuv444p10le',
 '-c:v','libx264','-crf','11','-preset','fast','-threads','10','-g','24','-bf','2','-colorspace','bt709','-color_trc','iec61966-2-1','-color_primaries','bt709',
 '-movflags','+faststart',tmp])
 meta=validate(tmp,count)
 meta.update(start=start,end=end,bytes=tmp.stat().st_size,sha256=sha(tmp))
 tmp.replace(target)
 stem.with_suffix('.json').write_text(json.dumps(meta,indent=2))
 report('PRINTED',target,round(meta['bytes']/1e6,1),'MB',meta['nb_read_frames'],'frames')
 for p in files:p.unlink()
def roll(scene,seq,first,last,spp,batch=24):
 if not re.fullmatch(r'[A-Za-z0-9_-]+',seq):raise ValueError(seq)
 master=Path('3d',scene+'.blend')
 folder=Path('render',seq)
 folder.mkdir(exist_ok=True,parents=True)
 path=Path('edit',seq)
 path.mkdir(exist_ok=True,parents=True)
 record=path/'take.json'
 conf=dict(scene=scene,first=first,last=last,stem=seq,spp=spp,batch=batch,sha256=sha(master))
 if record.exists() and json.loads(record.read_bytes())!=conf:raise ValueError('Settings changed mid-render. Choose a fresh take ID.')
 if not record.exists():record.write_text(json.dumps(conf,indent=2))
 with ThreadPoolExecutor(max_workers=1,thread_name_prefix='dailies') as encoder:
  pending=None
  return schedule(encoder,scene,seq,first,last,spp,batch,folder,path,master,conf)
def schedule(encoder,scene,seq,first,last,spp,batch,folder,path,master,conf):
 pending=None
 for a in range(first,last+1,batch):
  b=min(a+batch-1,last)
  stem=path/f'{a:04d}-{b:04d}'
  target=stem.with_suffix('.mp4')
  jf=stem.with_suffix('.json')
  if target.exists() and jf.exists() and sha(target)==json.loads(jf.read_bytes())['sha256']:
   report('VERIFIED',target)
   for j in range(a,b+1):(folder/f'{j:04d}.png').unlink(missing_ok=True)
   continue
  if pending and (pending.done() or shutil.disk_usage('.').free/2**30<6.95):pending.result()
  if sha(master)!=conf['sha256']:raise ValueError('Scene changed mid-render')
  if shutil.disk_usage('.').free/2**30<4.06:raise RuntimeError('Check working space')
  report('RENDERING',stem,'spp',spp)
  cmd=['./src/bl','render',scene,seq,f'{a}:{b}',3840,spp,'png']
  for k in range(4):
   env={**os.environ}
   if k>=1:env['CYCLES_METAL_DISABLE_BINARY_ARCHIVES']='1'
   if k>=2:env['CYCLES_METAL_ASYNC_PSO_CREATION']='0'
   log=Path('logs',seq+'_'+str(a)+('_try'+str(k) if k else '')+'.txt')
   with log.open('a') as f:
    try:run(cmd,stdout=f,stderr=sp.STDOUT,env=env);break
    except sp.CalledProcessError:
     report('Retry needed',log)
     if k==3 or 'Frame' in log.read_text(errors='replace')[-80:] or shutil.disk_usage('.').free<3.96*2**30:raise
  # Keep exactly one previous packet in flight while the next scene loads.
  if pending:pending.result()
  pending=encoder.submit(encode,folder,a,b,stem)
 if pending:pending.result()
 report('FINISHED',scene,first,last)
if __name__=='__main__':roll(sys.argv[1],sys.argv[2],*map(int,sys.argv[3:]))

