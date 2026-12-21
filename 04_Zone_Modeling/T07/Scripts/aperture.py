"""仅在通用场地底托的梯井外壁范围内开洞。保留底托其余边界，提供后续衔接数据。"""
from base import *
import sys,numpy as np
sys.path.insert(0,str(r/'03_Main_Structure/Scripts'))
import structure as g
from shapely import Polygon,box,union_all,to_geojson
old=next(row for row in rd(r/'03_Main_Structure/Evidence/geometry.json') if row[3]=='场地底托')
v,faces=old[-1][0];v=np.array(v)
top=union_all([Polygon(v[q,:2]) for q in faces if np.allclose(v[q,2],-.16)])
tunnel=box(-10.025,-.16,-5.305,7.89)
assert top.contains(tunnel)
result=top-tunnel
assert result.is_valid and result.symmetric_difference(top).equals(tunnel)
g.region('G02')
g.prism('场地底托',result,-.82,-.16,'基')
out=[[*k,t] for k,t in g.C.items()][0];assert old[:5]==out[:5]
dump(e/'interface.json',dict(remove=['G02_F00_场地底托'],parts=[out],keep=[],范围=tunnel.bounds,洞口面积=tunnel.area,洞外对称差=(result|tunnel).symmetric_difference(top).area))
print('开孔',tunnel.area)
