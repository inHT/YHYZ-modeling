"""写入本区交接说明，仅引用经过开卷、渲染与回测的版本。"""
from base import *
from urllib.parse import unquote
import re
c=rd(e/'checks.json')
assert c['SHA256']==sha(src)==sha(cp) and c['汇总']['总计']==45172
def read(f):return f.read_text('utf-8-sig')
def once(t,a,u):
 assert t.count(a)==1,a
 return t.replace(a,u,1)
report=p/'T07_Progress_Report.md';status=r/'Project_Status.md';md=r/'README.md';tb=r/'02_Architecture_Bible/Building_Design_Table.md';archive=r/'Archive_Index.md'
names=sorted((p/'Preview').glob('*.png'));assert len(names)==40
links='\n\n'.join(' · '.join(f'[{k.stem}](Preview/{k.name})' for k in names[i:i+4]) for i in range(0,40,4))
body=f"""# T07 三院 · v01

2026-12-20　第四阶段 · 第九区　已建模、检查和修复，等待确认

[主工程](../../真实校园建筑项目.blend) · [本机独立检查点](Project_Building_Zone_T07_v01.blend) · [开工前 F01 v01](Backup/F01_v01.blend) · [项目状态](../../Project_Status.md)

![三院总览](Evidence/三院总览.jpg)

[实景对读](Evidence/实景对读.jpg) · [同机位建模前后](Evidence/建模前后.jpg) · [九处院口实测](Evidence/九口实测.jpg) · [下行梯及两跑剖面](Evidence/南院下行梯.jpg) · [40 图审阅索引](Evidence/审阅索引.jpg)

## 打开工程与核对位置

使用 Blender 5.0.1。默认机位为 Z07_01_中院东望。ViewLayer 可对照教学楼、东西廊和院地。选「T07 · 单区检查」可隔离 557 个网格对象。转到「T07 · 三座庭院」分别展开 C1–3 园路、L1–3 池沿与坐具、R1 玻璃棚、S1 下行梯、W1 弧屏和 G3 格栅架。「T07 · 联检」内有 40 台相机，先看 02、03 和 24，再看 11–13、28–36、37。

保留活动校园、原始隐藏参照和先前各区检查层。主工程、独立检查点和[精修备份](Backup/04_三院精修.blend)均为 {c['字节']:,} 字节，SHA-256 为 `{c['SHA256']}`。底稿和[已确认 F01](../F01/Project_Building_Zone_F01_v01.blend)同版，保留 [中北院](Backup/01_中北院.blend)、[初装](Backup/02_三院初装.blend)、[井口联接](Backup/03_井口联接.blend) 三份过程文件供追溯。初装中的旧底托遮挡问题已在后续节点修复。

## 实景、原模型与设计取舍

依据[建筑规范](../../02_Architecture_Bible/Architecture_Bible.md)、[设计表](../../02_Architecture_Bible/Building_Design_Table.md)、[区域图](../../01_Building_Analysis/Building_Zone_Map.md)、[调查报告](../../01_Building_Analysis/Building_Analysis_Report.md)、[主体报告](../../03_Main_Structure/Structure_Progress_Report.md)和[实景索引](../../01_Building_Analysis/Photo_Index.md)。打开主工程读取分块原参照的 {c['原始分块局部面']:,} 个局部面，另在分材质原文件中查验院地与地下阶梯，保留[地表记录](Evidence/blocks.json)和[地下记录](Evidence/below.json)。分材质源文件由较新版本 Blender 写入，本次仅只读核对，未回存。三份原始文件校验值未变。

按 +Y 为图面北、+X 为东、0.73 m/BU 平面比例定位。三院地面 0.00 m，沿用 T06 西侧下阶、T05 东侧下阶及 T02–04 南口踏步，翼楼首层 +0.45 m。P004 由西看东，左北右南。西侧环廊和椭圆采光中庭归 T06，未增设第四座院子。

|位置与边界（米）|照片及原模型支持的特征|已实施与推定内容|
|---|---|---|
|南院 X −37.96…13.14，Y −6.57…17.52|[P004 局部](Evidence/P004_南院定位.png)可见灰顶和深色围合。原模型同址有玻璃顶、木屏、梯级、下层地面。用户确认建地下折返梯|主道从屏北绕行，南侧支路通梯口。曲屏约 34.50 m，28 跨，224 片。钢玻璃棚 30 块分格，东侧檐沟收水。屏高、节点和柱距为推定|
|中院 X −29.20…13.14，Y 32.12…55.48|P004、P029 的中央草坪、侧向铺地、两道长线嵌条、灰石坐沿及低矮百叶小品|西侧避开环廊。草坪两端收窄，四组条凳、矮灯、树穴、沿墙种植面分开建模。百叶台只按可见轮廓建模，未推定设备用途|
|北院 X −37.96…13.14，Y 70.08…94.90|P004 绿地回路，原模型西北有格架、步石及低台。P008 为类似构造参照，照片所在院落未独立证实|按用户确认只建一处开敞格栅架、八块汀步、四组座凳和一张桌。环路与步石支线分开，架体另有铺装入口。木条间距和桌椅排法按原模型推定|

南院首跑向北，折返向南。相对 MC 院地 −42 BU，低位地面为 −49 BU。按项目竖向比例取总落差 4.55 m，现实化为 26 个 175 mm 高差，每跑 12 级 295 mm 踏面，半层取等分 −2.275 m。原模型中间平台约 −46 BU，未直接照搬方块梯级。设挡墙、中隔、扶手、踏面止滑、平台墙灯、井口玻璃防护及底层门。门后空间与功能无本区证据，止于下层门口，未延展车库。详见[首跑实剖](Evidence/剖实1.png)和[次跑实剖](Evidence/剖实2.png)。

## 构件复用与边界

- 原 T07 仅有三块控制板。保留三座院子的既有边界、高程和 160 mm 地面构造厚度，在板内分出找平层、面层、边带与排水。沿用第三阶段闭合截面、C04 与 F01 杆件方法、链接网格缓存、T04 至 F01 的分区复测方法。共 348 份网格数据，249 个对象共用网格，130 个倒角修改器可保留编辑。
- M11 以 900 × 600 mm 分仓，中院按 P029 对分成 900 × 300 mm，留 5 mm 缝。实铺 3,410 块含裁切，分为铺石带管理。M03 灰石用于坐沿、树穴和收边。设 27 个树穴、22 盏低灯、6 条线性边沟和三处踏步口细篦。铺装与种植层平面核算每院拼合差小于 0.00002 ㎡，重合差小于 0.00005 ㎡。
- **唯一跨区修改**为第三阶段的全校共用底托 G02_F00_场地底托。原网格贯穿下行梯，按井壁外轮廓 X −10.025…−5.305、Y −0.16…7.89 局部开孔 37.996 ㎡。保留原对象、外周和其他孔。平面布尔复算洞外对称差为 0，重开后顶点与设计偏差不超过 0.012 mm。其余 16,161 个区外对象指纹一致。八个已确认建筑区未改。未开展 G02 前庭建模。
- 后续若通过脚本重组全校，按 [T07 清单](Evidence/parts.json)替换三块旧院地，并同时应用[共用底托开孔清单](Evidence/interface.json)。不能叠回完整旧底托。可直接从当前工程接续，不必重装。脚本包括[放样](Scripts/build.py)、[院地](Scripts/terrain.py)、[坐沿与灯](Scripts/fittings.py)、[下行梯](Scripts/entrance.py)、[北院架体](Scripts/pergola.py)、[共用接口](Scripts/aperture.py)及[装配](Scripts/assemble.py)。

## 问题与复核

1. 初轮树穴越过中院池边、北院第一块汀步压住回路。调整树穴和汀步起点，完成平面包含与路径检查。南院一处树圈与曲屏柱脚相交，已移开。
2. 首次装配中曲屏直梁与弧线存在偏差，8 个挂件未接触。改为同弧放样，逐段校核挂件。清除百叶角柱、墙裙、凳托相交和弯道裁砖侵入镶边的情况。
3. 初装渲染实际看到底托挡住首跑。开孔后重新检查 24 级踏面、两段井道净空、半层及底部落脚面。将踏步前排水开槽收至 9 mm，并补齐跨缝细篦。原教学翼止口比楼面高 3 mm，按既有实测保留。铺面分开抽检，避免坐凳脚与砖面齐平时误识别。
4. 正背、左右、顶视、轴测、俯剖、连接近景及实景对读均已复查。调整中院视平线，给梯井制作两张实体截面图，区分前景断口和后面的墙面。单区图不含其他建筑，主场景保留九口上下游关系。

|实测项目|结果|
|---|---|
|Blender 求值几何|557 个网格对象、6,280 个连通实体、95,230 个基础面、134,697 个求值面。开边或绕序异常、孤点、退化面、非正体积、悬空及资源缺失均为 0|
|分层截面|17,287 对候选中 1,158 对为挂件、栏夹、扶手、斜撑、管箍和沟托等有意连接，无未分类或跨区冲突。该项为分层抽样|
|T07 测线|11,588 项通过，含九口标高与净空 1,170 项，路径承托与净空 4,428 项，铺石面 4,656 项，另查边沟、树穴、矮灯、坐沿、雨棚、格架和下行梯|
|校园回测|含 T07 共 45,172 项通过。旧空院测线保留原坐标，依据已建成的玻璃棚、百叶台及院边石核对命中对象。另有三条新测线核对主要露天带|
|工程复渲|在精修备份、独立检查点和当前主工程重开默认机位，2,640 × 1,560 工作台图 RGB 像素完全一致|

[检查摘要](Evidence/checks.json) · [单区明细](Evidence/verified.json) · [网格记录](Evidence/verified.csv) · [根工程回测](Evidence/regression.json) · [相交明细](Evidence/finalcontact.json) · [路径及模块定位](Evidence/layout.json) · [出图清单](Evidence/preview.csv) · [复核脚本](Scripts/verify.py) · [测线脚本](Scripts/raytest.py) · [回测脚本](Scripts/regression.py)

**交接边界**　工程保留建筑识别色、院地、硬质构件与低篱。预览采用工作台与 Cycles。乔木、展示材质和试光在[出图进程](Scripts/render.py)中临时创建，见[树形校样](Scripts/plantstudy.py)。独立工程可直接查看结构，最终植被、UV、材质和环境光仍留待后续阶段。尺寸与地下接口属于美术推定，未作水力或承载验算。本轮未发现仍需修复的通行或几何问题。等待用户确认，再建议接续 G01 临街主门，未启动该区。

## 全部预览

{links}
"""

