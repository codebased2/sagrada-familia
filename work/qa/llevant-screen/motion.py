from sample import *
width,height=512,288
frames={}
for a,b,s in clips:
    p=sp.Popen(['nice','-n','12','ffmpeg','-v','error','-nostdin','-threads','1','-filter_threads','1','-i',clipfile(a,b,s),'-vf',f'scale={width}:{height}:in_color_matrix=bt709:flags=area,format=rgb24','-threads','1','-fps_mode','passthrough','-f','rawvideo','-'],stdout=sp.PIPE)
    for n in range(a,b+1):
        im=Image.frombytes('RGB',(width,height),p.stdout.read(width*height*3))
        frames[n]=im
    assert p.wait()==0
    if b==93: continue
    for first,last in ([(71,82),(83,94),(95,106),(107,116)] if b==116 else [(186,197),(198,206)]):
        strip=Image.new('RGB',(width*3, (height+16)*((last-first)//3+1)))
        d=ImageDraw.Draw(strip)
        for n in range(first,last+1):
            i=n-first
            x,y=(i%3)*width,(i//3)*(height+16)
            strip.paste(frames[n],(x,y+16))
            d.text((x+4,y+1),f'{n:04}',fill='white')
        strip.save(f'motion{first}-{last}.jpg',quality=96,subsampling=0)
    print(a,b,flush=True)
