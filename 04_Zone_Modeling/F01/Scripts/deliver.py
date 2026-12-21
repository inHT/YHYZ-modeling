"""汇总已落盘的交付证据，不重做几何，不覆盖模型。"""
from base import *
import re
from urllib.parse import unquote
c=rd(e/'checks.json')
assert c['SHA256']==sha(src)==sha(cp)==sha(b/'06_完稿.blend')
assert sha(b/'T04_v02.blend')==sha(prev)==c['开工底稿']
assert c['检查数']==4978 and c['累计']==33584 and c['正式预览']==40
assert sum(c['内部连接'].values())==3737 and c['长凳支承点']==80
def text(f):return f.read_text('utf-8-sig')
status=r/'Project_Status.md';readme=r/'README.md';table=r/'02_Architecture_Bible/Building_Design_Table.md';report=p/'F01_Progress_Report.md'
names=sorted((p/'Preview').glob('*.png'))
views='\n\n'.join(' · '.join(f'[{f.stem}](Preview/{f.name})' for f in names[j:j+3]) for j in range(0,len(names),3))
a=c['复渲']
assert a['差异像素']==138 and a['像素中心命中']=={'T05':137,'F01':1} and a['本区最大通道差']==2
detail=f"""# F01 看台及附房 · v01

2026-12-20　第四阶段 · 第八区 · 已完成建模与复核，等待确认

[主工程](../../真实校园建筑项目.blend) · [独立检查点](Project_Building_Zone_F01_v01.blend) · [开工前 T04 v02](Backup/T04_v02.blend) · [项目进度](../../Project_Status.md)

![从场内看九峰白棚、分段座席、两端附房和桥下柱廊](Evidence/看台总览.jpg)

[建模前后](Evidence/建模前后.jpg) · [实景对读](Evidence/实景对读.jpg) · [三桥通行](Evidence/三桥通行.jpg) · [分层与剖面](Evidence/分层与剖面.jpg) · [40 张审阅索引](Evidence/审阅索引.jpg)

## 在 Blender 中检查

用 Blender {c['版本']} 打开独立检查点。默认相机 ZF1_01_东侧全景。ViewLayer 可以沿桥查看教学东廊、桥下车道和看台之间的关系。切换「F01 · 单区检查」可单独查看本区的 1,330 个网格对象。机位在「F01 · 联检」。重点看 04–08 的柱廊与通场口、18–20 的三处入场、21–25 的座席及屋盖、29–32 的剖切图。

主工程和独立检查点均保留整个校园。二者与[完稿备份](Backup/06_完稿.blend)逐文件校验一致，共 {c['字节数']:,} 字节/份。SHA-256 为 `{c['SHA256']}`。开工前另存的[三翼确认版本](Backup/T04_v02.blend)与 [T04 v02](../T04/Project_Building_Zone_T04_v02.blend) 一致。旧区冷备位置见[归档清单](../../Archive_Index.md)。

## 范围与实景依据

依据[分区图](../../01_Building_Analysis/Building_Zone_Map.md)、[照片索引](../../01_Building_Analysis/Photo_Index.md)和[建筑规范](../../02_Architecture_Bible/Architecture_Bible.md)。结合三份原始 MC 模型，在原始平面 X 46…72、Y −31…153 BU 范围核对 {c['MC局部面数']:,} 个局部面。落位以已确认校园的米制坐标为准。附房及阶座主体 X 35.04–50.36 m、Y −20.44–109.50 m，收边、挑出和屋盖计入后本区范围约 X 33.969–51.712 m、Y −20.64–109.70 m，高点 +14.40 m。

|依据|对照后实施的调整|推定边界|
|---|---|---|
|P003 场内全貌，P007 比例|原连续阶座改为分段蓝椅和黄梯，红椅排出 Y H Y Z。恢复中部台口、两端附房和北端通场口|座椅数量、排距和中央长凳布置按可用宽度设计|
|P003 棚形，P060 支撑|将粗模的十二折改成后侧可见九峰、前缘连续薄檐的十八幅白棚|峰位、支座间距、杆径、节点和汇水路径按建筑逻辑补齐|
|P030–032、P062 桥下及街侧|内退门面、白柱、桥端玻璃栏、灯槽和通车空间分开处理，给既有桥脚及落水管让位|背侧分间、门洞细分、升降井位置为推定。未照搬商铺招牌|
|P034 端部|两端以实墙、暗框窗、高位百叶收尾，北端保留穿行|室内房间用途和设备未获实测确认|

## 建成结构和接续方式

- **沿街附房**　首层地坪 +0.45 m。背侧分 13 段组织房间与通场口，设 29 处窗、12 组双开门，做出窗台、压口、门扇、铰链、过梁及内退柱廊。南端设升降井外壳、两层入口与入口坡道。北通场口向场地一侧下坡，路侧仍有三级踏步，不能据此认定为全程无障碍通路。
- **阶座和看台**　7 段座区、8 条通场梯，每条有 34 个高差、33 级踏面。普通段 11 排，中央台下 6 排，台上布置长凳。共 1,270 把曲面椅，蓝 1,102、红 168。座壳、支座、踏面、梯道边扶手、平台护栏分别建模。座数是模型清点值。
- **白棚**　变截面悬挑桁架和分叉支撑落在平台柱座上。底板、肋板、锚固件、脊压条与薄檐分件。10 道谷沟在西侧接汇水斗与立管。构造用于建筑表现，未进行结构承载或排水能力计算。
- **三桥**　C04 在 X = 35.04 m 接原位保留的 `F01_PL_看台平台`。三处同为 +5.65 m。保留 T05 短梯、C04 端缝、梁柱和中桥孔沿，不重复做桥头，未改变 F02 或 G02。详见[三处接缝实测俯剖](Evidence/实测三桥接缝俯剖.png)。

|接点|中心 Y / m|桥面宽 / m|入场视角|
|---|---:|---:|---|
|南直桥|8.76|7.30|[南桥](Preview/18_南直桥进场.png)|
|中央开孔桥|46.72|16.06|[中桥](Preview/19_中桥与白桁架.png)|
|北直桥|86.14|7.30|[北桥](Preview/20_北桥望端房.png)|

## 模块与后续编辑

原区 12 件中保留平台，替换 11 件粗模，装入 1,329 件新对象。沿用第三阶段闭合截面和 C04 杆件、端部压口做法，以及教学翼门窗分层与 T04 回测方法。链接网格用于重复开间、椅组、梯道、防护和钢架，异形端跨与中央台单独收口。710 份网格数据供 1,330 个网格对象使用，其中 750 个对象共享网格。编辑共享数据会同时改变同组实例。

|构件前缀|可复用构件|来源|
|---|---|---|
|RD、EN、LF|路侧门窗、端房、升降入口|[附房](Scripts/rooms.py)|
|ST、CB、IS、SE|阶座、中央台、场边梯、分色椅|[阶座](Scripts/bowl.py)|
|GD|防护、夹件、扶手|[护栏](Scripts/guard.py)|
|BR、RF、SK、DR|柱脚、桁架、折棚、雨水系统|[钢架](Scripts/trusses.py) · [棚与沟](Scripts/skin.py)|

分区集合为「F01 · 看台及附房」与「F01 · 看台及附房 · 顶」。[尺寸和定位](Evidence/layout.json) · [保留、替换与新增清单](Evidence/parts.json) · [几何工具](Scripts/build.py) · [装配](Scripts/assemble.py)。后续以已验收工程接续，无需重复装配。工程保留构件识别色，预览采用 Blender 工作台及 Cycles，临时灯光、剖切与展示材质仅用于出图。

## 实际检查与修复

1. 北口原踏步碰到既有 C04 柱脚和落管。改在 Y 85.168–86.592 m 之间，净宽约 1.424 m，原桥位不动。沿车道、平台纵向和桥头横向重新测通。
2. 调整中央第 6 排椅背、横托及凳板落点，20 条长凳各核 4 个支承点，80 点均接触。补齐门铰衬翼，删除端部两根重复立管。
3. 路侧 3 mm 止滑条原倒角产生 234 个退化面。修正局部倒角后重查求值网格，退化面归零。避开 T05 对排水机位的遮挡，给 04、05、06、38 的背光处补光，重新选片。
4. 复查东正面、西背面、南北侧、俯视、前后轴测、桥头及剖面。核对照片中的棚形、红字、两端房、通场口和柱廊。检查点与根工程均独立重开。

|检查范围|结果|
|---|---|
|几何|11,622 个连通实体，基础面 274,200，求值面 286,536。开边或绕序错误、孤点、退化面、非正体积、未接触件和缺失资源均为 0|
|连接|分层截面筛查 14,713 对候选，3,737 对为钢管、包边、夹件等 9 类构造连接。跨区交叠、完全重复、未归类均为 0。该项为抽样截面检查|
|F01|4,978 项通过，含 1,270 把座椅逐座测点和排前踏面、8 梯上下行与净空、门窗、坡道、桥端、钢架和雨水节点|
|校园|含本区共 33,584 项回测通过。区外 14,795 个既有对象指纹未变，三份原始 MC 文件哈希未变|
|图像|40 张正式 PNG 尺寸和灰度范围通过，哈希各异。6 张图版可读。单区东正面与轴测图两次复渲 RGB 逐像素一致|

全景复渲 3,600 × 1,280 中有 138 个像素出现差异，整图最大通道差 12/255。逐点回投像素中心，137 个命中背景 T05，1 个命中 F01 折棚后扣管，后者差 2/255。见[像素明细](Evidence/pixel_hits.json)和[校验摘要](Evidence/checks.json)。可对照[独立东面](Evidence/核点11_东正面.png)与[根工程东面](Evidence/核根11_东正面.png)、[独立轴测](Evidence/核点16_独立轴测.png)与[根工程轴测](Evidence/核根16_独立轴测.png)。

[单区复核](Evidence/verified.json) · [逐项测线](Evidence/verified.csv) · [校园回测](Evidence/regression.json) · [连接分类](Evidence/joints.json) · [接触明细](Evidence/finalcontact.json) · [检查脚本](Scripts/verify.py) · [通行脚本](Scripts/routes.py) · [预览清单](Evidence/preview.csv)

## 交接范围

本次检查未发现尚待修复的结构或接缝问题。实际座数、承重构造、内部房间分隔及升降井位置仍可依据后续实景修订。未做最终 UV、材质、商铺品牌、升降设备运行和场外跑道细化。F01 等待确认。建议下一步按四翼已确定的入口标高和 T06 边界处理 T07 三院，本次未开始。

## 40 张正式预览

{views}
"""

