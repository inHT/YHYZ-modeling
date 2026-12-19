# 学校建筑现实化项目进度

更新于 2026-12-18。**第四阶段分区建模已处理 2 / 32 区。T06 已确认。T01 教学一翼西梯 v02 已修订并复验，等待用户确认。尚未开始 T05 或其他新区。**

## 当前工程与交接

继续编辑[真实校园建筑项目.blend](真实校园建筑项目.blend)。与 [T01 v02 检查点](04_Zone_Modeling/T01/Project_Building_Zone_T01_v02.blend)的 SHA-256 同为 `34a7d471567d8973410711fa88867b4b31025c15dcafa6cb98383568c8b7b7f6`。默认相机 09 从南廊看西梯入口。主层可看周边关系，「T01 · 单区检查」只显示本区。

**用户明确的 T01–T04 西梯规则**　四翼远离 T05 的楼梯均按南北向、半层平台贴窗墙、实体墙围合、有门组的封闭楼梯间建模。参考[楼梯口实景](游戏地图现实参考图片/楼梯口.jpg)、[设计表修订](02_Architecture_Bible/Building_Design_Table.md)和 [T01 v02 走向图](04_Zone_Modeling/T01/Evidence/V02/南北走向核对.png)。T02、T03、T04 当前白模仍是旧梯井，在各自获准时重开楼板并逐翼复核，不能直接沿用旧梯和栏杆。T05 不在本次修订范围内。

- [T01 v02 区域报告](04_Zone_Modeling/T01/T01_Progress_Report_v02.md) · [门口实景对照](04_Zone_Modeling/T01/Evidence/V02/楼梯口实景对照.jpg) · [36 图索引](04_Zone_Modeling/T01/Evidence/V02/审阅索引.jpg)
- [西梯入口](04_Zone_Modeling/T01/Preview/V02/30_按照片看梯口.png) · [梯内](04_Zone_Modeling/T01/Preview/V02/31_入门看北窗.png) · [半层平台](04_Zone_Modeling/T01/Preview/V02/33_半层临窗转身.png) · [二层平面](04_Zone_Modeling/T01/Preview/V02/34_西端二层平面.png) · [纵剖](04_Zone_Modeling/T01/Preview/V02/26_西梯南北剖面.png) · [横剖](04_Zone_Modeling/T01/Preview/V02/32_楼梯间横剖面.png) · [三处接楼线框](04_Zone_Modeling/T01/Preview/V02/29_三向接楼线框.png)
- [构件清单](04_Zone_Modeling/T01/Evidence/V02/root.csv) · [根工程测点](04_Zone_Modeling/T01/Evidence/V02/root.json) · [旧区回测](04_Zone_Modeling/T01/Evidence/V02/regression.json) · [验收记录](04_Zone_Modeling/T01/Evidence/V02/checks.json)

## 第四阶段第 02 区　T01 教学一翼 v02

1. [首版存档](04_Zone_Modeling/T01/Project_Building_Zone_T01_v01.blend)和[首版报告](04_Zone_Modeling/T01/T01_Progress_Report.md)保留。旧版按主体白模制作的东西向开放梯已作废。此次仅替换 T01 的 152 个关联对象，装入 279 个对象，另有 1,804 个本区网格对象指纹未变。T01 现有 2,083 个网格对象、352 份网格数据、35 台审查相机。
2. 原五层 25 间教室、双窗、外廊、入口、挑台、花格、屋顶和三向接缝保留。西梯改为四组南北双跑，四处半层贴北窗墙，设全高侧墙和中墙、五层门组、墙裙及靠墙扶手。西侧另有贯通 T06 的通廊。
3. 989 条西梯专项、更新后的 634 项本区检查与 225 个分间墙测点通过。T06 的 219 项与原主体 67 个标高回测一致。区外 1,473 个对象指纹一致。最终拓扑和接触检查通过，截面抽查未见超阈值交叠。
4. 实景支持走向、围合与门厅形式。精确尺寸、窗格、开门状态、管线、未见部位及西挑台、设备和排水布置仍含推定。试光色和材料仅供预览。实测、机电、室内陈设、正式材质与场地尚未完成。

## 第四阶段第 01 区归档　T06 已确认

