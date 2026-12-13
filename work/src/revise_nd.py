from pathlib import Path
def patch(name,pairs):
 p=Path('src/'+name+'.py');s=p.read_text();p.with_suffix('.prevD').write_text(s)
 for a,b in pairs:
    if a not in s:raise ValueError((name,a))
    s=s.replace(a,b)
 p.write_text(s)
patch('nadal',[
 ('passing(COURT)','passing(COURT)\nfrom treball import workforce\nworkforce()'),
 ('1893 — 1915','1893 — 1910'),('1915 — 1933','1910 — 1933'),
 ('sc.render.motion_blur_shutter=.191',"""sc.render.motion_blur_shutter=.175
anim(sc.render,'motion_blur_shutter',[(270,.062),(278,.052),(292,.114),(315,.152),(365,.215),(396,.164),(397,.096),(430,.142),(465,.138),(509,.208),(526,.268)])""")])
patch('barcelona',[('(1915,396)','(1910,396),(1915,423),(1917,441)')])
patch('machina',[
 ('tx=x+.357*i-.191','tx=x+.522*i-.261'),
 ('-.566,0),(0,.566,0),.041,iron,24','-.572,0),(0,.572,0),.041,iron,24'),
 ('g.rod((0,-.572,0),(0,.572,0),.034,steel,7)',"""for sy in [-1,1]:
            g.rod((0,.548*sy,0),(0,.584*sy,0),.052,iron,26,smooth=False)
            g.rod((0,.584*sy,0),(0,.613*sy,0),.033,iron,6,smooth=False)
            g.rod((0,.613*sy,0),(0,.628*sy,0),.021,umber,12,smooth=False)
            g.rod((-.035,.621*sy,.013),(.035,.621*sy,-.013),.005,steel,5)
            for j1 in range(12):
                a=j1*T/12
                g.rod((.044*cos(a),.581*sy,.044*sin(a)),(.044*cos(a),.585*sy,.044*sin(a)),.003,umber,5)
        """),
 ("'a08c72','rusty_metal',.631,.21,.0018,.295,.247,.00045,.86","'998c7b','rusty_metal',.531,.583,.0026,.317,.417,.00046,.762"),
 ("'574037','granite_wall',1.048,.367,.0017,.497,.742,.0004,.668","'674a35','rusty_metal',.598,.692,.0047,.483,.616,.00086,.559"),
 ("(42.69,-15.481,.018)","(42.69,-15.481,.578)"),
 ("(44.2,-18.604,.001)","(44.294,-18.621,.251)"),
 ("(43.844,-13.463,-.014),(44.324,-21.83,-.062),269,300,'man-in-black-suit'","(44.972,-14.717,-.008),(44.984,-22.063,-.017),271,293,'man-in-gray-suit'")])
patch('parvis',[
 ('for d in [-1.,0.,.34]:','for d in [-.973,-.612,-.247,.094,.342]:'),
 ('g.beam(p(a0,0,d),p(a1,0,d),.448,.092,m)','g.beam(p(a0,.023*(d+.174),d),p(a1,.019*(d+.191),d),.357 if d<.3 else .283,.082,m)'),
 ('        if (j+k)%2==0 or j>=steps-2:',"""        if code=='N':
            from treball import labor
            labor(cat,code,k,j,x,y,rx,ry,rot,za,ze,a,b,modern)
        elif (j+k)%2==0 or j>=steps-2:"""),
 ('if i in (4,9,12,16,19):','if i in (4,9,12,16,19):'),
 ('if t>a+5:\n                derrick(RIG,33.43','if t>a+5 and i in (4,12,19):\n                derrick(RIG,33.43'),
 ('x=43.171+rng.uniform(0,1.672)','x=44.846+rng.uniform(0,.886)'),
 ('x+rng.uniform(-1.376,1.174)','x+rng.uniform(-.226,.251)')])
patch('portal',[
 ('511+f*4.17 if key==\'faith1\'','build(z+h*f)+2.5 if key==\'faith1\''),
 ("        g=c(build(apex),base,ang)","""        if bay==2:
            # Carved archivolts already frame the opening in the 1910 and 1920 photographs.
            # The final Faith relief, added later, replaces the timber hoarding on the upper part.
            for i in range(19):
                z=12.37+i*.531
                g=c(build(z)+2,base,ang,struck=517+i//5)
                depth=-thick(z)-.409
                r=3.74*(1.-.72*ease(i/19))
                for j in [-1,1]:
                    g.roughblock(x+j*r,depth,z,.619,.812,.568,.049,rng.choice([NAT,CUT,REL]),.043)
                    g.rod((x+j*(r-.103),depth-.186,z-.287),(x+j*(r-.262),depth-.312,z+.358),.188,REL,9,.122)
                    if i%2==0:
                        vine(g,(x+j*r,depth,z),(x+j*(r+.242),depth-.573,z+.872),.17,rng.choice([NAT,EARLY,CUT]),.197)
            for i in range(2):
                g=c(build(21.)+i,base,ang,struck=516+i)
                g.arch(x,-5.31-i*.211,15.3,2.728-i*.167,6.128,REL,.263,.525,20,.534)
            g=c(build(17.)+4,base,ang,struck=517)
            g.lancet(x,-5.216,12.62,5.421,8.822,'Recess',NAT,.148,.458)
            for k in range(7):
                g.rod((x-1.331+.457*k,-5.459,12.61),(x-1.331+.457*k,-5.493,18.294-.641*abs(k-3)),.037,'Wrought',6)
        g=c(build(apex),base,ang)""")])
p=Path('shot-list.md');p.write_text(p.read_text().replace('1893–1915','1893–1910').replace('1915–33','1910–33'))

