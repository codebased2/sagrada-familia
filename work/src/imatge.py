"""Small static fired clay figure on the suspended wood cross at the apse.
Silhouette and placement based on the 9of9 survey, 197452340, 175879189.
The loincloth has folded edges and overlaps the carved hips.
"""
from vidre import *
from random import Random

def talla():
    g=Geo((.082,14.683,0.))
    wood=pbr('Creu • roure','885530','weathered_brown_planks',.973,.411,.0021,.422,.164,.00047)
    g.box((0.,0.,(6.053+8.721)*.5),(.146,.124,8.721-6.053),wood)
    g.box((0.,.0,8.317),(1.511,.129,.132),wood)
    for s in (-1,1):
        for v in (-1,1):
            g.box((s*.375,-.061,8.317+v*.064),(.754,.013,.009),wood)
        g.box((s*.072,-.058,7.387),(.009,.019,2.671),wood)
    g.make('Fusta • creu de l’altar',CHANCEL,bevel=.0027).location.z=-.257
    g=Geo((.082,14.683,0.))
    m=pbr('Figura de terra cuita','845841','clay_plaster',.282,.203,.00121,.712,.286,.00039)
    slip=pbr('Engalba de la figura','91624b','clay_plaster',.323,.333,.0014,.712,.276,.00064)
    cloth=pbr('Perizoni • terracota clara','8c664b','clay_plaster',.316,.281,.00081,.696,.18,.00047)
    hair=mat('Rínxols • terra cuita','76462f',.629)
    line=mat('Petites incisions','693a23',.761)
    def limb(sections,m=m,n=18):
        # The radius of each section is given in the orthogonal component plane.
        path=[V(a[:3]) for a in sections];rings=[]
        v=V((0,-1,0))
        for i,node in enumerate(path):
            p=path[max(0,i-1)];q=path[min(i+1,len(path)-1)]
            axis=(q-p).normalized();u=axis.cross(v).normalized();v=u.cross(axis).normalized()
            rings.append([tuple(node+c*sections[i][3]*u+d*sections[i][4]*v) for c,d in loop(n)])
        g.strip(rings,m,True,True,True)
    # The simplified sections preserve the pose at scale behind the screen of the lamp cords.
    limb([(-.012,-.148,7.214,.042,.043),(-.017,-.146,7.272,.12,.086),(-.019,-.172,7.394,.147,.099),
          (-.014,-.188,7.533,.115,.082),(.0,-.201,7.628,.121,.077),(.0,-.196,7.694,.147,.105),
          (.0,-.186,7.781,.168,.12),(.003,-.164,7.897,.208,.131),(.007,-.163,7.942,.177,.109),
          (.012,-.162,7.998,.074,.076),(.018,-.188,8.071,.056,.052)],m,28)
    for s in (-1,1):
        x=lambda a:a*s
        g.sphere((x(.084),-.257,7.866),(.089,.026,.047),slip,12,7,.012,s*.1)
        limb([(x(.154),-.162,7.878,.064,.071),(x(.221),-.155,7.937,.069,.067),
              (x(.293),-.151,8.017,.051,.052),(x(.343),-.137,8.067,.047,.052),
              (x(.433),-.109,8.151,.036,.037),(x(.484),-.1,8.185,.039,.041),
              (x(.552),-.086,8.263,.034,.036),(x(.636),-.075,8.343,.027,.024),
              (x(.676),-.077,8.364,.038,.017),(x(.702),-.082,8.393,.018,.017)])
        for finger in range(4):
            w=finger-1.5
            p=(x(.679+.013*w),-.086,8.367-.013*w)
            q=(x(.711+.014*w),-.107,8.418-.016*w)
            g.rod(p,q,.0091,m,7,.0064)
        g.sphere((x(.642),-.103,8.348),(.011,.009,.012),'Bronze',8,6)
        d=.043 if s>0 else -.019
        limb([(x(.077),-.165,7.316,.079,.081),(x(.083),-.233,7.211,.073,.076),
              (x(.076),-.329,7.061,.06,.065),(x(.071),-.389+d,6.948,.051,.053),
              (x(.073),-.394+d,6.91,.045,.042),(x(.059),-.29+d,6.842,.058,.057),
              (x(.047),-.202+d,6.713,.037,.046),(x(.016),-.109,6.59,.025,.029),
              (x(.005),-.135,6.545,.032,.041),(x(.014),-.171,6.47,.032,.017)])
    # A separate continuous drape and five radiating lap folds.
    levels=[]
    for j,(z,rx,ry,y) in enumerate([(7.437,.147,.121,-.179),(7.413,.161,.13,-.177),(7.366,.152,.138,-.177),(7.279,.16,.137,-.211),(7.186,.167,.128,-.257),(7.139,.161,.119,-.279)]):
        row=[]
        for a in circle(52):
            v=(1.+.025*cos(a*5+.648*j)+.041*cos(a*3-.523*j))
            row.append((rx*v*cos(a)-.009,y+ry*v*sin(a),z+.013*cos(2.*a)+.0122*sin(5.*a)))
        levels.append(row)
    g.strip(levels,cloth,True,True,True)
    for j in range(5):
        g.pipe([(-.134,-.205-j*.004,7.418),(-.071,-.295-j*.016,7.412-.028*j),
                (.036,-.313-j*.023,7.393-.044*j),(.134,-.25-j*.025,7.387-.051*j)],.0094,cloth,8)
    # Modelled hair, beard and ridges of the cast. Kept in a matte fired clay.
    g.sphere((.014,-.171,8.075),(.083,.091,.118),m,20,14,.006)
    g.sphere((.018,-.159,8.156),(.081,.083,.054),hair,15,9,.009)
    g.sphere((.013,-.253,8.102),(.018,.023,.023),m,11,7)
    g.sphere((.013,-.229,8.029),(.053,.045,.051),hair,12,9,.022)
    for s in [-1,1]:
        g.pipe([(.014+s*.011,-.247,8.13),(.014+s*.035,-.249,8.127),(.014+s*.056,-.23,8.118)],.0063,line,6)
        for k in range(4):
            g.pipe([(.014+s*(.043+.006*k),-.185+k*.016,8.183-k*.002),
                    (.014+s*.084,-.157+k*.009,8.116),(.014+s*(.088-.003*k),-.103,8.047),(.014+s*.069,-.13+.013*k,7.986)],.013,hair,7)
    # Narrow interlocking planes make the abdomen, rib cage, and beard
    # read as modelled relief from the floor under the hanging lanterns.
    cut=pbr('Terra vermella • ombra','854c30','clay_plaster',.176,.314,.0014,.811,.192,.00021)
    fine=pbr('Terra il·luminada','b37954','clay_plaster',.168,.247,.0011,.736,.177,.0005)
    for side in [-1.,1.]:
        def path(points,r=.007,material=slip):
            g.pipe([(side*x,y,z) for x,y,z in points],r,material,7)
        path([(.181,-.206,7.935),(.114,-.265,7.957),(.074,-.276,7.947),(.014,-.255,7.909)],.0108,fine)
        path([(.151,-.218,7.846),(.117,-.267,7.808),(.061,-.297,7.793),(.008,-.303,7.805)],.0071,cut)
        for j in range(5):
            x=.111-.007*j
            z=7.809-.0295*j
            y=-.266+.009*j
            path([(x+.039,y+.023,z+.037),(x,y,z+.012),(x-.029,y-.017,z-.009)],.0074 if j%2 else .0094,fine)
            path([(x+.039,y+.018,z+.027),(x,y-.003,z+.001),(x-.029,y-.018,z-.019)],.0054,cut)
        path([(.132,-.255,7.738),(.093,-.279,7.712),(.036,-.291,7.661),(.012,-.274,7.625)],.0104,cut)
        path([(.056,-.288,7.728),(.031,-.289,7.687),(.016,-.278,7.649)],.0093,fine)
        path([(.119,-.232,7.547),(.103,-.244,7.461),(.076,-.261,7.432)],.0087,cut)
        path([(.121,-.196,7.335),(.07,-.338,7.041),(.079,-.417,6.945)],.0099,fine)
        path([(.073,-.424,6.929),(.067,-.385,6.879),(.048,-.243,6.718),(.019,-.147,6.616)],.0084,cut)
        path([(.131,-.223,7.9),(.207,-.221,7.96),(.329,-.183,8.066)],.0123,fine)
        path([(.17,-.219,7.896),(.221,-.216,7.927),(.292,-.193,8.017)],.0065,cut)
        path([(.444,-.134,8.158),(.498,-.129,8.224),(.608,-.112,8.317)],.0068,fine)
        path([(.128,-.216,7.946),(.039,-.229,7.995),(.029,-.21,8.039)],.0085,cut)
        path([(.071,-.167,8.136),(.078,-.217,8.099),(.061,-.21,8.043),(.047,-.209,8.023)],.0134,hair)
        for j in range(3):
            path([(.012+.021*j,-.256+.007*j,8.061),(.017+.016*j,-.274+.008*j,8.027),(.009+.012*j,-.238+.004*j,7.976-.006*j)],.0112,line if j==2 else hair)
        for j in range(4):
            path([(.042+j*.011,-.226+j*.013,8.181),(.067+j*.008,-.202+j*.007,8.141),
                (.079+j*.005,-.164+j*.009,8.072),(.085+j*.003,-.142+j*.009,8.015),(.065+j*.008,-.149,7.974)],.0137,hair)
    g.pipe([(.0,-.251,8.151),(.0,-.269,8.109),(.005,-.277,8.089)],.0107,fine,8)
    g.sphere((-.006,-.279,7.562),(.011,.007,.012),line,7,4)
    # The photographed arms rise more steeply from the torso than in
    # the initial draught. Preserve both palm contacts at the crossbeam.
    def carved(p):
        x,y,z=p
        x-=.082
        y-=14.683
        t=ease((z-7.351)/.464)
        d=1.-ease((abs(x)-.189)/.424)
        lift=t*d
        base=ease((7.388-z)/.781)
        neck=ease((z-7.951)/.167)*d
        return (.082+x*(1.-.077*ease((abs(x)-.08)/.232))+.016*neck,
                14.683+y-.034*lift+.007*neck,z-.112*lift-.064*base+.078*neck*(-y-.142))
    g.v=[carved(p) for p in g.v]
    g.make('Terracota • figura de l’altar',CHANCEL).location.z=-.257