arc=text(r/'Archive_Index.md').replace('\\','/')
st=text(status)
cut='## T04 v02 及三翼确认归档'
assert cut in st
hist=cut+st.split(cut,1)[1]
hist=hist.replace('三翼已确认，当前接续 F01。','三翼已确认。F01 开工以此版为底稿。')
hist=hist.replace('已确认 → F01 → T07','已确认 → F01 v01 待确认 → T07')
hist=re.sub(r'(?m)^三栋教学翼已建模。待三翼确认后，.*$', '三翼已确认，F01 v01 已建模并暂停待确认。建议后续只接续 **T07 三院**，对齐四翼入口和 T06 环廊边缘，处理南院硬地、中院步道与北院环形路径。T07 尚未开始。',hist)
# 只改进度表中已确定转入冷备的旧链接，保留原相对路径和历史记录。
def archived(m):
    label,u=m.groups()
    f=unquote(u.split('#')[0])
    if not f.endswith('.blend') or (r/f).exists():return m.group(0)
    assert f in arc,f
    return f'[{label}（冷备）](Archive_Index.md "{f}")'
hist=re.sub(r'\[([^\[\]\n]+)\]\(([^)\n]+)\)',archived,hist)
newstatus=f"""# 学校建筑现实化项目进度

更新于 2026-12-20。第四阶段已建模 **8 / 32 区**。T06、T01 v03、T05 v02、C04 v01、T04 v02、T03 v01、T02 v01 七区已确认。**F01 v01 看台及附房已完成建模，暂停等待用户确认**。其余 24 区尚未开始。

## 当前交接 · F01 v01

[校园主工程](真实校园建筑项目.blend) · [独立检查点](04_Zone_Modeling/F01/Project_Building_Zone_F01_v01.blend) · [开工前备份](04_Zone_Modeling/F01/Backup/T04_v02.blend) · [分区报告及 40 张预览](04_Zone_Modeling/F01/F01_Progress_Report.md) · [检查摘要](04_Zone_Modeling/F01/Evidence/checks.json)

![F01 看台及附房](04_Zone_Modeling/F01/Evidence/看台总览.jpg)

[实景对读](04_Zone_Modeling/F01/Evidence/实景对读.jpg) · [建模前后](04_Zone_Modeling/F01/Evidence/建模前后.jpg) · [三桥通行](04_Zone_Modeling/F01/Evidence/三桥通行.jpg) · [分层与剖面](04_Zone_Modeling/F01/Evidence/分层与剖面.jpg)

- 采用 P003 可辨认的九峰白棚与分段蓝红座席。完成 7 段座区、8 条通场梯、中央台、两端附房、背侧柱廊及通场口。保留原 +5.65 m 看台平台，按三处桥端复核。模型共 1,270 把座椅，座数、内部分隔、支点及升降井位置为设计推定。
- 在 Blender 5.0.1 打开主工程，切换「F01 · 单区检查」可隔离本区 1,330 件网格。主工程和独立检查点的 SHA-256 均为 `{c['SHA256']}`。
- 完稿、独立检查点和根工程经重开复核。F01 4,978 项检查通过，全工程含本区 33,584 项通过。区外 14,795 个对象指纹不变。三份原始 MC 模型哈希未变。单区两组复渲逐像素相同，全景有 138 个像素微差，详见[逐点定位](04_Zone_Modeling/F01/Evidence/pixel_hits.json)。
- **下一建议为 T07 三院，尚未开始。** 等待确认后再接续四翼入口与 T06 环廊，保留三桥和看台现状。

以下按各期交接时的工程状态存档。当前版本以本页上方 F01 为准。历史条目中标为「冷备」的链接通往[取回清单](Archive_Index.md)，悬停可查原路径。T04 v02 和 F01 工程保留在本机。

"""+hist
assert 'F01 v01 待确认 → T07' in newstatus and 'F01 尚未开始' not in newstatus
def once(s,a,b2):
    assert s.count(a)==1,a
    return s.replace(a,b2)
