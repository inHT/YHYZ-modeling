"""每次仅装配一翼，按上次已验收的实际工程核对区外网格。"""
from pathlib import Path
import bpy,bmesh,numpy as np,hashlib,json,sys,collections,csv
from mathutils import Vector
base=Path(__file__).resolve().parent
q,*args=sys.argv[sys.argv.index('--')+1:]
assert q in ('T04','T03','T02')
p=base.parents[1];e=p/'Evidence/V02';root=p.parents[1]
assert q=='T04'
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

delta=json.loads((e/'delta.json').read_text('utf8'))
def full(t):return '_'.join([t[0],t[1],t[3]])
touched=set(delta['remove'])|{full(t) for t in delta['parts']}
def protected(o):return o.name not in touched and not o.name.startswith('Z04_')
src=p/'Backup/V02/T02_v01.blend'
assert sha(src)==sha(root/'真实校园建筑项目.blend')==sha(p.parent/'T02/Project_Building_Zone_T02_v01.blend')
path=p/('Backup/V02/'+args[0]+'.blend')
assert not path.exists()
bpy.ops.wm.open_mainfile(filepath=str(src),use_scripts=False)
s=bpy.context.scene
s.name='余杭一中 · 04 分区 · T04 v02'
before=source()
before['sha']=sha(src)
before['outside']={o.name:signature(o) for o in s.objects if protected(o)}
before['all']=sorted(o.name for o in s.objects if o.type=='MESH')
before['move']={k:[s.objects[k].data.name,list(s.objects[k].location)] for k in delta['move']}
(e/'before.json').write_text(json.dumps(before,ensure_ascii=False),'utf8')
groups={}
for i in range(1,6):
 f=f'F{i:02d}'
 groups['T04',f]=s.objects['T04_'+f+'_梯厅踢脚'].users_collection[0]
 groups['T05',f]=s.objects['T05_'+f+'_北端山墙'].users_collection[0]
for nm,vector in delta['move'].items():
 o=s.objects[nm];o.location+=Vector(vector);o['版本']='04.T04.2';o['依据']='西墙梯间移位，沿用原网格'
for nm in delta['remove']:
 o=s.objects[nm];assert o.type=='MESH' and o.get('区域')==nm[:3]
 if nm.startswith('T05'):assert '北端' in nm or '北转角' in nm
 bpy.data.objects.remove(o,do_unlink=True)
palette=dict(墙='E8E6DC',瓷='DFE1DD',缝='62686A',板='D8D5CE',阶='B8B5AE',拱='404957',顶='53606E',栏='717880',网='535D65',机='B6B9B5',门='867966',青='415964',陶='BAB8B2',影='586268',梁='B5B5B0',铁='384149',钢='ABB1B6',木='AF8055',暖='BA9877',金='C0944C',基='888783',铺='B9B7B0',窗='425D69',玻='97B7BC',天='789FAF',石='C5C0B6',坪='748055',砂='E4DCCB',光='FCF5E2',底='4E5050')
def color(o,c):
 o.color=(*[(int(palette[c][i:i+2],16)/255)**2.2 for i in (0,2,4)],1)
 o['组别']=c

palette.update(内="E8E6DC",裙='CEBBA9',棕='563B32',栗='83533C',枫='DFC4A7',套='C0B398',朱='BA2C27',阶='969695',陶='797874')
cache={}
for q,f,z,part,c,solids in delta['parts']:
 nm=f'{q}_{f}_{part}'
 if nm in delta['move']:continue
 assert nm not in s.objects,nm
 if nm in delta['copy']:
    sourceName,offset=delta['copy'][nm]
    o=s.objects[sourceName].copy();o.name=nm;groups[q,f].objects.link(o);o.location.x+=offset
    o['共用来源']=sourceName;o['版本']='04.T04.2';o['依据']='北端与原宽格共用'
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
 o=bpy.data.objects.new(nm,cache[sig]);groups[q,f].objects.link(o);o.location=center
 color(o,c);o['区域']=q;o['层位']=f;o['设计标高_m']=z;o['版本']='04.T04.2';o['实体']=len(solids)


 o['依据']='按本翼实际边界组装'
 ref=s.objects.get('T01_'+f+'_'+part)
 if ref and ref.get('组别')==c:o.color=ref.color[:]
 if part.endswith(('门扇','内窗板','扶手','上框','下框','竖框','通道过梁','框架柱')):
    mod=o.modifiers.new('收边','BEVEL');mod.width=.0015;mod.segments=2;mod.limit_method='ANGLE';mod.harden_normals=True
s['说明']='T04 v02 西梯贴墙，首层通往 C02，上层小房间。临 C03 一侧北端由 T05 收口，两组方格封闭。'
exec((base/'views.py').read_text('utf-8-sig'))
s.render.filepath='//04_T04_v02_'
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(path),compress=True,relative_remap=False)
print('装配完成',len(s.objects),'新网格',len(cache))
