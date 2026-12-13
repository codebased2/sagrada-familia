"""Manual projected UV anchors for sculptural relief, with labels and descriptors."""
from registration import *
from assets import info
from PIL import Image
marks=[];notes=[]
def patch(k,face,box,description,w,h):
    assert len(box)==4
    hits=dict(id=k,face=face)
    for (x,y),corner in zip(box,['BL','BR','TR','TL']):
        assert 0<=x<=w and 0<=y<=h
        marks.append(dict(**hits,corner=corner,u=round(x/w,7),v=round(1-y/h,7)))
    notes.append(dict(**hits,license=info(k)['license'],note=description))
def lupyan(name,box,description):patch(175879185,name,box,description,1062,1650)
def direct(name,box,description):patch(141874321,name,box,description,1450,1024)
direct('Charity / lower relief',[(24,750),(782,743),(760,8),(78,12)],'Musicians, Annunciation and star. Stop above the modern door opening and the right-hand metalwork.')
direct('Charity / left Magi',[(38,841),(354,873),(354,740),(44,741)],'Left sculptural group. Avoid using the lower fence and visitors.')
direct('Charity / genealogy',[(354,875),(644,870),(638,725),(360,724)],'Double arch and central genealogy. Mask the dark intrados and modern green foliage transoms.')
direct('Faith / upper relief',[(909,555),(1307,534),(1169,49),(935,51)],'Upper chapel and Mary at the temple. Excludes the white pole at lower right.')
direct('Faith / teaching group',[(915,664),(1203,625),(1196,476),(938,490)],'Central Faith carving, above the modern white mast.')
direct('Palm / capital',[(779,570),(899,559),(933,283),(740,285)],'Right-hand finial of the palm between Charity and Faith.')
lupyan('Charity / Annunciation',[(96,1639),(989,1639),(778,883),(295,883)],'Musicians through the upper wrought canopy. Recess the central paired lancets.')
lupyan('Charity / Coronation',[(302,908),(747,908),(621,571),(428,571)],'Upper triangular Coronation niche. Edge follows the carved arch.')
lupyan('Charity / monogram',[(427,587),(618,587),(584,437),(474,437)],'Monogram and pelican. The right margin approaches a temporary bracket.')
lupyan('Charity / cypress',[(478,448),(581,448),(557,302),(501,302)],'Cypress. Use a silhouette mask and exclude the distant crane and sky.')
lupyan('Stone / louvres',[(313,399),(431,407),(430,238),(383,233)],'Left inner belfry portion below the scaffold. Wrap on the perforated shaft with a depth recess.')
lupyan('Stone / honey ashlar',[(675,804),(747,756),(731,598),(679,607)],'Short belfry base sample with visible stone coursing. Check the slit near the top before use.')
def west(name,box,description):patch(175879205,name,box,description,1450,969)
def long(name,box,description):patch(200850157,name,box,description,1069,1550)
west('Passion / Crucifixion',[(515,955),(953,955),(847,646),(606,646)],'Undercroft niche. The sculpture group is visible below the crucifix.')
west('Passion / pediment left',[(60,676),(727,391),(719,230),(57,590)],'Sloped left pediment. Mask spaces between individual pale ribs and leave projecting letters as relief.')
west('Passion / pediment right',[(727,391),(1399,660),(1399,571),(719,230)],'Sloped right pediment. The outermost end is outside the photograph.')
west('Passion / inner belfry',[(519,258),(657,258),(648,133),(581,133)],'Cut perforations behind shaded stone louvers.')
long('Belfry / inner Nativity',[(632,727),(689,727),(677,485),(647,485)],'Unobstructed shaft above lower gallery. The left side is brighter.')
long('Belfry / outer Nativity',[(409,773),(465,773),(451,566),(426,566)],'Shaft and one line of raised ornament. Lower edge at the sill course.')
long('Belfry / inscription',[(644,485),(679,485),(671,401),(650,401)],'Vertical lettering above the belfry, below the mosaic.')
long('Belfry / trencadis',[(648,401),(676,401),(670,302),(650,302)],'Mosaic terminal, excluding the upper flower.')
long('Belfry / terminal',[(644,309),(679,309),(677,268),(641,268)],'Crown. Mask the sky between the points.')
long('Nave / east lower bay',[(180,1158),(243,1158),(250,1066),(185,1066)],'Rose and lancets, east lower bay from outside.')
long('Nave / east gable',[(184,1066),(250,1066),(249,884),(197,884)],'Sloping gable and paired recesses. Mask edges to the adjacent bays.')
long('Christ / panel',[(550,518),(602,518),(593,292),(553,292)],'Central sandstone facets and vertical diamond glazing. Excludes upper cross and lower scaffold.')
long('Christ / cross',[(523,141),(624,141),(621,16),(524,16)],'Exterior of the finished cross. Use a silhouette mask against sky.')
long('Mary / star',[(726,307),(776,307),(776,255),(726,255)],'Star viewed along one axis. Mask sky between points.')
long('Nativity / cypress',[(567,780),(609,780),(604,638),(573,638)],'Slender cypress above Charity, seen at lower obliquity than the 2023 picture.')
patch(69767852,'Hope / lower relief',[(4,752),(1110,749),(996,52),(225,53)],'CC BY 2.0. Richard Mortel. Flight into Egypt and the Massacre of the Innocents. The door threshold is outside the crop.',1250,833)
patch(69767770,'Faith / lower relief',[(132,744),(1245,720),(922,40),(326,58)],'CC BY 2.0. Richard Mortel. Christ preaching, Visitation and carpentry. Use as matched-scale counterpart to Hope.',1250,833)
def export():
    tabulate(marks,'portal_corners.csv');tabulate(notes,'portal_notes.csv');grid('portal')
if __name__=='__main__':export()
