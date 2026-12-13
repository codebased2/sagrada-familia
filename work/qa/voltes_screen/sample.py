import subprocess as sp, random, pathlib
out=pathlib.Path('qa/voltes_screen')
source='qa/VoltesJ.mp4'
seed=398417
rng=random.Random(seed)
stills=sorted(rng.sample(range(140),9))
bursts=[rng.randrange(lo,hi-9+1) for lo,hi in [(0,47),(47,94),(94,140)]]
print(f'{seed=} random offsets {stills=} {bursts=}')
print(f'Film frames {list(map(lambda n:n+704,stills))} bursts {[(704+b,704+b+8) for b in bursts]}')
with (out/'samples.txt').open('w') as f:
 print(f'{seed=} random offsets {stills=} {bursts=}',file=f)
 print(f'Film frames {list(map(lambda n:n+704,stills))} bursts {[(704+b,704+b+8) for b in bursts]}',file=f)
# These two windows were checked separately after the seeded review.
follow_ups=[(705-704,8),(828-704,12)]
for start,n in [(s,1) for s in stills]+[(s,9) for s in bursts]+follow_ups:
 sp.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-ss',f'{start/24:.9f}','-i',source,'-frames:v',str(n),'-start_number',str(start+704),str(out/'f%03d.png')],check=True)
