import pymupdf as fitz, pathlib
views={}
def crop(key,file,page,rect,pw):
 doc=fitz.open('sources/F%02d.pdf'%file)
 p=doc[page-1]; w,h=p.rect.width,p.rect.height
 c=fitz.Rect(rect[0]*w,rect[1]*h,rect[2]*w,rect[3]*h)
 z=pw/c.width
 p.get_pixmap(matrix=fitz.Matrix(z,z),clip=c).save(f'refs/{key}.png')
 views[key]=(file,page,rect,pw)
crop("towers",10,2,(.68,.125,.99,.92),980)
crop("crypt",5,3,(.037,.49,.486,.92),1150)
crop("apse",9,3,(.53,.51,.97,.937),1060)
crop("passion",7,3,(.21,.175,.48,.696),940)
crop("nativity",6,3,(.205,.352,.475,.942),940)
crop("glory",8,4,(.03,.055,.467,.952),1210)
crop("side",2,3,(.698,.035,.991,.87),855)
crop("interior",9,5,(.027,.041,.974,.912),1550)
crop("vault",4,4,(.027,.042,.975,.917),1550)
crop("site",2,3,(.019,.05,.679,.896),1590)
crop("apse_ext",5,4,(.022,.03,.98,.93),1580)
crop("pinnacle",10,5,(.029,.05,.969,.912),1350)
crop("lanterns",10,4,(.035,.435,.498,.921),1030)
crop("temple_overview",10,2,(.028,.026,.47,.82),1050)
crop("sacristy",10,6,(.534,.33,.949,.925),905)
crop("Nativity1925",6,2,(.703,.187,.973,.718),910)
crop("nave_detail",9,7,(0,0,1,1),1650)
crop("main_choir",9,8,(0,0,1,1),1650)
crop("stages",2,6,(.228,.125,.991,.93),1870)
crop("fruit_baskets",6,3,(.713,.183,.974,.908),680)
crop("apse_finials",5,5,(.53,.524,.971,.946),940)
crop("passion_1917",7,2,(.529,.527,.879,.919),890)
# Extract the complete embedded drawing separately from the surrounding page text.
with fitz.open('sources/F08.pdf') as d:
 r=next(i for i in d[3].get_images()if i[2:4]==(462,733))
 pix=fitz.Pixmap(d,r[0])
 if pix.n>4:pix=fitz.Pixmap(fitz.csRGB,pix)
 pix.save('refs/baptistery.png')
 views['baptistery']=(8,4,(.7182,.2384,.955,.7666),462)
crop("columns",9,6,(.393,.195,.972,.811),1300)
crop("glazing",9,8,(.205,.19,.795,.714),1200)
crop("apse_vault",9,3,(.029,.529,.288,.939),920)
import json
pathlib.Path('data/view_info.json').write_text(json.dumps(views,indent=2))
