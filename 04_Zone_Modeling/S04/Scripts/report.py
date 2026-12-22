"""南折廊报告及交接。汇总已经读回的文件，保留上一版和云盘记录。"""
from base import *
import re,datetime
v=rd(e/'checks.json');u=rd(e/'verified.json');g=rd(e/'regression.json');h=rd(e/'walk.json')
digest=sha(src);old=sha(prev)
assert digest==v['SHA256']==sha(cp)==g['sha']==h['SHA256']
assert not h['异常'] and not any(v['异常'].values())
assert v['预览']==36 and len(v['图版'])==11
assert len(u['rays'])==20586 and g['总计']==95494
stamp=datetime.date.today().isoformat()
files=sorted((p/'Preview').glob('*.png'))
def link(q):return f"[{q.stem.replace('_',' · ')}](Preview/{q.name})"
def raw(n):
 line=next(k for k in read(r/'01_Building_Analysis/Photo_Index.md').splitlines() if '| P%03d '%n in k)
 fn=line.split('[')[1].split(']')[0]
 assert (r/'游戏地图现实参考图片'/fn).exists()
 return '[P%03d](../../游戏地图现实参考图片/'%n+fn.replace(' ','%20').replace('(','%28').replace(')','%29')+')'
cams='\n'.join('| '+' | '.join(link(q) for q in files[i:i+3])+' |' for i in range(0,36,3))
report=f"""# S04 南折廊 · 第四阶段 v02

{stamp}　建模、修复、重开检查与预览已完成，待用户确认。上一分区 G02 已确认。

[主工程](../../真实校园建筑项目.blend) · [S04 独立检查点](Project_Building_Zone_S04_v02.blend) · [G02 开工备份](Backup/G02_v01.blend) · [36 张图索引](Evidence/审阅索引.jpg) · [实景对读](Evidence/实景对读.jpg) · [建模前后](Evidence/建模前后.jpg)

![南折廊](Evidence/南折廊总览.jpg)

## 范围与判断

北端接 T01，直段向南，过车口后转向东南，沿体育馆 H01 一侧展开。在 S01、S02、S03 分别接翼楼，在 S05 西、北两面接塔。三翼每层各一处接口，共 15 处。每层均检查 T01 接缝和两处端塔门洞。仅建折廊侧楼板、边界、收边与通道，保留邻区主体及 G02 地面，车行薄面只做到本次车口近旁。

| 依据 | 采用的做法 | 仍有不确定性 |
|---|---|---|
| {raw(55)} | 在体育馆旁保留架空首层与四层连续白腰带、木色竖栅。 | 竖片节距、截面、色差和背面开间依据结构分格推定。 |
| {raw(56)} | 灰柱支承折梁，桥下木格片顺车行方向排列，设叠层收口、嵌灯和临路踏步。 | 照片索引把该位置标为疑似 S04，缺少实测尺度。折角、路面宽度和灯具尺寸据模型推算。 |
| {raw(50)}、{raw(52)} | 参考同校走廊的条板、横灯、竖栅和内栏组合。 | 不将两张图认定为 S04 的特定位置。 |
| [原始底层](Evidence/放样0.png)、[过桥层](Evidence/放样1.png)、[顶部](Evidence/放样2.png) | 从隐藏原始参照中提取本区附近 541,262 个面中心及法线。以竖向面和层间高度确认折线、过车和二层短梯。 | 红线为第三阶段主体顶板轮廓。局部补板和构造尺度由本轮设计。 |

**车口位置需要重点审阅。** 第三阶段暂定中心在原模型 Y = −49 BU。原始低位区间约为 −48 至 −39 BU，抬高段约为 −47 至 −40 BU，二者中线都在 −43.5 BU。按水平换算 0.73 米/BU，本轮将中心从 −35.770 米调至 −31.755 米，向 T01 靠近 4.015 米。P056 可供折梁外形参考，拍摄点及车口实际位置尚待核实。这是依据模型作出的选择，可从[两层原始测点对照](Evidence/车口定位.jpg)、[定位参数](Evidence/config.json)和[车口纵剖](Preview/19_廊桥纵剖.png)复核。

## 完成的建筑构件

- **梁板和转角**　直廊宽 5.84 米。五层板面分别为 0.45、4.35、8.25、12.15、16.05 米，层高 3.90 米。斜廊沿原轴线 128∶−127 展开。翼楼前厅和塔前采用独立转角补板、端墙、接缝和踢脚。首层另有六组下庭台阶。
- **过车带**　6.90 米宽局部路面带路缘、边线和中线。首层两边各经两级踏板与首层平台构成三级高差。二层每端四级独立踏板接高台，五个踢面各 166 毫米，平台长 7 米，桥面升至 5.18 米。折梁、内退滴水线、下层格片和灯具分别建模。
- **临空边和吊顶**　分跨排布 272 段木色竖栅和内栏，共 4,740 根竖片。普通层扶手顶距楼板 1.30 米。桥头的踢脚、栏基和竖片随折线变化。153 跨条板吊顶设暗底、边轨、横档和吊件。计入转角、桥下后共 187 处灯具。
- **顶构**　主体顶板面 19.95 米，金属压顶最高 20.65 米。女儿墙在 T01 坡檐处退让，补防水层、竖泛水、天沟、保护层分格和 15 处带篦落水口。屋面为分层示意，精细找坡、穿板及内排立管未深化。

[通廊平面与日夜](Evidence/通廊平面与日夜.jpg) · [车口与短梯](Evidence/车口与短梯.jpg) · [三翼与端塔](Evidence/三翼与端塔.jpg) · [构造近景](Evidence/构造近景.jpg) · [单区检查](Evidence/单区六面.jpg)

## 工程组织与复用

在 Blender 5.0.1 中以 G02 确认版为基准。原 S04 共 15 件网格对象，原位保留三至五层主板和顶板，换出 11 件临时构件，新增 1,136 件网格对象。完成版单区共 1,140 件网格对象，使用 356 份网格数据，其中 1,025 件对象共享网格数据。96 个修改器保留可编辑。按层、按构件种类组织重复实体。

| Collection 或视图层 | 内容 |
|---|---|
| 04_CONNECTING_AREAS 下的 S04 · 南组团折廊 | F01 至 F05 五个楼层子集合。新建梁柱、楼地面、车口、翼口、竖片、内栏、吊顶。保留原主板。 |
| 06_ROOF_STRUCTURE 下的 S04 · 南组团折廊 · 顶 | 原顶板和新增 RF 屋面子集合。 |
| 10_VIEWS · 审查机位 / S04 · 联检 | ZS4_01 至 ZS4_36。打开工程默认为 01，车口正面为 04，纵剖为 19。 |
| S04 · 单区检查 | 隔离折廊网格。在 ViewLayer 中看与周边的衔接。 |

沿用主体阶段的闭合截面和面片三角化、C04 与 T05 的分段桥梁思路、T01 的栏杆和木条吊顶做法，以及立春图书馆、G02 的共享网格装配和核验流程。利用本区[平面参数](Evidence/layout.json)按净跨重排。桥梯、折梁、斜廊端头、补板和塔前接头独立放样。建模入口见 [build.py](Scripts/build.py)，分项包括[车口](Scripts/bridge.py)、[框架](Scripts/frame.py)、[屏栏](Scripts/screen.py)、[顶棚](Scripts/finish.py)和[屋面](Scripts/roof.py)。

## 发现和修复

| 检查中发现 | 修订和复查 |
|---|---|
| [首轮截面](Evidence/scan1.json)有 88 对局部重叠，含端塔侧墙与边柱、边梁。 | 调整折角边界、梁端和柱位，保留端塔原墙。[第二轮](Evidence/scan2_统计.json)为零。 |
| [吊顶检查](Evidence/probe3.json)中，低三层斜廊有 69 组灯盒、光带缺少可验证的支承。 | 增加成对吊件与背板相接。抬高过车口滴水收边，避免下探。 |
| 南一翼与塔口原转身平台偏紧。扩板后[末跨吊顶](Evidence/scan4.json)与两向边梁出现 30 处交叠。 | 保留加宽平台。斜廊吊顶末端提前 0.54 米收口，复测[无交叠](Evidence/scan5_统计.json)。 |
| 对照 P056，桥下初版格片方向、檐口层次及灯具与实景有差异。 | 木格改为顺车行排布，调整折梁外缘阴线和分层，嵌入四道灯。终版重做截面扫描与灯位测量。 |

| 35 号机位放大后，看到斜廊柱与柱之间有空缝。常规路面和穿插检测没有覆盖这类间隙。 | 沿二至五层每层 28 段加折弯封边。封边与二、三翼端部踢脚的 [8 处交叠](Evidence/scan7.json)已通过缩短踢脚修正。补测 672 条转角线，直角斜切处按实际切面核对距离。 |

[修复前后的局部对照](Evidence/转角复查.jpg) · [初版工程，只留作对照](Project_Building_Zone_S04_v01.blend) · [首版检查和预览](Backup/V01/Evidence/checks.json)

## 保存后实测

- [检查汇总](Evidence/checks.json)与[逐件清单](Evidence/verified.csv)记录 24,672 个连通实体。150,096 个基础面，修改器求值后 176,736 面。开边或绕序异常、孤点、退化面、非正体积、未接触支承的实体均为零。支承按触碰关系核对，容差 0.25 毫米。
- [终版截面扫描](Evidence/scan8_统计.json)以本轮构件清单匹配各区设计几何。包围盒筛选后，对涉及本区的 148,433 对候选做五个高度的截面抽检，未发现重叠。该检查与实际求值网格的拓扑检测互补，仍有截面之间的抽样局限。
- [本区测线](Evidence/rays.csv)共 20,586 条，涵盖板面、通行、三翼接头、塔门、桥梯、桥底、栏杆、灯具、竖片和屋面。[主工程回测](Evidence/regression.json)含本区在内共 95,494 项通过。旧车口三个测点保留，现命中 0.30 米高临路踏步。新中线加验三个点，均穿过格片间隙命中标高 4.758 米的衬板。
- [独立加密检查](Evidence/walk.json)及[实测记录](Evidence/walk.csv)共 87,172 条，另外统计。含各层直廊、斜廊九排落脚与 2.40 米高度内的净空抽样，及车道上 5,831 组双向测距。桥底最低标高 4.600 米，最低净高按路面和标线顶分别为 4.588 米和 4.586 米。仅表示虚拟模型尺寸。
- [临空边连续性](Evidence/edge_root.json)单独复核 56 段，按扶手高度、最大间距 25 毫米逐段横测，桥面处跟随折梁起伏。53,400 个点全部命中扶手、柱或收边。见[逐点记录](Evidence/edge.csv)与[封边脚本](Scripts/corners.py)。各类检查有覆盖重合，分别统计。
- 区外 19,842 个对象的几何与变换等指纹一致。原 13 个单区层和两馆合看层的网格名单逐一比对一致。三份 MC 文件哈希比对通过，隐藏参照维持原样，未加入方块占位。
- [完稿节点](Backup/07_收口复核.blend)、[独立版](Project_Building_Zone_S04_v02.blend)、[主工程](../../真实校园建筑项目.blend)字节相同。开工版另存，过程文件分 01 至 07 留存于 [Backup](Backup/)。[三次重开](Evidence/reopen_pixels.json)默认机位的工作台复渲相对独立版的差异分别为 {v['工作台复渲对比']['checked_reopen']['差异像素']} 和 {v['工作台复渲对比']['regression']['差异像素']} 像素。根工程复渲用时 {g['工作台复渲秒']} 秒，该进程峰值工作集 {g['峰值工作集MiB']} MiB。
- 开工时 G02 的 SHA-256 为 `{old}`。本版为 `{digest}`。

## 预览与后续

以下为直接重开完稿工程所出的 [36 张原始预览](Evidence/preview.csv)。11 至 19、24、25 是工作台图，其他 25 张使用 Cycles，36 为试灯。材质、灯光和背景只用于观察。正式材质、UV、环境接路、绿化、真实标牌与最终灯光均未开展。周边尚未分区制作的建筑保持主体阶段状态。

| 预览 | 预览 | 预览 |
|---|---|---|
{cams}

**下一建议为 S01 南一翼。** 首个翼楼口已经在本区留好，接下来可沿其板面和端墙核对翼楼开口、入口标高及错坡屋顶。等待用户确认 S04，尚未开始 S01。
"""

