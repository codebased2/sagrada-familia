from pathlib import Path
def rewrite(name,pairs):
 p=Path('src/'+name+'.py');s=p.read_text();p.with_suffix('.prevC').write_text(s)
 for a,b in pairs:
    if a not in s:raise ValueError((name,a))
    s=s.replace(a,b)
 p.write_text(s)
rewrite('barcelona',[
 ('(1930,526),(1936,527)','(1930,514),(1933,526),(1936,527)'),
 ("def fabric(era='all',limit=2220,detail=True):","def fabric(era='all',limit=2220,detail=True,modernise=False):\n    if modernise:from teixit import finish_block,old_blocks,weather"),
 ('        npart+=1','        if modernise:finish_block(g,idx,xy,x,y,z,n,r,year)\n        npart+=1'),
 ("    if era!='late':infill(cat)","    if era!='late':infill(cat)\n    if modernise:old_blocks(era);weather()"),
 ("if year>1930 and era=='historic':continue","if year>(1933 if modernise else 1930) and era=='historic':continue"),
 ("f=fr(rng.randint(1912,1986))","f=fr(rng.randint(1907,1946) if era=='historic' else rng.randint(1915,1986))"),
 ("vehicles=max(1,round((b-a)/(50 if a<540 else 21)))","vehicles=max(1,round((b-a)/(34 if a<540 else 29)))"),
 ("if rng.random()>.48:continue","if rng.random()>(.253 if a<643 else .387 if a<760 else .511):continue"),
 ("if era=='historic' and a>525:continue","if era=='historic' and a>525 or era=='early' and a>703:continue"),
 ("(477,575,['1930s-black-sedan','1920s-vintage-touring-car'])","(477,514,['1920s-vintage-touring-car']),(514,575,['1930s-black-sedan','1920s-vintage-touring-car'])")])
rewrite('groves',[
 ('rng=Random(7225)','rng=Random(7225);sizes={}'),
 ('z=o.dimensions.z or 5.18',"""if name not in sizes:sizes[name]=max(v.co.z for v in o.data.vertices)-min(v.co.z for v in o.data.vertices)
        real=sizes[name]
        z=real*o.scale.z or 5.18
        if o.animation_data and o.animation_data.action:
            for fc in o.animation_data.action.fcurves:
                if fc.data_path=='scale':
                    for key in fc.keyframe_points:key.co.y*=real
                    fc.update()""")])
rewrite('parvis',[
 ("year<1931","year<1934"),
 ("fabric(era,2190 if year>1930 else 1735)","fabric(era,2190 if year>1933 else 1755,modernise=True)"),
 ("avenues(era,year>1930)","avenues(era,year>1933)"),
 ("        renew_trees()","        renew_trees()\n        from teixit import streets,pedestrians\n        streets(era);pedestrians(era)"),
 ("[SAPPER,'lumberjack',VEST,'factory-worker-character']","[SAPPER,VEST,'man-in-gray-suit',VEST]"),
 ("        b=523-(i//4)","        b=523-int((i+1)*.391)"),
 ("else 501 if i==16 else 521","else 496 if i==16 else 515"),
 ("            if t>a+5:","            t=min(b,t)\n            if t>a+5:")])
rewrite('teixit',[
 ("year>1930 and era","year>1933 and era"),
 ("if i>13 else '1920s","if i>13 else '1920s"),
 ('f=rng.randint(512,524)','f=rng.randint(514,524)')])
rewrite("bell",[
 ('(88,500),(96,508),(h,517)','(88,497),(96,505),(h,513)'),
 ('(87,501),(99,510),(h,518)','(87,498),(99,507),(h,514)'),
 ('(92,497),(h,505)','(92,494),(h,503)'),
 ('rng.choice(palette),10,w if i<7 else w+.114)','rng.choice(palette),22,w if i<7 else w+.114,smooth=False)')])
rewrite('portal',[
 ("when=547 if code=='N'","when=516 if code=='N'"),
 ("g=c(550,base,ang)","g=c(516,base,ang)"),
 ("    g.lathe(0,-3.467,[(38.171,1.208),(39.7,1.663),(40.723,1.434),(44.621,1.734),(47.71,1.169),(55.26,.729),(58.59,.171)],green,14)","""    profile=[(38.171,1.208),(39.7,1.663),(40.723,1.434),(44.621,1.734),(47.71,1.169),(51.71,.913),(55.26,.729),(58.59,.171)]
    for i,(p,q) in enumerate(zip(profile,profile[1:])):
        g=c(516+i,base,ang)
        g.lathe(0,-3.467,[p,q],green,14)"""),
 ("        z=42.512+j*.771","        z=42.512+j*.771\n        g=c(518+j*.229,base,ang)"),
 ("        z=43.225+j*.697","        g=c(518.56+j*.226,base,ang)\n        z=43.225+j*.697"),
 ("    g.frame(base,ang)\n    g.cyl(0,-3.467,57.74","    g=c(523,base,ang)\n    g.cyl(0,-3.467,57.74"),
 ("    g=c(549,base,ang)","    g=c(517,base,ang)"),
 ("patch(c,lambda f:build(z+h*f)+2.3,base,ang,key","patch(c,lambda f: 511+f*4.17 if key=='faith1' else 515+f*5.212 if key=='faith' else build(z+h*f)+2.3,base,ang,key")])
rewrite("nadal",[
 ("parc(1930)","parc(1933)"),
 ("from machina import passing,corso,torre","from machina import passing,corso,torre,trackfocus"),
 ("270,396,corso,stop=3.88","270,396,corso,stop=4.8,focus=trackfocus"),
 ("(270,3.412),(279,4.157)","(270,4.387),(279,4.728)"),
 ("1915 — 1930","1915 — 1933"),
 ("(270,0,43.3,10.4,6.091","(270,0,15.7,13.6,6.461"),
 ("(326,3,-59,51,1.728","(326,3,-44,51,3.728"),
 ("(341,3,-88,52,5.976","(341,3,-66,52,6.976"),
 ("(352,2,-97,39,6.186","(352,2,-72,39,6.886"),
 ("(363,2,-101,21,4.917","(363,2,-87,23,5.917"),
 ("(377,0,-33,9,2.068","(377,0,-34,10.71,3.568"),
 ("(396,1,-26,31,6.474","(396,1,-28,29,5.474"),
 ("(397,1,-18,34,6.361","(397,1,-21,34,5.361"),
 ("(418,1,-38,51,7.238","(418,1,-38,51,6.678"),
 ("veil(sc,1.271,(.536,.609,.702,1));horizon(sc,(.536,.609,.702,1),.116)","veil(sc,1.432,(.462,.537,.652,1));horizon(sc,(.462,.537,.652,1),.142)"),
 ("motion_blur_shutter=.239","motion_blur_shutter=.191")])
p=Path('shot-list.md');p.write_text(p.read_text().replace('1915–30','1915–33'))

