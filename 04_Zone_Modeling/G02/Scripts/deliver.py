"""核对当前根文件，保留最新的云盘记录，只更新本次本地交接。"""
from base import *
import re
h=rd(e/'checks.json')
digest=h['SHA256'];old=sha(prev)
assert digest==sha(src)==sha(cp) and sha(b/'L02_v01.blend')==old
assert h['计入已建区']==74908 and h['预览']==40 and (p/'G02_Progress_Report.md').exists()
def replace(t,a,y):
 assert t.count(a)==1,a
 return t.replace(a,y)
def links(t,base):
 for part in re.findall(r'\]\(([^)]+)\)',t):
    if not part.startswith(('http','#')):assert (base/part).exists(),part
files=[r/'Project_Status.md',r/'README.md',r/'02_Architecture_Bible/Building_Design_Table.md',r/'Archive_Index.md']
current={f:read(f) for f in files}
st,readme,design,archive=[current[f] for f in files]
assert 'G02 · 前庭已保存' in st
old_st=read(b/'Project_Status.md')
assert st.split('## L01、L02 已确认归档')[1].strip()==old_st.split('## 当前交接 · 立春图书馆 L01 与 L02')[1].strip()
# 只替换本次交接段，保留各版历史。
head=f"""# 学校建筑现实化项目进度

更新于 2026-12-21。第四阶段已完成 **13 / 32 区**。T06、T01、T05、C04、T04、T03、T02、F01、T07、G01、L01、L02 已确认。**G02 轴线前庭 v01 待确认**，其余 19 区未开始分区建模。

## 当前交接 · G02 轴线前庭

[主工程](真实校园建筑项目.blend) · [独立检查点](04_Zone_Modeling/G02/{cp.name}) · [分区报告](04_Zone_Modeling/G02/G02_Progress_Report.md) · [开工前 L02](04_Zone_Modeling/G02/Backup/L02_v01.blend) · [检查汇总](04_Zone_Modeling/G02/Evidence/checks.json)

![轴线前庭](04_Zone_Modeling/G02/Evidence/前庭总览.jpg)

[40 张预览](04_Zone_Modeling/G02/Evidence/审阅索引.jpg) · [现场对照](04_Zone_Modeling/G02/Evidence/实景对读.jpg) · [步行和夜景](04_Zone_Modeling/G02/Evidence/步行与日夜.jpg) · [构造近景](04_Zone_Modeling/G02/Evidence/构造近景.jpg) · [前后对照](04_Zone_Modeling/G02/Evidence/建模前后.jpg)

- 斜铺从 G01 门后转到 L01 与 T06 之间，中轴留空 12 m。完成 16 座树池、24 根景柱、双亭、4 组展窗、7 处种植岛、星带花槽与沟篦，向北预留 C01 转向。4 件原场地构件原位保留。
- 重开主工程和独立版。根文件与独立版 SHA-256 同为 `{digest}`。新增 1,157 个网格对象，按「G02 · 单区检查」隔离。修正亭扣、雨管、北园树杈及 T07 可见性。区外 18,660 个对象的指纹无变动，13 个既有隔离层网格集合不变。
- [全区回测](04_Zone_Modeling/G02/Evidence/regression.json) 74,908 项通过，其中本区 16,518 条，另有 [9,416 条步行测线](04_Zone_Modeling/G02/Evidence/walk.json)通过。对比独立版，主工程工作台复渲有 20 个像素差异，中心射线落在 T05 背景，详见[差异记录](04_Zone_Modeling/G02/Evidence/reopen_pixels.json)。
- 题字与挂幅位置、绿化和亭顶细节为推定，展窗内容占位，临时试光、细叶与材质仅供观察。等待用户确认，建议下一分区为 **S04 南折廊**，未开工。

## L01、L02 立春图书馆 v01 确认归档

"""
links(head,r)
hist=st.split('## L01、L02 已确认归档')[1].lstrip()
hist=replace(hist,'[主工程，已合并两区](真实校园建筑项目.blend)','[确认时的主工程](04_Zone_Modeling/G02/Backup/L02_v01.blend)')
hist=hist.replace('L02 与根工程字节相同','L02 与确认时的根工程字节相同').replace('根工程复测主体和已建分区 58,390','当时根工程复测主体和已建分区 58,390')
hist=re.sub(r'- 暂停等待用户确认。建议下一分区为 \*\*G02[^\n]+','- 用户已确认 L01、L02，并指定 G02。',hist)
hist=hist.replace('G02 未建。前庭接入时参考','此处记录 G01 交接时的状态。G02 已在 v01 接入，参考').replace('原 G02 前庭仍未建模。','T07 确认时前庭尚未建模，现已接入并保留孔口。')
hist=replace(hist,'G01 已确认 → L01、L02 待确认 → G02|先核对景与两馆高差，再定前庭','G01、L01、L02 已确认 → G02 待确认|门后、两馆和教学阶前接口已核')
hist=replace(hist,'G01 临街主门已确认，L01、L02 待确认，建议下一分区为 G02 轴线前庭。','G01、L01、L02 已确认，G02 前庭待确认。下一建议为 S04 南折廊，尚未启动。')
status=head+hist
readme=replace(readme,'12 / 32 区，其中 10 区已确认，2 区待确认','13 / 32 区，其中 12 区已确认，1 区待确认')
readme=replace(readme,'L01 与 L02 v01 待确认','L01 与 L02 v01 已确认，G02 v01 待确认')
readme=readme.replace('均待确认。可看[两馆总览]','均已确认。可看[两馆总览]').replace('例如「立春图书馆','例如「G02 · 单区检查」「立春图书馆').replace('    └── L02/','    ├── L02/\n    └── G02/')
add='[G02 轴线前庭 v01](04_Zone_Modeling/G02/G02_Progress_Report.md) 已完成，待确认。可查看[轴线前庭](04_Zone_Modeling/G02/Evidence/前庭总览.jpg)、[实景对读](04_Zone_Modeling/G02/Evidence/实景对读.jpg)、[步行与日夜](04_Zone_Modeling/G02/Evidence/步行与日夜.jpg)和[40 张预览索引](04_Zone_Modeling/G02/Evidence/审阅索引.jpg)。'
links(add,r)
readme=replace(readme,'低厅功能和座席数是建模推定。','低厅功能和座席数是建模推定。\n\n'+add)
design=replace(design,'立春图书馆 L01、L02 v01（2026-12-21，待确认）','立春图书馆 L01、L02 v01（2026-12-21，已确认）')
design=replace(design,'景柱数量及字位待核','按原模型采用 24 根景柱，部分题字位置推定')
annex="""**轴线前庭 G02 v01（2026-12-21，待确认）**　[分区记录](../04_Zone_Modeling/G02/G02_Progress_Report.md)和[接口图](../04_Zone_Modeling/G02/Evidence/铺装与接口.jpg)。主轴 Y = 44.53 m，净留 12 m。24 根景柱顶高 +3.72 m，16 处树池四面坐凳，双亭薄顶向背沟找坡。斜入口沿 G01 接头局部扩至原区框外。仅在原控制板上加 +6 mm 灰缝和 +12 mm 石面层，原坡、阶、T07 底托和井孔保留。北向通路止于本区，C01 尚未深化。亭顶、景柱字位、树种和公告内容待核。"""
links(annex,files[2].parent)
design=design.rstrip()+'\n\n'+annex+'\n'
# 同时段已有独立的云盘记录，保持已有清单，新增本地版本的校验值。
backup(files[3],b/'Archive_Index_交接前.md')
rows=[f'| `真实校园建筑项目.blend` | `{digest}` |',f'| `04_Zone_Modeling/G02/{cp.name}` 与 `G02/Backup/04_精修.blend` | 同上 |']
for tag in ['03_树阵与绿岛','02_双亭与雕塑']:
 f=b/(tag+'.blend');sha0=sha(f);assert sha0==rd(e/(tag+'.json'))['sha']
 rows.append(f'| `04_Zone_Modeling/G02/Backup/{f.name}` | `{sha0}` |')
rows.append(f'| `04_Zone_Modeling/L02/{prev.name}` 与 `L02/Backup/04_两馆完稿.blend` | `{old}` |')
archive=replace(archive,f'| `真实校园建筑项目.blend` | `{old}` |\n| `04_Zone_Modeling/L02/{prev.name}` 与 `L02/Backup/04_两馆完稿.blend` | 同上 |','\n'.join(rows))
archive=replace(archive,'## 本地仍保留','## 本地仍保留\n\nG02 交接补记。本轮新增 02 至 04 节点及 v01 独立检查点仅核验本地版本，未执行上传。既有云盘记录见下表相应条目。')
archive=archive.replace('G02 尚未确认，没有独立检查点。','G02 v01 独立检查点已在本机保存，待用户确认。此前云盘清单只记录开工备份和 01 节点，本轮未上传 v01。')
for f in files:assert current[f]==read(f),f
for f,t in zip(files,[status,readme,design,archive]):
 tmp=f.with_suffix('.G02.tmp');assert not tmp.exists()
 tmp.write_text(t,'utf8');tmp.replace(f)
 assert read(f)==t
 print('已核对',f.name,len(t))