# 保留 F01 交接记录和其后全部旧区归档。用开工前快照还原历史段。
hist=read(b/'Project_Status.md').split('## 当前交接 · F01 v01',1)[1]
hist=hist.replace('F01 v01 待确认 → T07','F01 v01 已确认 → T07 v01 待确认')
hist=re.sub(r'(?m)^- \*\*下一建议为 T07 三院，尚未开始。.*$', '- 用户确认 F01 后指定 T07 三院。F01 版本见上方独立检查点，根工程现已接续 T07。',hist)
hist=re.sub(r'(?m)^三翼已确认，F01 v01 已建模并暂停待确认。.*$','教学区四翼、东西廊、跨路平台及 F01 已确认，三院 v01 等待确认。之后建议按原顺序处理 G01 临街主门，先核对斜街界和门内转向。',hist)
hist=hist.replace('当前版本以本页上方 F01 为准','当前版本以本页上方 T07 为准')
st=f"""# 学校建筑现实化项目进度

更新于 2026-12-20。第四阶段已建模 **9 / 32 区**。T06、T01 v03、T05 v02、C04 v01、T04 v02、T03 v01、T02 v01、F01 v01 八区已确认。**T07 v01 三院已完成建模，暂停等待用户确认**。其余 23 区尚未开始。

## 当前交接 · T07 v01

[校园主工程](真实校园建筑项目.blend) · [独立检查点](04_Zone_Modeling/T07/Project_Building_Zone_T07_v01.blend) · [开工前 F01](04_Zone_Modeling/T07/Backup/F01_v01.blend) · [报告与 40 张预览](04_Zone_Modeling/T07/T07_Progress_Report.md) · [检查汇总](04_Zone_Modeling/T07/Evidence/checks.json)

![T07 三院总览](04_Zone_Modeling/T07/Evidence/三院总览.jpg)

[实景对照](04_Zone_Modeling/T07/Evidence/实景对读.jpg) · [建模前后](04_Zone_Modeling/T07/Evidence/建模前后.jpg) · [南院双剖](04_Zone_Modeling/T07/Evidence/南院下行梯.jpg) · [九口实测](04_Zone_Modeling/T07/Evidence/九口实测.jpg)

- 用户确认南院按原模型做钢玻璃雨棚、弧形格栅与地下折返梯。中院依 P029 做分段草坪、坐沿、长条铺石和百叶小品。北院只建一处格栅架、坐凳、汀步，环路接回三处入口。
- T07 · 单区检查含 557 个网格对象。保留原有九处踏步。除本区外，仅在 G02 名下的全校共用底托按梯井外轮廓开孔，洞外轮廓不变。后续重新装配时须采用[接口清单](04_Zone_Modeling/T07/Evidence/interface.json)。原 G02 前庭仍未建模。
- 单区复核 11,588 项，含既有区域共 45,172 项通过。工程与检查点 SHA-256 均为 `{c['SHA256']}`。重开后默认视角 RGB 像素完全一致。见[根工程回测](04_Zone_Modeling/T07/Evidence/regression.json)。
- 下一建议为 **G01 临街主门**，未开始。用户确认前不接续其他区域。

## F01 确认归档 · v01"""+hist
rm=read(md)
if 'T07 v01 待确认' not in rm:
 rm=once(rm,'8 / 32 区，其中 7 区已确认，1 区待确认','9 / 32 区，其中 8 区已确认，1 区待确认')
 rm=once(rm,'已确认，F01 v01 待确认','、F01 v01 已确认，T07 v01 待确认').replace('T02 v01 、','T02 v01、')
 line=next(t for t in rm.splitlines() if '当前根工程含 [F01' in t)
 rm=once(rm,line,line.split('当前根工程含')[0]+'[F01 看台及附房](04_Zone_Modeling/F01/F01_Progress_Report.md) 已确认。当前根工程含 [T07 三院](04_Zone_Modeling/T07/T07_Progress_Report.md)，等待确认。可看[三院总览](04_Zone_Modeling/T07/Evidence/三院总览.jpg)、[南院下行梯](04_Zone_Modeling/T07/Evidence/南院下行梯.jpg)、[实景对读](04_Zone_Modeling/T07/Evidence/实景对读.jpg)和[预览索引](04_Zone_Modeling/T07/Evidence/审阅索引.jpg)。独立检查点保留在本机。')
 rm=once(rm,'例如「F01 · 单区检查」','例如「T07 · 单区检查」「F01 · 单区检查」')
 rm=once(rm,'    └── F01/','    ├── F01/\n    └── T07/')
