import numpy as np,json,math
pos=np.array([221.94,95.68,126.053])
def unit(v):return v/np.linalg.norm(v)
w=unit(np.array([11.25,4.571,35.739])-pos);u=unit(np.cross(w,[0,0,1.]));v=np.cross(u,w)
def project(x,y,z):
 d=np.array([x,y,z])-pos
 return tuple(round(k) for k in (np.array([560,315])+np.array([u@d,-v@d])*24.636*1120/36/(w@d)))
ts=json.load(open('city/terrats.json'))
all=[('O'+tag,b,n,x,y)for tag,b,end,n,p,x,y in json.load(open('city/earlier.json')) if end>1933]
all+=[('B'+tag,b,n,*np.mean(p,axis=0)) for tag,b,n,p in json.load(open('city/parts.json'))['parts'] if b<=1933]
for tag,b,n,x,y in all:
 a,c=project(x,y,n*3.44+1.52);site=ts.get(tag,{})
 if 761<a<996 and 359<c<567:print(tag,b,n,round(x),round(y),(a,c),[str((it,round(rad,1),project(f,g,n*3.5+2)))for it,f,g,rad in site.get('pts',[])])
