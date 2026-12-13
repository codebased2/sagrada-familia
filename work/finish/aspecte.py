"""Lighting continuity, weather, the optical finish, and editorial fades."""
from camera import props,plate,root
from guio import takes
import numpy as np,math
def ease(t,u,x):
    k=max(0.,min(1.,(x-t)/(u-t)))
    return k*k*(3.-2.*k)
def interp(t,a):
    return float(np.interp(t,*zip(*a)))
def mix(a,b,u):return (1.-u)*np.asarray(a)+u*np.asarray(b)
def bearing(sky,yaw,vx,vy,rise):return [(props[sky+'_puresky_4k'][2]-yaw)/360,vx,vy,rise]
def design(p,key,n,stage=True,weather=None):
    t,f,noise,_=map(float,p[4])
    yaw=math.degrees(math.atan2(p[3,1],p[3,0]))
    power=p[3,3];view=int(p[9,0])>=0
    geo=key not in ('DG06','DD09','DM10')
    u=(n-1)/(len(takes[key]['points'])-1)
    # Projected light, scattered haze at the city floor, neutral print stock.
    alpha=0. if geo else -1.
    strength=.0
    aircol=[.693,.726,.792];haze=[.51,.593,.734];gain=[.53,.64,.86]
    cloud=1.19;chroma=1.3;spread=.126;top=.062
    look=[.01,1.076,.119,1.]
    stock=[.28,.836,.721,.00499]
    colour=[.064,.0,.0,.0]
    tint=[1.,.584,.277];flare=.03
    wash=[.0,.0,.0]
    skyA='sunflowers';skyB='evening_road_01';sw=.0
    y1=-20.;y2=44.;wind=[0.,0.];rise=1.55
    if key=='DP01':
        look=[-.035,1.062,.156,1.17]
        stock=[.35,.738,.814,.0051]
        top=.019;colour=[.107,.006,.002,-.005]
        flare=.043
    elif key in ('DP02','DC02'):
        look=[-.019,1.078,.151,1.079];stock=[.367,1.011,.811,.0051]
        strength=.129;colour=[.071,.0,.001,-.005];top=.021
        alpha=.88;wind=[.24+.49*(t-4.),-.318-.082*(t-4.)]
    elif key=='DA03':
        strength=.084;alpha=.98
        skyA='sunflowers';skyB='farm_field'
        y1=-42.;y2=-63.;wind=[.438*(t-15.08),-.327*(t-15.08)]
        sw=.051+.912*ease(12.63,13.93,t)*(1.-ease(14.626,15.997,t))+.906*ease(16.093,17.77,t)
        rise=1.348;chroma=1.377;cloud=1.38
        haze=[.794,.756,.709];gain=[.266,.361,.524];spread=.106;top=.131
        gain=np.array(gain)*(.986+.435*ease(15.19,16.15,t))
        aircol=[.772,.762,.789];look=[.067,1.132,.159,1.151]
        colour=[.124,-.004,.004,-.002]
        flare=.077
    elif key in ('DR04','DT05'):
        strength=.121;alpha=.975
        skyA='sunflowers';skyB='kloppenheim_06'
        gust=t-25.19
        y1=-47.;y2=-96.;wind=[.241*gust,-.327*gust]
        sw=.114+.793*ease(20.61,22.78,t)*(1.-ease(23.74,25.49,t))+.624*ease(28.14,31.41,t)
        rise=1.786;chroma=1.394;cloud=1.318;spread=.105;top=.144
        haze=[.756,.691,.678];gain=[.271,.343,.501]
        aircol=[.754,.721,.691]
        look=[.031,1.063,.123,1.]
        colour=[.14,-.004,.002,.001];stock=[.26,1.16,.775,.0047]
        flare=.039
        if key=='DT05':
            shade=ease(31.44,33.51,t)
            look[0]-=.476*shade
            look[1]-=.304*shade
            top+=.126*shade
    elif key=='DG06':
        look=[-.113,.872,.141,.844];stock=[.436,.816,.847,.00543]
        top=.032
    elif key=='DV07':
        strength=.117;alpha=.967
        skyA='aristea_wreck';skyB='sunflowers'
        y1=-72.;y2=-121.;wind=[-.526*(t-42.02),.214*(t-42.)]
        sw=.028+.849*ease(38.52,42.417,t)
        rise=1.73;chroma=1.34;cloud=1.317;spread=.121;top=.091
        haze=[.741,.72,.728];gain=[.291,.383,.557]
        cool=1.-ease(37.41,40.01,t)
        look=[-.016-.23*cool,1.054-.349*cool,.143,1.021]
        aircol=[.69,.696,.716]
        colour=[.13,-.008,.001,.003]
    elif key=='DN08':
        strength=.191;alpha=.923
        skyA='farm_field';skyB='scythian_tombs'
        y1=-42.;y2=-123.;wind=[-.158*(t-50.86),.289*(t-50.86)]
        sw=ease(49.,52.96,t)
        rise=1.025;chroma=1.43;cloud=1.31;spread=.112;top=.094
        haze=[.541,.622,.747];gain=[.486,.581,.793]
        aircol=[.711,.716,.742]
        look=[.03,1.098,.124,1.106]
        colour=[.116,-.002,.0,.001];flare=.077
        look[0]+=.172*ease(52.,54.91,t)
    elif key=='DD09':
        stock=[.314,.816,1.56,.00423]
        look=[.056,1.148,.133,.815]
        top=.032;colour=[.074,.003,.0,-.002]
    elif key=='DM10':
        look=[.059,1.203,.128,1.051]
        stock=[.271,.874,1.491,.00401]
        colour=[.02,.0,.0,.0];top=.041
    elif key=='DS11':
        strength=.153;alpha=.91
        fade=ease(73.63,76.59,t)
        gloom=ease(75.138,77.68,t)
        skyA='farm_field';skyB='belfast_sunset'
        y1=-57.;y2=-146.;wind=[-.358*(t-72.31),-.177*(t-73.5)]
        sw=ease(72.186,75.244,t)
        rise=1.57;chroma=1.268;cloud=1.27;spread=.113;top=.11
        haze=mix([.711,.694,.762],[.046,.053,.109],.49*fade+.51*gloom)+np.array([.347,.055,.01])*fade*(1.-gloom)
        gain=mix([.316,.419,.59],[.006,.014,.051],.624*fade+.376*gloom)
        gain+=np.array([.149,-.023,-.049])*fade*(1.-gloom)
        aircol=mix([.774,.781,.824],[.106,.133,.236],.493*fade+.507*gloom)
        strength=.117-.105*gloom
        colour=[.094,.0,.0,.0];look=[.025,1.157,.119,.91]
        stock=[.27,1.025,1.21,.0044];flare=.049*(1.-fade)
        alpha-=.344*gloom
    elif key=='DL11':
        strength=.192;alpha=.934;skyA='scythian_tombs';y1=-126.;wind=[-u*.754,u*.52]
        rise=1.61;chroma=1.226;cloud=1.08;spread=.124;top=.131
        aircol=[.735,.734,.756];gain=[.339,.439,.679]
        stock=[.332,.935,.77,.0044];look=[.063,1.061,.118,.843]
    elif key=='DW12':
        strength=.189;alpha=.914;skyA='scythian_tombs';y1=-124.;wind=[-u*.954,-.51+u*.62]
        rise=1.57;chroma=1.199;cloud=1.08;spread=.129;top=.103
        look=[.034,1.102,.136,1.134]
    elif key=='DX13':
        strength=.22;alpha=.901;skyA='evening_road_01';skyB='industrial_sunset_02'
        y1=-92.;y2=-111.;wind=[.82-.14*(t-85.83),.25-.132*(t-85.83)]
        sw=ease(88.517,91.87,t)
        gain=[.447,.494,.698];haze=[.634,.668,.701]
        aircol=[.704,.742,.791]
        rise=1.88;chroma=1.28;cloud=1.164;spread=.176;top=.086
        stock=[.253,1.055,.955,.00461];look=[.023,1.079,.133,1.046]
        flare=.043
    elif key=='DE13':
        night=ease(95.12,97.449,t)
        alpha=.884-.638*night
        # Against thin particle trails favour the light already integrated by Cycles.
        alpha*=1.-ease(96.627,97.332,t)
        skyA='industrial_sunset_02';skyB='belfast_sunset'
        y1=134.;y2=160.;wind=[.22*(t-97.41),-.15*(t-97.41)]
        sw=ease(94.923,96.947,t)
        rise=1.246;chroma=1.293;cloud=1.196;spread=.113;top=.088
        haze=mix([.415,.446,.524],[.012,.017,.046],night)
        gain=mix([.41,.59,.813],[.009,.013,.028],night)
        strength=.0
        stock=[.255,.835,1.018,.00441];flare=0.
        look=[.063,1.123,.115,.717]
    elif key=='DH14':
        # Lamps rise once, and stay on long enough for the street to follow.
        evening=ease(104.213,106.9,t);night=ease(105.233,107.155,t)*(1.-ease(108.84,111.47,t))
        dawn=ease(109.146,112.297,t)
        alpha=.918-.437*night
        skyA='sunflowers';skyB='evening_road_01'
        y1=-47.;y2=-82.;wind=[.439*(t-104.5),-.166*(t-104.5)];sw=ease(103.37,106.88,t)
        rise=1.58;chroma=1.315;cloud=1.21;spread=.121;top=.109
        warmth=evening*(1.-night)*(1.-dawn)
        haze=mix([.76,.707,.698],[.017,.023,.054],night)+np.array([.38,-.079,-.129])*warmth
        gain=mix([.284,.347,.562],[.009,.016,.043],night)
        strength=.113-.089*night;aircol=mix([.791,.774,.737],[.123,.144,.223],night)
        stock=[.287,.972,1.144,.0049];look=[.016,1.094,.119,.923];flare=.039*(1.-night)
        colour=[.156,-.004,.001,.0]
    if weather:
        skyA,y1,wind,rise=weather;sw=.0
    p[4,3]=sw
    p[5]=bearing(skyA,y1,*wind,rise)
    p[6]=bearing(skyB,y2,wind[0]*1.235,wind[1]*1.27,rise*.965)
    p[7]=[*gain,1.]
    p[8]=[*haze,spread]
    p[9]=[alpha,cloud,chroma,top]
    p[10]=[*aircol,strength]
    p[11]=look
    p[12]=stock
    p[15]=[1.,.014,.016,.021]
    p[16]=[*tint,flare]
    p[17]=colour
    p[18]=[*wash,.397 if alpha>.4 else .397*max(0.,alpha/.4)]
    # At sea level a strip of salt haze has to bridge the horizon and distant land.
    if key in ('DA03','DR04','DT05','DV07'):
        p[19,1]=1. if key=='DA03' else .641
        p[19,2]=1. if key=='DA03' else .771
    if key in ('DR04','DT05'):
        p[13,2]=.83*ease(20.1,22.9,t)
        p[19,2]=.944
        p[11,0]+=.137*ease(20.11,21.59,t)*(1.-ease(22.64,24.21,t))
        p[19,1]-=.128*ease(24.3,27.89,t)
        p[8,3]=.103-.026*ease(27.88,31.98,t)
        p[11,0]+=.162*ease(31.52,32.8,t)
        p[11,1]+=.115*ease(31.54,33.23,t)
    if key in ('DS11','DL11'):
        p[13,2]=.71*(1.-ease(72.,73.521,t)) if key=='DS11' else .62*ease(80.3,81.341,t)
    if key=='DV07':
        p[19,1]+=.358*ease(44.31,45.615,t)
    if key=='DN08':
        high=1.-ease(46.016,46.997,t)
        p[19,1]=.999*(1.-ease(46.306,46.947,t))
        p[19,2]=.681*high
        p[7,:3]=mix(p[7,:3],[.291,.383,.557],high)
        p[8,:3]=mix(p[8,:3],[.741,.72,.728],high)
        p[10,:3]=mix(p[10,:3],[.69,.696,.716],high)
        p[10,3]=.191-.074*high
        p[11]=mix(p[11],[-.016,1.054,.143,1.021],high)
        p[17]=mix(p[17],[.13,-.008,.001,.003],high)
    if key=='DS11':
        p[19,1]=.984-.517*ease(68.45,71.6,t)-.349*ease(76.7,77.726,t)
        p[19,2]=.974*(1.-ease(73.41,74.692,t))
        amber=ease(74.017,75.734,t)*(1.-ease(76.45,77.538,t))
        p[8,:3]+=np.array([.039,.013,.025])*amber
        p[7,:3]+=np.array([.004,.003,.007])*amber
        p[10,:3]=mix(p[10,:3],[.437,.359,.356],amber*.92)
        p[11,1]-=.040*amber
        p[14,0]=amber
        p[14,1]=ease(75.176,77.129,t)
        p[14,2]=1.
        p[14,3]=ease(74.414,75.69,t)*(1.-.726*ease(77.193,78.87,t))
        p[7,:3]+=np.array([.021,.012,.01])*amber
    if key=='DL11':
        blue=1.-ease(79.795,81.445,t)
        p[19,1]=.613-.411*blue
        p[7,:3]=mix(p[7,:3],[.008,.022,.061],blue)
        p[8,:3]=mix(p[8,:3],[.021,.041,.099],blue)
        p[10,:3]=mix(p[10,:3],[.124,.155,.294],blue)
        p[10,3]=.162-.12*blue
        p[3,3]=max(0.,p[3,3]*(1.-blue))
        p[9,0]=.919-.264*blue
        p[11,0]=.053-.086*blue
        p[12,2]=1.089
        p[17,1:]=[-.010*blue,.0,.014*blue]
    if key=='DX13':
        # Let Tibidabo keep its silhouette while the camera turns out to sea.
        # Carry the same marine layer over both sides of the world boundary.
        sea=ease(48.,91.,n)*(1.-ease(166.,194.,n))
        p[19,1]=.13+.822*sea
        p[19,2]=.932*sea
        p[8,3]=.176-.063*sea
        p[14,3]=.405*sea
    if key=='DH14':
        p[14,1]=.91*ease(100.53,101.914,t)*(1.-ease(105.69,106.713,t))
        p[19,1]=.52*(1.-.75*night)
        p[19,3]=.974*(1.-ease(99.613,101.527,t))
    if not stage:
        p[9]=[-1,1,1,0]
        p[11]=[0,1,0,0];p[12]=0;p[17]=0
    return (skyA,skyB) if alpha>0. else ()

