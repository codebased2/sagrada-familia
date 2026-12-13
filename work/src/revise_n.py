from pathlib import Path
for name in ['nadal','bell','parvis','machina','portal']:
    f=Path('src',name+'.py');bk=f.with_suffix('.fromNadalA')
    if not bk.exists():bk.write_bytes(f.read_bytes())
    s=bk.read_text()
    if name=='nadal':
        s=s[:s.index('def corso(')]+'''from machina import passing,corso,torre
passing(COURT)
dolly=camera('04   El Naixement   •   1893 — 1915',270,396,corso,stop=3.88)
anim(dolly.data.dof,'aperture_fstop',[(270,3.412),(279,4.157),(299,5.581),(325,6.174),(396,7.188)])
camera('05   Bernabé i els tres campanars   •   1915 — 1930',397,526,torre,stop=6.62)
'''+s[s.index('sunlight(['):]
        s=s.replace('270,0,-12,19,5.131','270,0,43.3,10.4,6.091').replace('291,1,-28,36,7.215','291,1,-16,30,6.926')
        s=s.replace('511,2,-68,32,6.651','511,2,-56,24,6.651').replace('526,2,-96,16,5.717','526,0,-9.86,12.63,6.394')
        s=s.replace('sc.frame_start=270','''from air import veil,horizon
sc.cycles.diffuse_bounces=2
veil(sc,1.271,(.536,.609,.702,1));horizon(sc,(.536,.609,.702,1),.116)
sc.view_settings.exposure=-.193
sc.render.motion_blur_shutter=.239
sc.frame_start=270''')
    if name=='bell':
        s=s.replace('(-2,270),(0,274),(5,284),(12,300),(20,316),(27,343),(35,366),(46,388),(60,415),(72,446)','(-2,223),(0,266),(5,275),(12,286),(20,294),(27,304),(35,342),(41,369),(46,393),(60,417),(72,445)')
        s=s.replace('(78,466),(83,487),(88,504),(96,514),(h,525)','(78,466),(83,484),(88,500),(96,508),(h,517)').replace('(78,468),(82,483),(87,502),(99,516),(h,524)','(78,468),(82,483),(87,501),(99,510),(h,518)').replace('(77,465),(81,481),(92,497),(h,508)','(77,465),(81,481),(92,497),(h,505)')
        s=s.replace('count=round((top-start)/1.47)','count=round((top-start)/(1.466 if code=="N" else 1.417))')
        s=s.replace("width=.257 if code=='N' else .218","width=.226 if code=='N' else .232")
        s=s.replace('w=-.103;off','w=-.194;off').replace('[(w+.052,0),(w+.06,.202),(-.843,.678),(-.887,.359)]','[(w-.035,0),(w+.038,.144),(-.847,.592),(-.896,.358)]')
        s=s.replace('g.strip(sections,t.choice(alternate))','g.strip(sections,t.choice([REL,NAT,DARK,NAT] if code=="N" else alternate))')
        s=s.replace("g.rod(beamset(a,.201,b0+.19,w+.035),beamset(a,.8,b0+.19,w+.035),.067,body,5)","""g.rod(beamset(a,.211,b0+.145,w+.058),beamset(a,.793,b0+.145,w+.058),.041,body,6)
            if code=='N':
                for k1 in range(4):
                    d0=z+(k1+.023)*pitch*.25
                    d1=z+(k1+.991)*pitch*.25
                    d2=t.uniform(.016,.068)
                    g.strip([[beamset(a,offp,t1,dv) for offp,dv in [(-.162,-.063),(.164,-.063),(.159,d2),(-.163,d2)]] for t1 in (d0,d1)],t.choice([NAT,REL,EARLY,NAT,DARK]))
                if i>0 and i%3==0:
                    for s in [-1,1]:
                        g.rod(beamset(a,.172*s,z-.433,-.041),beamset(a,.175*s,z+.114,.079),.045,REL,6,.092)""")
    if name=='machina':
        s=s.replace('rusty_metal_03','rusty_metal').replace('wood_table_001','medieval_wood')
        s=s.replace('return -24.814+.079*(f-268)+.00625*(f-268)**2 if f<302 else -14.903+.5886*(f-302)','return -24.814+.079*(f-268)+.00625*(f-268)**2 if f<302 else -14.903+.5528*(f-302)')
    if name=='parvis':
        s=s.replace("if not modern:\n        g=Geo()\n        g.cyl(0,23.5", "if not modern:\n        g=Geo()\n        g.cyl(0,23.5")
        s=s.replace("    rng=Random(8125);g=Geo();n=111", "    from milieu import dusty\n    rng=Random(8125);g=Geo();n=188")
        s=s.replace("m='Site soil' if n1>.18 else 'Loam' if n1<-.552 else 'Quarry floor'","m=dusty('Site soil') if not modern else 'Paving'")
        s=s.replace('    cart(COURT,268,356,(46.576,-24.778,.066),(46.576,16.163,.066),1893)','')
        s=s.replace('for a,b in [(268,356),(359,437),(440,517)]:','for a,b in [(359,437),(440,517)]:')
        s=s.replace("if i%2==1:x=43.088+rng.uniform(0,2.261)","if i%2==1:x=43.171+rng.uniform(0,1.672)")
        s=s.replace("[SAPPER,GREEN,VEST,'farmer-in-overalls']","[SAPPER,'lumberjack',VEST,'factory-worker-character']")
        s=s.replace('a=rng.randint(252,471)','a=rng.randint(291,471)')
        s=s.replace('26.84,271,342,381','26.84,263,297,340').replace('35.96,284,359,386','35.96,272,322,350').replace('32.15,274,354,375','32.15,263,316,352').replace('36.74,297,367,417','36.74,276,341,362')
        s=s.replace('b=526-(i//5)','b=523-(i//4)')
    if name=='portal':
        s=s.replace('    # Footings, steps',"""    from rosari import portals,work_access,entrance
    portals(c,base,ang)
    if frame<571:work_access(c,base,ang)
    entrance(c,base,ang)
    c.build()
    # Footings, steps""")
        s=s.replace('        g=lay(j*.175)','        g=c(569+j*.25,base,ang)')
        s=s.replace("m=image_mat('Gres • '+key,BASE/'relief'/(key+'.jpg'),.815,sat=.87,value=.81)","""portico=key in ('hope','hope1','faith','faith1','lower','cor','central','mon','holy','magi','overdoor')
    m=image_mat('Gres • '+key,BASE/'relief'/(key+'.jpg'),.829,sat=.713,value=.463 if portico else .719)""")
        s=s.replace("        b=nd(nt,'ShaderNodeBump',-195,-383)","""        if portico:
            orig=bs.inputs['Base Color'].links[0].from_socket
            bs.location=(681,327)
            warm=mix(nt,orig,(.752,.545,.358,1.),'MULTIPLY',.872,-143,174)
            aged=mix(nt,warm,(.123,.085,.054,1.),'MIX',.129,98,363)
            edge(nt,aged,bs.inputs['Base Color'])
        b=nd(nt,'ShaderNodeBump',-195,-383)""")
        s=s.replace("dd=y-depth*(.203+.764*float(d))*weight-bow*(1.-a*a)+.17*depth*(1-weight)","""dd=y-depth*(.149+.943*float(d))*weight-bow*(1.-a*a)+.17*depth*(1-weight)
        if portico:
            dd+=.075+.0561*h*v+.137*(1.-mask)
            dd+=.036*sin(a*18+v*15)*sin(v*26+.513*a)""")
        s=s.replace('round(w*(6 if simple else 14)),tap,.171','round(w*(9 if simple else 21)),tap,.296')
        s=s.replace('g=lay(h+.995,j)','g=lay(h+.995,j,2.7)')
    f.write_text(s)