table=read(tb)
if '**T07 v01' not in table:
 line=next(t for t in table.splitlines() if t.startswith('|T07 三院|'))
 table=once(table,line,'|T07 三院|−52…18 / −8…129|南院玻璃棚与弧屏、中院草坪及坐沿、北院环道与单座格栅架|沿用周边教学立面，M11 分仓铺石、M03 灰石收边、M20 种植面|九处院口，地坪 0.00。南院折返梯下至 −4.55，门后未延建|三院保持露天，仅南院设局部玻璃棚、北院单处开架|P004、012、029 和原模型。P008 作构造参照。用户确认南院下行梯及北院格栅架、坐凳、汀步|')
 table=once(table,'**F01 v01（2026-12-20，待确认）**','**F01 v01（2026-12-20，已确认）**')
 table=once(table,'**边界分工**','**T07 v01（2026-12-20，待确认）**　[三院清单](../04_Zone_Modeling/T07/Evidence/parts.json)替换三块控制面。另按[共用底托清单](../04_Zone_Modeling/T07/Evidence/interface.json)在 G02_F00_场地底托保留南院井孔。后续 G02 仅处理前庭，不补回旧底托。施工尺寸与地下门位置为建模推断，见[分区报告](../04_Zone_Modeling/T07/T07_Progress_Report.md)。\n\n**边界分工**')
