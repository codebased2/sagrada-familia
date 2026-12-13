from pathlib import Path
def fix(f,changes):
 n=Path('src')/(f+'.py');o=n.with_suffix('.py.preM')
 if not o.exists():o.write_bytes(n.read_bytes())
 s=o.read_text()
 for a,b in changes:
    if a not in s:raise ValueError(f+' '+a)
    s=s.replace(a,b)
 n.write_text(s)
fix('performance',[
 ("from company import *","from company import *\nimport rostres"),
 ("    me.name='Coreografia", """    if rostres.use(label) and who=='mestre':
        xyz=rostres.base_garment(me,who,xyz)
    me.name='Coreografia"""),
 ("    g=Geo()\n    if cap:", """    g=Geo()
    if rostres.use(label):
        rostres.boina(g,cap,scarf)
        return g
    if cap:"""),
 ("    if cap or scarf or beard:", """    real=rostres.use(label) and str(a['actor'])=='mestre'
    if real or cap or scarf or beard:"""),
 ("        hat=g.make('Roba • '+label,cat,start,end,parent=o)", """        if not(cap or scarf) and real:
            hat=empty('Roba • '+label,cat);hat.parent=o
        else:
            hat=g.make('Roba • '+label,cat,start,end,parent=o)
        if real:
            head=obj('Seguidor • '+label,rostres.visage(rostres.number(label,costume)),cat)
            head.parent=hat;show(head,start,end)"""),
 ("            if q0 and q.dot", """            if real:q=rostres.aim(label,j,len(a['head']),q)
            if q0 and q.dot""")])
fix('linen',[
 ("('614832','788690','50443a','735032')","('53463d','97a2a6','524036','735032')"),
 ("    add((z>.55)&(z<.846),shirt,.911)", """    add((z>.53)&(z<.867),shirt,.938)
    add((w<.055)&(z>.846)&(y<-.021),'b37c61',.803)"""),
 ("    add(body&(z<.824)&((y>.002)|(z<.669+1.913*w)),jacket,.914)", """    # Neck has a V opening narrowing symmetrically. Keep bare arms clear of the edge.
    torso=(w<.100+.002*soft(z,.81,.73)-.012*soft(z,.64,.551))
    tab=torso&(z>.54)&(z<.837)&((y>.015)|(z<.724+w*1.803))
    add(tab,jacket,.967)
    add(tab&(z<.573),'3c2e27',.836)
    add((z>.857)&(w<.067)&(y>-.023),'735341',.438)"""),
 ("    add((z>=.829)&(w<.047)&(y<0),'966743',.118)", "    add((z>=.849)&(w<.046)&(y<-.012),'966743',.376)")])
fix('pedrera',[
 ("x+.975 if hero else x,y+.794 if hero","x+1.278 if hero else x,y+.11 if hero"),
 ("-.878 if hero else .0,'cguide'","-1.46 if hero else .0,'cguide'")])
fix('envellit',[
 (" col=mix(nt,hue,s,'MULTIPLY',.71,146,531)", """ mid=srgb('644931' if pale<0 else ('95724e' if pale>0 else '7d5d41'))
 wood=mix(nt,hue,mid,'MIX',.32,60,742)
 col=mix(nt,wood,s,'MULTIPLY',.614,287,543)"""),
 ("[(71,.00676),(84,.00826),(90,.0072),(102,.002),(111,0.)]","[(71,.00414),(85,.0041),(89,.0053),(106,.00059),(109,0.)]"),
 ("show(cloud,67,113)","show(cloud,67,109)")])
fix('early',[
 ('-7.783,18.368','-6.94,18.368'),('-8.348,44.563','-8.574,43.526'),('-8.237,17.032','-6.667,17.032'),
 ('-9.113,15.539','-6.936,15.539'),('-10.707,13.468','-7.923,13.468'),('-13.365,8.761','-10.339,8.761'),('-14.57,3.083','-12.28,3.083'),
 ("(71,1,-143.4,32.471,6.419,'ffe4c1',.739,.309),\n(87,1,-131.4,36.775,5.926,'ffe9cd',.882,.381),", """(71,1,-184.,30.317,6.775,'ffe3b7',.684,.343),
(83,1,-174.,33.46,6.243,'ffe2bf',.717,.377),
(90,1,-156.,36.775,6.202,'ffe9cd',.88,.395),"""),
 ("horizon(sc,(.533,.595,.676,1),.111)","horizon(sc,(.533,.595,.676,1),.111)\nfrom raw_air import clear_air\nclear_air(sc)"),
 ("sc.view_settings.exposure=-.168","sc.view_settings.exposure=-.216"),
 ("sc.cycles.filter_width=1.12","sc.cycles.filter_width=1.071"),
 ("finish('CriptaL'","finish('CriptaM'")])