a=r/'Project_Status.md';top=read(a)
oldstatus=top.split('## G02 已确认归档',1)[1].lstrip()
oldstatus=oldstatus.replace('[主工程](真实校园建筑项目.blend)','[确认时的主工程](04_Zone_Modeling/S04/Backup/G02_v01.blend)',1)
oldstatus=oldstatus.replace('等待用户确认，建议下一分区为 **S04 南折廊**，未开工。','用户已确认 G02，本次已接续 S04。')
oldstatus=oldstatus.replace('L01、L02 已确认 → G02 待确认','L01、L02 已确认 → G02 已确认').replace('|南翼|S04 →','|南翼|S04 v02 待确认 →')
oldstatus=oldstatus.replace('G01、L01、L02 已确认，G02 前庭待确认。下一建议为 S04 南折廊，尚未启动。','G01、L01、L02 和 G02 已确认。S04 南折廊 v02 已完成，待确认。下一建议为 S01 南一翼，尚未开始。')
newstatus=f"""# 学校建筑现实化项目进度

第四阶段已完成 14 / 32 区，其中 13 区已确认，1 区待确认。其余 18 区尚未开始分区建模。{stamp} 更新。

## 当前交接 · S04 南折廊 v02

[主工程](真实校园建筑项目.blend) · [独立检查点](04_Zone_Modeling/S04/Project_Building_Zone_S04_v02.blend) · [报告](04_Zone_Modeling/S04/S04_Progress_Report.md) · [开工前 G02](04_Zone_Modeling/S04/Backup/G02_v01.blend) · [实测汇总](04_Zone_Modeling/S04/Evidence/checks.json)

![南折廊](04_Zone_Modeling/S04/Evidence/南折廊总览.jpg)

[36 张预览](04_Zone_Modeling/S04/Evidence/审阅索引.jpg) · [实景对读](04_Zone_Modeling/S04/Evidence/实景对读.jpg) · [车口定位](04_Zone_Modeling/S04/Evidence/车口定位.jpg) · [车口与短梯](04_Zone_Modeling/S04/Evidence/车口与短梯.jpg) · [三翼与端塔](04_Zone_Modeling/S04/Evidence/三翼与端塔.jpg) · [转角复查](04_Zone_Modeling/S04/Evidence/转角复查.jpg) · [单区六面](04_Zone_Modeling/S04/Evidence/单区六面.jpg)

- 五层通廊北接 T01，斜段接 S01 至 S03，末端接 S05 双口。首层架空，二至五层木色竖栅与白腰带连续绕转角。单区视图层「S04 · 单区检查」共 1,140 件网格对象，保留三至五层原主板和原顶板。
- 按原模型低位过车带和二层抬高段的共同中线，桥中心从 Y = −35.770 米调至 −31.755 米，向 T01 移动 4.015 米。桥面 5.18 米，标线顶至桥底最低 4.586 米。车口的现实位置与具体尺寸待核。P055 对应体育馆侧格栅，P056 作为疑似车口的折梁形态参考。
- 修正梁柱和塔墙相交、灯盒支承、平台宽度、吊顶收口及桥底格片方向。v02 补齐临空转角和接墙端部，另修踢脚交叠。区外 19,842 个对象指纹与原 14 个隔离层网格名单未变。主工程与独立版 SHA-256 同为 `{digest}`。
- [主工程回测](04_Zone_Modeling/S04/Evidence/regression.json) 95,494 项通过，含本区 20,586 条。另测[步行和净高](04_Zone_Modeling/S04/Evidence/walk.json) 87,172 条及[临空边](04_Zone_Modeling/S04/Evidence/edge_root.json) 53,400 点。仅预览使用临时材质和试光，细部找坡、管网和衔接道路环境未深化。
- **等待确认。** 建议下一分区为 S01 南一翼，沿已建折廊首个翼口核对板面、翼楼开口和错坡屋面。未开始相邻区。

## G02 已确认归档

"""+oldstatus
rf=r/'README.md';df=r/'02_Architecture_Bible/Building_Design_Table.md';af=r/'Archive_Index.md'
overview=read(rf)
overview=overview.replace('已完成 13 / 32 区，其中 12 区已确认','已完成 14 / 32 区，其中 13 区已确认').replace('G02 v01 待确认','G02 v01 已确认，S04 v02 待确认').replace('G02_Progress_Report.md) 已完成，待确认','G02_Progress_Report.md) 已确认')
if 'S04_Progress_Report.md' not in overview:
 z='[S04 南折廊 v02](04_Zone_Modeling/S04/S04_Progress_Report.md) 已完成，待确认。可查看[南折廊总览](04_Zone_Modeling/S04/Evidence/南折廊总览.jpg)、[车口定位](04_Zone_Modeling/S04/Evidence/车口定位.jpg)、[转角复查](04_Zone_Modeling/S04/Evidence/转角复查.jpg)和[36 张预览](04_Zone_Modeling/S04/Evidence/审阅索引.jpg)。'
 line=next(line for line in overview.splitlines() if line.startswith('[G02 轴线'))
 overview=overview.replace(line,line+'\n\n'+z).replace('例如「G02 · 单区检查」','例如「S04 · 单区检查」「G02 · 单区检查」').replace('    └── G02/','    ├── G02/\n    └── S04/')
