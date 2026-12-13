"""Check the reference gallery and its local research media against the acquisition logs."""
from pathlib import Path
import hashlib,csv,json
out=Path('../outputs/Research')
x=out/'History'
t=list(csv.DictReader(open(x/'inventory.csv')))
for a in t:
 p=x/a['local_file']
 assert p.is_file(),p
 assert p.stat().st_size==int(a['bytes']) and hashlib.sha256(p.read_bytes()).hexdigest()==a['sha256'],p
print(len(t),'history downloads verified by hash')
y=out/'Modern'
a=list(csv.DictReader(open(y/'provenance.csv')))
for row in a:
 p=y/row['local_file']
 assert p.is_file(),p
 assert int(row['bytes'])==p.stat().st_size,p
 if row['sha1'] and len(row['sha1'])==40:assert hashlib.sha1(p.read_bytes()).hexdigest()==row['sha1']
print(len(a),'modern photographs verified')

