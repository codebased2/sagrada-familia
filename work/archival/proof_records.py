from catalog import *
from sheets import sheet
import sys
arg=sys.argv[1]
if arg=='wm':
 data=[r for r in commons() if r['local_file']]
 title='Commons and public collection originals'
elif arg=='timeline':
 data=[r for r in chronolist() if r['local_file']]
 title='Photographic chronology, study copies'
else:raise SystemExit('Expected wm or timeline')
data.sort(key=lambda r:(yr(r['year']),r['id']))
if len(sys.argv)>2:data=data[int(sys.argv[2]):]
if len(sys.argv)>3:data=data[:int(sys.argv[3])]
print('references',len(data),flush=True)
sheet(data,title,arg+str(sys.argv[2] if len(sys.argv)>2 else ''),'Working material only. Full credits in index.csv.','private/proofs',False)
