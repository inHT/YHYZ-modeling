"""对重开后的全校求值对象建立投影索引。调用 Blender 原生 Object.ray_cast，斜向和重合命中回退至 Scene.ray_cast。"""
from collections import defaultdict
import math
class World:
 def __init__(self,sc,dg):
    self.sc=sc;self.idx=[defaultdict(list) for _ in range(3)]
    self.n=0;self.ties=0;self.fallback=0
    for ob in sc.objects:
        if ob.type!='MESH' or not ob.visible_get():continue
        o=ob.evaluated_get(dg);mat=o.matrix_world
        points=[mat@Vector(t) for t in o.bound_box]
        lo=[min(z[i] for z in points)-.00015 for i in range(3)]
        hi=[max(z[i] for z in points)+.00015 for i in range(3)]
        for k in range(3):
            f=(k+1)%3;g=(k+2)%3
            rec=(lo,hi,o,ob,mat,mat.inverted())
            for x in range(math.floor(lo[f]),math.floor(hi[f])+1):
                for y in range(math.floor(lo[g]),math.floor(hi[g])+1):self.idx[k][x,y].append(rec)
 def __getattr__(self,it):return getattr(self.sc,it)
 def ray_cast(self,dg,origin,direction,distance=1e6):
    pos=Vector(origin);d=Vector(direction).normalized();self.n+=1
    k=max(range(3),key=lambda x:abs(d[x]));u=(k+1)%3;v=(k+2)%3
    if d[u] or d[v]:
        self.fallback+=1
        return self.sc.ray_cast(dg,pos,d,distance=distance)
    a,b=sorted((pos[k],pos[k]+d[k]*distance));hit=None;best=distance+.00002;tie=False
    for lo,hi,ob,raw,m,mi in self.idx[k][math.floor(pos[u]),math.floor(pos[v])]:
        if hi[k]<a or lo[k]>b or not lo[u]<=pos[u]<=hi[u] or not lo[v]<=pos[v]<=hi[v]:continue
        vec=mi.to_3x3()@d
        ok,point,normal,f=ob.ray_cast(mi@pos,vec.normalized(),distance=vec.length*distance)
        if not ok:continue
        xyz=m@point;dst=(xyz-pos).length
        if dst>distance+.00001:continue
        if abs(best-dst)<.00004:tie=True
        elif dst<best:hit=(True,xyz,(m.to_3x3()@normal).normalized(),f,raw,m);best=dst;tie=False
    if tie:
        self.ties+=1
        return self.sc.ray_cast(dg,pos,d,distance=distance)
    return hit if hit else (False,None,None,-1,None,None)
s=World(s,dg)
