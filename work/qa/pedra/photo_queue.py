from commons import *
from datetime import datetime
ids=sys.argv[2:]
for n in ids:
 if Path('sources/'+n+'.jpg').exists() or (sys.argv[1]=='preview' and Path('previews/'+n+'.jpg').exists()):continue
 for i in range(3):
  try: 
   fetch([n],sys.argv[1],gap=12 if sys.argv[1]=='full' else 2.5)
   break
  except RuntimeError as e:
   dur=int(str(e).split()[-1])
   print('429, wait',max(dur,42*(i+1)),flush=True)
   time.sleep(max(dur,42*(i+1)))
 else:break