# 仅更正本机留存记录。没有转移文件或改动云盘。
if not (b/'Archive_Index.md').exists():shutil.copyfile(archive,b/'Archive_Index.md')
ar=read(archive);prevsha=c['底稿']
if 'T07_v01.blend' not in ar:
 ar=once(ar,'| `真实校园建筑项目.blend` | `'+prevsha+'` |','| `真实校园建筑项目.blend` | `'+c['SHA256']+'` |\n| `04_Zone_Modeling/T07/Project_Building_Zone_T07_v01.blend` | 同上 |\n| `04_Zone_Modeling/T07/Backup/04_三院精修.blend` | 同上 |\n| `04_Zone_Modeling/T07/Backup/01_中北院.blend` 至 `03_井口联接.blend` | 本机过程备份 |\n| `04_Zone_Modeling/T07/Backup/F01_v01.blend` | `'+prevsha+'` |')
 ar=ar.replace('同上，F01 确认前先留','同上，F01 已确认，保留原有备份').replace('F01 过程备份，确认前先留','F01 过程备份，保留在本机').replace('等 F01 确认后再决定是否外置','F01 已确认，未移动文件').replace('与根工程相同，F01 确认前未删','与 F01 独立检查点相同，仍在本地')
def check(f,t,changes):
 n=0
 for k in re.findall(r'\]\(([^)\n]+)\)',t):
    k=k.split(' "',1)[0].split('#')[0]
    if not k or k.startswith(('http','mailto:')):continue
    path=(f.parent/unquote(k)).resolve()
    assert path in changes or path.exists(),(f,k)
    n+=1
 return n
out={report:body,status:st,md:rm,tb:table,archive:ar}
for f,t in out.items():check(f,t,out)
for f,t in out.items():
 if not f.exists() or read(f)!=t:f.write_text(t,'utf8')
for f,t in out.items():
 assert read(f)==t
 print(f.name,check(f,read(f),{}))
print('交接记录已核对',c['SHA256'])