rm=text(readme);tb=text(table)
if 'F01 v01 待确认' not in rm:
    rm=once(rm,'7 / 32 区，其中 4 区已确认，3 区待确认','8 / 32 区，其中 7 区已确认，1 区待确认')
    rm=once(rm,'T04 v02、T03 v01、T02 v01 待确认','T04 v02、T03 v01、T02 v01 已确认，F01 v01 待确认')
    old=next(l for l in rm.splitlines() if l.startswith('三栋教学翼等待确认。'))
    rm=once(rm,old,'已确认 [T04 v02 西梯及北端墙修订](04_Zone_Modeling/T04/T04_Progress_Report_v02.md)、[T03 教学三翼](04_Zone_Modeling/T03/T03_Progress_Report.md) 和 [T02 教学二翼](04_Zone_Modeling/T02/T02_Progress_Report.md)。当前根工程含 [F01 看台及附房](04_Zone_Modeling/F01/F01_Progress_Report.md)，待确认。可查看[看台总览](04_Zone_Modeling/F01/Evidence/看台总览.jpg)、[实景对读](04_Zone_Modeling/F01/Evidence/实景对读.jpg)和[审阅索引](04_Zone_Modeling/F01/Evidence/审阅索引.jpg)。F01 独立检查点保留在本机。')
    rm=once(rm,'    └── T02/','    ├── T02/\n    └── F01/')
    rm=once(rm,'例如「T04 · 单区检查」','例如「F01 · 单区检查」「T04 · 单区检查」')
