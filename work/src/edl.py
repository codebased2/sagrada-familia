"""Frame-accurate edit. Exclude pre-roll and discarded coverage by exact frame.
Run from the work folder. Use an explicit cut list to replace selected takes.
The hash of each source is checked before exposing it to the final grade.
"""
from pathlib import Path
import hashlib,os,sys,re,json,time,subprocess as sp
ROOT=Path(__file__).resolve().parents[1]
ORIGINAL=[('K01',1,70),('X02',71,116),('Z02',117,185),('X03',186,269),
 ('AO04',270,396),('AO05',397,526),('D06',527,575),('I07',576,703),
 ('S08',704,843),('K09',844,932),('M10',933,1012),('O11',1013,1115),
 ('E11b',1116,1144),('J12',1145,1218),('K13',1219,1277),('F13d',1278,1309),('D14',1310,1440)]
def filehash(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def index(edl=ORIGINAL,lo=1,hi=1440):
    ordered={};cur=lo
    for key,a,b in edl:
        if b<lo or a>hi:continue
        a=max(lo,a);b=min(hi,b)
        assert a==cur and b>=a,(a,b,key,cur)
        root=ROOT/'edit'/key
        shooting=json.loads((root/'take.json').read_text())
        assert shooting['first']<=a and shooting['last']>=b and shooting['stem']==key
        for shot in sorted(root.glob('????-????.mp4')):
            start,end=map(int,shot.stem.split('-'))
            if start>b or end<a:continue
            meta=json.loads(shot.with_suffix('.json').read_text())
            assert meta['start']==start and meta['end']==end and int(meta['nb_read_frames'])==end-start+1
            assert meta['width']==3840 and meta['height']==2160 and meta['pix_fmt']=='yuv444p10le'
            assert meta['r_frame_rate']=='24/1' and meta['sha256']==filehash(shot),shot
            for n in range(max(start,a),min(end,b)+1):
                assert n==cur,(key,cur,n)
                ordered[n]=(shot,n-start,end-start+1)
                cur+=1
    assert cur==hi+1,(cur,hi)
    return ordered
def schedule(out,edl=ORIGINAL,lo=1,hi=1440):
    ordered=index(edl,lo,hi)
    pos=0;keep=[];files=[];last=None;lastfr=-1
    for n,(src,j,sz) in ordered.items():
        if src!=last or j!=lastfr+1:
            files.append(src);base=pos;pos+=sz
            last=src
        if keep and keep[-1][1]==base+j-1:keep[-1][1]+=1
        else:keep.append([base+j,base+j])
        lastfr=j
    out=Path(out)
    out.with_suffix('.ffconcat').write_text('ffconcat version 1.0\n'+''.join("file '"+str(s).replace("'","'\\''")+"'\n" for s in files))
    out.with_suffix('.cut.json').write_text(json.dumps(dict(span=[lo,hi],takes=edl,keep=keep,total=pos,frames=len(ordered)),indent=2))
    test="+".join('between(n,%d,%d)'%(start,end) for start,end in keep)
    assert sum(e-s+1 for s,e in keep)==hi-lo+1
    return ['-f','concat','-safe','0','-i',str(out.with_suffix('.ffconcat'))],"select='"+test+"',setpts=N/(24*TB)"
def check(path,num):
    meta=json.loads(sp.check_output(['ffprobe','-v','error','-select_streams','v:0','-count_frames','-show_entries','stream=width,height,nb_read_frames,pix_fmt,avg_frame_rate,duration','-of','json',str(path)]))['streams'][0]
    print(path,meta,flush=True)
    assert int(meta['nb_read_frames'])==num and meta['avg_frame_rate']=='24/1',meta
    assert abs(float(meta['duration'])-num/24.)<.0001
    return meta
def offline(label,lo=1,hi=1440,width=1440,edl=ORIGINAL):
    out=ROOT/'qa'/label
    src,filt=schedule(out,edl,lo,hi)
    target=out.with_suffix('.mp4')
    sp.run(['ffmpeg','-hide_banner','-loglevel','error','-xerror','-y','-threads','4']+src+[
     '-filter_threads','4','-vf',filt+f',scale={width}:-2:flags=lanczos+accurate_rnd:in_color_matrix=bt709:out_color_matrix=bt709,format=yuv420p',
     '-r','24','-c:v','libx264','-crf','14','-preset','fast','-threads','6','-colorspace','bt709','-color_primaries','bt709','-color_trc','iec61966-2-1','-movflags','+faststart',str(target)],check=True)
    check(target,hi-lo+1)
if __name__=='__main__':offline(sys.argv[1],*map(int,sys.argv[2:]))

