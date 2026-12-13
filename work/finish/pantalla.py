import os,time,subprocess as sp,sys,csv
from pathlib import Path
W=Path(__file__).resolve().parents[1]
rows={r['Sequence']+'.'+r['Sequence frame']:r for r in csv.DictReader((W/'frame-index.csv').open())}
for shot in sys.argv[2:]:
    style=sys.argv[1]
    scene=rows[shot]['Scene']
    log=W/('logs/pantalla-'+shot+'-'+style)
    opts=['-M'] if os.environ.get('MAX','1')=='1' else ['-p','25','60',os.environ.get('WW','2176'),os.environ.get('HH','1224')]
    print(shot,scene,time.ctime(),flush=True)
    cmd=['open','-n','-g','-W',str(W/'apps/Blender.app'),'--stdout',str(log),'--stderr',str(log)+'.err','--args','--factory-startup','--disable-autoexec','-t','6',*opts,str(W/'3d'/(scene+'.blend')),'--python',str(W/'finish/mirada_blender.py'),'--',shot,style]
    sp.run(cmd,check=True,timeout=190)
    print(shot,log.read_text()[-470:],Path(str(log)+'.err').read_text()[-500:],flush=True)
    assert (W/f'qa/mirada/{shot}-{style}.png').is_file()
