"""只在三个工程及图像全部通过后更新进度。"""
from pathlib import Path
import json,sys,hashlib,datetime
from PIL import Image,ImageStat
base=Path(__file__).resolve().parent;d=base.parents[1];r=d.parent
def read(p):return json.loads(p.read_text('utf-8-sig'))
def sha(f):
 with f.open('rb') as stream:return hashlib.file_digest(stream,'sha256').hexdigest()
def put(p,t):
 tmp=p.with_name(p.name+'.核对中')
 tmp.write_text(t.strip()+'\n',encoding='utf8')
 tmp.replace(p)
orig=read(r/'01_Building_Analysis/Evidence/originals.json')
mc={Path(k['Path']).name:k['Hash'].lower() for k in orig[1:]}
assert len(mc)==3 and all(sha(r/k)==v for k,v in mc.items())
seq=['T04','T03','T02']
names=dict(T04='教学四翼',T03='教学三翼',T02='教学二翼')
diff={
'T04':"""北端朝向生活区，西接教餐廊 C02，东接生活廊 C03。南面下三层仅留 T06 西口，不照搬 T01 南折通道。首层西侧在封闭梯间与第一间教室之间留出独立过道，西端梁跨过过道，楼上恢复原柱线。首层东侧收窄第五间教室，重新放置双门、两组北窗、廊窗、内梁和窗台。两条分流廊都有真实出口，墙角、顶格、灯槽和金属地面接缝分别止于既有通廊。二层接低廊屋顶，北窗下槛局部退让。""",
'T03':"""南面下三层保留 T06 西口，在圆形中庭北边再留 5.84 m 宽的环廊开口。重排柱间栏板和下框，增加柱边、石脚、压边和梁下格栅，避开弧栏、井板和采光顶。四五层围栏连续。西面首层直接接门厅磨石平台。二层原挑台上方仅余 1.95 m，改为封闭墙和竖格。三层原挑台会进入门厅横额，改用带压边和内窗槛的采光窗。保留四、五层挑台。""",
'T02':"""北面接 T06 环廊南端。首至三层开放西侧通口，门垛、线灯和接地条只做到本翼边界。相邻第一间教室的六樘 W1 窗面向室内，保留采光和开启扇，撤去面向环廊的室外机和挑板。改做内凹窗套、陶面窗槛、护窗横栏、木格和防撞脚，端头避开 T06 既有栏座。第四层按低厅压顶重新分解白框、竖片底座、金属盖板与滴边。西山墙落管以空心管嘴朝檐后沟排出。南侧仅留接西廊的小口。"""}
fix={
'T04':"""检查发现教室白框抵入 C03 低顶，T05 角斗与原沟端、落管重复，南角分层线交错。局部退框并重算檐沟，保留 T05 原排水构件。按接触检查把悬空的西泛水延至支承面，补齐内返。另把门头收边、踢脚倒角和接檐扣片纳入测量预期。""",
'T03':"""处理了与 T06 入厅台基、横额和挑檐的碰撞，退让 T05 竖白框、横线及管托，切开环廊返边处二层下框。二次排查再修正西端踢脚和窗台压边。检测从玻璃内片起算，靠东侧低点按 T05 既有谷槽纵坡单独复测。""",
'T02':"""初查西立管穿过门厅横额、屋面沟和台基。重设末端与抱箍，用竖向测线核对管口正对檐后沟。收窄滴边，修正内窗中垛、格栅、防撞脚与栏端封口的重合。另核对低厅泛水、环廊南口、护窗栏和窗外通行带。初检把横穿 T06 框架柱和首层实窗台的位置当成自由通道。按实测柱边、窗台止点单独校核，并增测绕柱路径。"""}
basis={
'T04':'P007 可辨最北翼与低廊位置。依已有 C02、C03 端线定位。西通道和东侧缩间的宽度、门头、梁位与泛水收法为设计推定。',
'T03':'P004 可辨中庭北翼与西门厅，P026 可辨采光井和弧栏。环廊北口按 T06 的实体边界确定，二三层西端的墙窗组合、木格与内侧收口为设计推定。',
'T02':'P004 可辨中庭南翼与低厅屋顶，P026 用于校对环廊曲线。第一开间的护栏和格栅、檐口防水、排水末端按现有几何推定。'}

