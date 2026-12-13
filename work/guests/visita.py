"""Gather and identify quiet stand-and-talk motion. CMU Graphics Lab."""
from pathlib import Path
import subprocess,hashlib,csv
from concurrent.futures import ThreadPoolExecutor
root=Path(__file__).resolve().parent/'mocap'
host='https://mocap.cs.cmu.edu/subjects/'
codes=['18_08','19_08','140_06','140_07','141_20','111_28','113_21','82_08','93_07']
def get(n):
    file=root/n
    d=n.replace('.asf','').split('_')[0]
    url=host+d+'/'+n
    if not file.is_file():
        try:
            response=subprocess.check_output(['curl','--retry','1','--max-time','55','-fsSL',url])
            if b':FULLY-SPECIFIED' not in response and b':bonedata' not in response:print('reject',n,response[:24]);return
            file.write_bytes(response)
        except subprocess.SubprocessError:print('retry',n);return
    return (n,url,hashlib.sha256(file.read_bytes()).hexdigest())
if __name__=='__main__':
    files=[c+'.amc' for c in codes]+sorted(set(c.split('_')[0]+'.asf' for c in codes))
    with ThreadPoolExecutor(3) as pool:entries=list(pool.map(get,files))
    with open(root/'index.csv') as f:known=set(t['filename'] for t in csv.DictReader(f))
    with open(root/'index.csv','a',newline='') as f:
        w=csv.writer(f)
        for r in entries:
            if r and r[0] not in known:w.writerow(r)
    from motion import *
    for c in codes:
        if (root/(c+'.amc')).is_file() and (root/(c.split('_')[0]+'.asf')).is_file():
            try:
                p=sample(c,'face')
                print(c,len(p['head']),np.round(np.ptp(p['root'],axis=0),2),np.round(np.mean(p['head'],axis=0),2))
            except Exception as e:print(c,str(e))
