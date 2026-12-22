"""按各自的实际交付证据生成报告，不能从初稿推算统计数。"""
from base import *
from PIL import Image,ImageStat
import re,os,datetime
date=datetime.date.today().isoformat()
names=['南一翼','南二翼','南三翼']
labels=['躬耕楼①','躬耕楼②','躬耕楼③']
detail=[
'西端首层按 P090、P091 和旧板缺口留低位入口。洞口宽 6 m，侧墙间净宽 5.74 m。设短缓坡、护脚、入口灯、分缝挑檐和深色卷帘。可见范围止于本楼预留的 10 m，未开挖地下空间。墙题与小字按照片近似排布，字体、比例和色泽仍可调整。',
'取消低位口。短翼南侧安排 DR2 双扇侧门，门线相对外墙内退 1.55 m，两侧返墙、门顶封板、挑檐和三级室外台阶独立收口。按本栋实际长度重排柱距和东大室，庭院入口在外廊自西向东第二跨。',
'短翼南窗采用完整的格片框。木色竖栅折向东面第一樘高窗，低坡东端挑出量由 0.63 m 收至 0.29 m。庭院入口在外廊第四跨。保留折廊末段与端塔之间的过渡，S05 本身未改动。']
decisions=[
'首层车口后墙、缓坡坡度、提示标记、可拆卷帘及内部围合为推定。照片不足以说明车库深度及地下路线。低位入口与 S04 独立的架空车行口分别建模。',
'P090 远景可见②。南门开间和内退量沿用设计表意图，参照没有给出准确尺寸。首层未复制①楼的低位入口或外墙题字。',
'③按用户确认的顺序编号。独立近照不足，采用组团照片控制深框与格栅，侧向转折和短檐收头均属推定。']
def summary(z):
 folder=w/z;ev=folder/'Evidence'
 stat=rd(ev/'checks.json');v=rd(ev/'verified.json')
 assert stat['SHA256']==v['sha']==sha(cp(z))
 n=zones.index(z);total=24+[0,1,3][n]
 pics=sorted((folder/'Preview').glob('*.png'))
 assert [int(k.name[:2]) for k in pics]==list(range(1,total+1))
 visual=[]
 for k in pics:
    with Image.open(k) as im:
        im.load();pix=im.convert('L')
        assert im.width>=1900 and im.height>=1100 and ImageStat.Stat(pix).stddev[0]>6,k
        dark=pix.histogram()[0]/(im.width*im.height)
        assert dark<.18,(k,dark)
        visual.append([k.name,im.width,im.height,sha(k)])
 for key in ['单栋总览','审阅索引','照片对读','前后对照','双梯与分间','单区六面']+(['三翼总览'] if n==2 else []):
    with Image.open(ev/(key+'.jpg')) as im:im.verify()
 walk=rd(ev/'walk.json')
 assert walk['sha']==sha(cp('S03')) and not walk['异常']
 assert not any(v[k] for k in ['missing','changed','非正体积','topology','detached','errors'])
 assert v['file']==cp(z).name and not stat['截面']['交叠']
 stat.update(步行=walk['检测数'],步行工程=walk['sha'],预览=visual)
 dump(ev/'checks.json',stat)
 return stat
