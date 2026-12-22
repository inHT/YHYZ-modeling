"""沿用第三阶段原有测线，并记录一次本机工作台复渲的进程内存。"""
import bpy,sys,time,json,ctypes
from pathlib import Path
from mathutils import Vector
p=Path(__file__).resolve().parents[1];e=p/'Evidence';wings=p.parent/'T04'
last=p.parents[1]/'03_Main_Structure'
Z,name=sys.argv[-2:];folder=p.parent/Z;e=folder/'Evidence'
path=p.parents[1]/'真实校园建筑项目.blend' if name=='root' else folder/(name+'.blend')
tag='regression' if name=='root' else 'checkreg'
bpy.ops.wm.open_mainfile(filepath=str(path),use_scripts=False)
s=bpy.context.scene
dg=bpy.context.evaluated_depsgraph_get()
import hashlib
exec((p.parent/'G01/Scripts/grid.py').read_text('utf-8-sig'))
r={'sha':hashlib.sha256(path.read_bytes()).hexdigest()}
assert r['sha']==json.loads((e/'verified.json').read_text('utf8'))['sha']
src=(last/'Scripts/verify.py').read_text('utf8')
# 从 03 阶段的空院变为有局部构筑物。保留原测点并改核相应屋面，另测露天位置。
src=src.replace("y*.73,.1,1,None)","y*.73,.1,1,3.173575 if y==7 else None)")
# 三阶段南侧暂定车口现已按原模重定。保留三个老点，另加验新车道中线。
src=src.replace("x,-49*.73,.1,1,4.60","x,-49*.73,.1,1,.30")
exec(src[src.index('def hit('):src.index('s.render.filepath=')])
before=json.loads((last/'Evidence/root.json').read_text('utf8'))['rays']
r['回测数']=len(r['rays'])
r['高度变化']={k:v for k,v in r['rays'].items() if v[0]!=before[k][0]}
print('开始旧区复测',flush=True)
assert set(r['高度变化'])=={'庭院7','南过车口-42.8','南过车口-40.88','南过车口-38.94'} and '夹胶板' in r['高度变化']['庭院7'][1] and len(r['rays'])==len(before)
assert all('下路踏步' in v[1] for k,v in r['高度变化'].items() if k.startswith('南过'))
r['现车道']={str(xx):hit(xx,-43.5*.73,.1,1) for xx in (-42.8,-40.88,-38.94)}
assert all(v[0]>=4.60 and v[1].startswith('S04_') for v in r['现车道'].values()),r['现车道']
# 原 T06 的各项复测，包括从 T01 西梯穿过的接口。
previous=p.parent/'T06'
v=(previous/'Scripts/verify.py').read_text('utf8')
v=v.replace("test('露天院',-10,y,.1,None,1)","test('露天院',-10,y,.1,{5:3.295075,44:.138,80:None}[y],1)")
# 西侧原入口地面测点恰处在中心拼缝，标高为砂浆顶 +6 mm。原踏级高程沿用。
v=v.replace("test('三级踏步',x+sg*dx,y,1,z)","test('三级踏步',x+sg*dx,y,1,.006 if abs(x+sg*dx+60.45)<.0001 and y==44.53 else z)")
import textwrap
data={}
exec(textwrap.dedent(v[v.index(' tests=[];bad=[]'):v.index(' print(\'区域范围')]))
assert not data['obstructions'] and not data['verticalIssues']
prior=json.loads((previous/'Evidence/root.json').read_text('utf8'))
r['西廊投点变更']=[]
assert len(data['tests'])==len(prior['tests']) and data['passage']==prior['passage']
for aa,bb in zip(data['tests'],prior['tests']):
    if aa!=bb:
        r['西廊投点变更'].append([aa,bb])
        if bb==['三级踏步',-60.45,44.53,1,-1,0,0.,'G02_F00_前庭平台']:
            assert aa==['三级踏步',-60.45,44.53,1,-1,.006,.006,'G02_PV_灰缝承托']
            r['前庭地坪复测']=[bb,aa]
            continue
        assert aa[:5]==bb[:5] and aa[7].startswith('T07_') and (aa[0]=='露天院' or aa[5:7]==bb[5:7]),(aa,bb)
