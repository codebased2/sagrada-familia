from pathlib import Path
def rev(name,mods):
 q=Path('src/'+name+'.py');b=Path('src/'+name+'_c.bak')
 if not b.exists():b.write_text(q.read_text())
 s=b.read_text()
 for a,h in mods:
  assert a in s,a
  s=s.replace(a,h)
 q.write_text(s)
rev('early',[
("from groves import fields","from groves import fields,renew_trees\nfrom terrace import terrace"),
("crypt()\ndef ascent","crypt()\nterrace()\nrenew_trees()\ndef ascent"),
("4.957+34.91*v","4.36+34.91*v"),
("31.52-3.236*f","32.69-4.38*f"),
("1440","1440") if False else ("sunlight(schedule)","sunlight(schedule)")])
rev('stage',[
("sc.view_layers[0].use_pass_mist=True","sc.view_layers[0].use_pass_mist=False;sc.view_layers[0].use_pass_z=True"),
("mn.inputs[1].default_value=15.537*haze","mn.inputs[1].default_value=.000422*haze"),
("rl.outputs['Mist']","rl.outputs['Depth']"),("cut.inputs[1].default_value=.9999","cut.inputs[1].default_value=24999"),
("(.442,.505,.578,1)","(.404,.479,.56,1)")])
rev('apse',[
("g.roughblock(0,0,21.997,L+.191,1.36,.279,.034,EARLY,.012)","""g.roughblock(0,0,21.997,L+.191,1.36,.279,.034,EARLY,.012)
    g.box((0,.067,20.64),(L+.063,.774,2.543),EARLY)
    for side in (-1,1):
        g.cyl(side*.246,-.485,18.674,22.163,.129,CUT,8,.103)
        g.rod((side*.26,-.502,19.398),(side*.11,-.67,21.83),.07,CUT,6)
    g.roughblock(0,-.375,21.913,L+.03,.873,.327,.042,CUT,.012)
    g.roughblock(0,-.166,22.286,L+.215,1.317,.492,.042,EARLY,.014)
    g=c(t+33,center,theta)
    g.roughblock(0,-.065,23.891,L+.102,.951,2.976,.037,EARLY,.008)
    g.roughblock(0,-.016,25.416,L+.182,1.174,.366,.043,CUT,.014)
    for j in (-1,1):
        g.cyl(j*.219,-.527,22.164,25.743,.083,CUT,7)
    g.cyl(0,-.578,19.632,25.78,.178,CUT,8)
    crown_of_leaves(g,0,-.558,25.476,.306,1.248,k,False)"""),
("for j in range(3):\n            zz=z+.445*j+.2225","for j in range(3):\n            zz=z+.445*j+.2225"),
("if z<24.4:","if z<28.4:"),
("w=1.748-remap(i,8,24,0,.422)","w=1.79-remap(i,8,24,0,.366)"),
("r=1.474-j*.1474","r=1.491-j*.1499"),
("g.roughblock(0,.184,zz,w,thickness,.444,.023,EARLY,.009)","g.roughblock(0,.184,zz,w,thickness,.444,.023,EARLY if (i+j)%3 else R.choice(DRESSED),.009)"),
("if (j+i)%4==0:","if (j+i)%4==0 and z<12.38:"),
("g.cyl(0,0,39.171,41.737,4.261,EARLY,14,3.692)","g.cyl(0,0,39.171,41.737,4.261,EARLY,14,3.692)\n    g.cyl(0,0,41.324,42.741,3.966,CUT,14,3.648)"),
("a=blend(.433,1.947,k)","a=blend(.285,1.776,k)"),
("r=blend(46.31,104.74,k)+6.521*sin(k*pi)","r=blend(47.38,101.835,k)+8.228*sin(k*pi)"),
("z=7.115+11.21*k","z=6.815+8.761*k"),
("h=4.91+19.241*k+3.317*sin(k*pi)","h=5.495+19.154*k+2.994*sin(k*pi)"),
("sunlight","sunlight") if False else ("t+27,t+53,t+57,2.684","t+26,t+50,t+56,2.572"),
("t-7,t+20,t+26,2.658","t-8,t+14,t+20,2.658"),
("t-7,t+42,t+48,2.468","t-5,t+39,t+41,2.669"),
("t-4,t+41,t+48,2.661","t-4,t+39,t+43,2.742"),
("t+26,t+50,t+56,2.572","t+26,t+50,t+55,2.572"),
("g.make('Hoisting stages',A3,221,251)","g.make('Hoisting stages',A3,221,251)"),
("if dynamic:apse_engine()","""if dynamic:
        apse_engine()
        for i in range(6):
            a=pi/7*(i+1); g=Geo(aps_xy(17.275,a,0),a+pi/2)
            for side in (-1,1):
                for off in (-1,1):
                    g.rod((side*1.801,off*1.831,23.155),(side*1.732,off*1.846,50.783),.073,'Timber',7,.059)
                for k in range(10):
                    z=24.911+.03*i+k*2.558
                    g.rod((1.81*side,-2.336,z),(1.797*side,2.411,z+.126),.067,'Timber',7)
                    y=1.874*side
                    g.rod((1.884,y,z),(-2.16,y,z+.19),.077,'Timber',6)
                    g.rod((-1.761,y,z+.221),(1.734,y,z+2.531),.054,'Timber',7)
            g.make('High staging • braces',A3,230+abs(2-i),253+(i%3)*3)
        # The two connected timber gantries match the upper-stage photograph.
        for i in range(5):
            a=pi/7*(i+1);b=pi/7*(i+2)
            g=Geo()
            for z in (32.735,38.442,43.16,47.663):
                p=aps_xy(17.48,a,z);q=aps_xy(17.48,b,z)
                for k in (-1,1):
                    g.rod((p[0]+k*.26,p[1]+.49*k,z),(q[0]+k*.26,q[1]+.49*k,z+.13),.096,'Timber',6)
                if z>45:g.rod(p,(q[0],q[1],z-3.551),.061,'Timber',6)
            g.make('Upper walkways • pinacles',A3,237+i,254+i)""")])

