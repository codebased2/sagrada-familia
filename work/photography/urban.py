from pediment import *
# Relative frontage observations from street-facing roofline, left to right, in January 2025.
bound=[221,317,424,547,670,806,940,1081]
modules=[
 ('cream, green shutters',[254,291],6,'Two upper arched openings, short balconies paired every other floor, returning around the chamfer.'),
 ('smoky gray',[336,359,383,406],6,'Four narrow lights. Top story paired arches, lower center bays have continuous iron balcony.'),
 ('coral and pale ochre',[444,467,503,526],6,'Paired blue shutters, twin arch pediments, cream ornamental medallion and white roofline.'),
 ('pale sand',[568,593,623,650],5,'Rounded upper windows, narrow radiused balconies at ends and a set-back attic behind a stone parapet.'),
 ('buff, dark iron',[692,716,762,785],5,'Two widely spaced pairs of openings above narrow balcony slabs and a pale shop level.'),
 ('pale yellow and cream',[824,849,902,922],5,'White central strip between pairs of turquoise shutters. Roof access volume stepped back.'),
 ('weathered umber',[968,993,1035,1062],5,'Dark balcony pairs and mixed glazing. The lower right is hidden behind tree crowns.')]
def elevations():
    data=[]
    for i,((description,windows,levels,note),a,b) in enumerate(zip(modules,bound,bound[1:])):
        data.append(dict(source=158276432,related_CC0=61900330,frontage=chr(65+i),
                         x0=round((a-bound[0])/(bound[-1]-bound[0]),5),x1=round((b-bound[0])/(bound[-1]-bound[0]),5),
                         main_upper_levels=levels,bay_count=len(windows),
                         bay_center_fractions=' '.join(str(round((x-a)/(b-a),3)) for x in windows),
                         appearance=description,note=note))
    tabulate(data,'eixample_frontages.csv')
def sea(name,box,note):patch(59424164,name,box,note,1280,1055)
sea('Barcelona / sea horizon',[(1,340),(1278,340),(1278,28),(1,28)],'Hazy maritime horizon with port towers in July 2013. CC BY 3.0, rheins. Keep out of historical views before the modern seafront.')
sea('Barcelona / rooftop strip',[(3,479),(436,479),(434,343),(3,343)],'Sunlit tile and masonry above an avenue, toward the Mediterranean. Contemporary rooftop services visible.')
sea('Barcelona / distant terrace roofs',[(751,442),(1240,440),(1242,340),(742,339)],'Mixed ochre, terracotta and white residential roofs below the seafront horizon.')
sea('Barcelona / red party wall',[(688,851),(880,832),(875,792),(686,795)],'Unpainted upper party wall of a block facing the courtyard. Strong sunlight.')
sea('Barcelona / peach balconies',[(98,905),(160,912),(162,781),(98,776)],'Modern upper window bays, right edge of a low apartment block.')
patch(72748304,'Faith / 2014 entry head',[(562,1100),(746,1086),(681,852),(581,853)],'2014 before the current doors. Use only the stone above the white pole and exclude the bright flare.',779,1170)
patch(72748304,'Charity / 2014 relief',[(146,1048),(482,1050),(412,714),(212,715)],'Tracery, players and lower angels before the green bronze entrance leaves. Mask the foreground metal gate.',779,1170)
patch(72748304,'Faith / Presentation 2014',[(562,810),(681,803),(629,675),(575,678)],'Carved Presentation scene and arches, photographed toward the sun.',779,1170)
if __name__=='__main__':export();elevations()