data={};report={};checks={}
def project(q):return d/q/f'Project_Building_Zone_{q}_v01.blend'
details={'T04':['教餐廊通长剖面','生活廊通长剖面'],'T03':['门厅西端剖面'],'T02':['檐后沟剖面','环廊采光窗剖面']}
trial='--test' in sys.argv
for ix,q in enumerate(seq[:2] if trial else seq):
 p=d/q;e=p/'Evidence'
 v=data[q]=read(e/'verified.json');pre=['C04','T04','T03'][ix];c=v['counts']
 st=read(e/'overlap_统计.json');planes=read(e/'planes.json')
 assert v['sha']==sha(project(q))==planes['sha']
 assert sha(project(pre))==sha(p/'Backup'/(pre+'_v01.blend'))==read(e/'before.json')['sha']
 assert not st['交叠'] and not read(e/'overlap.json')
 assert planes['实体数']==c['连通实体'] and not planes['非正体积'] and len(planes['分间墙'])==225
 assert not any(v[k] for k in ('missing','changed','保留变化','verticalIssues','obstructions','非正体积','topology','detached'))
 assert read(e/('recheck.json' if q=='T02' else 'passed.json'))['sha']==v['sha']
 assert v['共用']+v['保留指纹']<=c['对象'] and c['新相机']==34
 assert v['图层'][q+' · 单区检查']==c['对象'] and len(v['门组'])==5
 figs=sorted((p/'Preview').glob('*.png'))
 assert [int(x.name[:2]) for x in figs]==list(range(1,35))
 images={}
 for f in figs+[e/(k+'.jpg') for k in ['分区总览','审阅索引','阶段对读','实景对照']]+[e/'接楼线框.png']+([] if trial else [e/(name+'.png') for name in details[q]]):
    im=Image.open(f);im.load()
    assert min(im.size)>=880 and max(ImageStat.Stat(im.convert('RGB').resize((270,190))).stddev)>5,(f.name,im.size)
    images[f.name]={'分辨率':list(im.size),'sha':sha(f)}
 assert len(set(k['sha'] for k in images.values()))==len(images)
 n=v['checks']+len(v['west'])+225
 checks[q]=dict(区域=q,前序=pre,工程=v['file'],工程指纹=v['sha'],前序指纹=sha(project(pre)),未改动区外对象=v['outside'],原件=v['保留指纹'],共享T01=v['共用'],计数=c,基础检查=v['checks'],专项=len(v['west']),分间墙=225,总测点=n,分层截面=st,原始工程=mc,几何指纹=v['geometry'],预览与附图=images)
 y0=round(v['Y平移']-21.17,2);y1=round(v['Y平移']-6.57,2)
 lines=['|编号|视图|编号|视图|','|---|---|---|---|']
 def link(f):return f.name[:2]+'|['+f.stem[3:]+'](Preview/'+f.name+')'
 for i in range(17):lines.append('|'+link(figs[i])+'|'+link(figs[i+17])+'|')
 index='\n'.join(lines)
 report[q]=f"""# 第四阶段 · {q} {names[q]} v01

{datetime.date.today().isoformat()}　已建模，待用户确认。以 [{pre} 开工备份](Backup/{pre}_v01.blend) 为起点。保存为 [本翼独立检查点]({v['file']})，可在 Blender 5.0.1 内选择「{q} · 单区检查」隔离。

![本翼预览](Evidence/分区总览.jpg)

[审阅索引](Evidence/审阅索引.jpg) · [实景对照](Evidence/实景对照.jpg) · [装配前后](Evidence/阶段对读.jpg) · [接楼线框](Evidence/接楼线框.png)

最终根工程补切图　{' · '.join('['+name+'](Evidence/'+name+'.png)' for name in details[q])}

## 边界与本翼改造

以 [分区图](../../01_Building_Analysis/Building_Zone_Map.md)、[设计表](../../02_Architecture_Bible/Building_Design_Table.md) 和主体工程为依据。主楼板 X 为 −51.83 至 13.14 m，Y 为 {y0:.2f} 至 {y1:.2f} m。五层完成面分别为 +0.45、+4.35、+8.25、+12.15、+16.05 m。南高北低，坡顶高低端 +21.95 与 +20.33 m。檐口、台阶和挑台另行出挑。东接 T05 的翼坡、折线及落水节点，西接 T06。

{diff[q]}

## 复用与证据

- 保留第三阶段对象 {v['保留指纹']} 个。通过本地关联复制复用 T01 v03 网格的对象 {v['共用']:,} 个。另有 {c['对象']-v['保留指纹']-v['共用']} 个对象由本翼脚本重算。外墙、楼板、梁柱、25 间教室、双门和廊窗、白框、外机网屏、外廊与屋面均按层组织。编辑共用网格会同步影响其他翼，局部改造前请先转为单用户。
- 沿用已确认的西梯。梯段北上南返，半层平台贴北窗，实墙围合，有中央隔墙、贴墙扶手及墙裙。首层两组门，二至五层每层一组居中，没有梯口红管或无出口凹槽。东梯保持 T05 的东西向、半层贴东窗与入口敞开，不再添加门墙或楼梯。
- {basis[q]} P012、P029 与 P006 用于核对双层框、实栏、竖格、窗组和网屏的比例。西梯样式沿用楼梯口实拍及用户对 T01 的修订。现场照片不能确定各间准确用途、门扇状态、栏杆和排水尺寸。预览采用临时试色，实景并非等比例量测。
- 增量见 [装配清单](Evidence/parts.json)。共用 [构件提取和接缝脚本](../T04/Scripts/build.py) 与 [本翼定制脚本](../T04/Scripts/{q}.py)。每次只组装指定翼。工程包含本地网格，不依赖外部链接库。

## 实际检查和修复

{fix[q]}

|复核项目|结果|
|---|---|
|重开独立版|本翼 {c['对象']:,} 个网格对象，{c['网格']} 份网格数据，{c['评估面']:,} 个求值面，{c['修改器']} 个修改器|
|几何与支承|{c['连通实体']:,} 个连通实体逐个检查有向体积。未检出开边、绕序异常、孤点、退化面、非正体积或失联实体|
|分层截面|初检 {read(e/'trial_统计.json')['交叠']} 对疑点，修复后对 {st['对数']:,} 对候选构件按五个相对高度抽样，未检出正面积交叠|
|通行、梯段、洞口和屋面|基础 {v['checks']} 项，专项 {len(v['west']):,} 项，另有 225 个分间墙测点，共 {n:,} 项。复查异常 0|
|保护相邻区|{v['outside']:,} 个区外对象比对无变化，原始参照仍隐藏，三份 MC 源文件哈希一致|
|工程 SHA-256|{v['sha']}|

[原始试算](Evidence/trial.json) · [最终截面](Evidence/overlap_统计.json) · [重开检查](Evidence/verified.json) · [实体和墙位](Evidence/planes.json) · [对象清单](Evidence/verified.csv) · [交付核验](Evidence/checks.json)

复查覆盖固定测线、实体接触、截面样本和多角度图像，不能排除全部细微穿插。支承与通行核验用于三维模型，不构成结构、消防、排水或导航认证。尚未制作最终材料、UV、室内布置、完整设备管网和环境。窗型、落水与局部开口如有更清晰实拍可继续校正。

## 预览原图

{index}
"""
 print(q,'检查',n,'预览',len(figs))

