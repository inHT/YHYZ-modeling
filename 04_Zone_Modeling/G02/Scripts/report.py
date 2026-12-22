"""根据重开、测线、全区回测及图片清单填入交接报告和链接。"""
from base import *
import re,collections
k=rd(e/'checks.json');v=rd(e/'verified.json');walk=rd(e/'walk.json')
digest=k['SHA256']
assert digest==sha(cp)==sha(src)==sha(b/'04_精修.blend')
assert k['预览']==40 and len(k['图版'])==10
assert k['本区测线']==16518 and k['计入已建区']==74908 and k['另测连续步行']==9416
plan=rd(e/'layout.json')
assert len(set(q[0] for q in plan['题字']))==9
before=rd(e/'before.json')
assert before['sha']==sha(prev)==sha(b/'L02_v01.blend')
pics=sorted((p/'Preview').glob('*.png'))
def link(q):return f'[{q.stem.replace("_"," ")}](Preview/{q.name})'
def gallery(a,b0):
 return ' · '.join(link(q) for q in pics[a-1:b0])
def write(path,t):
 tmp=path.with_suffix('.G02.tmp');assert not tmp.exists()
 tmp.write_text(t.rstrip()+'\n','utf8')
 tmp.replace(path)
def checklinks(here,t):
 for part in re.findall(r'\]\(([^)]+)\)',t):
    if not part.startswith(('http','#')):assert (here/part).exists(),part
