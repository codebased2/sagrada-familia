from pathlib import Path
def rev(name,mods):
 q=Path('src/'+name+'.py');b=Path('src/'+name+'_07.bak')
 if not b.exists():b.write_text(q.read_text())
 s=b.read_text()
 for a,h in mods:
  assert a in s,a
  s=s.replace(a,h)
 q.write_text(s)
rev('handling',[
('=.88;hs.inputs', '=.75;hs.inputs'),
("(.08,(1.,1.,1.)),(.32,(.00,.00,.00))","(.117,(1.,1.,1.)),(.32,(.00,.00,.00)),(.88,(.01,.01,.01)),(1.,(.69,.69,.69))"),
('-.11),(14,-.035)','-.065),(14,.006)'),
('(54,.076),(63,-.045),(70,-.132)','(54,.068),(63,.126),(70,.22)'),
('p[:,0]+=.041*upper*sin(f*.064)','''p[:,0]+=.041*upper*sin(f*.064)
        hand_zone=soft(y,.259,-.11)*soft(z,.914,1.013)*soft(z,1.43,1.26)
        elbow=soft(abs(x),.104,.21)*soft(z,1.018,1.194)*soft(z,1.608,1.31)
        skew=np.tanh(x*26)*hand_zone
        p[:,1]+=skew*(.111+.046*sin(.094*f+.41))
        p[:,2]+=skew*(.084+.038*sin(.094*f+.41))+.043*elbow*cos(.129*f)
        p[:,0]+=np.sign(x)*elbow*(.033+.043*sin(.12*f))
        p[:,1]-=.078*elbow*ease((f-52)/18)'''),
('x,y,z=v.copy().T\n    near','x,y,z=v.copy().T\n    near'),
('(.025+.014*np.sin','(.033+.015*np.sin')])
rev('stone',[
("g.roughblock(.567*j,-.01,.054,.147,.835,.082,.004,'Formwork',.003)","g.roughblock(.567*j,-.01,.06,.147,.835,.095,.004,'Formwork',.002)"),
('x=i*1.384','x=i*1.386'),
("limestone(g,(x,.10,.29),(1.293,.841,.561),'Rough • 2' if i>0 else 'Rough • 3',.013,20+i)","limestone(g,(x,.10,.29),(1.293,.841,.561),m if i>0 else 'Rough • 3',.0093,20+i)"),
("return ((1.015+.68*k,-3.42+.835*t,1.29-.626*k),(-.229+.27*t,-.134,.967-.617*ease(t*1.11+.034)),42.5+5.75*t)","return ((.633+1.047*k,-3.466+.752*t,1.679-.843*k),(-.056+.116*t,-.203,.729-.352*ease(t*1.05+.045)),54.9-1.93*t)"),
("(.511","(.511") if False else ("R.uniform(.001,.006)*cos(a)","R.uniform(.001,.007)*cos(a)"),
("R.uniform(-.027,.027)),.00031","R.uniform(-.026,.028)),.00025"),
("d/(radius*5.25)*T+k*T/3","d/(radius*5.05)*T+k*T/3+.16*sin(d*18.4+1.21*k)+.142*cos(d*9.6+k)"),
("t*(radius*.511)","t*(radius*(.519+.026*sin(43*d+k)))"),
("radius*.08,'b69c77'","radius*.073,'907c5d'")])