if trial:sys.exit()
e=d/'T02/Evidence';final=read(e/'root.json')
assert final['sha']==sha(r/'真实校园建筑项目.blend')==data['T02']['sha']
for k in ['checks','counts','west','tests','passage','门组','glazing','headroom','changed','missing','detached','verticalIssues','obstructions','geometry','共用','图层']:
 assert final[k]==data['T02'][k],k
import numpy as np
visual=[np.array(Image.open(e/(f+'_reopen.png')).convert('RGB'),dtype=int) for f in ('verified','root')]
dif=np.abs(visual[0]-visual[1])
pix=int((dif.max(axis=2)>0).sum());peak=int(dif.max())
assert peak<=5 and pix<100
checks['T02']['工作台图差异']={'像素数':pix,'峰值通道差':peak,'大小':list(visual[0].shape[:2])}
for f in [e/'四翼实景对读.jpg',e/'合院71_西侧四翼.png',e/'合院72_北侧双廊.png']:
 im=Image.open(f);im.load();assert im.width>2700
 checks['T02']['预览与附图'][f.name]={'分辨率':list(im.size),'sha':sha(f)}
reg=read(e/'regression.json')
assert not reg['高度变化']
assert all(reg[q+'回测']==checks[q]['总测点'] for q in seq)
ts=sum(checks[q]['总测点'] for q in seq);ns=sum(v['counts']['对象'] for v in data.values())
copies=sum(v['共用'] for v in data.values());solids=sum(v['counts']['连通实体'] for v in data.values())
pairs=sum(checks[q]['分层截面']['对数'] for q in seq)
regstr='、'.join(k+' '+str(reg[k])+' 项' for k in ['T06回测','T01回测','T01西梯','T05回测','C04回测'])
assert (d/'T04/Evidence/三翼总览.jpg').exists()
for q in seq:
 p=d/q;ck=checks[q]
 ck.update(根工程=final['sha'],根工程回测=reg[q+'回测'])
 put(p/'Evidence/checks.json',json.dumps(ck,ensure_ascii=False,indent=2))
 put(p/(q+'_Progress_Report.md'),report[q]+f"""
## 最终合并检查

在包含三翼的 [根工程](../../真实校园建筑项目.blend) 重新执行本翼的 {ck['总测点']:,} 项验证，未见异常，详见 [跨区复查](../T02/Evidence/regression.json)。根工程为 T02 v01。独立检查点保留到本翼交付时的场景，后建的翼不回写旧检查点。待三翼统一确认后再继续。
""")
 if q!='T04':put(p/'Scripts/README.md',f"""# {q} 建模脚本

[本翼定制](../../T04/Scripts/{q}.py) 与 [装配和检查工具](../../T04/Scripts/README.md) 在 T04 的共享脚本目录维护。本区 [构件清单](../Evidence/parts.json) 已保存，打开检查点无需运行脚本。""")
put(d/'T04/Scripts/README.md',"""# 教学翼共用脚本

本轮按 T04、T03、T02 依次运行，每次只传一个区域编号。Blender 5.0.1，外部 Python 使用 NumPy、Shapely 和 Pillow。打开完成的工程无需安装这些依赖。三栋均复用 T01 v03 的实体表和设计库。

|文件|作用|
|---|---|
|inspect_wings.py|确定原始边界与相邻构件|
|build.py、T04.py、T03.py、T02.py|提取相同组件并按本翼定制，形成每区独立的 parts.json|
|contact.py|纳入先前分区的实体，做分层截面相交抽检|
|assemble.py、views.py|从当时的开工备份组装，保留原件、链接本地网格、设置单区图层和机位|
|verify.py、routes.py、wire.py|重开、验证边界、几何、实体接触、测线和投影|
|render.py、section.py、joint.py、boards.py、sky.py、compare.py|出正式图、实切、最终根工程接楼剖面、证据页|
|stage.py|检查版次并管理开工备份、检查点和主文件切换，不用于日常预览|
|regression.py、reports.py|最终根工程回测和交付记录|

按区域保存现场记录。初检和中间复查中的异常用以追溯修复，验收以 verified.json、planes.json、overlap_统计.json、checks.json 和最终回测为准。早期脚本是现场操作记录，会校验当时的输入版本。避免在完成版上运行开工或发布步骤。
""")
status=r/'Project_Status.md';s=status.read_text('utf-8-sig')
archive=s[s.index('## C04 交接归档'):]
archive=archive.replace('T04 → T03 → T02 → F01','T04、T03、T02 v01 待确认 → F01').replace('从东廊三处接口接桥，再核看台和其余各翼，最后核三院','沿 C04 三处接口接看台，再核三院').replace('按用户本轮指定顺序先做三栋教学翼。待三翼确认后','三栋教学翼已建模。待三翼确认后')
def row(q):
 u='04_Zone_Modeling/'+q;v=data[q]
 return f"|{q} {names[q]}|[工程]({u}/{v['file']}) · [报告]({u}/{q}_Progress_Report.md) · [预览]({u}/Evidence/分区总览.jpg) · [核验]({u}/Evidence/checks.json)|{v['counts']['对象']:,}|{v['共用']:,}|{checks[q]['总测点']:,}|"