report=f"""# G02 轴线前庭 · 第四阶段分区报告

2026-12-21　v01　**已建模、已重开复核，待用户确认**。本轮仅处理 G02。图书馆 L01 与 L02 已确认。

[主工程](../../真实校园建筑项目.blend) · [独立检查点]({cp.name}) · [开工前 L02](Backup/L02_v01.blend) · [40 张预览索引](Evidence/审阅索引.jpg) · [检查汇总](Evidence/checks.json)

![从图书馆看向教学门厅](Evidence/前庭总览.jpg)

## 使用与边界

打开默认相机 ZG2_01，在 ViewLayer 看整体衔接。单独审查使用「G02 · 单区检查」。新增网格在「09_SITE · 场地基准」下的「G02 · 轴线前庭 · 分区构件」，36 台相机在「10_VIEWS · 审查机位」下的「G02 · 联检」。四个补拍镜头只在出图时生成。原始参照继续隐藏。

保留「G02 · 轴线前庭」中的用地控制板、场地路面基准、前庭平台及场地底托，均不纳入本次单区视图。四件指纹与开工前相同，尤其保留 T07 南院梯井开孔。新构件从地坪基准上起，外区的门厅、大阶、斜坡、栏杆与门架未重建。北侧只做到前庭的转向通道，未向 C01 续建。

| 相接处 | 本区收头 | 复核结果 |
|---|---|---|
| G01 主门 | 斜铺跟随门架，顺坡末端 +1 mm 经 780 mm 过渡到 +12 mm | 47 列、每列 5 个落点，花槽两侧均可通行 |
| L01 东馆 | 大阶前收边，南侧坡脚从 +2 mm 过渡 750 mm 到铺石面 | 116 个阶前及起步点、85 个坡口点。测线中的「西馆」指广场西侧的 L01 东馆 |
| T06 教学门厅 | 大阶前留出落脚带，两坡原起点与过渡石差 1 mm | 两侧坡面 182 点，踏步与防滑条分开测量 |
| C01 方向 | 在北树阵外转向西北，终点仍在 G02 | 只验证走至前庭北边界内，未将未建路段计入 |

[建模前后](Evidence/建模前后.jpg) · [单区四向、平面及轴测](Evidence/单区六面.jpg) · [接口](Evidence/铺装与接口.jpg) · [构造近景](Evidence/构造近景.jpg) · [步行路线与夜间视线](Evidence/步行与日夜.jpg)

## 实景依据与建模取舍

依据[建筑规范](../../02_Architecture_Bible/Architecture_Bible.md)、[分区边界](../../01_Building_Analysis/Building_Zone_Map.md)、[建筑分析](../../01_Building_Analysis/Building_Analysis_Report.md)、[主体结构交接](../../03_Main_Structure/Structure_Progress_Report.md)及[照片索引](../../01_Building_Analysis/Photo_Index.md)。先核照片，再用原模型推断间距和数量。下述尺寸均为工程模型值。

- **铺装与行走。** P005、009、011、051 用于核对两座弧门、斜路、中轴与树阵。边界多边形约 6,350.66 平方米，另有门后过渡带。扣除树池、花槽、种植岛和坡口后净铺装区约 {plan['净铺面']:,.2f} 平方米，含沟线和缝。600 × 900 mm 模数配窄条，灰缝承托顶 +6 mm、铺石顶 +12 mm，为基准板上的表现层。两路沟在中带断开，盖边、短肋和暗底独立。未建地下排水系统。
- **树阵与景柱。** P020–022 可见石柱线脚、黑字、挂幅、木凳与转角石，P087 支持树池上照。原模型确定 16 座树池、24 根景柱与双亭的定位。中央对景带宽 12 m。每池四面坐凳和两盏地灯，另设 6 盏庭灯。景柱顶标高 3.72 m。9 根柱的 10 个面排入 5 组字句，字形、重复分布、印记和金色饰纹按照片近似，其余保留素面。详见[题字与放样](Evidence/layout.json)。
- **入口。** P016、018、019 核门内外关系。P019 支持花槽、红色飘带、中央镂空星、六颗侧星和球灯。仅处理可读的“自由平等”“文明和谐”“公正法治”，未补猜其他标语。斜向坐标取自模型。支架和花槽断面为构造推定。
- **双亭与绿岛。** P005 显示两处薄顶及侧园。按空间关系做四柱、主次梁、格扇、对坐长凳和八跨透光顶，1.8% 找坡、背沟和弯管为推断。4 组双面展窗共 8 跨，展板为可替换色块。7 处种植岛，18 棵侧园乔木，另有树池乔木 16 棵及 {len(plan['冠幅'])-34*36} 组灌丛。树种、季相、株距细节和具体灯位不作实测认定。

[与 P005、019、021、087 对读](Evidence/实景对读.jpg) · [柱刻与树座](Evidence/柱刻与树座.jpg) · [双亭与展窗](Evidence/双亭与展窗.jpg)

## 实际检查与修复

| 检查 | 处理和结果 |
|---|---|
| 按过程节点逐轮检查 | [01 铺装](Backup/01_铺装与树阵定位.blend) → [02 亭与雕塑](Backup/02_双亭与雕塑.blend) → [03 树阵](Backup/03_树阵与绿岛.blend) → [04 精修](Backup/04_精修.blend)。修正双亭 64 个未贴合的装饰扣件、雨管与柱脚相碰、北园树杈穿展窗及 T07 单区混入前庭的问题。树池草皮扣除树干、灯座。|
| 实体与法线 | 1,157 个对象，668 份网格，549 个对象使用共享网格，135 个修改器，19,013 个连通实体。基础面 293,914，求值面 323,322。未检出开边、绕序问题、孤点、退化面、非正体积或脱离支承的实体。[独立重开记录](Evidence/verified.json) |
| 交叠复查 | 46,495 对候选按共同高度抽取 5 层水平截面。[13,162 条搭接记录](Evidence/joints.csv)中 12,416 条为同株干枝和叶团，567 条为灌丛、花叶与邻接件，179 条为灯肋、管接、展窗、挂幅和雕塑连接。包含 9 处低枝贴沿，未见跨区穿插。该检查为截面抽样，不能排除未抽中位置的微小误差。 |
| 实测通路 | [区内 16,518 条](Evidence/rays.csv)全通过，包含铺片、沟篦、四面凳、亭顶、星带、坡口和中轴 5 个高度。另按 1.70 m 宽、11 条平行线对两路绕行、两处阶前、北转通路抽测[9,416 条](Evidence/walk.csv)，无落脚中断或净空异常。属模型检查，未做通行规范鉴定。 |
| 既有工程 | [整场 74,908 项回测](Evidence/regression.json)含 58,390 项既有检查及上述 16,518 条区内测线，另测步行线不计入。T06 原阶前点 (−60.45, 44.53) 对准铺装中心缝，保留原坐标，将预期命中由 0 改为 +6 mm 灰缝承托，同时核对两侧铺石 +12 mm。其余踏步标高未变。 |
| 工程保护 | 18,660 个区外对象的几何、变换等指纹不变。原始三份导出文件校验通过，旧视图层逐层核对网格名称集合，[13 个既有隔离层](Evidence/walk.json)一致。根文件、独立版及精修节点字节相同。 |
| 复渲 | 与独立版工作台图相比，精修节点有 19 个像素不同，主工程有 20 个，总计每幅 5,344,000 像素，最大单通道差分别为 8、7。差异均在画面上部，中心射线均落在背景 T05。未改 T05。[差异明细](Evidence/reopen_pixels.json) · [逐点命中](Evidence/reopen_hits.json) · [主工程复渲](Evidence/regression.png) |

## 可复用构件与后续事项

沿用第三阶段的闭合棱柱算法、G01 的铺石裁切和文字轮廓方法、F01 与 C04 杆件做法、两馆的链接网格和重开复核方式、T07 的植被试光经验。重复结构按局部坐标和面序匹配共享网格，特殊收口保留单件。可按下表编辑。

| 分组 | 内容 | 生成脚本 |
|---|---|---|
| PV、DR | 铺面、坡口与暗沟盖 | [ground.py](Scripts/ground.py) |
| TR、PC、LT、GL | 树座、景柱、庭灯与挂幅 | [court.py](Scripts/court.py) · [stone.py](Scripts/stone.py) |
| HT、SG | 亭架、格扇、排水和展窗 | [canopies.py](Scripts/canopies.py) |
| AR、FL | 星带、花槽及花叶 | [emblem.py](Scripts/emblem.py) · [green.py](Scripts/green.py) |
| GD、PL | 绿岛、绿篱、树干与分枝 | [green.py](Scripts/green.py) |

正式 UV、纹理、最终绿化、夜景与周边环境留待后续阶段。工程内保留可编辑的闭合树冠和草皮。Cycles 预览按相同枝团位置临时细化叶片和短草，临时材质、灯光与试叶未写入主文件。未确认的题字笔形、展窗内容、树种及双亭屋面细节可单独替换。下一建议为 **S04 南折廊**，由 T01 南侧落点核对车道和折线关系，尚未开工。

### 预览与复核文件

- 主要视线　{gallery(1,5)}
- 步行体验　{gallery(6,10)}
- 各向与平面　{gallery(11,17)}
- 整体和接头　{gallery(18,24)}
- 细部及剖切　{gallery(25,30)}
- 侧园与夜间　{gallery(31,36)}
- 补拍节点　{gallery(37,40)}

[逐图尺寸和哈希](Evidence/preview.csv) · [过程复核](Evidence/checked.json) · [独立检查点清单](Evidence/verified.csv) · [脚本](Scripts/) · [操作说明](Scripts/复核说明.md)

工程 SHA-256 为 `{digest}`，文件大小 {cp.stat().st_size:,} 字节。"""

