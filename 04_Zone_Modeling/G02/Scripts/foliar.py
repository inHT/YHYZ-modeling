"""近看枝叶校样。按实模枝团的尺度与位置批量布叶，复用 T07 的临时叶片做法。"""
import json,numpy as np
from mathutils import Vector
pl=json.loads((p/'Evidence/layout.json').read_text('utf8'))
rng=np.random.default_rng(87561)
def unit(v):return v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),.000001)
def leafmat(n,col):
    m=bpy.data.materials.new('试叶'+n);m.use_nodes=True;nt=m.node_tree
    pr=nt.nodes.get('Principled BSDF');pr.inputs[0].default_value=(*col,1)
    pr.inputs['Roughness'].default_value=.67
    tr=nt.nodes.new('ShaderNodeBsdfTranslucent');tr.inputs[0].default_value=(*col,1)
    mix=nt.nodes.new('ShaderNodeMixShader');mix.inputs[0].default_value=.32
    nt.links.new(pr.outputs[0],mix.inputs[1]);nt.links.new(tr.outputs[0],mix.inputs[2])
    nt.links.new(mix.outputs[0],nt.nodes.get('Material Output').inputs[0])
    return m
pal=[(.055,.107,.018),(.094,.177,.024),(.198,.298,.034),(.272,.366,.055),(.084,.113,.023),(.122,.036,.022),(.217,.062,.032)]
mlist=[leafmat(str(hh),col0) for hh,col0 in enumerate(pal)]
def leaves(n,pts,axes,kinds,sz):
    # 每片叶由有弯折的两片三角面组成，叶尖从枝团斜向下垂。
    dirs=unit(axes+.77*rng.normal(size=pts.shape))
    across=unit(np.cross(dirs,rng.normal(size=pts.shape)))
    length=rng.uniform(.087,.189,(len(pts),1))*sz
    midpt=pts+dirs*length*.49;tip=pts+dirs*length;tip[:,2]-=length[:,0]*.263
    side=across*length*rng.uniform(.165,.328,(len(pts),1))
    vert=np.stack([pts,midpt+side,tip,midpt-side],axis=1).reshape(-1,3)
    faces=np.array([0,1,2,0,2,3])[None,:]+4*np.arange(len(pts))[:,None]
    mesh=bpy.data.meshes.new(n);mesh.vertices.add(len(vert));mesh.vertices.foreach_set('co',vert.astype('f').ravel())
    mesh.loops.add(faces.size);mesh.loops.foreach_set('vertex_index',faces.astype('i').ravel())
    mesh.polygons.add(2*len(pts));mesh.polygons.foreach_set('loop_start',np.arange(0,faces.size,3,dtype='i'))
    for mat in mlist:mesh.materials.append(mat)
    mesh.polygons.foreach_set('material_index',np.repeat(kinds,2).astype('i'));mesh.update(calc_edges=True)
    ob=bpy.data.objects.new(n,mesh);s.collection.objects.link(ob)
for i0 in range(0,len(pl['冠幅']),120):
    sub=pl['冠幅'][i0:i0+120]
    amount=142;per=9
    xyz=np.repeat(np.array([i[:3] for i in sub]),amount,axis=0)
    wh=np.repeat(np.array([i[3:6] for i in sub]),amount,axis=0)
    flag=np.repeat(np.array([i[6]=='紫叶' for i in sub]),amount*per)
    axis=unit(rng.normal(size=xyz.shape))
    a0=xyz+wh*axis*rng.uniform(.51,1.068,(len(xyz),1))
    axis=np.repeat(axis,per,axis=0)
    sh1=axis*rng.uniform(.018,.228,(len(axis),1))
    orig=np.repeat(a0,per,axis=0)+sh1+rng.normal(0,.038,axis.shape)
    kinds=np.clip(np.rint(rng.normal(1.24,.86,len(orig))+axis[:,2]*.617),0,3)
    kinds[flag]=rng.integers(5,7,flag.sum())
    leaves('叶丛%03d'%i0,orig,axis,kinds,1.03)
# 灌丛边缘依托原有绿篱截面。
import mathutils
for j0,(shell,holes,zt,c0) in enumerate(pl['丛植']):
    def contour(pts):
        samp=[]
        for u,v in zip(pts,pts[1:]):
            size=math.dist(u,v)
            if size>.015:samp.append(np.linspace(u,v,max(1,round(size*97))))
        return np.vstack(samp)
    xy=np.vstack([contour(one) for one in [shell,*holes]])
    xyz=np.column_stack((xy,rng.uniform(.197,zt+.027,len(xy))))
    zz=unit(rng.normal(size=xyz.shape));zz[:,2]+=.51
    leaves('灌木%02d'%j0,xyz,zz,rng.integers(5,7,len(xy)) if c0=='紫叶' else rng.integers(0,3,len(xy)),.653)

# 以实际冠幅与着色为依据显示高密度试叶，主文件保留可编辑的树团网格。
for ob in list(s.objects):
    if ob.name.startswith('G02_PL_') and '枝叶' in ob.name or ob.name.startswith('G02_GD_灌丛'):ob.hide_render=True
sod=[]
for x,y,z in pl['树池']:
    co=rng.uniform(-1.18,1.18,(6200,2))
    for val,rad in [(0,.322),(.967,.171),(-.967,.171)]:co=co[np.linalg.norm(co-val,axis=1)>rad]
    sod.append(np.column_stack((co+[x,y],np.ones(len(co))*.348)))
ss=np.vstack(sod)
leaves('树池短草',ss,np.tile([0,0,2.3],(len(ss),1)),rng.integers(0,4,len(ss)),.293)
