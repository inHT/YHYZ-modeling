"""读取检查点的修改器输出。复核实体朝向和分间墙，提取二层接缝投影线段。"""
import bpy,bmesh,sys,json,hashlib
from pathlib import Path
from mathutils import Vector
p=Path(__file__).resolve().parents[2]
e=p/'Evidence/V02'
c=json.loads((e/'candidate.json').read_text('utf8'))
path=p/c['file']
assert hashlib.sha256(path.read_bytes()).hexdigest()==c['sha']
bpy.ops.wm.open_mainfile(filepath=str(path),use_scripts=False)
s=bpy.context.scene; dg=bpy.context.evaluated_depsgraph_get()
edges={};signed={};validations=[]
for o in s.objects:
 if o.type!='MESH' or o.get('区域') not in ('T01','T02','T03','T04','C04','T05'):continue
 name=o.name
 local=o.get('区域')=='T05'
 if not local and '_F02_' not in name and not name.startswith('C04'):continue
 m=o.evaluated_get(dg).data
 bm=bmesh.new();bm.from_mesh(m)
 if local:
    # 按每个封闭实体分别计算有向体积，使用局部坐标和双精度标量。
    volumes=[]
    for f in bm.faces:
        if f.tag:continue
        f.tag=True;stack=[f];volume=0.
        x,y,z=f.verts[0].co
        while stack:
            face=stack.pop()
            pts=[(v.co.x-x,v.co.y-y,v.co.z-z) for v in face.verts]
            a,b,d=pts[0]
            for (j,k,l),(u,v,w) in zip(pts[1:],pts[2:]):
                volume+=a*(k*w-l*v)+b*(l*u-j*w)+d*(j*v-k*u)
            for edge in face.edges:
                for near in edge.link_faces:
                    if not near.tag:near.tag=True;stack.append(near)
        volumes.append(volume/6)
    signed[name]=[len(volumes),min(volumes)]
 if '_F02_' in name or name.startswith('C04') or '东窗墙' in name:
    bm.transform(o.matrix_world)
    bm.normal_update()
    top=8.249 if '东梯' in name and name.endswith(('梯段','平台','梯间中墙','平台承梁')) else 5.88
    lines=set()
    for ed in bm.edges:
        if ed.calc_face_angle(0)<.3:continue
        a,b=[v.co.copy() for v in ed.verts]
        if a.z>b.z:a,b=b,a
        if b.z<4.3499 or a.z>top:continue
        if b.z-a.z>1.e-7:
            if b.z>top:b=a.lerp(b,(top-a.z)/(b.z-a.z))
            if a.z<4.3499:a=a.lerp(b,(4.3499-a.z)/(b.z-a.z))
        xy=sorted([(round(v.x,5),round(v.y,5)) for v in (a,b)])
        if xy[0]==xy[1]:continue
        lines.add((*xy[0],*xy[1]))
    if lines:edges[name]=sorted(lines)
 bm.free()
layout=json.loads((e/'layout.json').read_text('utf8'))
for i,z in enumerate([.45,4.35,8.25,12.15,16.05],1):
 for (a,b),(u,v) in zip(layout['分间'],layout['分间'][1:]):
    if abs(u-b)>.001:continue
    for x in (18.4,20.63,22.32,24.36,26.58):
        for delta in (.04,1.54,3.23):
            hit,pt,_,_,obj,_=s.ray_cast(dg,Vector((x,b-.115,z+delta)),Vector((0,1,0)),distance=.32)
            validations.append([i,x,b,z+delta,obj.name if hit else '',round(pt.y,5) if hit else None])
            assert hit and obj.name==f'T05_F{i:02d}_内分隔墙' and abs(pt.y-b+.08)<.0001,validations[-1]
data={'sha':c['sha'],'实体数':sum(q[0] for q in signed.values()),'非正体积':{k:v for k,v in signed.items() if v[1]<=0},'分间墙':validations}
print('实体',data['实体数'],'体积问题',len(data['非正体积']),'分间墙检查',len(validations),'线框来源',len(edges))
(e/'planes.json').write_text(json.dumps(data,ensure_ascii=False,indent=1),'utf8')
(e/'edges.json').write_text(json.dumps(edges,ensure_ascii=False),'utf8')
assert data['实体数']==c['counts']['连通实体'] and not data['非正体积']