[T06 检查点](04_Zone_Modeling/T06/Project_Building_Zone_T06_v01.blend)与 [T01 开工前的备份](04_Zone_Modeling/T01/Backup/T06_真实校园建筑项目.blend)的 SHA-256 同为 `53d4c11310f0aae020ead44926c3c39502683c88db2f106907b07942148376b3`。[T06 交接时的进度](04_Zone_Modeling/T01/Backup/T06_Project_Status.md)、[阶段三根备份](04_Zone_Modeling/T06/Backup/03_真实校园建筑项目.blend)与[阶段三进度](04_Zone_Modeling/T06/Backup/03_Project_Status.md)保留。

- [区域报告](04_Zone_Modeling/T06/T06_Progress_Report.md) · [25 图索引](04_Zone_Modeling/T06/Evidence/审阅索引.jpg) · [阶段对读](04_Zone_Modeling/T06/Evidence/阶段对读.jpg) · [构件清单](04_Zone_Modeling/T06/Evidence/root.csv) · [根工程测点](04_Zone_Modeling/T06/Evidence/root.json) · [验收记录](04_Zone_Modeling/T06/Evidence/checks.json)
- [正面](04_Zone_Modeling/T06/Preview/01_广场正望.png) · [中庭](04_Zone_Modeling/T06/Preview/03_中庭仰望.png) · [独立轴测](04_Zone_Modeling/T06/Preview/16_分区等轴测.png) · [全局接楼关系](04_Zone_Modeling/T06/Preview/08_四翼接口.png) · [西廊](04_Zone_Modeling/T06/Preview/22_上层出廊.png) · [剖切](04_Zone_Modeling/T06/Preview/20_前厅剖切.png) · [接缝线框](04_Zone_Modeling/T06/Preview/25_接楼线框.png)

以下四条为 T06 交接时的记录。

1. 本轮获用户授权自主选择一区。按总控、Prompt 4 与统一执行规则，核对实际工程、建筑调查、分区、第三阶段交接、设计规范、实景与原始参照。未读取 Prompt 5–8 正文。
2. 完成门厅深拱及后退竖肋、侧窗、双缓坡与转向平台、三层环廊、下沉庭心、分片玻璃采光顶、南北西廊遮阳及防护、院口台阶和六端接缝。沿用原拱、主次梁、柱网等 20 个对象。现 T06 有 376 个网格对象、171 份网格数据、24 台新增相机。05 下 T06 与 06 下 T06 顶构共同组成单区。视图层「T06 · 单区检查」可单独查看。00_REFERENCE 下保留唯一原始实例。
3. 已修复旧坡上口、扶手和花格干涉、连接片、玻璃试光及剖切视点。主文件与检查点分别重开，工作台复渲像素一致。本区 219 条射线通过，原 67 项高度复测无变化。区外 1,131 个场景对象指纹一致。未检出失联实体或开边等拓扑问题，碰撞为截面抽查。
4. 预览采用临时材质与灯光，保存工程使用工作台识别色。双侧坡、环廊曲率、题字字形、种植盘、屋面找坡和暗排为设计推定。设备、最终材料、室内、场地及真实尺寸未完成或未核实。相邻教学翼西梯及防护仍为第三阶段状态。

## 建议顺序　每次只执行一个区

|组团|顺序|先后理由|
|---|---|---|
|教学与运动接口|T06 已确认 → T01 待确认 → **T05** → C04 → F01 → T02 → T03 → T04 → T07|先定样翼窗墙与梯端，再闭合桥头及看台，重复翼按各自接口调整，最后核三院|
|前庭及公共建筑|G01 → L01 → L02 → G02|先核对景与两馆高差，再定前庭|
|南翼|S04 → S01 → S02 → S03 → S05 → H01|以折廊和车道为基准，再依次接翼楼、塔体和场馆|
|生活与低廊|R01 → C02 → D01 → D02 → D04 → D03 → D05 → C03 → C01 → C05|先核餐厅和样栋，再处理短翼、楼群及低廊|
|室外运动|F02 → F03 → F04|以看台及既有建筑边界核对运动场地|

用户确认 T01 后，建议只做 **T05 教学东侧通廊**。先核 X=13.14 m 处五层齐平接口，保留 T01 的东端门、廊侧接条和屋面止线。复用 W2、RA1 与 SC1，核对四翼开口、转角谷线、二层三组桥头短梯与首层车道净空。C04 桥面和 F01 看台只作对位参照。后续排序是建议，尚未执行。

