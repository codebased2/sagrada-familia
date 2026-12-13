from consensus import *
def area(ppm=64):
    return Frustum(ppm,'76779066',(-18.25,18.25,3.6,26.6),39.41)
def low(ppm):
    names=['175879185','76779194','86475177','24321953','24321952','69767770','69767852','69767855']
    a=area(ppm)
    a.solve(names);fuse(a,names)
if __name__=='__main__':low(int(sys.argv[1]))
