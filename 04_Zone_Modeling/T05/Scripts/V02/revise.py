"""增量几何清单。延续 04.T05.1 已审核坐标，只撤换指定对象。"""
import sys,json,re
from pathlib import Path
import numpy as np
from shapely import Polygon,box
p=Path(__file__).resolve().parents[2];e=p/'Evidence/V02'
sys.path.insert(0,str(p.parents[1]/'03_Main_Structure/Scripts'))
import structure as g
from structure import B,mid,rect,oval,prism,level,lin
g.region('T05')
source=json.loads((e/'source.json').read_text('utf8'))['obj']
legacy=json.loads((p/'Evidence/parts.json').read_text('utf8'))
plan=json.loads((p/'Evidence/layout.json').read_text('utf8'))
E=13.14;D=17.91;X=27.01;S=-21.17;N=109.50
remove=set()
def retire(match):
 for name in source:
    if re.fullmatch(match,name):remove.add(name)
# 入口完全敞开，原墙背面的墙裙和闭门五金也随墙撤下。
retire(r'T05_F0[1-5]_东梯[1-4](?:廊墙|踢脚|内墙裙接长|压边接长|(?:上行门|下行门|居中门).+)')
assert sum(n.endswith('门框') for n in remove)==24
for i,z in enumerate(plan['楼层'][:-1],1):
 level(i,z)
 h=z+3.67
 for j,y in enumerate(plan['东梯']):
    tag='东梯%d'%(j+1)
    for side,sign in [('南',-1),('北',1)]:
        k=tag+side
        yy=y+sign*1.89
        if not (j==0 and sign==-1):
            # 续齐两侧纵墙，入口全宽内无门垛、上亮或门槛。
            l,r=sorted((yy,yy+sign*.20))
            B(k+'侧续墙',D,D+.30,l,r,z,h)
            B(k+'脚线端头',D-.025,D,l,r,z,z+.15,'基')
        if j==0 and sign==-1 and i==1:continue
        l,r=sorted((yy,yy-sign*.013))
        B(k+'入口裙板',D,18.53,l,r,z,z+1.02,'裙')
        l,r=sorted((yy,yy-sign*.018))
        B(k+'入口压线',D,18.53,l,r,z+1.02,z+1.041,'棕')
    # 格栅到平顶的末端留一条封边，门洞内不再做吊楣。
    B(tag+'顶棚封边',D,D+.026,y-1.89,y+1.89,h-.19,h,'底')
    B(tag+'平台灯底座',19.28,19.50,y-.67,y+.67,h-.038,h,'钢')
    B(tag+'平台灯罩',19.299,19.481,y-.647,y+.647,h-.058,h-.038,'光')
if 'roof' in sys.argv:
 exec((p/'Scripts/V02/folds.py').read_text('utf8'))
added=[[*k,v] for k,v in g.C.items()]
names=lambda part:part[0]+'_'+part[1]+'_'+part[3]
assert not set(map(names,added)) & (set(source)-remove)
delta={'撤换':sorted(remove),'新增':added}
data={'remove':sorted(set(legacy['remove'])|{n for n in remove if n not in set(map(names,legacy['parts']))}),'parts':[part for part in legacy['parts'] if names(part) not in remove]+added}
for n,val in [('delta',delta),('layout',plan),('parts',data)]:
 (e/(n+'.json')).write_text(json.dumps(val,ensure_ascii=False,separators=(',',':')),'utf8')
print('撤换',len(remove),'新增',len(added),'保留',len(source)-len(remove),'本区',len(source)-len(remove)+len(added))
