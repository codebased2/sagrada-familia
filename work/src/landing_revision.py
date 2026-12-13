"""Apply the east gantry camera, the receiver and the two working levels."""
from pathlib import Path
import shutil
def revise(name,replacements):
 path=Path('src/'+name+'.py')
 archive=path.with_suffix('.beforeLanding')
 if not archive.exists():shutil.copy2(path,archive)
 orig=archive.read_text()
 for l,r in replacements:
    if l not in orig:raise ValueError((name,l))
    orig=orig.replace(l,r)
 path.write_text(orig)
revise('treball',[
('    if b-a<4:return',"""    if b-a<4:return
    if k==0 and j==3 and code=='N':return"""),
('(48.78,393,404,17.806),(54.186,404,414,17.382)','(48.78,393,417,17.806)'),
('(59.612,414,425,16.813)','(55.781,417,424,17.382),(60.12,424,429,16.813)'),
('(65.041,425,436,16.665)','(65.041,429,436,16.665)'),
("        carriage=empty('Galera", """        if a==393:
            from llevant import landing
            landing(BASTIDA,CREW)
            continue
        carriage=empty('Galera"""),
('        player(cat,p,inward+.166+rng.uniform(-.29,.371),role,who,rng.uniform(1.598,1.766),t,end,rng.choice([11,17]),cap=\'715441\' if who==VEST and j%2 else None)',"""        if code=='N' and (k==0 or j%2==0) and j>0:
            from performance import play
            which='cduckcycle' if role in ('tend','chisel','stone') else 'csightcycle'
            play(cat,p,inward+.033,which,rng.uniform(1.61,1.768),t,end,0,24 if j%2 else 32,True,cap=rng.choice(['635243','5d4a3b','6c675d','42362b']),costume=(j+k+it)%5)
        else:player(cat,p,inward+.166+rng.uniform(-.29,.371),role,who,rng.uniform(1.598,1.766),t,end,rng.choice([11,17]),cap='715441' if who==VEST and j%2 else None)"""),
])
revise('parvis',[
('                g.rod(p(a0,1.,.394)',"""                bay=(code=='N' and k==0 and j==3 and t==1 and i in (8,9))
                if not(bay and i==9):g.rod(p(a0,1.,.394)"""),
('                if (i+j)%2:g.rod(p(a0,.061','                if (i+j)%2 and not bay:g.rod(p(a0,.061'),
('                if t==1 and i%4==j%4:g.box','                if t==1 and i%4==j%4 and not bay:g.box')
])
revise('machina',[
('     [396,112.916,17.256,22.772,32.512,.201,24.905,24.677]', '     [396,112.916,17.256,22.772,32.512,.201,25.865,23.568]'),
("""     [397,44.833,-21.642,48.091,37.649,-15.876,49.677,42.151],
     [403,45.67,-25.119,51.649,36.247,-15.165,52.117,42.338],
     [412,48.658,-30.092,54.121,34.596,-14.581,54.723,41.916],""","""     [397,44.293,-20.143,48.671,38.627,-15.42,49.814,40.759],
     [402,45.577,-20.642,50.786,38.236,-15.431,51.306,44.013],
     [409,47.249,-20.829,52.012,37.267,-15.211,50.654,43.188],
     [415,49.115,-23.484,53.75,36.577,-14.627,52.364,41.656],
     [424,52.345,-28.441,58.159,34.272,-13.855,59.002,39.601],"""),
])
revise('nadal',[
('(397,.103),(405,.085),(430,.096)','(397,.059),(402,.093),(408,.126),(414,.105),(430,.085)'),
("camera('05   Bernabé", "topcam=camera('05   Bernabé"),
('torre,stop=6.62)','torre,stop=6.38)\nanim(topcam.data.dof,\'aperture_fstop\',[(397,5.084),(404,5.611),(418,6.319),(456,7.115),(526,7.995)])')
])
revise('bell',[
("is_door=code=='N' and (k in (0,3) and (j in (12,13) if k==0 else j in (10,11))) and za<7.2","is_door=code=='N' and (j in (13,14) if k in (0,2) else j in (9,10)) and za<7.2"),
('            g=get(zb,i)\n            g.rod(foo(a,za,0)',"""            if code=='N' and za<7.1 and (i==3 if k in (0,2) else i==2):continue
            g=get(zb,i)
            g.rod(foo(a,za,0)""")
])