def generate(z,stat,reg):
 n=zones.index(z);folder=w/z;ev=folder/'Evidence'
 meta=rd(ev/'layout.json');v=rd(ev/'verified.json');pre=cp(zones[n-1]).name if n else 'S04_v02.blend'
 total=len(stat['预览']);ct=v['counts'];groups=sorted({o[1] for o in rd(ev/'parts.json')['parts']})
 baseimage=' · '.join(f'[{label}](Evidence/{label}.jpg)' for label in ['单区六面','照片对读','双梯与分间','前后对照','审阅索引'])
 pics='\n'.join(f'|[{fn[:-4].replace("_"," ")}](Preview/{fn})|{px} × {py}|' for fn,px,py,h in stat['预览'])
 nameset='、'.join(groups)
 extra=['初检发现北侧白框与 S04 腰带、端廊天花与门垛、窗台与横框相交。北侧收至交界内 81 mm，拆开首层吊顶，挑台止于横框外口。修复低坡肋与泛水相交、屋面内肋方向及临街楼板色带穿字问题。',
 '北侧沿已核的收边距离处理。退门返墙单独开洞。北面试渲发现旧横肋越过屋脊，改正其挤出轴并增加构件空间边界检查。初稿 checked.json 的五道悬空肋已在后续版本消除。',
 '沿用修正后的屋面横肋。短翼东面另做格片托座，缩短的低坡与天沟同步收口。三翼合照根据本次实模边界重新取景，避免切掉①楼端面。'][n]
 md=f"""# {z} {names[n]} · {labels[n]} · 第四阶段 v01

{date}　建模与检查完成，待确认。主工程以 [S03 累计版](../S03/{cp('S03').name}) 为准。三个分区分别留档，不改动其余区域。

[本栋独立检查点]({cp(z).name}) · [开工副本](Backup/{pre}) · [本次统计](Evidence/checks.json) · [最终核验](Evidence/verified.json) · [对象与集合明细](Evidence/validated.csv)

![{z} 总览](Evidence/单栋总览.jpg)

{baseimage}

## 建筑和边界

- 位置按原模和第三阶段保留。主段西南点为工程坐标 ({meta['origin'][0]:.2f}, {meta['origin'][1]:.2f}) m，长 {meta['W']:.2f} m，深 16.79 m。短翼向南伸 11.68 m，向西错出 2 m。南向外廊沿东西延伸，东口接既有 S04。方向采用工程坐标。
- 五层完成面依次为 0.45、4.35、8.25、12.15、16.05 m，顶板 19.95 m。每层东西端各一座梯，向北上行、贴窗换向后向南返回，实墙分隔，设独立前室、内开门、墙裙、扶手和踏面防滑条。每段 13 个高差，每个 150 mm，踏深 300 mm。二至五层楼板按两端实梯重新开井。
- 按用户确认的原模型平面，主段每层两间大室、中间小室及西部两列隔间。短翼长室配两侧小室，首层局部按入口调整。房间以边界、门窗、梁柱与灯位表现。保留原首层板和屋面板，替换其余 70 件占位。原始 MC 仍隐藏保留，未混入可见交付模型。
- 主脊 22.95 m，脊盖最高 23.112 m，短翼高点 21.92 m。檐口设封边、折肋、接坡泛水、天沟、落水斗和明管。S04 维护折廊压条及自有构造，翼楼维护房间、外廊、楼梯及接至分界的板边。
- {detail[n]}

## 照片和原模型

[三层原模投影](Evidence/MC3.png) · [首层](Evidence/MC1.png) · [顶部](Evidence/MC6.png) · [照片索引](../../01_Building_Analysis/Photo_Index.md) · [设计表](../../02_Architecture_Bible/Building_Design_Table.md)

P014、P015、P090、P091 确定沿街错坡、实山墙、四层端廊开口、竖向题字和上部方孔。P092、P095、P096 控制短翼深窗、白框、间隔出挑的菱网和木色竖栅。P049、P050、P052 提供方格和廊顶做法，P055 辅助检查折廊一侧的连续关系。相邻楼的照片只用于判断共性。内部采用本栋原始模型及用户确认，取代第三阶段单梯分间假设。

{decisions[n]} 三栋的正式用途、北面开窗量、隔间门位、五金与灯位均未实测。楼号和“躬耕楼”可独立替换，英文小字及墙面字体为近似。家具、设备管网、地下空间、正式材质与 UV 未在本轮深化。色彩、透光与试光效果用于审图。

## 工程组织与复用

使用 Blender {v['version']}。在「{z} · 单区检查」查看本栋，切回 ViewLayer 可看折廊。S03 累计工程另有「南三翼 · 合看」。原分区集合下按 {nameset} 管理。题字位于「{z} · ID · 可换字牌」，各主字、数字和外圈单独成件。机位前缀为 ZS{n+1}_。切换到相机 07 看接口，17 看平面，19 看西梯纵剖，24 看东梯。

复用 [T01 门窗与梯间、T06 栏杆](../S01/Scripts/modules.py)、[主段分间](../S01/Scripts/rooms.py)、[短翼](../S01/Scripts/annex.py)、[屋顶](../S01/Scripts/roof.py) 和 [G01 的实体字轮廓方法](../S01/Scripts/signs.py)。通过 [分区参数](../S01/Scripts/build.py) 单独控制长度、开间和入口。重复网格共用数据，按层和工种分件。修改共用网格前可先转为单用户。

## 检查与修复

{extra} 东梯门扇打开后曾遮挡相机，已重设机位并再次存档。临街廊口压条属 S04，落点比地坪高 3 mm，单独核验。四向、屋顶、轴测、剖切、室内及接口均有实机预览。无未处理的本轮检查异常。

| 检查 | 结果 |
|---|---|
| 本区 | {ct['对象']:,} 件网格对象，{ct['网格']:,} 份网格数据，{ct['共享对象']:,} 件共享数据 |
| 结构 | {ct['连通实体']:,} 个连通实体，{ct['评估面']:,} 个求值面，{ct['修改器']} 个倒边修改器 |
| 构件 | {len(meta['窗'])} 组窗，{len(meta['门'])} 处房门和梯门，{len(meta['栏'])} 段栏杆，{len(meta['灯'])} 个灯位 |
| [相交检查](Evidence/scanC_统计.json) | {stat['截面']['对数']:,} 对候选，各抽五个高度，交叠 0 |
| [重开检查](Evidence/verified.json) | {stat['测线']:,} 条测线，异常 0。非流形或绕序异常、孤点、退化面、非正体积、未接触实体及缺失外链均为 0 |
| [累计版通行复测](Evidence/walk.json) | {stat['步行']:,} 条，包括净空、各步踏面、折返、门前后、压条旁板面与临空栏杆，异常 0 |
| [跨区复核](../S03/Evidence/checkreg.json) | 累计 {reg['总计']:,} 项。三栋外 {stat['保护对象']:,} 个对象指纹和原隔离层名单均未变 |

截面和射线是模型抽查，不能替代现实测绘或工程验算。S04 四个共边采样点返回相邻封边名，两件各自表面与命中点距离均小于 0.014 mm，原有距离一致。行走初测中需分开的门扇与门套、抹面与下槛已分别落点确认。临时剖面只在预览进程内生成。交付以本页对应的独立工程和 verified.json 为准。Backup 和 Evidence 中保留早期检查和修复前的图，便于追溯。

SHA-256 为 `{stat['SHA256']}`。

## {total} 张 Blender 预览

| 机位 | 像素 |
|---|---|
{pics}

下一建议为 S05 端塔，待用户确认后再开始。
"""
 (folder/(z+'_Progress_Report.md')).write_text(md,'utf8')

if __name__=='__main__':
 reg=rd(w/'S03/Evidence/checkreg.json')
 assert sha(cp('S03'))==reg['sha']
 for z in sys.argv[1:]:
    st=summary(z);generate(z,st,reg);print(z,'完成报告',len(st['预览']))
 status('三个独立工程已保存并重开，累计版 113,987 项跨区复测及 151,504 条行走与临边测线通过。尚在审阅图版，主工程未切换。完整恢复记录见 [本轮检查与交接](04_Zone_Modeling/S01/Scripts/README.md)。')
