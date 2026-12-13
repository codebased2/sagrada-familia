"""Conform the negative to the concert soundtrack, maintaining constant
24 fps and sample-exact sync across the intermediate chapter joins."""
from pathlib import Path
import os,sys,subprocess as sp,hashlib,json
from guio import timeline,takes,root,idx,FPS,END
from positiu import check,filehash,ff
targetdir=root.parent/'outputs'
project=root/'finish'
info='“The Miracle of Flight” by Scott Buckley – edited under CC BY 4.0. www.scottbuckley.com.au'
description='Barcelona, 1882–2026. A reconstruction of the Sagrada Família and a vision of its completion.'
chapterNames={'DP01':'1882  ·  The first stone','DA03':'1889  ·  The apse','DR04':'1893  ·  Nativity','DG06':'1936  ·  The workshop','DV07':'1954  ·  Passion','DN08':'1978  ·  The stone forest','DD09':'2010  ·  The nave opens','DS11':'2016  ·  Above the city','DX13':'2025  ·  Seven lifts','DE13':'2026  ·  First light','DH14':'A vision of completion'}
def probe(path):
    r=sp.check_output(['ffprobe','-v','error','-show_entries','stream=index,codec_type,codec_name,nb_frames,start_time,width,height,color_transfer,color_primaries,color_space,duration,duration_ts,time_base,avg_frame_rate,pix_fmt,sample_rate,channels,bit_rate:format=size,duration:chapter=id,start_time,end_time','-of','json',str(path)])
    return json.loads(r)
def proof(path,frames,large=True):
    d=probe(path)
    print(path,d,flush=True)
    v,a=d['streams'][0:2]
    assert v['codec_type']=='video' and a['codec_type']=='audio'
    assert int(v['nb_frames'])==frames and v['avg_frame_rate']=='24/1'
    assert v['pix_fmt']==('yuv420p10le' if large else 'yuv420p') and (v['width'],v['height'])==((3840,2160) if large else (1920,1080))
    assert v['color_space']=='bt709' and v['color_primaries']=='bt709'
    assert v['color_transfer']==('iec61966-2-1' if large else 'bt709')
    assert a['sample_rate']=='48000' and a['channels']==2
    assert float(v['start_time'])==0. and float(a['start_time'])==0.
    assert abs(float(v['duration'])-frames/FPS)<.000002
    assert abs(float(a['duration'])-frames/FPS)<.002
    assert abs(float(d['format']['duration'])-frames/FPS)<.003
    # Check every decoded presentation timestamp, including the chapter cuts.
    data=sp.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','packet=pts,duration','-of','json',str(path)])
    stamps=sorted((int(x['pts']),int(x['duration'])) for x in json.loads(data)['packets'])
    dts=int(v['time_base'].split('/')[1])//FPS
    expect=[(i*dts,dts) for i in range(frames)]
    diffs=[(s,q) for s,q in zip(stamps,expect) if s!=q]
    assert len(stamps)==frames and not diffs,(len(stamps),frames,diffs[:8])
    return d
def concat(out,roll='Coure',score='E',start='DP01',end='DH14',chapters=False,review=False):
    out=Path(out).resolve()
    out.parent.mkdir(exist_ok=True,parents=True)
    path=project/roll
    if roll=='Llevant':
        from vol import extended
        timing=extended()
    else:timing=takes
    head=timing[start]['start'];stop=timing[end]['stop']
    suffix=f'{start}_{end}'
    parts=timeline[timeline.index(start):timeline.index(end)+1]
    written=0
    src=path/(suffix+'.ffconcat')
    with src.open('w') as table:
        print('ffconcat version 1.0',file=table)
        for key in parts:
            film=path/(key+'.mp4');meta=json.loads(film.with_suffix('.json').read_text())
            assert meta['sha256']==filehash(film) and meta['scene']==key
            assert meta['first']==1 and meta['original_start']==head+written
            assert meta['last']==len(timing[key]['points'])==int(meta['nb_read_frames'])
            print("file '"+str(film)+"'",file=table)
            print('duration %.10f'%(meta['last']/FPS),file=table)
            written+=meta['last']
    assert written==stop-head
    wav=root/'audio'/('print'+score)/'estereo.wav'
    args=['-f','concat','-safe','0','-i',str(src),'-ss','%.10f'%(head/FPS),'-t','%.10f'%(written/FPS),'-i',str(wav)]
    maps=['-map','0:v:0','-map','1:a:0','-map_metadata','-1','-map_chapters','-1']
    if chapters:
        infoFile=path/(suffix+'.metadata')
        names=[k for k in parts if k in chapterNames]
        with infoFile.open('w') as f:
            print(';FFMETADATA1',file=f)
            for j,k in enumerate(names):
                l=timing[k]['start']-head
                r=written if j==len(names)-1 else timing[names[j+1]]['start']-head
                print(f'[CHAPTER]\nTIMEBASE=1/24\nSTART={l}\nEND={r}\ntitle={chapterNames[k]}',file=f)
        args+=['-f','ffmetadata','-i',str(infoFile)]
        maps[-1]='2'
        maps[-3]='2'
    video=['-c:v','copy','-tag:v','hvc1','-bsf:v','hevc_metadata=colour_primaries=1:transfer_characteristics=13:matrix_coefficients=1:video_full_range_flag=0','-video_track_timescale','24000','-color_trc','iec61966-2-1']
    if review:
        video=['-filter_threads','4','-vf','scale=1920:1080:flags=lanczos+accurate_rnd:in_color_matrix=bt709:out_color_matrix=bt709,format=yuv420p,setparams=range=limited:color_primaries=bt709:color_trc=bt709:colorspace=bt709','-c:v','libx264','-bsf:v','h264_metadata=colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1:video_full_range_flag=0','-threads','8','-preset','fast','-crf','14','-profile:v','high','-g','48','-maxrate','24M','-bufsize','36M','-tag:v','avc1','-video_track_timescale','24000','-color_trc','bt709']
    title='Sagrada Família  ·  Casa de Llum'
    meta=['-metadata','title='+title,'-metadata','description='+description,'-metadata','comment='+info,'-metadata','composer=Scott Buckley']
    partial=out.with_suffix('.partial.mp4')
    command=ff+['-threads','5']+args+maps+video+['-color_primaries','bt709','-colorspace','bt709','-c:a','aac','-b:a','320k','-ar','48000','-ac','2','-movie_timescale','48000','-movflags','+faststart+write_colr']+meta+[str(partial)]
    print('RUN',parts,head,written,'to',partial,flush=True)
    sp.run(command,check=True)
    doc=proof(partial,written,not review)
    doc.update(sha256=filehash(partial),score=score,roll=roll,shots=parts,head=head,nframes=written)
    partial.replace(out)
    (path/(out.stem+'_export.json')).write_text(json.dumps(doc,indent=2))
    return out
if __name__=='__main__':
    import argparse
    cli=argparse.ArgumentParser()
    cli.add_argument('out')
    cli.add_argument('start',nargs='?',default='DP01')
    cli.add_argument('end',nargs='?',default='DH14')
    cli.add_argument('--review',action='store_true')
    cli.add_argument('--chapters',action='store_true')
    cli.add_argument('--roll',default='Coure')
    cli.add_argument('--score',default='E')
    concat(**vars(cli.parse_args()))

