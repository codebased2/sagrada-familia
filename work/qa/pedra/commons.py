from request_files import *
def fetch(ids,mode='preview',gap=2.1):
 for n in ids:
  x=catalog[str(n)]
  if x['local_file']:continue
  name='sources/'+str(n)+'.jpg' if mode=='full' else 'previews/'+str(n)+'.jpg'
  if Path(name).exists():continue
  u=geturl(x['title'],0 if mode=='full' else 250)
  if mode=='preview':u=u.replace('upload.wikimedia','thumb.wikimedia')
  b=getf(u,name,timeout=36)
  if b:
   with Image.open(BytesIO(b)) as im: print(im.size,flush=True)
  time.sleep(gap)
def sheets():
 l=sorted(Path('previews').glob('[0-9]*.jpg'))
 for k in range(0,len(l),30):contact(l[k:k+30],f'sheets/w{k}.jpg',col=6,w=249,h=260)
if __name__=='__main__':
 if sys.argv[1]=='sheets':sheets()
 if sys.argv[1]=='full':fetch(sys.argv[2:],'full')
 if sys.argv[1]=='preview':fetch(sys.argv[2:])
