"""Relative lantern geometry read from Foundation booklet 8, page 4."""
from report import tabulate
rows=[]
# Front elevation crop coordinate frame in pixels. The top of the entrance podium is y 1776.
# Use the centerline (630), the outer back lamp (1088) and highest tip (24) as anchors.
back=[(173,769,847,41,1334),(272,653,744,46,1251),(404,499,609,53,1214),(528,367,485,61,1147),(630,24,249,113,None),(730,367,485,61,1147),(856,499,609,53,1214),(987,653,744,46,1251),(1088,769,847,41,1334)]
front=[(214,912,978,32,1328),(337,804,875,36,1306),(464,705,777,36,1254),(630,571,695,64,1218),(796,705,777,36,1254),(922,804,875,36,1306),(1046,912,978,32,1328)]
for row,lights in [('street',front),('rear',back)]:
    for i,(x,y,shoulder,w,lower) in enumerate(lights,1):
        rows.append(dict(row=row,index_left_to_right=i,x_half_span=round((x-630)/458,4),tip_height_ratio=round((1776-y)/1752,4),shoulder_height_ratio=round((1776-shoulder)/1752,4),lowest_visible_lip_ratio=round((1776-lower)/1752,4) if lower else '',shoulder_diameter_half_span=round(w/458,4),source_page=4))
if __name__=='__main__':tabulate(rows,'glory_lanterns.csv')
