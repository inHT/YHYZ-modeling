"""核对本轮文件与工程，主工程仅当仍为开工版时更新。"""
from report import *
from urllib.parse import unquote
def rel(path):return path.relative_to(r).as_posix()
def safe_write(file,txt,basefile=None):
 if file.exists() and read(file)==txt:return
 if basefile:assert sha(basefile)==sha(file),file
 tmp=file.with_suffix('.pending.md')
 tmp.write_text(txt,'utf8');os.replace(tmp,file)
def links(md,txt=None):
 if txt is None:txt=read(md)
 bad=[]
 for value in re.findall(r'\]\(([^)]+)\)',txt):
    val=unquote(value.split('"')[0].strip())
    if val.startswith(('https://','http://','#')):continue
    if not (md.parent/val).exists():bad.append(val)
 assert not bad,(md,bad[:4])
def handover():
 ev=w/'S03/Evidence';reg=rd(ev/'checkreg.json')
 assert reg['sha']==sha(cp('S03'))
 stats={z:summary(z) for z in zones}
 assert reg['总计']==95494+sum(v['测线'] for v in stats.values())
 assert sha(src) in (sha(b/'S04_v02.blend'),sha(cp('S03')))
 assert sha(b/'S04_v02.blend')==sha(cp('S04'))==rd(e/'before.json')['sha']
 for z in zones:
    generate(z,stats[z],reg)
    links(w/z/(z+'_Progress_Report.md'))
 # 核对旧版清单中的其他文件均未被替换。
 statusdoc=read(b/'Project_Status.md')
 base=read(b/'README.md');design=read(b/'Building_Design_Table.md')
 archive=read(b/'Archive_Index.md')
 sig=stats['S03']['SHA256']
 rights=sum(t['步行'] for t in stats.values())
 count=sum(t['统计']['对象'] for t in stats.values())
 ntests=sum(t['测线'] for t in stats.values())
 scan=sum(t['截面']['对数'] for t in stats.values())
 previews=sum(len(t['预览']) for t in stats.values())
 rows=[];paths=[]
 for n,z in enumerate(zones):
    f='04_Zone_Modeling/'+z
    paths.append(f'[{z} {labels[n]}]({f}/{z}_Progress_Report.md)')
    rows.append(f"|{z} {labels[n]}|[{stats[z]['统计']['对象']:,} 件]({rel(cp(z))})|[分区报告]({f}/{z}_Progress_Report.md) · [照片对读]({f}/Evidence/照片对读.jpg) · [双梯剖切]({f}/Evidence/双梯与分间.jpg) · [{len(stats[z]['预览'])} 张]({f}/Evidence/审阅索引.jpg)|{stats[z]['测线']:,}|")
 table='\n'.join(rows)
 reportlinks='、'.join(paths)
 link0='04_Zone_Modeling/S03/Evidence'
 now=f"""第四阶段已完成 17 / 32 区，其中 13 区已确认，4 区待确认。其余 15 区尚未开始分区建模。{date} 更新。

## 当前交接 · 躬耕楼①②③

[校园主工程](真实校园建筑项目.blend) · [三翼累计版]({rel(cp('S03'))}) · [开工前 S04 v02](04_Zone_Modeling/S01/Backup/S04_v02.blend) · [合看鸟瞰](04_Zone_Modeling/S03/Preview/26_南组鸟瞰.png)

![三翼总览]({link0}/三翼总览.jpg)

| 分区 | 独立检查点 | 审阅 | 重开测线 |
|---|---|---|---:|
{table}

- 用户确认按原始模型制作东西两端双梯、两大室和小隔间。三栋分设可替换的“躬耕楼”①②③题字。沿街有四层端廊开口、通风方孔与错坡山墙，内院侧采用深窗、格片和挑台菱网。五层走廊接既有 S04。
- ①低位入口只做到原板洞口范围，卷帘和缓坡为推定。②短翼首层南门内退。③东南角格栅转折、短檐后收。背面开窗、用途和不可见结构仍待实测。只在预览进程中试光，不含正式材质与地下空间。
- 纠正白框与折廊腰带相交、首层门垛与吊顶相交、挑台收边、泛水、横肋方向和被门扇挡住的相机。合看层「南三翼 · 合看」含 {count:,} 件，三栋各有独立检查层。{previews} 张预览。三栋外 20,802 个对象指纹及原隔离层网格清单未改变。
- [累计工程回测]({link0}/checkreg.json) {reg['总计']:,} 项通过，含本轮 {ntests:,} 条。另核 {rights:,} 条行走与临边测线、{scan:,} 对候选相交，不计入前数。SHA-256 为 `{sig}`，主工程与 S03 独立版一致。
- 三栋待确认。G02 已确认，S04 原待确认状态保留。建议接续 S05 端塔，核实与折廊末段的两个入口。等待用户确认后再开始。

"""
 history=statusdoc[statusdoc.index('## 当前交接 · S04'):].replace('## 当前交接 · S04','## 上一交接 · S04',1).replace('[主工程](真实校园建筑项目.blend)','[当时工程](04_Zone_Modeling/S01/Backup/S04_v02.blend)',1)
 history=history.replace('- **等待确认。** 建议下一分区为 S01 南一翼，沿已建折廊首个翼口核对板面、翼楼开口和错坡屋面。未开始相邻区。','- S04 待确认。后续依用户指定接续 S01、S02、S03，见页首。')
 history=history.replace('S04 v02 待确认 → S01 → S02 → S03 → S05 → H01','S04 v02、S01 至 S03 v01 待确认 → S05 → H01').replace('S04 南折廊 v02 已完成，待确认。下一建议为 S01 南一翼，尚未开始。','S04 南折廊 v02 与 S01、S02、S03 v01 待确认。下一建议为 S05 端塔。')
 updated='# 学校建筑现实化项目进度\n\n'+now+history
 links(r/'Project_Status.md',now)
 text=base.replace('14 / 32 区，其中 13 区已确认，1 区待确认','17 / 32 区，其中 13 区已确认，4 区待确认').replace('S04 v02 待确认 |','S04 v02 和 S01、S02、S03 v01 待确认 |').replace('例如「S04 · 单区检查」','例如「南三翼 · 合看」「S01 · 单区检查」「S02 · 单区检查」「S03 · 单区检查」「S04 · 单区检查」').replace('    └── S04/', '    ├── S01/\n    ├── S02/\n    ├── S03/\n    └── S04/')
 blurb=f"""南组三翼已完成，待确认。可看[三翼总览]({link0}/三翼总览.jpg)和[南组鸟瞰](04_Zone_Modeling/S03/Preview/26_南组鸟瞰.png)，分栋报告见{reportlinks}。三栋有独立检查点，主工程对应 S03 累计版。

"""
 text=text.replace('[S04 南折廊 v02]',blurb+'[S04 南折廊 v02]',1)
 links(r/'README.md',blurb)
 rec=f"""

**南组三翼 S01、S02、S03 v01（{date}，待确认）**

用户确认按原模两端各设一座折返梯，主段两间大室与小隔间。三栋题字按躬耕楼①②③可换件处理。五层南廊与既有 S04 接板，屋面主脊 22.95 m，短翼 21.92 m。①保留临街低位入口，止于原开洞范围。②南门内退 1.55 m。③短翼格栅转角、短檐后收。用途、背向立面和隐蔽做法待核。以上采用用户确认与模型深化结论，表中早期推定供追溯。

[三翼总览](../{link0}/三翼总览.jpg) · {reportlinks.replace('](04_','](../04_')}
"""
 bible=r/'02_Architecture_Bible/Building_Design_Table.md'
 links(bible,rec)
 ar0='| `真实校园建筑项目.blend` | `'+sha(cp('S04'))+'` |'
 assert ar0 in archive
 ar1=['| `真实校园建筑项目.blend` | `'+sig+'` |']
 for z in zones[::-1]:
    ar1.append(f'| `{rel(cp(z))}` | `{stats[z]["SHA256"]}` |')
    for file in sorted((w/z/'Backup').glob('*.blend')):
        if file.name!='S04_v02.blend':ar1.append(f'| `{rel(file)}` | `{sha(file)}` |')
 ar1.append(ar0.replace('真实校园建筑项目.blend','04_Zone_Modeling/S01/Backup/S04_v02.blend'))
 archive1=archive.replace(ar0,'\n'.join(ar1),1).replace('## 本地仍保留','## 本地仍保留\n\n'+date+' 本地补记。S01、S02、S03 各自的 v01 及过程副本仅存于工作区。Backup 内前区副本反映装配时机位，三栋交付版本已统一修正东梯机位。未上传或删除云端文件。',1)
 for f0 in [r/'README.md',bible,r/'Archive_Index.md']:
    assert sha(f0)==sha(b/f0.name) or sig in read(r/'Project_Status.md')
 if sha(src)!=sig:
    tmp=r/'南三翼_累计待切换.blend'
    backup(cp('S03'),tmp)
    assert sha(src)==sha(b/'S04_v02.blend')
    os.replace(tmp,src)
 assert sha(src)==sig
 for file,txt in [(bible,design.rstrip()+rec),(r/'README.md',text),(r/'Archive_Index.md',archive1)]:
    safe_write(file,txt,b/file.name)
 safe_write(r/'Project_Status.md',updated)
 print('累计工程和交接完成',count,ntests,rights,scan,previews,sig)
if __name__=='__main__':handover()
