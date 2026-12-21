"""本机进度、归档索引与后续接口。保留开工前原文和已确认的历史交接。"""
from base import *
import datetime,re
date=datetime.date.today().isoformat()
def readtxt(f):return f.read_text('utf-8-sig')
def prior(n):return readtxt(b/n)
def checklinks(f,t):
 links=re.findall(r'\]\(([^)\n]+)\)',t)
 absent=[x for x in links if not (f.parent/x).exists()]
 assert not absent,(f,absent)
 print(f.name,'核对路径',len(links))
a=rd(e/'checks.json');u=rd(e2/'checks.json')
ha,hb=a['SHA256'],u['SHA256'];hc=sha(prev)
assert sha(src)==hb==sha(cp2) and sha(cp)==ha
assert sha(b/'G01_v01.blend')==hc and sha(p2/'Backup/L01_v01.blend')==ha
assert a['计入已建区']==55351 and u['计入已建区']==58390
for f in [p/'L01_Progress_Report.md',p2/'L02_Progress_Report.md']:checklinks(f,readtxt(f))
status=r/'Project_Status.md';design=r/'02_Architecture_Bible/Building_Design_Table.md'
files=[r/'README.md',r/'Archive_Index.md',design]
for f in files:
 assert prior(f.name)==readtxt(f),f
