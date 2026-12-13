from pathlib import Path
from PIL import Image,ImageOps,ImageDraw,ImageFont
def font(size,bold=False):
 return ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial'+(' Bold' if bold else '')+'.ttf',size)
def board(key,title,items,w=500,h=330,ncols=3):
 canvas=Image.new('RGB',(w*ncols,70+((len(items)+ncols-1)//ncols)*(h+58)+25),'#131820');d=ImageDraw.Draw(canvas)
 d.text((14,12),title,font=font(29,True),fill='#FDF9EE')
 d.text((15,46),'Architectural study only   /   Fundació Junta Constructora del Temple Expiatori de la Sagrada Família and credited photographers',font=font(15),fill='#BDCBDA')
 for i,(src,cap,sub) in enumerate(items):
  p=Path('refs')/('reports' if src.startswith('R20') else 'engineering' if src.startswith(('Jordi','Ingenia')) else 'details')/(src+'.jpg')
  im=ImageOps.exif_transpose(Image.open(p).convert('RGB'))
  im.thumbnail((w-14,h),Image.Resampling.LANCZOS)
  x=i%ncols*w;y=70+i//ncols*(h+58)
  canvas.paste(im,(x+(w-im.width)//2,y+(h-im.height)//2))
  d.text((x+10,y+h+5),cap,font=font(19,True),fill='#FFF4DA')
  d.text((x+10,y+h+29),sub+' / '+src,font=font(15),fill='#BFCDD5')
 canvas.save('refs/'+key+'.jpg',quality=94,subsampling=0)
board('evangelists','The four Evangelists   /   marble books and sculpted heads',[
('R2022-1-0','Mark · lion · Mc','Passion side toward the apse, 2022'),
('R2022-10-0','Luke · ox · Lc','Nativity side toward the apse, 2022'),
('R2023-2-0','Matthew and John · Mt / Jn','Both toward the Glory façade, 2023'),
('evDisplay','Matthew · man / John · eagle','Ground display before lifting'),
('ev0','Raised wing section','9 m high, stepped concrete feathers'),
('ev3','Sculpture lowered between the wings','September 2023'),
('ev7','A wing next to the star','Two work slings on the panel'),
('ev9','Luke · ox head','November 2022'),
('mary2_16','Gold icosahedra at night','Black oculi set into the gilded faces')],450,355)
board('cross_assembly','Jesus Christ tower   /   seven lifts for a cross',[
('cross0','Overall silhouette','17 m high, four horizontal arms at 13.5 m span'),
('R2024-10-0','Section mockup','White enamel tile, steel ribs and glazing'),
('cross10','Lower arm · hoist 1','7.25 m high, four preassembled panels'),
('R2025-1-0','Crane rig and steel frame','Octagonal central connection'),
('R2025-3-2','Finishing above the Eixample','Workers check the lifting rig'),
('cross2','Prefabricated component','Temporary cover during the lift'),
('cross11','Horizontal arms · hoists 3–6','Temporary work decks climb the crown'),
('cross8','Upper arm · hoist 7','20 February 2026, final cap'),
('mary2_17','Tower with scaffolding','Cross reaches 172.50 m')],465,350)
board('mary_star','Tower of the Virgin Mary   /   from six legs to a twelve-pointed star',[
('mary4','Lower formwork','10.8 m lift in April 2021'),
('mary2_10','Blue-to-white trencadís','Scattered gold pieces and dark joints'),
('mary7','Upper section','Three arms rise to 134 m'),
('mary2_11','Crown','Twelve small wrought-iron stars'),
('mary1','Secondary star and mosaic','Dark frame against blue ceramic'),
('evMark','Glass and stainless-steel seams','Above the apse'),
('mary0','Star in daylight','7.5 m span, 5.5 tonnes'),
('mary2_14','First illumination','8 December 2021'),
('R2022-3-0','Nighttime silhouette','Mary higher than Mark and Luke')],465,345)
board('panel_lifts','Prefabrication   /   tensioned stone and formwork',[
('Ingenia81-10-2','Prototype tensioned panel','Stainless-steel bars · Arup / Ingenia 81'),
('Ingenia81-11-0','Mary · 14 units per ring','Construction rig · Ingenia 81'),
('panel0','Jesus · final panel course at 142.5 m','4 December 2024'),
('R2024-1-0','Crane and working decks','Standing above five completed central towers'),
('panel9','Jesus · base of the pinnacle','White lettering and ceramic palms, May 2025'),
('R2025-3-0','Construction of the Glory façade','Rebar cages, wet casting and timber shutters')],480,365)
board('crane','The roof crane   /   main mast and horizontal steel brace',[
('crane24','Installation on the nave roof · May 2024','Base at 54 m, jib tip up to 203 m'),
('panel11','Jesus · 11th ring at 139.5 m','Workers and lifting hardware · May 2024'),
('crane26_1','Line of the mast from street level','Height reduced to 174 m · July 2026'),
('crane26_3','Roof deck seen from above','Mast over the nave, looking toward Glory'),
('crane26','Temporary brace to the Jesus tower','Workers loosen the steelwork'),
('crane26_4','Straps supporting the brace','Body harnesses and temporary railings'),
('crane26_5','The mast stands opposite the cross','Relative scale of crew and steel sections'),
('crane26_2','Brace clear of the tower','Slings at four separated pick points'),
('finalPhase_1','Work moves to Glory and the cloister','Ground display of stone figures · Sept 2026')],465,355)
