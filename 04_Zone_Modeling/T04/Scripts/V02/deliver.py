"""整理 T04 v02 检查记录并更新工程交接文档。只处理当前已验收过的工程内容。"""
from pathlib import Path
from urllib.parse import unquote
import hashlib, json, re
p=Path(__file__).resolve().parents[2]
e=p/'Evidence/V02'
r=p.parents[1]
back=p/'Backup/V02'
def rd(path):
    return path.read_text('utf-8-sig')
def load(n):
    return json.loads(rd(e/(n+'.json')))
def sha(f):
    h=hashlib.sha256()
    with f.open('rb') as handle:
        for block in iter(lambda:handle.read(4*1024*1024),b''):
            h.update(block)
    return h.hexdigest()
c=load('checks')
v=load('verified')
g=load('regression')
digest=c['SHA256']
assert digest==sha(r/c['工程'])==sha(p/c['检查点'])==g['sha']
assert c['根工程检查总数']==28606 and g['T04回测']==3275
status=r/'Project_Status.md'
readme=r/'README.md'
table=r/'02_Architecture_Bible/Building_Design_Table.md'
report=p/'T04_Progress_Report_v02.md'
sp=p/'Scripts/README.md'
V='04_Zone_Modeling/T04'
J=V+'/Evidence/V02'
files=sorted((p/'Preview/V02').glob('*.png'))
assert len(files)==42
def link(n):
    f=files[n-1]
    assert int(f.name[:2])==n
    return f'[{f.name[:2]} {f.stem[3:]}](Preview/V02/{f.name})'
def lnk(nums):
    return ' · '.join(link(n) for n in nums)
