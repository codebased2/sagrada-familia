"""Reference lighting directions for the Sagrada Família.

Coordinates are x toward Nativity, y toward apse, z up. The +x bearing can
be adjusted to match a registered surveyed plan. Inputs are nominal Barcelona
local times with the supplied timezone offset, avoiding implicit use of the
rendering machine's timezone. Outputs neglect atmospheric refraction and
intervening buildings. The Sun's emitting direction is the opposite vector.
Equations from NOAA GML, https://gml.noaa.gov/grad/solcalc/solareqns.PDF
"""
from math import radians as rad,degrees as deg,cos,sin,atan2,asin,tau
from calendar import isleap
from datetime import datetime
import csv

def sun(month,day,clock,utc_shift=1,year=2026,bearing=45,
        latitude=41.40358,longitude=2.17436):
    n=datetime(year,month,day).timetuple().tm_yday
    a=tau/(365+int(isleap(year)))*(n-1+(clock-12)/24.)
    eqn=229.18*(.000075+.001868*cos(a)-.032077*sin(a)-.014615*cos(2*a)-.040849*sin(2*a))
    decl=(.006918-.399912*cos(a)+.070257*sin(a)-.006758*cos(2*a)+
          .000907*sin(2*a)-.002697*cos(3*a)+.00148*sin(3*a))
    lat=rad(latitude)
    ha=rad((clock-utc_shift)*15.+eqn*.25+longitude-180.)
    up=sin(lat)*sin(decl)+cos(lat)*cos(decl)*cos(ha)
    east=-cos(decl)*sin(ha)
    north=cos(lat)*sin(decl)-sin(lat)*cos(decl)*cos(ha)
    az=deg(atan2(east,north))%360
    alt=deg(asin(up))
    b=rad(bearing)
    to_sun=(east*sin(b)+north*cos(b), -east*cos(b)+north*sin(b),up)
    return to_sun,az,alt

if __name__=='__main__':
    with open('solar.csv','w',newline='') as fp:
        w=csv.writer(fp)
        w.writerow(['date','Barcelona_hour','UTC_offset','azimuth_deg','altitude_deg','toward_sun_x_NE','toward_sun_y_NW','toward_sun_z_up'])
        for m,d,z in [(3,20,1),(6,21,2),(9,22,2),(12,21,1)]:
            for interval in range(96):
                hour=interval/4
                vec,az,alt=sun(m,d,hour,z)
                if alt<0:continue
                assert abs(1-sum(v*v for v in vec))<1e-7
                w.writerow([f'2026-{m:02}-{d:02}',f'{interval//4:02d}:{15*(interval%4):02d}',z,round(az,3),round(alt,3),*[round(v,6) for v in vec]])