assert '前庭地坪复测' in r
r['T06回测']=len(data['tests'])+len(data['passage'])
# 按原代码复跑 T01 的实际入口、梯间与接廊测线。
import numpy as np
prev1=p.parent/'T01'
v=(prev1/'Scripts/V03/verify.py').read_text('utf8')
data={}
diff=json.loads((prev1/'Evidence/V03/delta.json').read_text('utf8'))
items=[ob for ob in s.objects if ob.get('区域')=='T01']
exec(textwrap.dedent(v[v.index(' tests=[];bad=[]'):v.index(" print('区域范围")]))
prior=json.loads((prev1/'Evidence/V03/root.json').read_text('utf8'))
assert not data['obstructions'] and not data['verticalIssues']
for key in ['tests','passage','west','glazing','headroom','门组']:
    assert json.loads(json.dumps(data[key]))==prior[key],key
r['T01回测']=data['checks']
r['T01西梯']=len(data['west'])
# 保留车道测线的位置与距离。原来的厚板已分为边梁和楼板。
import collections
t5=p.parent/'T05'
items=[ob for ob in s.objects if ob.get('区域')=='T05'];data={}
rt=(t5/'Scripts/V02/routes.py').read_text('utf-8-sig').replace("e/'layout.json'","t5/'Evidence/V02/layout.json'")
rt=rt.replace("up,6.,'跨路桥面',4.75","up,6.,'边梁',4.75")
# 接楼完成后，翼楼板和檐底衬条与 T01 同型。沿原测线分别测衬底和主体板底。
rt=rt.replace("i==0 and (y<-21.17 or y>-6.57)","(y<a+.86 or y>b-.86)").replace("T0%d_RF_长翼坡屋面","T0%d_RF_单坡屋面")
rt=rt.replace("'庭院' if not h","'墙脚通边石' if not h")
exec(rt)
assert not data['errors'],data['errors'][:3]
assert all(a[6].startswith('C04_') for a in data['rays'] if a[0]=='车道净空')
r['T05回测']=len(data['rays'])+len(data['stairs'])+len(data['bridge'])
r['T05车道']=sum(a[0]=='车道净空' for a in data['rays'])
print('T05 结束',flush=True)
c4=p.parent/'C04'
def rerun(path,variables):
    env=dict(globals());env.update(variables);env['data']={}
    exec(path.read_text('utf-8-sig'),env)
    return env['data']
v4=rerun(c4/'Scripts/routes.py',dict(e=c4/'Evidence'))
assert not v4['errors'],v4['errors'][:3]
r['C04回测']=len(v4['rays'])
# 直接在最终根工程上重跑三翼测线和 225 个分间墙定位点。
print('C04 结束',flush=True)
for wing in ['T04','T03','T02']:
    print(wing,flush=True)
    ep=wings/'Evidence/V02' if wing=='T04' else p.parent/wing/'Evidence'
    v=json.loads((ep/'verified.json').read_text('utf8'))
    its=[o for o in s.objects if o.type=='MESH' and o.get('区域')==wing]
    new=rerun((wings/'Scripts/V02/routes.py' if wing=='T04' else wings/'Scripts/routes.py'),dict(e=ep,q=wing,items=its,dy=v['Y平移']))
    assert not new['obstructions'] and not new['verticalIssues'],(wing,new['verticalIssues'][:2],new['obstructions'][:2])
    assert len(its)==v['图层'][wing+' · 单区检查'] and len(new['west'])==len(v['west']) and new['checks']==v['checks']
    planes=json.loads((ep/'planes.json').read_text('utf8'))['分间墙']
    for i,j,x,y,z,name0,pos in planes:
        hit,pt,_,_,obj,_=s.ray_cast(dg,Vector((x+.41,y+v['Y平移'],z)),Vector((-1,0,0)),distance=.40)
        assert hit and obj.name==name0 and abs(pos-pt.x)<.0001,(wing,name0)
    r[wing+'回测']=new['checks']+len(new['west'])+len(planes)