note="""# 复核说明

在项目根目录启动 PowerShell。下列命令对应本次使用的 Blender 5.0.1。复核时使用独立检查点，在 Evidence 或 Preview 目录中写图，不会保存 Blender 文件。示例以「复看」为前缀，保留已交接的正式图。

```powershell
$blender = 'D:/Steam/steamapps/common/Blender/blender.exe'
$script = '04_Zone_Modeling/G02/Scripts'
& $blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P "$script/render.py" -- G02 Project_Building_Zone_G02_v01 100 22 复看 1 2 3
& $blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P "$script/render.py" -- G02 Project_Building_Zone_G02_v01 100 0 复看 11 12 13 14 15 16 17 30 32
& $blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P "$script/render.py" -- G02 Project_Building_Zone_G02_v01 100 32 复看 36
& $blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P "$script/render.py" -- G02 Project_Building_Zone_G02_v01 100 24 复看 37 38 39 40
& $blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P "$script/verify.py" -- G02 Project_Building_Zone_G02_v01 再检
```

- 日景使用 22 采样，补拍使用 24 采样，夜景单独进程为 32 采样。工作台用 0。Cycles 使用本机 OptiX，按 layout.json 和模型位置加载临时近景叶片，文件打开后的工作台显示保留的树冠实体。新生成图即使在同一机器上也可能有细小的采样差异。
- 图版与抽样结果均来自本次实存工程。verify.py 读取场景、部件清单与开工指纹，随后调用 raytest.py。regression.py 依次调用前序区脚本。walk.py 另核步行和隔离层。contact.py 按截面抽样，pack.py 汇总校验。保留开工时的整套已建区资料才能完整重跑。这些检查中的 root 始终指项目根文件。
- base.py、before.py、build.py、assemble.py、archive.py、交接脚本会生成或更新节点、记录和清单。它们用于制作过程，日常看图无需调用。早期过程节点为历史模型，当前 parts.json、layout.json 与测线对应 04 精修和 v01。
"""
target=p/'Scripts/复核说明.md'
write(target,note)
checklinks(p,report)
write(p/'G02_Progress_Report.md',report)
print('报告及说明',len(report),len(pics),'预览')