---

## 第三阶段历史记录（以下为当时状态）

当时 Prompt 3 已完成并验证。原始状态详见[备份](04_Zone_Modeling/T06/Backup/03_Project_Status.md)。

### 第三阶段工程

- [当时根工程](04_Zone_Modeling/T06/Backup/03_真实校园建筑项目.blend)与[第三阶段存档](03_Main_Structure/Main_Structure.blend)为同版，两者 SHA-256 均为 `72c86f44d3898b90e2b26bf3f2bb0e8dde7e42b8d6752a1abe87a3af6ca0ff44`。第二阶段[根工程备份](03_Main_Structure/Backup/02_真实校园建筑项目.blend)与[历史状态](03_Main_Structure/Backup/02_Project_Status.md)保留。Working.blend 是建模前的起点，不用于继续编辑。
- [主体报告](03_Main_Structure/Structure_Progress_Report.md) · [构件清单](03_Main_Structure/Evidence/components.csv) · [根工程测点](03_Main_Structure/Evidence/root.json) · [验收记录](03_Main_Structure/Evidence/checks.json) · [设计规范](02_Architecture_Bible/Architecture_Bible.md)
- [整体白模](03_Main_Structure/Preview/白模_01_整体等轴测.png) · [总平面对比](03_Main_Structure/Preview/A_同位总图.png) · [轴测对比](03_Main_Structure/Preview/B_同位轴测.png) · [近景](03_Main_Structure/Preview/C_结构近景.png) · [桥面及南廊](03_Main_Structure/Preview/D_跨接剖面.png) · [西厅及体育馆](03_Main_Structure/Preview/E_场馆剖面.png)

## 第三阶段已执行

1. 用户已指定启动第三阶段。核对项目规则、前两阶段成果与原始主参照，单独提取 Prompt 3。使用 Blender 5.0.1 建立独立主体，32 个区号有对应几何。四翼三院、东西门厅、图书馆与低厅、南翼折廊、塔体、体育馆、看台、五栋公寓、餐厅和通路已建。室外场地保留范围和高差。
2. 00_REFERENCE 下保留一份原始实例、索引、标高与旧相机，默认隐藏。禁止重复追加。主体共 1,064 个对象、370 个网格数据块，分区和层位可检索。顶构集中到 06_ROOF_STRUCTURE。27 台审查相机。平面 0.73 m/BU，Z=0 为道路。教学和南翼 3.90 m、公寓 3.60 m、餐厅 4.50 m 层高。
3. 修正入口柱位、侧坡、楼梯和墙梁相交、门洞及南场边界。桥面 Y=12、64、118 BU，均 +5.65 m。桥下实体段 +4.85 m，南折廊过车段 +4.60 m。两份工程分别重开，67 个测点通过，默认轴测重渲与交付图逐像素一致。主体评估网格 131,808 面，未检出开边、边绕序不一致、孤立点或退化面。碰撞检查为截面抽查。

## 保留事项与下一步

- 现为可编辑主体白模。尚无正式门窗、完整防护、外墙饰面、设备、完整交通与室内、最终材质、灯光和环境。试光仅在预览中使用。未核实实测比例、方位、南翼楼号、低厅用途与大跨度屋面节点。
- 等待确认主体与比例。经用户确认并明确目标区域后，再读取对应阶段提示。建议优先 T06 教学门厅及西廊，核对前框与环廊、侧坡和透视关系。目前没有执行分区深化。

---

## 第二阶段历史记录（以下为当时状态）

