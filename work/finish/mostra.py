"""Proof sheets. Compare the printed panoramas from the same optical centre."""

from positiu import *
from aspecte import *
from camera import dome
def skies(k,n,w,s):
    src=frame(k,n,s.m.w,s.m.h)
    fields=[('as staged',0),('sunflowers',-47.),('evening_road_01',-66.), ('scythian_tombs',-128.),
     ('farm_field',-59.),('wasteland_clouds',-140.),('kloppenheim_06',-123.), ('industrial_sunset_02',-155.), 
     ('industrial_sunset',-125.),('belfast_sunset',-139.), ('aristea_wreck',-124.), ('sunflowers',92.)]
    h=round(w*9/16)
    tile=Image.new("RGB",(w*3,(h+16)*4),(14,14,14));d=ImageDraw.Draw(tile)
    font=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',12)
    for j,(name,yaw) in enumerate(fields):
        p,z=plate(k,n)
        sky=design(p,k,n)
        if j:
            p[4,3]=.0
            p[5]=bearing(name,yaw,0.,0.,1.287)
            p[7,:3]*=np.array([.563,.598,.645])
            p[8]=[.807,.703,.63,.113]
            p[9]=[.979,1.36,1.31,.142]
            sky=(name,sky[1])
        im=resize(rgb8(s.m.expose(p,z,sky,src)),w)
        x=(j%3)*w;y=(j//3)*(h+16)
        tile.paste(im,(x,y));d.text((x+5,y+h),name,font=font,fill='white')
    tile.save(root/'qa/di'/f'Skies_{k}{n}.jpg',quality=97,subsampling=0)
if __name__=='__main__':
    s=Lab(1280,720,False)
    for k,n in samples(sys.argv[1:]):skies(k,n,384,s)

