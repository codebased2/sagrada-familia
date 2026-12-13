"""The production calendar. Anchors are attached to built fabric, independently of film speed."""
import numpy as np,math
from pathlib import Path
from guio import root,timeline,takes,FPS,idx
# Shots abut with the exact material state. Between the events the dates
# represent interpolated seasons of construction.
anchors={
'DP01':[(1,1882)],
'DP02':[(71,1883),(105,1883),(116,1884)],
'DC02':[(116,1884),(129,1885),(181,1889)],
'DA03':[(186,1889),(201,1890),(221,1891),(243,1892),(261,1893)],
'DR04':[(270,1893),(285,1895),(297,1896),(310,1899),(351,1904),(390,1909),(396,1910)],
'DT05':[(396,1910),(423,1915),(441,1917),(476,1925),(492,1925),(496,1926),(499,1927),(503,1928),(512,1930),(522,1934),(526,1934)],
'DG06':[(527,1936)],
'DV07':[(576,1954),(584,1954),(601,1958),(615,1960),(636,1963),(647,1965),(665,1969),(679,1972),(688,1973),(696,1976),(700,1976),(703,1977)],
'DN08':[(704,1978),(711,1978),(731,1986),(744,1989),(765,1995),(786,2000),(794,2001),(814,2004),(839,2009)],
'DD09':[(844,2010)],
'DM10':[(956,2014)],
'DS11':[(1013,2016),(1028,2017),(1039,2018),(1051,2019),(1059,2020),(1063,2021)],
'DL11':[(1116,2022)],
'DW12':[(1163,2024)],
'DX13':[(1219,2025),(1258,2025),(1258.65,2026)],
'DE13':[(1278,2026)]}
def value(key,n):
    if key not in anchors:return 0
    f=takes[key]['points'][n-1][0]
    return int(math.floor(.5+np.interp(f,*zip(*anchors[key]))))
def timing():
    years=[value(key,n+1) for key in timeline for n in range(len(takes[key]['points']))]
    assert all(a<=b or b==0 for a,b in zip(years,years[1:]))
    return years
if __name__=='__main__':
    import itertools
    f=timing();s=0
    for y,r in itertools.groupby(f):
        n=len(list(r));print(y,'%.3f → %.3f'%(s/FPS,(s+n)/FPS),n);s+=n

