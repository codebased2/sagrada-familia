import math
from fit import calc,write,home,np
def final():
 v=write('natal',[0.,-.0012,1.7113,38.743,-.09,1.467,.628])
 x,y,z=v.T
 mask=(x>40.3)&(x<41.55)&(z>3)&(z<10.)&(abs(y)>5)&(abs(y)<9)
 print('palms',*[np.round(np.percentile(v[mask&(y*k>0)],[5,50,95],axis=0),3) for k in (-1,1)])
 T=np.array([0.,0.,3.12749877,22.009189,-49.810239,-.09,1.5677246])
 T[0]=0;T[1]=0;T[3:5]+=(.115,-.111);T[5]=-.085
 v=write('interiors',T);x,y,z=v.T
 for i in [-15,-7.5,7.5,15]:
    print(np.stack([np.round(np.median(v[(abs(x-i)<1.4)&(abs(y-j)<1.4)&(z>2.25)&(z<14.5),:2],0)-[i,j],3) for j in [-45,-37.5,-30,-22.5,-7.5,7.5]]))
if __name__=='__main__':final()
