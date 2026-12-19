import sys, json, numpy as np, bpy, collections, gc
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
from inspect_scene import base,load
def get(seq,k,n=1,d=np.int32):
    a=np.empty(len(seq)*n,d)
    seq.foreach_get(k,a)
    return a.reshape(-1,n) if n>1 else a
def survey(i):
    s=load(i)
    out=base/'Work'
    stats=collections.Counter()
    rows=[]
    data=[]
    for idx,o in enumerate([o for o in s.objects if o.type=='MESH']):
        m=o.data
        masks=[False,o.name.startswith('linker_bake'),o.name!='Cube',o.name=='Linker World Mesh']
        sizes=get(m.polygons,'loop_total')
        stats['总三角']+=int((sizes==3).sum())
        stats['总四边']+=int((sizes==4).sum())
        if not masks[i]:continue
        assert np.all(sizes==4)
        p=get(m.vertices,'co',3,np.float32)
        t=np.array(o.matrix_world,dtype=np.float32)
        assert np.allclose(t[:3,:3],np.eye(3))
        p+=t[:3,3]
        v=get(m.loops,'vertex_index').reshape(-1,4)
        e=get(m.loops,'edge_index').reshape(-1,4)
        counts=np.bincount(e.ravel(),minlength=len(m.edges))
        stats['松边']+=int((counts==0).sum())
        stats['单面边']+=int((counts==1).sum())
        stats['多面边']+=int((counts>2).sum())
        stats['双面边']+=int((counts==2).sum())
        # 两个面在共边处方向相同，提示绕序不一致
        drift=np.bincount(e.ravel(),weights=np.where(v<np.roll(v,-1,1),1.,-1.).ravel(),minlength=len(counts))
        stats['同向双面边']+=int(((counts==2)&(drift!=0)).sum())
        stats['非有限顶点']+=int((~np.isfinite(p)).any(1).sum())
        stats['松点']+=int((np.bincount(v.ravel(),minlength=len(p))==0).sum())
        a=get(m.polygons,'area',d=np.float32)
        n=get(m.polygons,'normal',3,np.float32)
        stats['零面积']+=int((a<1e-8).sum())
        stats['异常法向']+=int((abs(np.linalg.norm(n,axis=1)-1)>.01).sum())
        # 1/2048 单位量化，世界空间四角排序后使用 64 位指纹
        code=np.rint((p+[800,400,80])*2048).astype(np.uint64)
        assert np.all(code.max(0)<[2**22,2**22,2**19])
        code=(code[:,0]<<41)+(code[:,1]<<19)+code[:,2]
        four=np.sort(code[v],axis=1)
        h=np.zeros(len(v),np.uint64)
        for k in range(4):
            h=(h^four[:,k])*np.uint64(0x9e3779b97f4a7c15)
            h ^= h>>27
        c=get(m.polygons,'center',3,np.float32)+t[:3,3]
        data.append((c,n.astype(np.float16),a,h,np.full(len(a),idx,np.int16)))
        rows.append([idx,o.name,len(p),len(a),len(m.edges),o.users_collection[0].name,[mat.name if mat else None for mat in m.materials]])
    c,n,a,h,idx=[np.concatenate(items) for items in zip(*data)]
    np.savez(out/f'geo{i}.npz',c=c,n=n,a=a,h=h,idx=idx)
    order=np.argsort(h)
    eq=np.diff(h[order])==0
    stats['重复面附加份数']=int(eq.sum())
    stats['反向重叠对相邻']=int((np.sum(n[order[1:][eq]]*n[order[:-1][eq]],1)<-.99).sum())
    result=dict(stats=dict(stats),rows=rows,version=list(bpy.data.version),bounds=[c.min(0).tolist(),c.max(0).tolist()])
    (base/f'Evidence/{i}_audit.json').write_text(json.dumps(result,ensure_ascii=False,indent=1),encoding='utf8')
    print(i,stats,result['version'],len(rows),c.shape,flush=True)
for i in (1,2,3):
    survey(i)
    gc.collect()