print('复测 F01',flush=True)
f01=p.parent/'F01'
v0=rerun(f01/'Scripts/routes.py',dict(e=f01/'Evidence'))
assert not v0['errors'] and len(v0['rays'])==4978
r['F01回测']=len(v0['rays'])
print('重测三院',flush=True)
old7=rerun(p.parent/'T07/Scripts/raytest.py',dict(e=p.parent/'T07/Evidence'))
assert not old7['errors'] and len(old7['rays'])==11588
r['T07回测']=len(old7['rays'])
print('重测主门',flush=True)
gate=rerun(p.parent/'G01/Scripts/raytest.py',dict(e=p.parent/'G01/Evidence'))
assert not gate['errors'] and len(gate['rays'])==6827,gate['errors'][:3]
r['G01回测']=len(gate['rays'])
for prezone in ['L01','L02']:
 sub=p.parent/prezone/'Evidence'
 first=rerun(p.parent/'L01/Scripts/raytest.py',dict(e=sub,Z=prezone))
 assert not first['errors'],first['errors'][:3]
 assert first['by']==json.loads((sub/'verified.json').read_text('utf8'))['by']
 r[prezone+'回测']=len(first['rays'])
front=rerun(p.parent/'G02/Scripts/raytest.py',dict(e=p.parent/'G02/Evidence',Z='G02'))
assert not front['errors'] and len(front['rays'])==16518
r['G02回测']=len(front['rays'])
print('复测南折廊',Z,flush=True)
r['相接处等距命中']=[]
def double_hit(x,y):
    from mathutils.bvhtree import BVHTree
    assert x[:5]==y[:5] and x[7:]==y[7:] and x[6] is not None and y[6] is not None and abs(x[6]-y[6])<.00001,(x,y)
    assert x[7] in x[5] and x[7] in y[5] and x[5].split('_')[0]==y[5].split('_')[0],(x,y)
    pt=Vector(x[1:4])+Vector(x[4])*x[6]
    offsets=[]
    for key in [x[5],y[5]]:
        ob=bpy.context.scene.objects[key]
        mesh=BVHTree.FromObject(ob,dg)
        hit=mesh.find_nearest(ob.matrix_world.inverted()@pt)
        off=(ob.matrix_world@hit[0]-pt).length
        assert off<.00003,(x,y,key,off)
        offsets.append(off)
    r['相接处等距命中'].append([x,y,offsets])
for q in ['S04','S01','S02','S03']:
    sub=p.parent/q/'Evidence'
    script=p.parent/('S04' if q=='S04' else 'S01')/'Scripts/raytest.py'
    my=rerun(script,dict(e=sub,Z=q))
    check=json.loads((sub/'verified.json').read_text('utf8'))
    assert not my['errors'] and my['by']==check['by'],(q,my['errors'][:5])
    assert len(my['rays'])==len(check['rays'])
    for x,y in zip(my['rays'],check['rays']):
        if x[5]!=y[5]:double_hit(x,y)
        else:assert x[:6]==y[:6] and (x[6]==y[6] or abs(x[6]-y[6])<.00001),(x,y)
    r[q+'回测']=len(my['rays']);r[q+'分组']=my['by']
r['总计']=sum(v for k,v in r.items() if k.endswith('回测') or k in ('T01西梯','回测数'))
assert r['总计']==95494+sum(r[q+'回测'] for q in ('S01','S02','S03'))
r['原生调用']=[s.n,s.ties,s.fallback]
s=s.sc
if name!='root':
    (e/(tag+'.json')).write_text(json.dumps(r,ensure_ascii=False,indent=1),'utf8')
    print('综合复查通过',r['总计'])
    raise SystemExit(0)
s.render.filepath=str(e/(tag+'.png'))
t=time.perf_counter()
bpy.ops.render.render(write_still=True)
r['工作台复渲秒']=round(time.perf_counter()-t,3)
class Counters(ctypes.Structure):
 _fields_=[('size',ctypes.c_ulong),('faults',ctypes.c_ulong),('peak',ctypes.c_size_t),('other',ctypes.c_size_t*7)]
info=Counters();info.size=ctypes.sizeof(info)
assert ctypes.windll.psapi.GetProcessMemoryInfo(ctypes.c_void_p(-1),ctypes.byref(info),info.size)
r['峰值工作集MiB']=round(info.peak/(1024*1024),1)
print({k:v for k,v in r.items() if k!='rays'})
(e/(tag+'.json')).write_text(json.dumps(r,ensure_ascii=False,indent=1),'utf8')
