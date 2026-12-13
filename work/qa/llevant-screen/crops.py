from sample import *
crops=[
(72,1220,1260,1200,805,'stone'),
(77,2180,1060,850,965,'guide'),
(77,3040,960,690,900,'operator'),
(102,1110,595,805,1190,'ropes'),
(115,800,380,1400,810,'arches'),
(115,405,0,1430,465,'yard'),
(193,2450,970,1390,940,'field'),
(194,1490,485,1450,975,'hoist')]
for n,x,y,w,h,s in crops:
    im=Image.open(framepath(n))
    im.crop((x,y,x+w,y+h)).save(f'detail{n}-{s}.png',compress_level=2)
