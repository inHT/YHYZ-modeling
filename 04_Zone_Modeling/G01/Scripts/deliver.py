"""把上一版的当前状态转成历史，保留既有分区交接细节。"""
from base import *
import datetime,re,os
date=datetime.date.today().isoformat()
a='04_Zone_Modeling/G01/'
z=rd(e/'checks.json');h=z['SHA256'];old=z['开工版']
assert sha(src)==h==sha(cp) and sha(b/'T07_v01.blend')==sha(prev)==old
assert z['预览']==36 and len(z['图版'])==8 and (p/'G01_Progress_Report.md').exists()
def orig(n):return (b/n).read_text('utf-8-sig')
def links(doc,text):
 for tag in re.findall(r'\]\(([^\n\)]*)\)',text):
    if not (tag.startswith(('#','http:','https:')) or '%' in tag):
        t=tag.split('#')[0]
        assert (doc.parent/t).exists(),(doc,tag)
links(p/'G01_Progress_Report.md',(p/'G01_Progress_Report.md').read_text('utf8'))
status=f"""# 学校建筑现实化项目进度

更新于 {date}。第四阶段已建模 **10 / 32 区**。T06、T01 v03、T05 v02、C04 v01、T04 v02、T03 v01、T02 v01、F01 v01、T07 v01 九区已确认。**G01 v01 临街主门已完成，等待用户确认**。其余 22 区未开始分区建模。

## 当前交接 · G01 v01

[校园主工程](真实校园建筑项目.blend) · [独立检查点]({a}{cp.name}) · [开工前 T07]({a}Backup/T07_v01.blend) · [报告及 36 张预览]({a}G01_Progress_Report.md) · [检查汇总]({a}Evidence/checks.json)

![G01 临街主门]({a}Evidence/主门总览.jpg)

[实景对读]({a}Evidence/实景对读.jpg) · [建模前后]({a}Evidence/建模前后.jpg) · [门洞实测]({a}Evidence/门洞实测.jpg) · [单区六面]({a}Evidence/单区六面.jpg) · [接头详查]({a}Evidence/接头详查.jpg) · [门额与题刻]({a}Evidence/门额与题刻.jpg) · [审阅索引]({a}Evidence/审阅索引.jpg)

- 依 P013、016、017、019、104 保留原门柱、后阶和斜街轴线，修建两翼折墙、内退玻璃与门卫室、前后门楣及底肋。街面金字“浙江省杭州第二中学余杭学校”和左侧景石“余杭第一中学”分别建模。题壁、铺石、伸缩门和球墩木箱归 G01。
- G01 · 单区检查含 617 件网格。修复折墙穿肋、窗边退化面、题板挂接、门扇底脚等。6,827 项本区测量通过，含既有区共 51,999 项通过。[主工程回测]({a}Evidence/regression.json)与独立工程一致，区外 16,751 个对象无变化。主工程 SHA-256 为 `{h}`。
- G02 未建。前庭接入时参考[门口清单]({a}Evidence/parts.json)，避免重复铺面。保留 T07 井孔及底托接口。题字笔迹、室内布置、屋顶排水和门前尺寸按照片推定，正式材质及周边环境留待后续。
- 暂停等待确认。建议下一分区为 **L01 立春图书馆**，未开工。

"""
links(r/'Project_Status.md',status)
tail='## T07 确认归档 · v01'+orig('Project_Status.md').split('## 当前交接 · T07 v01',1)[1]
tail=tail.replace('[校园主工程](真实校园建筑项目.blend) · [独立检查点](04_Zone_Modeling/T07/', '[T07 确认时主工程](04_Zone_Modeling/G01/Backup/T07_v01.blend) · [独立检查点](04_Zone_Modeling/T07/',1)
tail=tail.replace('- 下一建议为 **G01 临街主门**，未开始。用户确认前不接续其他区域。','- 三院已确认，随后按用户指定接续 G01 临街主门。').replace('T07 v01 待确认','T07 v01 已确认').replace('|G01 → L01','|G01 v01 待确认 → L01').replace('教学区四翼、东西廊、跨路平台及 F01 已确认，三院 v01 等待确认。之后建议按原顺序处理 G01 临街主门，先核对斜街界和门内转向。','教学区四翼、东西廊、跨路平台、看台和三院已确认。G01 临街主门待确认，建议下一分区为 L01 立春图书馆。')
page=orig('README.md').replace('已完成 9 / 32 区，其中 8 区已确认','已完成 10 / 32 区，其中 9 区已确认').replace('T07 v01 待确认','T07 v01 已确认，G01 v01 待确认')
page=page.replace('当前根工程含 [T07 三院](04_Zone_Modeling/T07/T07_Progress_Report.md)，等待确认。','[T07 三院](04_Zone_Modeling/T07/T07_Progress_Report.md) 已确认。').replace('独立检查点保留在本机。',f'独立检查点保留在本机。\n\n当前主工程含 [G01 临街主门]({a}G01_Progress_Report.md)，等待确认。可看[主门总览]({a}Evidence/主门总览.jpg)、[实景对读]({a}Evidence/实景对读.jpg)、[门洞实测]({a}Evidence/门洞实测.jpg)和[预览索引]({a}Evidence/审阅索引.jpg)。',1)
page=page.replace('例如「T07','例如「G01 · 单区检查」「T07').replace('    └── T07/','    ├── T07/\n    └── G01/')
db=orig('Building_Design_Table.md').replace('T07 v01（2026-12-20，待确认）','T07 v01（2026-12-20，已确认）')
db=db.replace('P013、019、104 证平梁与石。门卫窗、岗亭分配待核','P013、016、017、019、104。前后竖肋、两翼折墙、左石右壁。室内布局、排水和字形推定')
db=db.replace('**边界分工**',f'**G01 v01（{date}，待确认）**　[临街主门清单](../{a}Evidence/parts.json)换出主门六件粗模，保留原四柱、两处后阶。门额肋顶 +11.10，侧体压顶 +12.60。G02 接门区铺装，保留 G01 本地 Y=6.00 至 6.60 的顺坡，勿覆盖门区铺面或回填 T07 井口。见[分区报告](../{a}G01_Progress_Report.md)。\n\n**边界分工**')
idx=orig('Archive_Index.md').replace('更新于 2026-12-20','更新于 '+date,1)
ln=idx.splitlines()
assert '真实校园建筑项目.blend' in ln[13] and old in ln[13]
ln[13:14]=[f'| `真实校园建筑项目.blend` | `{h}` |',f'| `{a}{cp.name}` | 同上 |',f'| `{a}Backup/03_门岗精修.blend` | 同上 |',f'| `{a}Backup/01_折翼门架.blend` 与 `02_全门.blend` | 本机过程备份 |',f'| `{a}Backup/T07_v01.blend` | `{old}` |']
idx='\n'.join(ln)+'\n'
newdocs={r/'Archive_Index.md':idx,r/'README.md':page,r/'02_Architecture_Bible/Building_Design_Table.md':db,r/'Project_Status.md':status+tail}
for file,body in newdocs.items():
 current=file.read_text('utf-8-sig')
 assert current in (orig(file.name),body) or (file.name=='Project_Status.md' and '## G01 模型验收通过' in current),file
 for l in body.splitlines():
    if '/G01/' in l:links(file,l)
for file,body in newdocs.items():
 new=file.with_suffix('.g01.tmp')
 assert not new.exists()
 new.write_text(body,'utf8')
 os.replace(new,file)
 assert file.read_text('utf8')==body
 print(file.name,len(body))
