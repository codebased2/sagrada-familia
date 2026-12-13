from PIL import Image,ImageDraw,ImageFont
import random
r=random.Random(1249902512)
picks=sorted(r.sample(range(270,322),5))
a,b=r.randint(270,284),r.randint(296,310)
def sheet(out,frames,cols=3,size=(480,270),crop=None):
    w,h=size
    result=Image.new('RGB',(w*cols,(h+23)*((len(frames)+cols-1)//cols)),(22,21,20))
    pen=ImageDraw.Draw(result)
    try: font=ImageFont.load_default(size=17)
    except: font=ImageFont.load_default()
    for i,n in enumerate(frames):
        pic=Image.open('frame_%03d.png'%n)
        if crop is not None:pic=pic.crop(crop(n) if callable(crop) else crop)
        x,y=i%cols*w,i//cols*(h+23)
        result.paste(pic.resize((w,h),Image.Resampling.LANCZOS),(x,y+23))
        pen.text((x+9,y+1),f'F{n}',fill='white',font=font)
    result.save(out+'.jpg',quality=96,subsampling=0)
if __name__=="__main__":
    sheet("burst_A",range(a,a+12))
    sheet("burst_B",range(b,b+12))
    sheet("stills",picks,2,(672,378))
    sheet("lead",range(270,276))
    sheet("middle", range(288,297))
    sheet("end", range(309,322),3,(416,234))
    sheet('vanish',range(294,300),3,(414,384),lambda n:(942-(n-294)*21,0,1218-(n-294)*21,256))
    sheet('rails',range(270,278),2,(680,266),lambda n:(225+max(0,n-275)*36,428,905+max(0,n-275)*36,694))
    sheet('ballast',[270,273,275,276],2,(600,160),(810,650,1410,810))
    sheet('lift',range(305,321),4,(325,358),lambda n:(693-(n-305)*19,213,1234-(n-305)*19,810))
    sheet('hoist',range(302,318),4,(330,382),lambda n:(int(900-(n-302)*26),425 if n<310 else 287,int(1230-(n-302)*26),807 if n<310 else 669))
    sheet('platform',range(294,306),3,(410,244),lambda n:(int(870-(n-294)*32),max(0,(n-297)*17),int(1280-(n-294)*32),max(0,(n-297)*17)+244))
    sheet('load',range(311,321),5,(268,230),lambda n:(605-(n-311)*22,385+(n-311)*17,873-(n-311)*22,615+(n-311)*17))
    sheet('pusher',range(283,292),3,(467,342),lambda n: (0,0,780,573) if n==283 else (int(55+(n-284)*52),min(237,(n-284)*43),int(835+(n-284)*52),min(237,(n-284)*43)+573))
