"""沿用第三阶段原有测线，并记录一次本机工作台复渲的进程内存。"""
import bpy,sys,time,json,ctypes
from pathlib import Path
from mathutils import Vector
p=Path(__file__).resolve().parents[2];e=p/'Evidence/V02'
last=p.parents[1]/'03_Main_Structure'
bpy.ops.wm.open_mainfile(filepath=str(p.parents[1]/'真实校园建筑项目.blend'),use_scripts=False)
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
s.render.filepath=str(e/'regression.png')
t=time.perf_counter()
bpy.ops.render.render(write_still=True)
r['工作台复渲秒']=round(time.perf_counter()-t,3)
class Counters(ctypes.Structure):
 _fields_=[('size',ctypes.c_ulong),('faults',ctypes.c_ulong),('peak',ctypes.c_size_t),('other',ctypes.c_size_t*7)]
info=Counters();info.size=ctypes.sizeof(info)
assert ctypes.windll.psapi.GetProcessMemoryInfo(ctypes.c_void_p(-1),ctypes.byref(info),info.size)
r['峰值工作集MiB']=round(info.peak/(1024*1024),1)
print({k:v for k,v in r.items() if k!='rays'})
(e/'regression.json').write_text(json.dumps(r,ensure_ascii=False,indent=1),'utf8')
