"""从实际工程取得扶手线全长的横截面，不从收角的补件清单选测点。"""
import bpy,sys,hashlib,csv,json,math
from pathlib import Path
from mathutils import Vector
p=Path(__file__).resolve().parents[1];e=p/'Evidence'
path=p.parents[1]/'真实校园建筑项目.blend' if sys.argv[-1]=='root' else p/'Backup'/(sys.argv[-1]+'.blend')
name='edge_root' if sys.argv[-1]=='root' else 'edge_check'
assert hashlib.sha256(path.read_bytes()).hexdigest()==json.loads((e/'07_收口复核.json').read_text('utf8'))['sha']
bpy.ops.wm.open_mainfile(filepath=str(path),use_scripts=False)
s=bpy.context.scene;dg=bpy.context.evaluated_depsgraph_get()
src=(p/'Scripts/raytest.py').read_text('utf-8-sig')
exec(src[:src.index('def leg(')])
points=np.array(plan['边界']);segments=[]
def direction(j):
 v=points[(j+1)%len(points)]-points[j]
 return v/np.linalg.norm(v)
for j in [0,2,3,4,6,7,8,10,11,12,15,16,17,18]:
 u=direction(j);v=np.r_[-u[1],u[0]];left=direction(j-1);right=direction(j+1)
 L=np.linalg.norm(points[j+1]-points[j])
 lo=-.423*left.dot(v)/(1+left.dot(u));hi=L-.423*right.dot(v)/(1+right.dot(u))
 if j in (0,15):lo=0.
 if j in (2,6,10):lo=.212
 if j in (4,8):hi=L-.212
 if j in (12,18):hi=L
 n=math.ceil((hi-lo)/.025)
 for i,z in enumerate(T[1:5],2):
    before=len(errors)
    for a in np.linspace(lo+.0009,hi-.0009,n+1):
        origin=points[j]+a*u+.722*v
        ht=z+1.274
        if j in (0,18) and i==2:ht+=.83*np.clip((4.9-abs(origin[1]-Y))/1.4,0,1)
        check(f'{i}层边{j}',*origin,ht,(*(-v),0.),.431,'S04_')
    segments.append([i,j,round(hi-lo,5),n+1,len(errors)-before])
out=dict(SHA256=hashlib.sha256(path.read_bytes()).hexdigest(),分段=segments,总长度=round(sum(a[2] for a in segments),2),总数=len(records),错误=errors,命中分类=dict(collections.Counter(row[5].split('_')[-1].rstrip('0123456789') for row in records)))
(e/(name+'.json')).write_text(json.dumps(out,ensure_ascii=False,indent=1),'utf8')
if name=='edge_root':
 with (e/'edge.csv').open('w',encoding='utf-8-sig',newline='') as f:
    wri=csv.writer(f);wri.writerow(['区段','X','Y','Z','方向','实际对象','距离','目标','目标距离']);wri.writerows(records)
print(len(records),out['总长度'],len(errors),errors[:3],out['命中分类'])
assert not errors
