from PIL import Image, ImageDraw,ImageFont
import subprocess
def source(path='../FirstLight.mp4',w=1440,h=810,crop=None):
 cmd=['ffmpeg','-loglevel','error','-hwaccel','none','-i',path]
 if crop: cmd+=['-vf',crop]
 with subprocess.Popen(cmd+['-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE) as p:
  while True:
   a=p.stdout.read(w*h*3)
   if not a:break
   yield Image.frombytes('RGB',(w,h),a)
def sheet(frames,cols,size,fname):
 w,h=size
 out=Image.new('RGB',(cols*w,((len(frames)+cols-1)//cols)*h))
 for i,(f,im) in enumerate(frames):
  frame=im.resize(size,Image.Resampling.LANCZOS)
  draw=ImageDraw.Draw(frame);draw.rectangle((0,0,33,22),fill=(10,10,10));draw.text((5,2),f'{f:02}',font=ImageFont.load_default(16))
  out.paste(frame,((i%cols)*w,(i//cols)*h))
 out.save(fname,quality=94)
if __name__=='__main__':
 ims=list(enumerate(source(),1))
 sheet([ims[x-1] for x in [8,12,15,28,31,32,42,51,68]],3,(624,351),'still.jpg')
 for f in [9,37]:sheet(ims[f-1:f+7],2,(704,396),f'run{f}.jpg')
 for f in range(1,71,20):sheet(ims[f-1:f+19],4,(416,234),f'all{f}.jpg')
 for f in (8,15,32,42,51,68):ims[f-1][1].save(f'{f}.jpg',quality=97)