views='\n\n'.join(lnk(range(i,i+3)) for i in range(1,43,3))
rec=f"""# 第四阶段 · T04 教学四翼 v02

2026-12-20 完成复核，等待用户确认。以含 T04、T03、T02 的三翼合并工程为起点，只修订 T04 西端及用户指定的 C03 侧共用北端墙。T03、T02 保留 v01，T05 其余部位保持已确认的形态。

[校园根工程](../../真实校园建筑项目.blend) · [独立检查点]({c['检查点']}) · [修订前后](Evidence/V02/修订前后.jpg) · [首层与上层平面](Evidence/V02/西梯与房间.jpg) · [42 张预览索引](Evidence/V02/审阅索引.jpg) · [检查摘要](Evidence/V02/checks.json)

![T04 西梯、分层布局及北端墙](Evidence/V02/修订总览.jpg)

## 西梯和 C02 接口

从教学外廊面北看，左侧是贴西山墙的楼梯，右侧首层直通 C02 教餐廊，二至五层各有一间独立房间。下表尺寸取自工程世界坐标，单位为米，北向为 +Y。

|位置|已实施调整|核对机位|
|---|---|---|
|五层西端|梯间西移 4.52，踏步贴至西墙内面 X = −51.35。东侧设置独立墙，X = −47.57 至 −47.37。调整西北角支承、梯井和上层楼板，补回旧洞处地面。|{lnk([26,36])}|
|梯间|保留南北折返、半层平台贴北窗、实墙、中墙、墙裙及靠墙扶手。首层两组门，上层每层一组居中。不设红管，门边无敞开余槽。|{lnk([9,10,30])}|
|首层|外廊侧洞宽 4.50。北出口对准 C02 第一对柱子，中心 X = −43.07，原洞口宽 2.90，两边各设 0.04 的包边，净宽 2.82。同步调整过梁、灯槽、格栅、泛水及接缝盖板。|{lnk([31,42])}|
|二至五层|梯间东墙与第一间教室间共四间房，墙面间约 6.49 × 8.50，局部有边垛。每间设外廊门、廊窗和两樘北窗，配窗台、梁及踢脚。|{lnk([29,37,38,39])}|

## C03 一侧的共用端墙

用户截图对应 T04 北面与 T05 东廊相交处。原有开敞段在 T05 集合中。修订沿用这个归属，避免在同一位置叠加两面墙。撤去该处五层的栏杆、下槛和原窄格，按第二张示意图做连续实墙。每层并列两组 **4.20 × 1.86** 的等宽方格窗，沿用原宽格模数，内侧补玻璃、压框和隔墙收头。保留实际 C03 首层通口、相邻教室窗前网屏、T05 四处开放梯口和分段折坡屋面。

- 北端外观与内侧可看 {lnk([35,40,41])}。实际首层分流口可看 {link(32)}。
- 在 Blender 5.0.1 选择 ViewLayer 和相机 Z04_35_北端方格封墙，可对照用户截图。用「T04 · 单区检查」查看西梯和房间，用「T05 · 单区检查」查看端墙本体。查看两楼接缝时切回 ViewLayer。

## 依据、复用与推断

- 以本次用户对西梯位置和逐层用途的说明、原状截图和封闭示意为准。梯间门、墙裙和平台沿用先前的《楼梯口.jpg》与 T01 已确认做法。P004、P007 用于北侧低廊定位，P006、P012、P029 用于立面与窗组比例。参见 [v01 参考对照](Evidence/实景对照.jpg) 和 [建筑设计表](../../02_Architecture_Bible/Building_Design_Table.md)。旧图中的楼梯和北端口以本版为准。
- 复用移位对象 {v['move']} 件，包括梯段、平台、门扇及五金等。五层新增的西侧方格与东侧原宽格共用网格。T04 计 2,148 个网格对象，其中 {v['共用']:,} 个与 T01 关联。通过局部重做楼板和墙体保留既有教室轴线，未挪动其他教学翼。
- 房间用途、房门及双窗位置、出口精确宽度、墙厚和格窗细部根据现有轴线和构件推定。上述数值为模型尺寸，无现场测绘依据。房间留空，材质和试光仅供本阶段检查。
- 后续使用本版 [T04 装配表](Evidence/V02/parts.json) 和 [T05 装配表](Evidence/V02/T05_parts.json)。[本轮变化](Evidence/V02/delta.json) 可追溯具体构件。旧版装配表保留作历史记录。

## 实际检查与返修

1. 初稿北出口按低廊整体轮廓放宽。复核发现西边超出廊端地坪，且柱子侵入行走范围。根据实际接头地坪 X = −45.26 至 −40.88 和柱间净区 X = −44.635 至 −41.505，将开口收至 X = −44.52 至 −41.62。重测过道、接缝踏面及柱间通路。修正先前被墙裙、挂框背部影响的测点，保留实体遮挡检查。北端外景原机位受 D01 遮挡，已移至两楼间重新出图。
2. 重开修正版、独立检查点及根工程。T04 与 T05 合计 6,797 个网格对象，检查 28,996 个连通实体，未检出开边或绕序异常、孤点、退化面、非正体积实体或失去接触的构件。分层截面抽查 11,558 对候选构件，未发现交叠。范围外 {v['outside']:,} 个网格对象指纹未变化，三个 MC 源文件及隐藏参照通过核对。
3. 在根工程重新执行以下检查。T04 合计 **3,275 项**，通行和竖向异常记录均为空。专项检查包含梯间净空、两侧墙、房间分隔、C02 接头、原阳台口是否封住、方格背后是否有实物和 C03 出口通行。几何、截面及测线检查为模型抽查，不能推定全部位置无碰撞。

|T04 检查分组|数量|
|---|---:|
|楼板、立面、屋面等基础测线|633|
|窗框及玻璃|191|
|水平通行|93|
|梯段净空|96|
|西梯、通道、房间和共用端墙等专项|2,037|
|分间墙定位|225|

4. 根工程合计 **{c['根工程检查总数']:,} 项**。其中主体标高 67、T06 共 219、T01 常规 634 及西梯 1,515、T05 共 9,231（已含 30 条车道测线）、C04 共 8,517、T04 共 3,275、T03 共 2,527、T02 共 2,621。主体复测标高无变化，各区检查通过。核对正背立面、左右山墙、坡顶、轴测、两处低廊、剖面和室内。42 张正式 PNG 可读取，另有四张汇总图版。修订前图为同机位较低分辨率留档。
5. [独立检查点复渲](Evidence/V02/verified_reopen.png) 与 [根工程复渲](Evidence/V02/regression.png) 使用第 35 机位，分辨率 2600 × 1840，RGB 差异像素为 0。根工程与检查点逐文件核验 SHA-256 相同，均为 `{digest}`。原 [三翼合并检查点](../T02/Project_Building_Zone_T02_v01.blend) 及 [T04 v01](Project_Building_Zone_T04_v01.blend) 均保留。

[独立重开记录](Evidence/V02/verified.json) · [对象明细](Evidence/V02/verified.csv) · [体积及分间墙检查](Evidence/V02/planes.json) · [交叠统计](Evidence/V02/overlap_统计.json) · [根工程回测](Evidence/V02/regression.json) · [脚本说明](Scripts/README.md)

## 交接范围

本次完成 T04 结构修订。C02、C03 仅查接楼位置，连廊其余部分仍按原分区规划推进。房间用途及装修未定，未进行后续材质、陈设或最终灯光工作。未开始 F01。待用户确认 T04 v02、T03 v01、T02 v01 后，建议沿 C04 接口处理 F01 看台及附房。

## 正式预览原图

{views}
"""
head=f"""# 学校建筑现实化项目进度

更新于 2026-12-20。第四阶段已建模 **7 / 32 区**。T06、T01 v03、T05 v02、C04 v01 已确认。**T04 v02、T03 v01、T02 v01 待确认**。其余 25 区尚未开始分区建模。

## 当前工程与交接

[校园根工程](真实校园建筑项目.blend) 与 [T04 v02 独立检查点]({V}/{c['检查点']}) 是本次核验的同一版本，包含三栋教学翼的成果。SHA-256 为 `{digest}`。[三翼合并开工备份]({V}/Backup/V02/T02_v01.blend) 与 T02 v01 保留，均早于本次修订。

|待确认区域|当前记录|网格对象|复测项|
|---|---|---:|---:|
|T04 教学四翼 v02|[报告]({V}/T04_Progress_Report_v02.md) · [修订前后]({J}/修订前后.jpg) · [分层对照]({J}/西梯与房间.jpg) · [42 张预览]({J}/审阅索引.jpg)|2,148|3,275|
|T03 教学三翼 v01|[报告](04_Zone_Modeling/T03/T03_Progress_Report.md) · [预览](04_Zone_Modeling/T03/Evidence/分区总览.jpg)|2,056|2,527|
|T02 教学二翼 v01|[报告](04_Zone_Modeling/T02/T02_Progress_Report.md) · [预览](04_Zone_Modeling/T02/Evidence/分区总览.jpg)|2,046|2,621|

## T04 v02 西梯和北端墙

- 西梯贴西外墙，东侧另立实墙。首层与教室之间向北通 C02，已按实际地坪与柱位收口，包边后净宽 2.82 m。二至五层各设一间独立房间，暂不指定用途。西梯南北折返、贴北窗平台、首层两组门及上层居中门延续已确认做法。
- C03 一侧共用北端墙五层均撤除开敞栏杆，改为实墙，每层两组等宽方格窗。该段属于 T05 集合。保留邻近首层 C03 通口、开放东梯与分段折坡。可在 ViewLayer 选择 Z04_35_北端方格封墙查看全貌。
- 根工程已在 Blender 5.0.1 重开，共复测 28,606 项，无已检出的通行或标高异常。检查点和根工程第 35 机位复渲 RGB 一致。三份 MC 源文件未变。[检查摘要]({J}/checks.json) · [回测]({J}/regression.json)
- 后续检查须读取新版 [T04 装配表]({J}/parts.json) 与 [T05 装配表]({J}/T05_parts.json)，其余沿用各自已核验记录。旧版报告中的根工程和预览仅反映当时状态。

![T04 修订总览]({J}/修订总览.jpg)

**暂停在三翼确认点。** 确认后建议接续 C04 桥头的 F01 看台及附房，尚未开始。

## 三翼 v01 交接归档

下文保留本次西梯及北端墙修订前的记录。旧工程、数据和图像均以当时为准。

"""
oldstatus=rd(status)
if '## T04 v02 修订中' in oldstatus:
    tail=oldstatus.split('## 当前工程与交接\n\n',1)[1]
    assert '## C04 交接归档' in tail
    early,rest=tail.split('## C04 交接归档',1)
    early=early.replace('## 第四阶段第 05 至 07 区 · 全部待确认','### 第四阶段第 05 至 07 区 · v01 当时的交付')
    early=early.split('**暂停在三翼确认点。**')[0].rstrip()
    updated=head+early+'\n\n## C04 交接归档'+rest