tab='\n'.join(row(q) for q in seq)
put(status,f"""# 学校建筑现实化项目进度

更新于 {datetime.date.today().isoformat()}。第四阶段已建模 **7 / 32 区**。T06、T01 v03、T05 v02、C04 v01 已确认。T04、T03、T02 v01 待统一确认。其余 25 区尚未开始分区建模。

## 当前工程与交接

用户确认 C04 后指定依次处理 T04 → T03 → T02。[校园根工程](真实校园建筑项目.blend) 与 [T02 v01](04_Zone_Modeling/T02/{data['T02']['file']}) 的 SHA-256 相同，为 {final['sha']}。三栋均已在 Blender {final['version']} 重开，根工程按最终版另行重开。各自可以在「分区编号 · 单区检查」视图层隔离，或在 ViewLayer 检查接口。每区包括 34 个正式机位和预览，另有局部剖面。脚本共用 [T04 工具目录](04_Zone_Modeling/T04/Scripts/README.md)。

![教学组团西侧全景](04_Zone_Modeling/T02/Evidence/合院71_西侧四翼.png)

[四翼实景对读](04_Zone_Modeling/T02/Evidence/四翼实景对读.jpg) · [北侧双廊与三院](04_Zone_Modeling/T02/Evidence/合院72_北侧双廊.png) · [三翼接楼预览](04_Zone_Modeling/T04/Evidence/三翼总览.jpg)

最终根工程与本机 T02 检查点的对象、测线和文件内容一致。两次 2304 × 1536 工作台复渲有 {pix} 个像素数值微差，最大单通道差 {peak}/255。

## 第四阶段第 05 至 07 区 · 全部待确认

|区域|交付|网格对象|关联 T01|测点|
|---|---|---:|---:|---:|
{tab}

- T04 首层西接 C02，东接 C03，分流口、转换梁和缩短的第五间教室独立制作。
- T03 下三层接 T06 环廊北口，避让横额，首层平接，二层端墙、三层采光窗，四五层保留挑台。
- T02 接环廊南口，前三层第一间教室改为内窗收口，四层收低厅泛水。西管停在檐后沟上方。
- 三翼保留西梯南北折返、贴北窗的半层平台、实墙及门组，东端继续采用 T05 开放入口与分段折坡。结构按既有轴线与照片补足，特殊开间和接头细节为设计推断。

三翼共 {ns:,} 个网格对象，其中 {copies:,} 个与 T01 共用本地网格。对 {solids:,} 个实体核查体积，按翼抽查 {pairs:,} 对候选构件，最终无已检出的几何或通行异常。分层截面和测线是抽样检查。最终根工程重跑三翼 {ts:,} 项，并复查主体 {reg['回测数']} 项、{regstr}。三份原始 MC 模型的 SHA-256 未变。详见 [根工程检查](04_Zone_Modeling/T02/Evidence/root.json) 与 [跨区回测](04_Zone_Modeling/T02/Evidence/regression.json)。

**暂停在三翼确认点。** 建议确认后按 C04 桥头接续 F01 看台及附房，未开始该区。下方为此前交接记录，所述工程与确认状态按对应时间理解。

{archive}""")
f=r/'README.md';md=f.read_text('utf-8-sig')
md=md.replace('第四阶段分区建模已确认 3 / 32 区','第四阶段分区建模已完成 7 / 32 区，其中 4 区已确认，3 区待确认').replace('T06、T01 v03、T05 v02 已确认，C04 v01 已建模待确认','T06、T01 v03、T05 v02、C04 v01 已确认，T04、T03、T02 v01 待确认')
if '已完成本轮建模，等待确认' in md:
 a=md.index('\n\n[C04 看台跨路平台');b=md.index('## 打开工程',a)
 md=md[:a]+"""
- [C04 看台跨路平台 v01](04_Zone_Modeling/C04/C04_Progress_Report.md)

本轮三栋教学翼均已建模，等待确认。查看[接楼总览](04_Zone_Modeling/T04/Evidence/三翼总览.jpg)、[T04 教学四翼](04_Zone_Modeling/T04/T04_Progress_Report.md)、[T03 教学三翼](04_Zone_Modeling/T03/T03_Progress_Report.md)和 [T02 教学二翼](04_Zone_Modeling/T02/T02_Progress_Report.md)。公开仓库使用根工程查看，独立检查点保留在本机。

"""+md[b:]
md=md.replace('    └── C04/','    ├── C04/\n    ├── T04/\n    ├── T03/\n    └── T02/')
put(f,md)
print('完成',ns,copies,solids,pairs,ts,regstr,final['sha'])
