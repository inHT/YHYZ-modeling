"""T06 单区。复用 03 几何核心与已验构件，生成有版本的装配清单。"""
from pathlib import Path
import sys,json,collections
import numpy as np
from math import *
from shapely import Polygon,Point,box,union_all,LineString,affinity,make_valid,get_parts
p=Path(__file__).resolve().parents[1]
e=p/'Evidence'
prev=p.parents[1]/'03_Main_Structure'
sys.path.insert(0,str(prev/'Scripts'))
import structure as g
from structure import B,oval,rect,mid,lin,prism,level,wall,post,slab
g.region('T06')
A=-51.83; F=-57.67; M=44.53; X=-37.96; Y=44.895; E=-29.2
a=32.12;b=55.48
t=[.45,4.35,8.25,12.15]
gaps=[(-6.57,17.52),(70.08,94.9)]
hall=oval(X,Y,5.1,7.65)
def band(P,d):return P.buffer(d,join_style=2)-P
def sym(i,j,s):return sorted([M+s*i,M+s*j])
def read03():
 return {(f,tag):solids for q,f,z,tag,c,solids in json.loads((prev/'Evidence/geometry.json').read_text('utf8')) if q=='T06'}
old=read03()
discard=set()
def replace(*tags,f='EN'):
 for tr in tags:
    assert (f,tr) in old
    discard.add('T06_'+f+'_'+tr)
def rail(n,x1,x2,y1,y2,z,col='钢',w=.045,h=.045):
 if x1==x2:B(n,x1-w/2,x1+w/2,*sorted([y1,y2]),z,z+h,col)
 else:B(n,*sorted([x1,x2]),y1-w/2,y1+w/2,z,z+h,col)
def blades(n,x,y1,y2,z1,z2,pitch=.2):
 # 梳齿上下框与立梃分开，转角留出柱脚。
 for dz in [z1,z2-.055]:
    B(n+'压框',x,x+.14,y1,y2,dz,dz+.055,'铁')
 for y in mid(y1,y2,round((y2-y1)/pitch)):
    B(n+'竖片',x,x+.14,y-.03,y+.03,z1+.055,z2-.055,'木')
def build(steps):
 for part in ('entrance','atrium','links')[:steps]:
    exec((p/'Scripts'/(part+'.py')).read_text('utf8'),globals().copy())
 data=dict(remove=sorted(discard),parts=[[*key,val] for key,val in g.C.items()])
 (e/f'parts{steps}.json').write_text(json.dumps(data,ensure_ascii=False,separators=(',',':')),'utf8')
 print(len(g.C),sum(len(v) for v in g.C.values()),len(discard))
if __name__=='__main__':build(int(sys.argv[1]))