- 用户已指定开始第二阶段。已核对上一阶段成果和原始模型，读取 Prompt 2 并制定 [Architecture Bible](02_Architecture_Bible/Architecture_Bible.md)、[32 区设计表](02_Architecture_Bible/Building_Design_Table.md)、[材质计划](02_Architecture_Bible/Material_Library_Plan.md)、[执行计划](02_Architecture_Bible/Modeling_Execution_Plan.md)。完整验收与补正见[阶段报告](02_Architecture_Bible/Stage_02_Report.md)。
- [当时根工程](03_Main_Structure/Backup/02_真实校园建筑项目.blend)与[第二阶段存档](02_Architecture_Bible/Design_Reference.blend)已分别在 Blender 5.0.1 重开渲染。SHA-256 均为 `b2374994eac84dce30c039df937e224dc0d56d74c737b0a63724afa5ec0f0ef4`。[初始工程备份](02_Architecture_Bible/Backup/00_真实校园建筑项目.blend)与[历史状态](02_Architecture_Bible/Backup/01_Project_Status.md)已保留。不要再次追加参考集合。
- 根工程含一份非破坏性比例参照、32 个索引、37 个标高及接口定位点、轴测相机与四份文档。正式几何、材质和环境均未开始。[定位图](02_Architecture_Bible/Preview/01_校园定位.png) · [窗组](02_Architecture_Bible/Preview/02_教学窗组.png) · [双拱](02_Architecture_Bible/Preview/03_入口对景.png) · [桥面](02_Architecture_Bible/Preview/04_跨路平台.png) · [体量及色样](02_Architecture_Bible/Preview/05_体量与材料.png) · [比例参照渲染](02_Architecture_Bible/Preview/06_比例参照.png)
- 工作平面暂取 0.73 m/BU，道路 0.00，首层通常 +0.45。实例竖向 0.65 只用于对比。正式标高以规范为准，教学与南翼层高 3.90，公寓 3.60，餐厅 4.50 m。C04 修订范围及桥面中心 Y=12、64、118 BU，优先查[新版坐标表](02_Architecture_Bible/Evidence/controls.csv)。
- 未决项包括实测尺度、地理方位、南翼楼号、低厅归属、屋面与设备构造。仅在用户确认后再读取对应阶段提示，建议先核主体轴线、三院、桥头和车道高差。

---

## 第一阶段历史记录（以下为当时状态，原根工程现已备份）

### 已执行

- 本次启动时没有旧状态文件，故新建本文。总控文件的实际名称为 [MASTER PROMPT.md](MASTER%20PROMPT.md)。阶段提示只读取了 Prompt 1。
- 用本机 Blender 5.0.1 逐一打开三份导出和根工程，对照实际渲染、场景数据、拓扑和世界坐标。主参考为 [共享图集分块版](MC地图（共享图集分块）.blend)。按方块版用来辨认对象用途，合并版用于对照。未重复导入。
- 已查阅全部 104 个本地图像文件，其中 103 份内容不同。已核对公开资料和报道实景，整理 32 个调查单元、16 张图纸和对象映射。
- [原始工程](02_Architecture_Bible/Backup/00_真实校园建筑项目.blend) 仍为初始场景。三份导出、根工程及参考照片哈希均与调查前一致。没有开始正式建模、设计定稿或材料制作。

### 第一阶段成果

- [分析报告](01_Building_Analysis/Building_Analysis_Report.md) · [模型对比](01_Building_Analysis/Model_Comparison.md) · [分区检索表](01_Building_Analysis/Building_Zone_Map.md)
- [本地照片逐张索引](01_Building_Analysis/Photo_Index.md) · [来源及可信度](01_Building_Analysis/Reference_Source_List.md)
- [独立调查工程](01_Building_Analysis/Campus_Survey.blend) · [等轴测](01_Building_Analysis/Preview/01_等轴测.png) · [分区图](01_Building_Analysis/Preview/07_建筑分区.png) · [立面对读](01_Building_Analysis/Preview/15_四向对读.png) · [水平剖切](01_Building_Analysis/Preview/16_水平剖切.png)

调查副本从根工程另存，仅在副本内隐藏初始三对象，追加 Linker Renderable Bake，添加调查识别色及 01 · 调查视图 集合。重开验证 133 个分块、5,039,828 个地形面、13 台调查相机，无缺失文件图像或外链库。重渲染图 01 与交付图内的原始渲染区逐像素一致。副本 SHA-256 为 `A1587E2AC8EA386A8DEE22D1DFFD8EB3231430B7ED605313E0999AB3A2F3A211`。

### 第一阶段未决项与后续建议

世界坐标不变，+Z 向上，道路 Z = −42。米制比例、地理北向、南侧功能分配、报告厅准确归属、真实棚顶和设备层待核。用地面积反算仅作量级检查，未应用缩放。按方块版来自较新 Blender 文件版本，5.0.1 打开有兼容警告。

经用户确认后，建议优先校准水平与垂直比例，复核关键连接和照片缺口。下一阶段尚未执行，未生成正式建筑或设计规范。

