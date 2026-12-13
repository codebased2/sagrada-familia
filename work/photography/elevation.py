"""Normalized landmark observations from Foundation booklet 6, page 4.
The source is an illustration. x, z are fractions of the combined lower
frontage from the left wall beneath the chameleon to the right wall beneath
its counterpart. The sill is z=0. The corners are alignment references,
not a measured survey or a replacement for model coordinates.
"""
from report import tabulate
anchors = [
('left_wall',584,861),('left_palm',715,861),('genealogy',813,861),('right_palm',909,861),('right_wall',1034,861),
('left_chameleon',594,770),('right_chameleon',1020,770),('left_palmcapital',713,705),('right_palmcapital',907,705),
('hope_threshold',666,861),('hope_doorhead',666,794),('hope_guardian',666,743),('hope_wedding',667,644),('hope_boat',665,541),('hope_finial',665,380),
('charity_left_threshold',792,861),('charity_left_doorhead',792,770),('charity_right_threshold',834,861),('charity_right_doorhead',834,770),
('charity_holyfamily',810,771),('charity_star',813,665),('charity_annunciation',812,632),('charity_coronation',810,536),('charity_monogram',811,335),('charity_pelican',810,295),('charity_treebase',812,232),('charity_cross',810,45),
('faith_threshold',954,861),('faith_doorhead',954,794),('faith_Jesus',954,738),('faith_temple',954,655),('faith_mary',955,525),('faith_finial',953,388),
('Barnabas',612,552),('Simon',712,502),('Jude_Thaddeus',918,498),('Matthias',1003,550)]
def uv(x,y):return (x-584)/450.,(861-y)/450.
if __name__=='__main__':
    path='nativity_landmarks.csv'
    out=[dict(landmark=name,source_x_px=x,source_y_px=y,x_width=round(uv(x,y)[0],5),z_width=round(uv(x,y)[1],5)) for name,x,y in anchors]
    tabulate(out,path)
