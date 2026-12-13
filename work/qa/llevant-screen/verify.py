from sample import *
def extract(clip,rect,first,last,scale,cols,name):
    a,b,s=clip
    x,y,w,h=rect
    assert x+w<=3840 and y+h<=2160
    tw,th=int(w*scale),int(h*scale)
    p=sp.Popen(['nice','-n','12','ffmpeg','-v','error','-nostdin','-threads','1','-filter_threads','1','-i',clipfile(a,b,s),'-vf',f"select=between(n\\,{first-a}\\,{last-a}),crop={w}:{h}:{x}:{y},scale={tw}:{th}:in_color_matrix=bt709:flags=area,format=rgb24",'-threads','1','-fps_mode','passthrough','-f','rawvideo','-'],stdout=sp.PIPE)
    strip=Image.new('RGB',(tw*cols, (th+16)*((last-first)//cols+1)))
    d=ImageDraw.Draw(strip)
    for n in range(first,last+1):
        im=Image.frombytes('RGB',(tw,th),p.stdout.read(tw*th*3))
        i=n-first
        xx,yy=(i%cols)*tw,(i//cols)*(th+16)
        strip.paste(im,(xx,yy+16))
        d.text((xx+4,yy+1),f'{n:04}',fill='white')
    assert p.wait()==0
    strip.save(name+'.jpg',quality=96,subsampling=0)
extract(clips[1],(1100,660,735,870),94,105,0.6,4,'rig94-105')
extract(clips[0],(1710,920,940,760),82,93,0.5,4,'guide82-93')
extract(clips[1],(440,630,670,835),111,116,0.75,3,'walk111-116')
extract(clips[2],(1140,220,1620,1140),189,197,1/3,3,'cranes189-197')
