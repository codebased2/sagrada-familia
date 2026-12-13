"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "geo/guix.py": [
    [
      "    if k>0:choose&=(z>9.225)&(z<18.96)",
      "    if k>0:\n        # Traceried head of the detached right gable. Preserve the arched reveal, break\n        # the return diagonally, and knock the corner away in two opposing directions.\n        choose=shape&(z>line+.174)&(z>10.24+.613*crack)&(z<(22.94-.71*crack-.087*(w-12.)**2))\n        choose&=(y>8.11+.069*(z-12)+.514*crack)&(y<16.883-.242*(z-11)+.491*crack)\n        choose&=(z>y*.697+1.394+.819*crack)\n        choose&=(z+y*1.226<38.166+.68*crack)\n        choose&=(z>23.738-1.281*y+.379*crack)"
    ],
    [
      "w>.248",
      "w>.436"
    ],
    [
      "im=gaussian_filter(im,.84)+.021*octave(3)",
      "im=gaussian_filter(im,1.142)+.025*octave(3)\n # In the scan the nearest points below the portals are steps and safety fences.\n # At model scale, trim the datum to the back of the chamfered gypsum plinth.\n u=np.clip((z-2.18)/4.389,0.,1.);u=u*u*(3.-2.*u)\n toes=37.61+1.377*np.exp(-((w-4.335)/1.617)**2)+.898*np.exp(-((w-14.)/1.466)**2)\n toes+=.861*np.exp(-w*w/.557)+.143*np.clip((2.528-z)/.219,0.,1.)\n im=toes*(1.-u)+np.minimum(im,40.931+.267*np.maximum(0.,z-8.133))*u\n im=gaussian_filter(im,1.08)\n # Aged flakes and eroded points can leave needles on a small plaster cast.\n # A shallow opening closes high-frequency spikes but preserves the carved ridgeline.\n im=.34*im+.66*cv2.morphologyEx(im,cv2.MORPH_OPEN,np.ones((6,6),np.uint8))\n"
    ],
    [
      "back=34.783 if k else 33.879",
      "back=34.146 if k else 33.879"
    ],
    [
      "    vol=np.empty((*inside.shape,len(dep)),dtype='f')",
      "    vol=np.empty((*inside.shape,len(dep)),dtype='f')\n    edge=np.clip((z[s]-1.443)/.76,.0,1.)\n    yy,zz=y[s],z[s]\n    def wander(scale,step):\n        frames=[]\n        for j in range(2+len(dep)//step):\n            small=rng.normal(size=(max(3,inside.shape[0]//scale),max(3,inside.shape[1]//scale))).astype('f')\n            frames.append(cv2.resize(small,inside.shape[::-1],interpolation=cv2.INTER_CUBIC))\n        def noise(i):\n            a=i//step;u=i/step-a;u=u*u*(3.-2.*u)\n            return frames[a]+u*(frames[a+1]-frames[a])\n        return noise\n    broad,mid,grain=wander(19,11),wander(7,5),wander(3,2)"
    ],
    [
      "        off=(np.sin(d*1.38)*n0*.799+np.cos(d*7.46)*n1*.281+np.sin(d*.47)*n2*.522)\n        vol[:,:,i]=np.minimum(np.minimum(distance+off,(depth-d)/.061),((d-back)/.061))",
      "        if not k:\n            off=(.811*broad(i)+.503*mid(i)+.24*grain(i))*edge\n            off*=np.where(zz<6.01,.158,.86)\n            # A level, 4 mm deep footing on every pier.\n            off+=np.clip((1.739-zz)/.177,0.,1.)*1.776\n            boundary=(d-back)/.061\n        else:\n            off=3.973*broad(i)+1.554*mid(i)+.749*grain(i)\n            off-=np.clip((35.662-d)*4.438,0.,12.)\n            off-=(d-37.019)*np.clip(yy-12.061,-2.,2.77)*.92\n            boundary=(d-back-.712*np.clip((zz-16.225)/2.,0.,3.616)-n2*.176-n0*.077)/.061\n        vol[:,:,i]=np.minimum(np.minimum(distance+off,(depth-d)/.061),boundary)\n        if not k:vol[:,:,i]=np.minimum(vol[:,:,i],(zz-1.343)/.048)\n        else:\n            vol[:,:,i]=np.minimum(vol[:,:,i],(39.259-d+.317*np.sin(yy*1.37)+.624*np.cos(zz*1.814)+mid(i)*.078+grain(i)*.037)/.043)"
    ],
    [
      "    # The x,y,z axis remapping",
      "    if not k:\n        v[:,2]=np.maximum(.01211,v[:,2]-.00154)\n        v[:,2][v[:,2]<.01259]=.01201\n    # The x,y,z axis remapping"
    ],
    [
      "317000 if k==0 else 94000",
      "633000 if k==0 else 224000"
    ],
    [
      "guix{k}.npz",
      "guixD{k}.npz"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preAC06B")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
