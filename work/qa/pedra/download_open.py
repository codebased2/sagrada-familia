from request_files import *
import subprocess as sp
rows=json.loads(Path('meta/all_commons.json').read_text())
def download(key):
 r=rows[key];k=r['id'];size=r['size']
 file='masters/'+str(k)+'.jpg'
 if Path(file).exists():return True
 assert size<45000000
 tot=sum(int(x.split('\t')[0]) for x in open('traffic.tsv'))
 if tot+size>925_000_000:raise ValueError('download cap')
 url=r['url'].split('?')[0]
 cmd=['curl','--silent','--show-error','--location','--max-time','120','-A','CasaLlum/1.0 (historical architecture reference research)','--write-out','%{http_code}','-o',f'tmp/{k}.jpg',url]
 p=sp.run(cmd,capture_output=True)
 name=Path(f'tmp/{k}.jpg')
 if name.exists():
  with open('traffic.tsv','a') as h:h.write(f'{name.stat().st_size}\t{p.stdout.decode()}\t{file}\t{url}\n')
 if name.exists() and p.returncode==0 and name.stat().st_size==size and hashlib.sha1(name.read_bytes()).hexdigest()==r['sha1']:
  name.rename(file)
  print('Verified',key,k,size,r['LicenseShortName'],flush=True);return True
 if name.exists() and name.stat().st_size<4096:print('error',name.read_text(errors='replace')[:120])
 print('error',key,p.returncode,p.stdout,flush=True)
 return False
if __name__=='__main__':
 count=0
 for k in sys.argv[1:]:
  good=download(k)
  count=0 if good else count+1
  if count==2:break
  time.sleep(15 if good else 80)