table=read(df).replace('轴线前庭 G02 v01（2026-12-21，待确认）','轴线前庭 G02 v01（2026-12-21，已确认）')
if '南折廊 S04 v02' not in table:
 table=table.rstrip()+f"""

**南折廊 S04 v02（{stamp}，待确认）**　[分区记录](../04_Zone_Modeling/S04/S04_Progress_Report.md)与[接口平面](../04_Zone_Modeling/S04/Evidence/通廊平面与日夜.jpg)。五层直廊接斜廊，二至五层外侧竖栅配内侧栏杆，角部按柱间净空补封边。三翼各层廊口净宽 2.58 m。首翼至三翼的 X 接面依次为 −43.80、−16.79、23.36 m，通道中心 Y 分别为 −64.75、−107.09、−149.43 m。端墙、踢脚和补板已归本区，翼楼衔接时勿重复。车口按[原模两层中线](../04_Zone_Modeling/S04/Evidence/车口定位.jpg)采用 Y = −31.755 m，路面宽 6.90 m，桥板顶 5.18 m，现实定位仍待核。S01 自身低位坡口另行核对。
"""
archive=read(af)
if 'S04/Project_Building_Zone_S04_v02.blend' not in archive:
 token='| `真实校园建筑项目.blend` | `'+old+'` |'
 assert token in archive
 rows=['| `真实校园建筑项目.blend` | `'+digest+'` |','| `04_Zone_Modeling/S04/Project_Building_Zone_S04_v02.blend` 与 `S04/Backup/07_收口复核.blend` | 同上 |']
 for q in sorted(b.glob('0[1-6]_*.blend'),reverse=True):
    label='`04_Zone_Modeling/S04/Backup/'+q.name+'`'
    if q.name.startswith('05_'):
        assert sha(q)==sha(p/'Project_Building_Zone_S04_v01.blend')
        label+=' 与 `S04/Project_Building_Zone_S04_v01.blend`'
    rows.append('| '+label+' | `'+sha(q)+'` |')
 rows.append('| `04_Zone_Modeling/S04/Backup/G02_v01.blend` | `'+old+'` |')
 archive=archive.replace(token,'\n'.join(rows),1).replace('## 本地仍保留\n','## 本地仍保留\n\n'+stamp+' 本地补记。S04 两版独立工程、01 至 07 节点及开工前 G02 副本均留本机。本轮未上传，云盘既有记录不变。\n',1)
report_file=p/'S04_Progress_Report.md'
assert 'S04 v02 待确认' in overview and 'G02 已确认' in newstatus and 'S04 南折廊 v02 已完成' in newstatus
from urllib.parse import unquote
def targets(doc):return [unquote(s.split(' "')[0]) for s in re.findall(r'\]\(([^)\n]+)\)',doc)]
for fn,content in [(report_file,report),(a,newstatus),(rf,overview),(df,table)]:
 for dest in targets(content):
    if fn==report_file or 'S04/' in dest:
        assert (fn.parent/dest).exists() or (fn.parent/dest).resolve()==report_file.resolve(),(fn,dest)
print('检查通过',stamp,digest,len(targets(report)),'报告链接')
if '写入' in sys.argv:
 if not (b/'交接前进度.md').exists():backup(a,b/'交接前进度.md')
 for fn,content in [(report_file,report),(df,table),(rf,overview),(af,archive),(a,newstatus)]:
    if not fn.exists() or read(fn)!=content:fn.write_bytes(content.encode('utf-8'))
    assert read(fn)==content
    print(fn)
 assert sha(src)==digest==sha(cp) and sha(prev)==old