else:
    assert '## 三翼 v01 交接归档' in oldstatus and digest in oldstatus
    updated=head+oldstatus.split('旧工程、数据和图像均以当时为准。\n\n',1)[1]
updated=updated.replace('T04、T03、T02 v01 待确认 → F01','T04 v02、T03 v01、T02 v01 待确认 → F01')
assert '修订中' not in updated and '## 建议顺序' in updated
intro=rd(readme)
bib=rd(table)
sr=rd(sp)
if 'T04_Progress_Report_v02.md' not in intro:
    assert intro==rd(back/'README.md')
    intro=intro.replace('T04、T03、T02 v01 待确认','T04 v02、T03 v01、T02 v01 待确认')
    old=next(x for x in intro.splitlines() if x.startswith('本轮三栋教学翼均已建模'))
    intro=intro.replace(old,f'三栋教学翼等待确认。当前根工程包含 [T04 v02 西梯及北端墙修订]({V}/T04_Progress_Report_v02.md)、[T03 教学三翼](04_Zone_Modeling/T03/T03_Progress_Report.md) 和 [T02 教学二翼](04_Zone_Modeling/T02/T02_Progress_Report.md)。可先看 [T04 修订总览]({J}/修订总览.jpg) 和 [同机位对比]({J}/修订前后.jpg)。独立检查点保留在本机。')
    intro=intro.replace('例如「C04 · 单区检查」','例如「T04 · 单区检查」「C04 · 单区检查」')
    intro=intro.replace('「T01 · 单区检查」。','「T01 · 单区检查」。T04 与 T05 共用北端墙保留在 T05 集合，可在 ViewLayer 中选择相机 Z04_35_北端方格封墙查看接缝。')
