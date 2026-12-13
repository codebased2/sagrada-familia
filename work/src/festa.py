"""June lens test, with moving vapour, incandescent light and its reflection."""
import os,sys
sys.path.insert(0,os.path.dirname(__file__))
import common
from rodar import openfile
openfile(common.option('from','EstanyC'))
from stage import finish
from espigues import horizon,people
horizon();people()
from bengala import play
play()
finish(common.option('take','FestaA'),'1293,1297,1301,1304,1308',1307)

