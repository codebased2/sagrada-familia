from pathlib import Path
def revise(file,mods):
 p=Path('src/'+file+'.py')
 b=Path('src/'+file+'_04.bak')
 if not b.exists():b.write_text(p.read_text())
 s=b.read_text()
 for a,h in mods:
  assert a in s,a
  s=s.replace(a,h)
 p.write_text(s)
revise('handling',[
('.012*cos(x*54)+.003*sin(111*x)', '.012*cos(x*23+sin(41*x)+v*17)+.009*sin(34*x-4)+.003*cos(198*x+v*43)'),
('.115+sin(85*x-9*y)*.006','.115+sin(69*x-9*y+2*sin(22*x))*.004'),
('amount=(3-step)*rng.uniform(.0007,.0064)','amount=(3-step)*rng.uniform(.0014,.0041)+(.00398*cos(48*x+cos(x*14)+3*step)+.0034*sin(359*x+step*1.6))*(step!=3)'),
('for i in range(1900)','for i in range(3605)'),
('z=rng.uniform(.024,.077);y=-.381-rng.uniform(-.012,.019)-.0087*sin(x*48)','z=rng.uniform(.013,.093);y=-.392-rng.uniform(-.01,.009)-.0114*sin(x*35)-.014*cos(x*22+cos(x*48))-min(.017,(.11-z)*.28)'),
('r=rng.uniform(.001,.011)','r=rng.uniform(.002,.019)*(.52+.51*min(1,(.136-z)*13))'),
('r*.76,r*.67','r*.89,r*.65'),
('x,y,z),(r,r*.89','x,y,z),(r,r*.89'),
("hs.inputs['Saturation'].default_value=.09;hs.inputs['Value'].default_value=.71", """hs.inputs['Saturation'].default_value=.88;hs.inputs['Value'].default_value=.72
    tex=hs.outputs[0]
    sep=nd(nt,'ShaderNodeSeparateColor',-155,-80);edge(nt,tex,sep.inputs[0])
    ratio=nd(nt,'ShaderNodeMath',105,-139);ratio.operation='DIVIDE'
    edge(nt,sep.outputs[1],ratio.inputs[0]);edge(nt,sep.outputs[0],ratio.inputs[1])
    frac=ramp(nt,ratio.outputs[0],[(.08,(1.,1.,1.)),(.32,(.00,.00,.00))],304,-247)
    tone=nd(nt,'ShaderNodeRGBToBW',-233,408);edge(nt,tex,tone.inputs[0])
    plain=mix(nt,scale_vector(nt,tone.outputs[0],1.32,49,390),srgb('423b31'),'MIX',.76,341,412)
    edge(nt,mix(nt,tex,plain,'MIX',frac,660,229),bs.inputs['Base Color'])
    bs.location=(912,183);nt.nodes.get('Material Output').location=(1273,168)"""),
('def sidecrew(cat,root):','scale_vector=scale\ndef sidecrew(cat,root):'),
("for index,(f,theta) in enumerate(strain):","""h=Geo()
    h.sphere((0,0,.008),(.139,.164,.078),'473832',24,10,.025)
    h.sphere((0,-.104,-.039),(.122,.114,.016),'51473b',22,8,.03)
    h.sphere((-.001,-.005,.086),(.011,.014,.007),'342b24',9,5)
    cap=h.make('Cloth • peak',cat,parent=o)
    pts=[];angles=[]
    for index,(f,theta) in enumerate(strain):"""),
('p[:,0]+=.041*upper*sin(f*.064)','''p[:,0]+=.041*upper*sin(f*.064)
        crown=V((0,.63,1.86))
        new=V((0,.292,.871))+Matrix.Rotation(theta,3,'X')@(crown-V((0,.292,.871)))
        pts.append((f,new+V((.041*sin(f*.064),-theta*.465,-(theta+.09)*.25))))
        angles.append((f,theta-.031))'''),
('    return o\ndef grit','    anim(cap,"location",pts);anim(cap,"rotation_euler",angles,index=0)\n    return o\ndef grit')])
revise('stone',[
('.0029*(abs(sin(134*pp[0]+69*pp[2]+.44*broad))**7)*(.54+.46*sin(21*pp[0]+5*pp[2]))','.00176*(abs(sin(134*pp[0]+94*pp[2]+1.3*broad))**8)*(.68+.32*sin(21*pp[0]+5*pp[2]))'),
('strength=.0063*broad+.0068*fine+tool-.61*nicks','''chisel=bnoise.noise(V((q[0]*22+q[2]*21,q[1]*31,q[2]*8.3)),noise_basis='PERLIN_ORIGINAL')
        strength=.0042*broad+.00135*fine+.0024*chisel+tool-.94*nicks'''),
("'c3b394','sandstone_cracks',.81,.144,.012,.816,.84,.0025","'ab9b82','sandstone_cracks',.65,.419,.0055,.913,.921,.0036"),
('1.58,1.32,3.31','1.12,1.72,5.21'),
('(.21,(.32,.26,.191)),(.39,(.79,.738,.675))','(.21,(.24,.20,.14)),(.39,(.66,.584,.46))'),
('shade=mix(tree,prev,col,\'MULTIPLY\',.65','shade=mix(tree,prev,col,\'MULTIPLY\',.81'),
('g.rod((1.07,-1.337,.083),(1.439,-1.066,.076),.033','g.rod((1.22,-1.127,.042),(1.606,-.965,.062),.025'),
('g.roughblock(.921,-.659,.085,.099,.221,.102,.014,\'Wrought\',.002,.37)','g.roughblock(1.606,-.965,.062,.095,.204,.09,.008,\'Wrought\',.006,.37)'),
("g.make('Timber shear legs and bench',form)","""g.make('Timber shear legs and bench',form)
    g=Geo()
    for k,x in enumerate([-.6,.089,1.054,1.312,2.029,3.227,3.549,4.82,5.334,6.365]):
        g.box((x,2.1,4.88),(.22 if k%2 else .36,10.89,.086),'Formwork',.24)
    g.box((3.456,.842,4.55),(10,.249,.123),'Timber',-.30)
    g.box((4.056,-1.794,4.52),(10,.198,.138),'Timber',-.19)
    g.make('Skips and intermittent shade from the platform',form)"""),
('stop=1.91,focus=lambda t:3.149-.562*ease(t*.92+.026)-.016*t','stop=2.36,focus=lambda t:((V(view(t)[0])-V((.095,-.405,view(t)[1][2]))).length+.018)'),
("1,-19,43,5.65,'fff0d3',.89,.42","1,-22,43,6.82,'ffefd5',1.321,.344"),
("106,'b7d5ff'","77,'afd3ff'")])
