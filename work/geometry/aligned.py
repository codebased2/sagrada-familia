from scan_stats import *
marks=[];ideal=[]
for sign in (1,-1):
 for ya in (-48.75,-41.25,-33.75,-26.25,-18.75):
  m=(abs(y-ya)<2.8)&(x*sign>19)&(x*sign<26)&(h>43.2)&(h<44.5)&usable
  marks.append((x[m].mean(),y[m].mean()));ideal.append((22.5*sign,ya))
marks=np.array(marks,dtype='f8');ideal=np.array(ideal)
def fit(ref,obs):
 u,vals,vh=np.linalg.svd((ref-ref.mean(0)).T@(obs-obs.mean(0)))
 rot=u@vh; offset=obs.mean(0)-ref.mean(0)@rot
 return rot,offset
rot,offset=fit(ideal,marks)
phi=np.degrees(np.arctan2(rot[0,1],rot[0,0]));azimuth=44-phi
def aligned(q):return (q-offset)@rot.T
X,Y=aligned(np.column_stack([x,y])).T
H=h-3.
if __name__=='__main__':
 print('rotation',phi,'azimuth',azimuth,'offset',offset)
 print('marks',np.round(aligned(marks),3))
 print('residual',np.sqrt(np.mean((aligned(marks)-ideal)**2,axis=0)))
 rows=json.load(open('data/plan.json'))['shapes']
 for k,row in rows.items():
  if not k.startswith('Torre de '):continue
  xc,yc=row['centroid']
  if abs(xc)<24:continue
  m=((x-xc)**2+(y-yc)**2<3.8**2)&usable&(h<124)
  q=np.quantile(h[m],.99);m=m&(h>q-2.1)
  print(k,np.round([X[m].mean(),Y[m].mean(),H[m].max()],3))
 for sgn in (1,-1):
  print('side',sgn)
  for a,b in [(1,3),(4,10),(11,17),(18,24),(24,28),(28,30),(30,32),(32,36),(36,39),(39,42)]:
   m=usable&(Y<-19)&(Y>=-51.5)&(X*sgn>21.3)&(X*sgn<25.5)&(H>=a)&(H<b)
   groups=[]
   for distance in (0,1.25,2.5):
    q=m&(abs(Y-np.rint(Y/7.5)*7.5)>=distance)&(abs(Y-np.rint(Y/7.5)*7.5)<distance+1.25)
    groups.append([round(float(v),2)for v in np.quantile(X[q]*sgn,[.1,.5,.9])] if q.any()else None)
   print(a,b,groups)
