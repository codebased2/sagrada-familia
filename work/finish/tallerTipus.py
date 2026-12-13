"""Alternate motion titles, each with a matching set of tabular years."""
from pathlib import Path
def register(t,options):
    home=Path.home()/'Library/Fonts'
    t.stock.update({k:(str(home/f),0) for k,f in [
     ('Neue Montreal','NeueMontreal-Medium.otf'),('Montreal Book','NeueMontreal-Regular.otf'),
     ('Suisse Intl','SuisseIntl-Medium.otf'),('Suisse Book','SuisseIntl-Book.otf'),
     ('Suisse Black','SuisseIntl-Bold.otf'),('Suisse Light','SuisseIntl-Light.otf'),
     ('PP Mori','PPMori-Regular.otf'),('Mori Semibold','PPMori-SemiBold.otf'),
     ('Berkeley Mono','BerkeleyMono-Medium.otf'),('Mabry','MabryPro-Medium.ttf')]})
    t.stock.update({
     'Iowan':('Supplemental/Iowan Old Style.ttc',0),'Iowan italic':('Supplemental/Iowan Old Style.ttc',2),
     'Cochin':('Supplemental/Cochin.ttc',0),'Cochin italic':('Supplemental/Cochin.ttc',2),
     'Snell Roundhand':('Supplemental/SnellRoundhand.ttc',1),
     'DIN Condensed':('Supplemental/DIN Condensed Bold.ttf',0),
     'Athelas':('Supplemental/Athelas.ttc',0),
     'Athelas italic':('Supplemental/Athelas.ttc',1),
     'Typewriter':('Supplemental/AmericanTypewriter.ttc',0)})
    options.update({
      'E':('Iowan roman + italic','Suisse Intl',('Iowan',142,0,78,1),('Suisse Intl',53,5,0),('Iowan',226,0,1),('Suisse Intl',46,12)),
      'F':('DIN Condensed','Berkeley Mono',('DIN Condensed',168,3,68,0),('Berkeley Mono',77,2,1),('DIN Condensed',258,7,0),('Berkeley Mono',71,5)),
      'G':('Snell Roundhand','Cochin',('Cochin',156,1,77,2),('Cochin italic',78,1,1),('Snell Roundhand',241,0,0),('Cochin',55,12)),
      'H':('Neue Montreal','Berkeley Mono',('Neue Montreal',127,-2,73,0),('Berkeley Mono',49,2,0),('Neue Montreal',231,0,0),('Berkeley Mono',47,4)),
      'I':('Athelas','PP Mori',('Athelas',156,2,78,0),('PP Mori',59,2,1),('Athelas',198,14,0),('Athelas italic',73,2)),
      'J':('Suisse Intl','Suisse Intl',('Suisse Black',136,-2,79,0),('Suisse Book',61,0,1),('Suisse Black',181,0,0),('Suisse Book',43,9))})
def drawtitle(k,a,d,t):
    W=1920;ink=t.paper;honey=(246,210,154)
    if k=='E':
        f=t.glyphs('Iowan',223);g=t.glyphs('Iowan italic',235)
        x=round(W-(f.getlength('Sagrada')+63+g.getlength('Família'))/2)
        d.text((x,391),'Sagrada',font=f,anchor='ls',fill=ink,stroke_width=1)
        d.text((x+f.getlength('Sagrada')+63,391),'Família',font=g,anchor='ls',fill=ink,stroke_width=1)
        t.spacing(d,'BARCELONA',W,147,'Suisse Intl',45,15,honey,'centre')
    if k=='F':
        t.spacing(d,'SAGRADA FAMÍLIA',W,391,'DIN Condensed',271,7,ink,'centre')
        t.spacing(d,'BARCELONA   /   1882 — 2026',W,510,'Berkeley Mono',71,5,honey,'centre')
    if k=='G':
        d.text((1882,385),'Sagrada Família',font=t.glyphs('Snell Roundhand',256),anchor='ms',fill=ink)
        t.spacing(d,'BARCELONA',W,531,'Cochin',58,12,honey,'centre',stroke=1)
    if k=='H':
        d.text((W,399),'Sagrada Família',font=t.glyphs('Neue Montreal',258),anchor='ms',fill=ink)
        t.spacing(d,'BARCELONA',W,130,'Berkeley Mono',51,5,honey,'centre')
    if k=='I':
        t.spacing(d,'SAGRADA  FAMÍLIA',W,362,'Athelas',192,15,ink,'centre')
        d.text((W,521),'Barcelona',font=t.glyphs('Athelas italic',103),anchor='ms',fill=honey)
        d.line((1522,497,1661,497),fill=honey,width=3);d.line((2179,497,2318,497),fill=honey,width=3)
    if k=='J':
        font=t.glyphs('Suisse Black',221)
        d.text((W,272),'SAGRADA',font=font,anchor='ms',fill=ink)
        d.text((W,475),'FAMÍLIA',font=font,anchor='ms',fill=ink)
        t.spacing(d,'BARCELONA',W,608,'Suisse Intl',46,14,honey,'centre')
