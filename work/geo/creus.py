"""Cross sections of the three interleaving families of limbs. Render each
quadrant in its own colour. The axes are 1 m apart. Diagonal symmetry swaps x
and y for the outer two pairs."""
from vitri import *
v=xyz[f]
m=np.min(v[:,:,2],axis=1)
M=np.max(v[:,:,2],axis=1)
U=4
def render_serie(name,hs,xp,yp,sz=207,step=16):
    canvas=np.zeros((sz*4,sz*5,3),np.uint8)
    for j,h in enumerate(hs):
        x=(j%5)*sz;y=(j//5)*sz
        a=canvas[y:y+sz,x:x+sz]
        half=sz//2
        for i in range(-6,7):
            p=half+i*step
            col=(23,25,28) if i else (79,62,37)
            cv2.line(a,(p,0),(p,sz-1),col)
            cv2.line(a,(0,p),(sz-1,p),col)
        t=v[(m<h)&(M>=h)]
        t=np.roll(t,1,axis=1) if len(t)>0 else t
        u=np.roll(t,1,axis=1)
        mask=(t[:,:,2]<h)!=(u[:,:,2]<h)
        i=t[mask];k=u[mask]
        z=(h-i[:,2])/(k[:,2]-i[:,2])
        q=(i[:,:2]+(k[:,:2]-i[:,:2])*z[...,None]).reshape(-1,2,2)
        for idx,(ac,bc) in enumerate([(1,1),(1,-1),(-1,1),(-1,-1)]):
            pts=q*np.array([ac,bc])-np.array([xp,yp])
            pts=np.rint(pts*[step,-step]+half).astype('i')
            visible=((pts>=0)&(pts<sz)).all(-1).any(-1)
            cv2.polylines(a,list(pts[visible]),False,[(141,245,145),(227,145,87),(59,166,245),(152,123,206)][idx],1,cv2.LINE_AA)
        cv2.putText(a,str(h),(1,14),cv2.FONT_HERSHEY_SIMPLEX,.432,(245,254,255))
    cv2.imwrite('qa/coberta/creus'+name+'.png',canvas)
render_serie('12',[20.,23.,25.,26.,27.,28.,29.,30.,31.,32.,33.,34.,36.,37.,38.,40.,41.,42.,45.,51.],7.5,7.5)
for xp,yp in [(15.,7.5),(7.5,15.)]:
    render_serie('10'+str(int(xp)),[16.,18.,19.,20.,21.,22.,23.,24.,25.,26.,27.,28.,29.,30.,31.,33.,35.,37.,39.,42.],xp,yp)