assert '两区已保存' in readtxt(status)
head=f"""# 学校建筑现实化项目进度

更新于 {date}。第四阶段完成 **12 / 32 区**。T06、T01 v03、T05 v02、C04 v01、T04 v02、T03 v01、T02 v01、F01 v01、T07 v01、G01 v01 十区已确认。**L01、L02 立春图书馆 v01 待确认**。其余 20 区未开始分区建模。

## 当前交接 · 立春图书馆 L01 与 L02

[主工程，已合并两区](真实校园建筑项目.blend) · [两馆平面](04_Zone_Modeling/L02/Evidence/两馆平面.jpg) · [东西合剖与接口](04_Zone_Modeling/L02/Evidence/两馆接口.jpg) · [主工程回测](04_Zone_Modeling/L02/Evidence/regression.json)

![立春图书馆](04_Zone_Modeling/L02/Evidence/两馆总览.jpg)

| 版本 | 设计和复核 | 工程与资料 |
|---|---|---|
| L01 v01 东馆 | 四层阅览、宽弧与馆名、退进玻璃、折檐和三面木色竖栅。修补挑空柱、梯井及灯槽，北端接 C01。816 件网格对象，3,352 项区内检查通过。 | [独立检查点](04_Zone_Modeling/L01/{cp.name}) · [报告](04_Zone_Modeling/L01/L01_Progress_Report.md) · [24 张预览](04_Zone_Modeling/L01/Evidence/审阅索引.jpg) · [实景对读](04_Zone_Modeling/L01/Evidence/实景对读.jpg) · [检查](04_Zone_Modeling/L01/Evidence/checks.json) |
| L02 v01 西厅 | 保留下沉厅、台口及阶梯基座。补两翼夹层、梯、低屋面与折角门窗。修复高窗越界、座椅与墙面、护栏与饰面交叠。455 件网格对象，3,039 项区内检查通过。 | [独立检查点，含东馆](04_Zone_Modeling/L02/{cp2.name}) · [报告](04_Zone_Modeling/L02/L02_Progress_Report.md) · [24 张预览](04_Zone_Modeling/L02/Evidence/审阅索引.jpg) · [西厅内景](04_Zone_Modeling/L02/Evidence/西厅内景.jpg) · [检查](04_Zone_Modeling/L02/Evidence/checks.json) |

- L01 独立版记录东馆完成时的状态。L02 与根工程字节相同，SHA-256 为 `{hb}`。两馆共 1,271 个网格对象。切换「立春图书馆 · 两区合看」或任一单区检查视图层。共享西墙和门归 L01，低厅楼面、侧梯及夹层归 L02。
- 两区均从已保存文件重开。根工程复测主体和已建分区 58,390 项通过，默认工作台视角与独立版复渲 RGB 一致。分步保存时分别核对 17,357 和 18,185 个区外对象，无异常。原始导出三份文件哈希未变。脚本共用 [L01/Scripts](04_Zone_Modeling/L01/Scripts/)。
- 西厅暂按报告空间试排 9 排 252 席，功能和容量待核。两馆背立面、门厅内装、文字笔形和设备按现有证据推定。预览使用试光和临时材质。正式材质、UV 与环境未开始。
- 暂停等待用户确认。建议下一分区为 **G02 轴线前庭**，未开工。先核 G01 门后铺装、L01 大阶与南坡落口、T06 西门前及 C01 北端关系，勿覆盖原构件。

"""
checklinks(status,head)
old=prior('Project_Status.md').split('## 当前交接 · G01 v01',1)[1]
old=old.replace('[校园主工程](真实校园建筑项目.blend)','[G01 确认时主工程](04_Zone_Modeling/L01/Backup/G01_v01.blend)',1)
old=old.replace('暂停等待确认。建议下一分区为 **L01 立春图书馆**，未开工。','用户已确认 G01，随后指定 L01、L02。')
old=old.replace('当前版本以本页上方 T07 为准','当前版本以本页最上方交接为准').replace('G01 v01 待确认 → L01 → L02 → G02','G01 已确认 → L01、L02 待确认 → G02').replace('G01 临街主门待确认，建议下一分区为 L01 立春图书馆。','G01 临街主门已确认，L01、L02 待确认，建议下一分区为 G02 轴线前庭。')
rm=prior('README.md').replace('10 / 32 区，其中 9 区已确认，1 区待确认','12 / 32 区，其中 10 区已确认，2 区待确认').replace('G01 v01 待确认','G01 v01 已确认，L01 与 L02 v01 待确认')
rm=rm.replace('当前主工程含 [G01 临街主门](04_Zone_Modeling/G01/G01_Progress_Report.md)，等待确认。','[G01 临街主门](04_Zone_Modeling/G01/G01_Progress_Report.md) 已确认。')
rm=rm.replace('## 打开工程','''当前主工程包含立春图书馆 [L01 东馆](04_Zone_Modeling/L01/L01_Progress_Report.md) 与 [L02 低厅](04_Zone_Modeling/L02/L02_Progress_Report.md)，均待确认。可看[两馆总览](04_Zone_Modeling/L02/Evidence/两馆总览.jpg)、[剖切平面](04_Zone_Modeling/L02/Evidence/两馆平面.jpg)、[东馆对照](04_Zone_Modeling/L01/Evidence/实景对读.jpg)及[低厅内景](04_Zone_Modeling/L02/Evidence/西厅内景.jpg)。低厅功能和座席数是建模推定。

## 打开工程''').replace('例如「G01 · 单区检查」','例如「立春图书馆 · 两区合看」「L01 · 单区检查」「L02 · 单区检查」「G01 · 单区检查」').replace('    └── G01/','    ├── G01/\n    ├── L01/\n    └── L02/')
ar=prior('Archive_Index.md').replace('## 本地仍保留','## 本地仍保留\n\n'+date+' 补记。图书馆两版和开工备份均在本机，未变更云端清单。')
line=f'| `真实校园建筑项目.blend` | `{hc}` |'
assert line in ar
ar=ar.replace(line,f"""| `真实校园建筑项目.blend` | `{hb}` |
| `04_Zone_Modeling/L02/{cp2.name}` 与 `L02/Backup/04_两馆完稿.blend` | 同上 |
| `04_Zone_Modeling/L02/Backup/01_折角外墙.blend` 至 `03_联检.blend` | 本机过程备份 |
| `04_Zone_Modeling/L01/{cp.name}` | `{ha}` |
| `04_Zone_Modeling/L02/Backup/L01_v01.blend` 与 `L01/Backup/05_东馆完稿.blend` | 同上 |
| `04_Zone_Modeling/L01/Backup/01_弧门与外框.blend` 至 `04_东馆精修.blend` | 本机过程备份 |
| `04_Zone_Modeling/L01/Backup/G01_v01.blend` | `{hc}` |""")
ds=prior(design.name).replace('G01 v01（2026-12-21，待确认）','G01 v01（2026-12-21，已确认）')
ds=ds.replace('P011、021、051 证题字、弧口和栅幕。背面、楼板范围待核','P011、021、051 证题字、弧口和栅幕。四层按模型保留，背面与分间推定')
ds+=f"""
**立春图书馆 L01、L02 v01（{date}，待确认）**　[东馆](../04_Zone_Modeling/L01/L01_Progress_Report.md)四层标高 +1.35、+7.20、+11.10、+15.00 m，前庭接入口大阶和南坡，北接 C01。西墙 X = −141.62 m，首层 10 m 共享口和两侧门、二层夹层门归 L01。[低厅](../04_Zone_Modeling/L02/L02_Progress_Report.md)环厅首层 +1.35 m，夹层 +7.20 m，舞台 −1.20 m，底板面 −1.95 m，矮墙 +11.90 m。座席方案与功能待核，详见[两馆平面](../04_Zone_Modeling/L02/Evidence/两馆平面.jpg)。
"""
for f,t in zip(files+[status],[rm,ar,ds,head+'## G01 v01 确认归档'+old]):
 f.write_text(t,'utf8');assert readtxt(f)==t
 print(f.name,len(t))
