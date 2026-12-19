"""T05 读入既有墙、门窗、栏杆、梯段和真实装配清单。仅输出本区增量。"""
from pathlib import Path
import sys,json,collections
import numpy as np
from math import *
from shapely import Polygon,Point,LineString,box,union_all,affinity,get_parts
p=Path(__file__).resolve().parents[1];e=p/'Evidence'
prev=p.parents[1]/'03_Main_Structure'; first=p.parent/'T01'
sys.path.insert(0,str(prev/'Scripts'))
import structure as g
from structure import B,post,wall,lin,mid,rect,oval,prism,slab,level,flight
g.region('T05')
# 既有合格模块不反向改写，截取函数定义以免运行原构建入口。
def readpart(file,begin,end):
 src=(first/'Scripts'/file).read_text('utf8')
 return src[src.index(begin):src.index(end)]
exec(readpart('design.py','def patch','def build'))
exec(readpart('corridor.py','def fence','entry='))
T=g.T; E=13.14;X=27.01;S=-21.17;N=109.50;D=17.91;I=X-.3
ay=[i*.73 for i in [-19,34,86,140]]
gaps=[(a+7.3,b-7.3) for a,b in zip(ay,ay[1:])]
bridges=[(12*.73,7.3),(64*.73,16.06),(118*.73,7.3)]
old=json.loads((e/'before.json').read_text('utf8'))['old']
# 不改既有坡顶、短梯平台、院边梁和实板。
remove={n for n in old if n.endswith(('框架柱','折返梯','半层平台','东侧洞墙','端墙')) or n.endswith('楼板') and '_F01_' not in n}
db=json.loads((first/'Evidence/V03/parts6.json').read_text('utf8'))['parts']
notes={'短梯':bridges,'院口':gaps,'翼轴':ay,'窗':[],'房门':[],'楼层':T,'复用':{}}
def run(*mods):
 for m in mods:exec((p/'Scripts'/(m+'.py')).read_text('utf8'),globals())
def export():
 d={'parts':[[*k,v] for k,v in g.C.items()],'remove':sorted(remove)}
 (e/'parts.json').write_text(json.dumps(d,ensure_ascii=False,separators=(',',':')),'utf8')
 (e/'layout.json').write_text(json.dumps(notes,ensure_ascii=False,indent=1),'utf8')
 print('新增',len(g.C),'实体',sum(map(len,g.C.values())),'原位保留',len(old)-len(remove))
if __name__=='__main__':
 run(*sys.argv[1:]);export()
