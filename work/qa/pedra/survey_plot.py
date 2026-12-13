from projectset import *
def axial(name,y,z,width,height,ppm=110.,az=0):
 W,H=round(width*ppm),round(height*ppm)
 # Camera facing -x with exact orthographic sampling in plane.
 q=np.c_[(v[:,1]-y)*ppm+(W-1)*.5,(z-v[:,2])*ppm+(H-1)*.5,5000-v[:,0]]
 idx,dep,b=raster(q,W,H)
 image=sample_atlas(idx,b);pic=np.stack([image]*3,2)
 np.savez_compressed('tmp/'+name+'.npz',idx=idx,x=5000-dep)
 for u in np.arange(.5*np.ceil(2*(y-width/2)),y+width/2,.5):
  i=int((u-y)*ppm+(W-1)*.5);frac=abs(u-round(u))>0
  col=(120,110,40) if frac else (235,144,45)
  cv2.line(pic,(i,0),(i,H),col,1)
  cv2.putText(pic,str(round(u,1)),(i+3,17),0,.4,col,1)
 for u in np.arange(.5*np.ceil(2*(z-height/2)),z+height/2,.5):
  i=int((z-u)*ppm+(H-1)*.5);frac=abs(u-round(u))>0
  col=(126,60,104) if frac else (80,50,220)
  cv2.line(pic,(0,i),(W,i),col,1)
  cv2.putText(pic,str(round(u,1)),(8,i-3),0,.45,col,1)
 shade=np.clip(((5000-dep)-35.)*32.,0.,245.).astype('B')
 hm=cv2.applyColorMap(shade,cv2.COLORMAP_TURBO)
 cv2.imwrite('tmp/'+name+'.jpg',pic)
 cv2.imwrite('tmp/'+name+'-depth.jpg',hm)
if __name__=='__main__':
 axial('faith',11.5,9.5,9,9,105)
 axial('hope',-11.5,9.5,9,9,105)
 axial('angels',0,10,15,12,90)
 axial('crown',0,24.5,10,11,101)
