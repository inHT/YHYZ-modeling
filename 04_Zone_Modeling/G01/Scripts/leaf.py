"""沿 G01 冠幅表面生成仅用于光照预览的枝梢，按三院校样做法不写入工程。"""
import random,math
from mathutils import Vector
rng=random.Random(7729)
def foliage():
 vv=[];ff=[];cc=[];rr=rng.uniform
 for ob in sorted(s.objects,key=lambda ob:ob.name):
    if ob.get('区域')!='G01' or ob.get('组别') not in ['紫叶','柏','冬青','黄杨','花叶']:continue
    red=ob.get('组别') in ['紫叶','花叶'];pot='箱植' in ob.name
    mat=ob.matrix_world
    for poly in ob.data.polygons:
        if poly.normal.z<-.32:continue
        pts=[mat@ob.data.vertices[k].co for k in poly.vertices]
        for _ in range(int(poly.area*(576 if not pot else 820)+rng.random())):
            k=rng.randrange(1,len(pts)-1)
            a=math.sqrt(rng.random());b=rng.random()
            q=(1-a)*pts[0]+a*(1-b)*pts[k]+a*b*pts[k+1]
            n=(mat.to_3x3()@poly.normal).normalized()
            c=5 if red else (2 if ob.get('组别')=='黄杨' else 0)
            for j in range(3):
                t=rng.random()*math.tau+j*2.1
                ax=(n*rr(.36,1.19)+Vector((math.cos(t),math.sin(t),rr(-.11,1.32)))).normalized()
                w=ax.cross(Vector((0,0,1))).normalized()
                size=rr(.043,.128)*(.68 if red or pot else 1.)
                color=c+rng.randrange(3)
                if pot and rng.random()<.142:color=rng.choice([8,9,10])
                st=len(vv)
                vv.extend((tuple(q),tuple(q+size*(ax*.54+w*.31)),tuple(q+ax*size),tuple(q+size*(ax*.47-w*.27))))
                ff.append([st,st+1,st+2,st+3]);cc.append(color)
 me=bpy.data.meshes.new('临时枝叶');me.from_pydata(vv,[],ff);me.update()
 ob=bpy.data.objects.new('临时枝叶',me);s.collection.objects.link(ob)
 for col in [(.051,.072,.023),(.085,.124,.033),(.133,.168,.045),(.175,.245,.063),(.211,.281,.082),(.075,.027,.033),(.121,.046,.045),(.188,.099,.041),(.69,.26,.13),(.94,.75,.492),(.661,.432,.046)]:
    m=bpy.data.materials.new('试叶');m.use_nodes=True;a=m.node_tree.nodes.get('Principled BSDF');a.inputs[0].default_value=(*col,1);a.inputs['Roughness'].default_value=.65
    me.materials.append(m)
 me.polygons.foreach_set('material_index',cc)
foliage()
