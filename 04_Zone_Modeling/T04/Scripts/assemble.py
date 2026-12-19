"""每次仅装配一翼，按上次已验收的实际工程核对区外网格。"""
from pathlib import Path
import bpy,bmesh,numpy as np,hashlib,json,sys,collections,csv
from mathutils import Vector
base=Path(__file__).resolve().parent
q,*args=sys.argv[sys.argv.index('--')+1:]
assert q in ('T04','T03','T02')
p=base.parents[1]/q;e=p/'Evidence';root=p.parents[1]
pre={'T04':'C04','T03':'T04','T02':'T03'}[q]
label=q+' · 教学'+'零一二三四'[int(q[1:])]+'翼'
prefix='Z'+q[1:]+'_'
parts=json.loads((e/'parts.json').read_text('utf8'))
dy=parts['dy'];assert q==parts['zone']
sys.path.insert(0,str(root/'03_Main_Structure/Scripts'))
from check_source import source,sha
def signature(o):
 h=hashlib.sha256()
 h.update(str((o.data.name if o.data else None,o.type,tuple(o.color),o.hide_render,o.hide_get(),[x.name for x in o.users_collection],[(m.name,m.type,getattr(m,'width',None)) for m in o.modifiers])).encode())
 h.update(np.array(o.matrix_world).tobytes())
 if o.type=='MESH':
    m=o.data
    for seq,k,n,d in [(m.vertices,'co',3,np.float32),(m.loops,'vertex_index',1,np.int32),(m.polygons,'loop_start',1,np.int32),(m.polygons,'use_smooth',1,np.bool_)]:
        v=np.empty(len(seq)*n,dtype=d);seq.foreach_get(k,v);h.update(v)
    h.update(str([mat.name for mat in m.materials]).encode())
 return h.hexdigest()

tag=args[0];file=p/'Backup'/(pre+'_v01.blend')
assert sha(file)==sha(p.parent/pre/('Project_Building_Zone_'+pre+'_v01.blend'))==sha(root/'真实校园建筑项目.blend')
path=p/(tag+'.blend')
assert not path.exists()
bpy.ops.wm.open_mainfile(filepath=str(file),use_scripts=False)
s=bpy.context.scene
data=source();data['sha']=sha(file)
data['outside']={o.name:signature(o) for o in s.objects if not o.name.startswith(q+'_')}
data['old']={o.name:signature(o) for o in s.objects if o.name.startswith(q+'_')}
assert set(data['old'])==set(parts['remove']+parts['keep']) and len(data['old'])==58
assert not any(o.name.startswith(prefix) for o in s.objects)
(e/'before.json').write_text(json.dumps(data,ensure_ascii=False),'utf8')
s.name='余杭一中 · 04 分区 · '+q
s['说明']=label+'，从视图层单独检查各区。保留 T01 v03 西梯和 T05 v02 东梯约定。'
def folder(par,n):
 c=bpy.data.collections.new(n);par.children.link(c);return c
main=bpy.data.collections[label];rf=bpy.data.collections[label+' · 顶']
cams=folder(bpy.data.collections['10_VIEWS · 审查机位'],q+' · 联检')
for k in parts['remove']:
 o=s.objects[k];assert o.get('区域')==q
 bpy.data.objects.remove(o,do_unlink=True)
palette=dict(墙='E8E6DC',瓷='DFE1DD',缝='62686A',板='D8D5CE',阶='B8B5AE',拱='404957',顶='53606E',栏='717880',网='535D65',机='B6B9B5',门='867966',青='415964',陶='BAB8B2',影='586268',梁='B5B5B0',铁='384149',钢='ABB1B6',木='AF8055',暖='BA9877',金='C0944C',基='888783',铺='B9B7B0',窗='425D69',玻='97B7BC',天='789FAF',石='C5C0B6',坪='748055',砂='E4DCCB',光='FCF5E2',底='4E5050')
def color(o,c):
 o.color=(*[(int(palette[c][i:i+2],16)/255)**2.2 for i in (0,2,4)],1)
 o['组别']=c

palette.update(内="E8E6DC",裙='CEBBA9',棕='563B32',栗='83533C',枫='DFC4A7',套='C0B398',朱='BA2C27',阶='969695',陶='797874')
groups={};cache={}
for q,f,z,part,c,solids in parts['parts']:

 if f not in groups:groups[f]=folder(rf if f=='RF' else main,q+' · '+f)
 nm=f'{q}_{f}_{part}';assert nm not in s.objects
 if nm in parts['links']:
    src=s.objects[parts['links'][nm]]
    o=src.copy();o.name=nm;o.location.y+=dy;groups[f].objects.link(o)
    o['区域']=q;o['版本']='04.'+q+'.1';o['共用来源']=src.name
    o['依据']='沿用用户确认的 T01 v03'
    assert o.data==src.data
    continue
 vv=[];ff=[]
 for pts,faces in solids:
    k=len(vv);vv.extend(pts);ff.extend([[i+k for i in l] for l in faces])
 v=np.array(vv)
 center=np.r_[(v.min(0)[:2]+v.max(0)[:2])/2,v.min(0)[2]]
 u=(v-center).round(6)
 sig=hashlib.sha256(np.rint(u*1e6).astype('int64').tobytes()+str(ff).encode()).digest()
 if sig not in cache:
    m=bpy.data.meshes.new(nm+'·04');m.from_pydata(u.tolist(),[],ff);m.update()
    assert not m.validate(verbose=True),nm
    bm=bmesh.new();bm.from_mesh(m)
    assert all(ed.is_contiguous and ed.is_manifold for ed in bm.edges),nm
    assert bm.calc_volume(signed=True)>0,nm
    bm.free();cache[sig]=m
 o=bpy.data.objects.new(nm,cache[sig]);groups[f].objects.link(o);o.location=center
 color(o,c);o['区域']=q;o['层位']=f;o['设计标高_m']=z;o['版本']='04.'+q+'.1';o['实体']=len(solids)


 o['依据']='按本翼实际边界组装'
 ref=s.objects.get('T01_'+f+'_'+part)
 if ref and ref.get('组别')==c:o.color=ref.color[:]
 if part.endswith(('门扇','内窗板','扶手','上框','下框','竖框','通道过梁','框架柱')):
    mod=o.modifiers.new('收边','BEVEL');mod.width=.0015;mod.segments=2;mod.limit_method='ANGLE';mod.harden_normals=True
bpy.context.view_layer.update()
exec((base/'views.py').read_text('utf-8-sig'))
local=s.view_layers.new(q+' · 单区检查');local.use=False
for lc in local.layer_collection.children:
 if lc.name.startswith(('01_','06_','10_')):
    for child in lc.children:
        if child.collection not in (main,rf,cams):child.exclude=True
 else:lc.exclude=True
for view in s.view_layers:
 if view!=local and '单区检查' in view.name:view.layer_collection.children['10_VIEWS · 审查机位'].children[cams.name].exclude=True
 view.update()
assert sum(o.type=='MESH' for o in local.objects)==len(parts['parts'])+len(parts['keep'])
s.render.filepath='//04_'+q+'_'
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(path),compress=True,relative_remap=False)
print(q,'总数',len(s.objects),'新增网格',len(cache),'链接',len(parts['links']))
