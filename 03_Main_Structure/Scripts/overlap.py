"""用包围盒粗筛，在竖向重叠的内部截取实体水平截面，检查截面积。"""
from pathlib import Path
import sys,json,numpy as np,collections,functools
from shapely import Polygon,STRtree,box
p=Path(__file__).resolve().parents[1]/'Evidence'
names=[];mesh=[];limits=[]
for q,f,z,tag,c,solids in json.loads((p/'geometry.json').read_text('utf8')):
    for i,(v,faces) in enumerate(solids):
        names.append(f'{q}_{f}_{tag}.{i}')
        arr=np.array(v);mesh.append((arr,faces))
        limits.append([arr.min(0),arr.max(0)])
low,high=np.array(limits).transpose(1,0,2)
a,b=STRtree(box(*low[:,:2].T,*high[:,:2].T)).query(box(*low[:,:2].T,*high[:,:2].T))
ok=(a<b)&np.all(np.minimum(high[a],high[b])-np.maximum(low[a],low[b])>.001,axis=1)
@functools.lru_cache(60000)
def cut(i,z):
    v,faces=mesh[i]
    hit=v[:,2]>z
    paths=collections.defaultdict(list)
    xy={}
    for face in faces:
        crossed=[]
        for j,t in enumerate(face):
            r=face[j-1]
            if hit[t]!=hit[r]:
                k=(min(t,r),max(t,r));crossed.append(k)
                if k not in xy:
                    pt=v[t]+(v[r]-v[t])*((z-v[t,2])/(v[r,2]-v[t,2]))
                    xy[k]=pt[:2]
        if len(crossed)==2:
            l,r=crossed;paths[l].append(r);paths[r].append(l)
    result=Polygon()
    while paths:
        key=next(iter(paths));ring=[]
        while key in paths:
            ring.append(xy[key]);l,r=paths.pop(key);key=l if l in paths else r
        if len(ring)>2:result=result.symmetric_difference(Polygon(ring).buffer(0))
    return result
errors=[]
for i,j in zip(a[ok],b[ok]):
    # 对场地板同样抽查，门前踏步和坡道也列入。
    l=max(low[i,2],low[j,2]);r=min(high[i,2],high[j,2])
    for t in (.49321,.06173,.93827):
        z=round(l+t*(r-l),7)
        a1=cut(i,z);b1=cut(j,z)
        if not a1.intersects(b1):continue
        inter=a1.intersection(b1)
        if inter.area>.00015 and not inter.buffer(-.0001).is_empty:
            errors.append([names[i],names[j],round(z,4),round(inter.area,5),[round(w,3) for w in inter.bounds]]);break
(p/'overlap.json').write_text(json.dumps(errors,ensure_ascii=False,indent=1),'utf8')
print('抽样碰撞',len(errors),'包围框初筛',ok.sum())
chk=set()
for x,y,h,area,ext in errors:
    pair=tuple(t.split('_')[0][0]+t.split('_')[-1].split('.')[0] for t in [x,y])
    if pair not in chk:print(x,y,h,area,ext);chk.add(pair)
