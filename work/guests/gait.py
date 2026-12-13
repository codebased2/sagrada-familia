"""Carnegie Mellon Graphics Lab movement references and performance data."""
from pathlib import Path
import subprocess,concurrent.futures,hashlib,csv
take=['02_06','07_01','07_04','07_12','08_04','13_23','26_10','26_11','62_07','62_08','62_10','69_69','70_03','74_07','77_01','77_04','79_55','139_01','139_03','143_28']
here=Path(__file__).resolve().parent/'mocap'
def get(name):
 stem=name.split('.')[0].split('_')[0]
 url='https://mocap.cs.cmu.edu/subjects/'+stem+'/'+name
 file=here/name
 if not file.exists():
    r=subprocess.run(['curl','-LsSf','--retry','2','--max-time','65',url],stdout=subprocess.PIPE)
    if r.returncode!=0:print(name,r.returncode);return
    if b':DEGREES' not in r.stdout and b':version' not in r.stdout:print('check',name);return
    file.write_bytes(r.stdout)
 return [name,url,hashlib.sha256(file.read_bytes()).hexdigest()]
with concurrent.futures.ThreadPoolExecutor(4) as ex:
 rows=list(ex.map(get,[k+'.amc' for k in take]+sorted(set(k.split('_')[0]+'.asf' for k in take))))
with (here/'index.csv').open('w') as f:
 w=csv.writer(f);w.writerow(['filename','source','sha256'])
 w.writerows([z for z in rows if z])
print(len([i for i in rows if i]),'motion files available')
