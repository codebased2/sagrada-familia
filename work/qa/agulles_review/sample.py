import subprocess,json,pathlib
from PIL import Image,ImageDraw
params=json.load(open('samples.json'))
def ffmpeg(source,*args):
    subprocess.run(['ffmpeg','-y','-loglevel','error','-threads','3','-filter_threads','3','-i',source,*args[:-1],'-threads','3',args[-1]],check=True)
source='../CampanesAO.mp4'
ffmpeg(source,'-start_number','397','-c:v','mjpeg','-q:v','1','v%03d.jpg')
def tile(name,indices,width,cols,source='v%03d.jpg',crop=None):
    im=Image.open(source%indices[0]); im=im.crop(crop) if crop else im
    height=round(width*im.height/im.width)
    out=Image.new('RGB',(width*cols,(height+19)*(-(-len(indices)//cols))))
    draw=ImageDraw.Draw(out)
    for i,n in enumerate(indices):
        im=Image.open(source%n); im=im.crop(crop) if crop else im
        x=i%cols*width;y=i//cols*(height+19)
        out.paste(im.resize((width,height),Image.Resampling.LANCZOS),(x,y+19))
        draw.text((x+3,y+3),str(n),'white')
    out.save(name+'.jpg',quality=96)
tile('overview',params['frames'],630,2)
for start in params['clips']:
    ffmpeg(source,'-vf',f'trim=start_frame={start-397}:end_frame={start-397+24},setpts=PTS-STARTPTS','-c:v','libx264','-preset','ultrafast','-crf','12',f'c{start}.mp4')
    tile(f'motion{start}',range(start,start+24),420,4)
for n in params['native']:
    start=397+(n-397)//26*26
    movie=f'../../edit/AO05/{start:04d}-{start+25:04d}.mp4'
    ffmpeg(movie,'-vf',f'select=eq(n\\,{n-start})','-frames:v','1',f'n{n}.png')
    im=Image.open(f'n{n}.png')
    for i in range(6):
        x=(i%3)*1280;y=(i//3)*1080
        im.crop((x,y,x+1280,y+1080)).save(f'n{n}_{i}.png')
