"""沿用第三阶段原有测线，并记录一次本机工作台复渲的进程内存。"""
import bpy,sys,time,json,ctypes
from pathlib import Path
from mathutils import Vector
p=Path(__file__).resolve().parents[1];e=p/'Evidence'
last=p.parents[1]/'03_Main_Structure'
name=sys.argv[-1]
path=p.parents[1]/'真实校园建筑项目.blend' if name=='root' else p/(name+'.blend')
tag='regression' if name=='root' else 'checkreg'
bpy.ops.wm.open_mainfile(filepath=str(path),use_scripts=False)
s=bpy.context.scene
dg=bpy.context.evaluated_depsgraph_get()
r={}
src=(last/'Scripts/verify.py').read_text('utf8')
exec(src[src.index('def hit('):src.index('s.render.filepath=')])
before=json.loads((last/'Evidence/root.json').read_text('utf8'))['rays']
r['回测数']=len(r['rays'])
r['高度变化']={k:v for k,v in r['rays'].items() if v[0]!=before[k][0]}
assert not r['高度变化'] and len(r['rays'])==len(before)
# 原 T06 的各项复测，包括从 T01 西梯穿过的接口。
previous=p.parent/'T06'
v=(previous/'Scripts/verify.py').read_text('utf8')
import textwrap
data={}
exec(textwrap.dedent(v[v.index(' tests=[];bad=[]'):v.index(' print(\'区域范围')]))
assert not data['obstructions'] and not data['verticalIssues']
prior=json.loads((previous/'Evidence/root.json').read_text('utf8'))
assert data['tests']==prior['tests'] and data['passage']==prior['passage']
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
exec(rt)
assert not data['errors'],data['errors'][:3]
assert all(a[6].startswith('C04_') for a in data['rays'] if a[0]=='车道净空')
r['T05回测']=len(data['rays'])+len(data['stairs'])+len(data['bridge'])
r['T05车道']=sum(a[0]=='车道净空' for a in data['rays'])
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