if '**T04 西端与 C03 侧共用墙' not in bib:
    assert bib==rd(back/'Building_Design_Table.md')
    loc=next(x for x in bib.splitlines() if x.startswith('**T05 东梯与西梯分开处理'))
    note='**T04 西端与 C03 侧共用墙（2026-12-20，v02）**　按用户勘误，T04 西梯西侧紧贴本翼西墙，东侧另设全高墙。首层与教室间留通道对准 C02 第一对柱，二至五层每层一间，房间用途未指定。沿用西梯南北折返、贴北窗平台、首层两组门及楼上一组居中门。C03 侧与 T05 共用的北端墙五层封闭，每层两组等宽 SC1 方格窗，禁止恢复该段阳台开口。实际 C03 首层通口和 T05 四座东梯入口保持畅通。详见 [T04 v02](../04_Zone_Modeling/T04/T04_Progress_Report_v02.md)。'
    bib=bib.replace(loc,loc+'\n\n'+note)
    bib=bib.replace('西 C02、东侧 C03 由首层接出，东端 T05','西梯贴西墙，梯东首层通 C02，上层各一间房。东侧首层接 C03，端墙双格窗邻 T05')
    bib=bib.replace('P004、007 证北侧低廊。两处具体门位推定','P004、007 证北侧低廊。用户勘误确认分层布局和端墙，门窗尺寸推定')
if '## T04 v02 专项修订' not in sr:
    sr=sr.rstrip()+"""

## T04 v02 专项修订

以 [本次报告](../T04_Progress_Report_v02.md) 和根工程为准。此版本在三翼完成后处理西梯和共用北端墙。接楼检查用 [T04 当前装配表](../Evidence/V02/parts.json)、[T05 当前装配表](../Evidence/V02/T05_parts.json)。T03、T02 数据仍取各区 v01。

- V02 下的 geometry.py、assemble.py 和 views.py 记录局部替换、对象复用和相机。stage.py 只用于当时的版本发布。
- verify.py、routes.py、wire.py、contact.py、regression.py 记录几何、通行和根工程回测。regression.py 使用 root 参数时会先校验本次工程指纹，结果仅适用于本次版本。
- render.py、section.py 生成预览与剖切。plates.py 只排版正式图和原视角对照。checkpkg.py 核验本机工程、开工备份、源文件、预览和复渲。deliver.py 核对本次版号并整理交付文档。
"""
documents={report:rec,status:updated,readme:intro,table:bib,sp:sr}
def checklinks(f,s):
    n=0
    for ref in re.findall(r'\]\(([^)]+)\)',s):
        if ref.startswith(('https://','http://','#')):continue
        rel=unquote(ref.split('#')[0])
        assert (f.parent/rel).exists(),(f.name,rel)
        n+=1
    return n
def put(f,s):
    data=(b'\xef\xbb\xbf' if f.exists() and f.read_bytes().startswith(b'\xef\xbb\xbf') else b'')+s.encode('utf8')
    if f.exists() and data==f.read_bytes():return
    tmp=f.with_name(f.name+'.T04v02.tmp')
    tmp.write_bytes(data)
    assert rd(tmp)==s
    tmp.replace(f)
checklinks(report,rec)
put(report,rec)
for path,s in documents.items():
    if path in [status,readme,table,sp]:
        newlines='\n'.join(x for x in s.splitlines() if x not in rd(path).splitlines())
        checklinks(path,newlines)
for path,s in documents.items():
    put(path,s)
    assert rd(path)==s
    print(path.name,len(s))
print('报告有效链接',checklinks(report,rd(report)))
