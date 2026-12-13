import random,subprocess as sp
from pathlib import Path
p=Path('qa/pedrera_screen')
rng=random.Random(3426117)
stills=[rng.randrange(i,i+16) for i in range(576,704,16)]
clips=[rng.randint(i,i+20) for i in range(576,704,32)]
print(stills,clips,flush=True)
(p/'frames.txt').write_text(f'Random seed 3426117\nStills {stills}\n12-frame clip starts {clips}\n')
def ff(filters,name):
 sp.run(['ffmpeg','-v','error','-threads','2','-i','qa/PonentI.mp4','-filter_threads','2','-vf',filters,'-frames:v','1',str(p/name)],check=True)
ff('select='+('+'.join('eq(n\\,'+str(i-576)+')' for i in stills))+',scale=720:-1,tile=2x4:padding=2','overview.jpg')
for i in clips:
 ff(f'select=between(n\\,{i-576}\\,{i+11-576}),scale=480:-1,tile=3x4:padding=2',f'clip{i}.png')
for i in stills:
 sp.run(['env/bin/python','src/grab.py','I07',str(i),str(p/f'{i}.png')],check=True)
