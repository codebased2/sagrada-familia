"""Only remove isolated violet fringes in the moving layer of distant buildings."""
import cv2 as cv,numpy as np
def horizon(im,n):
    if im.shape[1]!=3840 or not 40<=n<=92:return im
    x0=round(np.interp(n,[40,60,69,80,92],[2228,2515,2613,2692,2860]))
    cy=round(np.interp(n,[40,60,69,80,92],[520,620,700,773,863]))
    a=im[cy-108:cy+167,x0:]
    r,g,b=cv.split((a>>8).astype(np.int16))
    # The horizon is ochre. Colour inversion in its speculars is blue.
    mask=(b-g>10)&(b-r>4)&(r+b-2*g>9)
    if mask.sum()<2:return im
    mask=cv.dilate(mask.astype(np.uint8),cv.getStructuringElement(cv.MORPH_ELLIPSE,(15,9)))
    if mask.mean()>.085:return im
    for i in range(3):
        a[:,:,i]=cv.inpaint(a[:,:,i],mask,4,cv.INPAINT_NS)
    return im

def dusk_shutter(im,n):
    # Shorten the high-contrast trail left by the jib in the blue hour.
    # The final lattice tube spans about 2 pixels in the 4K negative.
    if im.shape[1]!=3840 or not 165<=n<=173:return im
    roi=im[20:728,1288:1928]
    y,x=np.ogrid[:roi.shape[0],:roi.shape[1]]
    def ramp(t):
        u=np.clip(t,0.,1.).astype(np.float32)
        return u*u*(3.-2.*u)
    m=ramp((x-94)/77.)*ramp((633.-x)/49.)*ramp((681.-y)/73.)*ramp((y-16)/35.)
    base=roi.astype('f')/65535.
    mids=cv.medianBlur(roi,3).astype('f')/65535.
    clipped=np.minimum(base,mids+.016)
    # Average the refracted highlights over the width of one lattice strut.
    clean=cv.GaussianBlur(clipped,(0,0),float(np.interp(n,[165,166,167,168,170,172,173],[.59,1.05,1.42,1.94,1.88,1.62,.73])))
    w=cv.resize(clean,(56,88),interpolation=cv.INTER_AREA)
    field=cv.resize(cv.GaussianBlur(w,(0,0),5.16,1.35),(roi.shape[1],roi.shape[0]),interpolation=cv.INTER_CUBIC)
    power=float(np.interp(n,[165,166,167,168,169,170,171,172,173],[.02,.086,.077,.62,.69,.67,.69,.723,.23]))
    clean=clean+(field-clean)*power
    strength=float(np.interp(n,[165,166,167,172,173],[.37,.79,1.,1.,.62]))
    roi[:]=np.clip((base+(clean-base)*m[...,None]*strength)*65535.+.5,0,65535).astype(np.uint16)
    return im
