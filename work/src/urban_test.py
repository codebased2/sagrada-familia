import sys,os
sys.path.insert(0,os.path.dirname(__file__))
from stage import *
from barcelona import *
land()
fabric()
avenues()
g=Geo();g.box((0,-8,-.206),(122.2,122.2,.41),'Site soil');g.make('Plot','Site')
camera('A   Looking into hills',1,269,lambda t:((18,-38,11),(-4,38,5),34))
camera('B   A city emerges',270,575,lambda t:((105,-97,78),(0,0,9),31))
camera('C   The new neighborhood',576,843,lambda t:((-114,-69,115),(15,5,3),34))
camera('D   Looking south',844,1440,lambda t:((-115,-159,146),(20,12,70),39))
basic_sky(2,-109,18.3,5.7,'ffddaf',.75,.265)
finish('Streets','139,515,650,1422')