if '**F01 v01' not in tb:
    old=next(l for l in tb.splitlines() if l.startswith('|F01 看台及附房|'))
    tb=once(tb,old,'|F01 看台及附房|46…72 / −31…153|阶梯看台、中央台及两端附房，M01、M03|沿街 W1 缩格与 DR2，朝场 7 段蓝红座席、8 条通场梯|C04 上接 +5.65，桥下柱廊、北通场口及场边梯接场地|14.40，M13 九峰白折棚，M14 桁架，低点后排|P003 可见九峰，P030–032、060、062 证柱廊及屋盖。支点、排距和座数推定|')
    tb=once(tb,'**边界分工**','**F01 v01（2026-12-20，待确认）**　按[分区清单](../04_Zone_Modeling/F01/Evidence/parts.json)替换第三阶段的 11 件粗模，原位保留 F01_PL_看台平台。后续从当前工程接续，C04 三桥沿用[桥区清单](../04_Zone_Modeling/C04/Evidence/parts.json)，T05 以 [T04 修订后的共墙清单](../04_Zone_Modeling/T04/Evidence/V02/T05_parts.json)为准。接缝、通场口与模型座数见[本区报告](../04_Zone_Modeling/F01/F01_Progress_Report.md)。\n\n**边界分工**')
out={report:detail,status:newstatus,readme:rm,table:tb}
def checklinks(f,t):
    links=re.findall(r'\]\(([^)\n]+)\)',t)
    for link in links:
        link=link.split(' "',1)[0]
        if link.startswith(('http','#','mailto:')):continue
        path=(f.parent/unquote(link.split('#',1)[0])).resolve()
        assert path in out or path.exists(),(f.name,link)
    return len(links)
for f,t in out.items():checklinks(f,t)
assert text(status)==st
for f,t in out.items():
    if not f.exists() or text(f)!=t:f.write_text(t,encoding='utf8')
for f,t in out.items():
    assert text(f)==t
    print(f.name,checklinks(f,text(f)),'个链接')
print('F01 交付记录已经核对',c['SHA256'])
