"""试光用落叶小乔木及常绿树，按实际种植穴中心复用网格。仅加入渲染进程。"""
import json,random,math
from mathutils import Vector
pl=json.loads((p/'Evidence/layout.json').read_text('utf8'))
def swatch(n,rgb):
 m=bpy.data.materials.new(n);m.use_nodes=True;a=m.node_tree.nodes.get('Principled BSDF')
 a.inputs[0].default_value=(*rgb,1);a.inputs['Roughness'].default_value=.83
 if '叶' in n:
    a.inputs['Subsurface Weight'].default_value=.105
    a.inputs['Subsurface Scale'].default_value=.005
 return m
colors=[swatch('树皮',(.105,.080,.064)),swatch('暗叶',(.064,.123,.027)),swatch('绿叶',(.14,.219,.053)),swatch('梢叶',(.249,.326,.076)),swatch('枝皮',(.139,.116,.092))]
def sapling(num):
 rng=random.Random(374+num);r=rng.uniform
 vv=[];ff=[];cc=[]
 def axis(t):
    u=t.orthogonal().normalized();return u,t.cross(u).normalized()
 def twig(start,end,rad,r2):
    a=(end-start).normalized();u,v=axis(a);N=6 if rad<.026 else 10
    k=len(vv)
    for l1,rr in [(start,rad),(end,r2)]:
        for x0 in range(N):
            t=x0*math.tau/N;vv.append(tuple(l1+(math.cos(t)*u+math.sin(t)*v)*rr))
    for i0 in range(N):
        q=(i0+1)%N
        ff.append((k+i0,k+q,k+q+N,k+i0+N));cc.append(0 if rad>.016 else 4)
 def leaf(x,t):
    d=(t*.21+Vector((r(-1,1),r(-1,1),r(-.81,.79)))).normalized();u,v=axis(d)
    ang=r(-2.3,2.3);w=(u*math.sin(ang)+v*math.cos(ang))*r(.024,.053);l0=d*r(.12,.225)
    k=len(vv);vv.extend([tuple(x),tuple(x+l0*.43+w),tuple(x+l0-Vector((0,0,.032))),tuple(x+l0*.43-w)])
    ff.append((k,k+1,k+2,k+3));cc.append(rng.choice([1,1,2,2,2,3]))
 def spray(p0,d0,ln,rad,dep):
    d0=d0.normalized();q=p0
    for j0 in range(3):
        d0=(d0+Vector((r(-.24,.24),r(-.24,.24),r(-.07,.23)))).normalized()
        n=q+ln/3*d0
        twig(q,n,rad*(1-.22*j0),rad*(.78-.22*j0))
        if dep>0:
            u,v=axis(d0);t=r(0,6.28)
            spray(n,d0*.64+u*math.cos(t)+v*math.sin(t)+Vector((0,0,.33)),ln*r(.48,.71),rad*.473,dep-1)
        elif num!=0:
            for lm in range(8 if num==1 else 6):leaf(q.lerp(n,r(.05,1)),d0)
        q=n
 base=Vector((0,0,-.022));theta=r(0,6)
 for jj in range(14):
    end=base+Vector((r(-.079,.081),r(-.085,.085),.371))
    twig(base,end,.083-jj*.0048,.083-(jj+1)*.0048)
    if jj>=4:
        theta+=2.37
        spray(end,Vector((math.sin(theta),math.cos(theta),r(.28,1.18))),r(1.05,1.83)*(1.-.058*(jj-4)),.038-jj*.0017,3)
    base=end
 m=bpy.data.meshes.new('树形参考'+str(num));m.from_pydata(vv,[],ff);m.update()
 for col in colors:m.materials.append(col)
 m.polygons.foreach_set('material_index',cc)
 return m
tree=[sapling(i) for i in range(3)];rnd=random.Random(2611)
for n,(zone,x,y,rad) in enumerate(pl['树池']):
 t=0 if (zone==2 and n%3!=0) or (n%6==0) else 1+n%2
 obj=bpy.data.objects.new('临时树',tree[t]);s.collection.objects.link(obj);obj.location=(x,y,0)
 obj.rotation_euler[2]=rnd.uniform(-3.14,3.14);h0=rnd.uniform(.79,1.17);obj.scale=(h0,h0,h0)
