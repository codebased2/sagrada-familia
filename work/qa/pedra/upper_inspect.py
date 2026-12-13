from projectset import *
def compare():
 a=np.load('delivery/upper/controls.npz')
 s=spec('Sf_gp')
 cx,cy=4015,3250
 P=a['xyz']
 im=cv2.imread('tmp/gp-upper.pgm',0)
 if im is None:
  from upper_ties import getupper
  im=getupper('Sf_gp')[0]
 im=im[cy-2240:cy+1100-2240,cx-1552:cx+650-1552]
 im=cv2.cvtColor(im,cv2.COLOR_GRAY2BGR)
 q=project(P,s['params'],s['w'],s['h'])
 p=np.rint((q[:,:2]+.5)/4.-.5-[cx,cy]).astype('i')
 sel=(p[:,0]>0)&(p[:,0]<im.shape[1])&(p[:,1]>0)&(p[:,1]<im.shape[0])&a['upper']&(a['offset_y_scaled']<.81)
 sec=a['section_delta_m'][sel]
 col=cv2.applyColorMap(np.clip(255.*(sec+1.5)/1.7,0.,255.).astype('B'),cv2.COLORMAP_TURBO)
 hits=im.copy()
 hits[p[sel,1],p[sel,0]]=col[:,0,:]
 cv2.imwrite('tmp/verification.jpg',np.hstack([im,hits]))
if __name__=='__main__':compare()
