# 学校建筑现实化项目进度

更新于 2026-12-18。**Prompt 2 已完成并验证，等待用户确认。未读取 Prompt 3–8 正文，未进入 Prompt 3。**

## 当前工程与设计依据

- 用户已指定开始第二阶段。已核对上一阶段成果和原始模型，读取 Prompt 2 并制定 [Architecture Bible](02_Architecture_Bible/Architecture_Bible.md)、[32 区设计表](02_Architecture_Bible/Building_Design_Table.md)、[材质计划](02_Architecture_Bible/Material_Library_Plan.md)、[执行计划](02_Architecture_Bible/Modeling_Execution_Plan.md)。完整验收与补正见[阶段报告](02_Architecture_Bible/Stage_02_Report.md)。
- [当前根工程](真实校园建筑项目.blend)与[第二阶段存档](02_Architecture_Bible/Design_Reference.blend)已分别在 Blender 5.0.1 重开渲染。SHA-256 均为 `b2374994eac84dce30c039df937e224dc0d56d74c737b0a63724afa5ec0f0ef4`。[初始工程备份](02_Architecture_Bible/Backup/00_真实校园建筑项目.blend)与[历史状态](02_Architecture_Bible/Backup/01_Project_Status.md)已保留。不要再次追加参考集合。
- 根工程含一份非破坏性比例参照、32 个索引、37 个标高及接口定位点、轴测相机与四份文档。正式几何、材质和环境均未开始。[定位图](02_Architecture_Bible/Preview/01_校园定位.png) · [窗组](02_Architecture_Bible/Preview/02_教学窗组.png) · [双拱](02_Architecture_Bible/Preview/03_入口对景.png) · [桥面](02_Architecture_Bible/Preview/04_跨路平台.png) · [体量及色样](02_Architecture_Bible/Preview/05_体量与材料.png) · [比例参照渲染](02_Architecture_Bible/Preview/06_比例参照.png)
- 工作平面暂取 0.73 m/BU，道路 0.00，首层通常 +0.45。实例竖向 0.65 只用于对比。正式标高以规范为准，教学与南翼层高 3.90，公寓 3.60，餐厅 4.50 m。C04 修订范围及桥面中心 Y=12、64、118 BU，优先查[新版坐标表](02_Architecture_Bible/Evidence/controls.csv)。
- 未决项包括实测尺度、地理方位、南翼楼号、低厅归属、屋面与设备构造。仅在用户确认后再读取对应阶段提示，建议先核主体轴线、三院、桥头和车道高差。

---

## 第一阶段历史记录（以下为当时状态，原根工程现已备份）

### 已执行

- 本次启动时没有旧状态文件，故新建本文。总控文件的实际名称为 [MASTER PROMPT.md](MASTER%20PROMPT.md)。阶段提示只读取了 Prompt 1。
- 用本机 Blender 5.0.1 逐一打开三份导出和根工程，对照实际渲染、场景数据、拓扑和世界坐标。主参考为 [共享图集分块版](MC地图（共享图集分块）.blend)。按方块版用来辨认对象用途，合并版用于对照。未重复导入。
- 已查阅全部 104 个本地图像文件，其中 103 份内容不同。已核对公开资料和报道实景，整理 32 个调查单元、16 张图纸和对象映射。
- [原始工程](真实校园建筑项目.blend) 仍为初始场景。三份导出、根工程及参考照片哈希均与调查前一致。没有开始正式建模、设计定稿或材料制作。

### 第一阶段成果

- [分析报告](01_Building_Analysis/Building_Analysis_Report.md) · [模型对比](01_Building_Analysis/Model_Comparison.md) · [分区检索表](01_Building_Analysis/Building_Zone_Map.md)
- [本地照片逐张索引](01_Building_Analysis/Photo_Index.md) · [来源及可信度](01_Building_Analysis/Reference_Source_List.md)
- [独立调查工程](01_Building_Analysis/Campus_Survey.blend) · [等轴测](01_Building_Analysis/Preview/01_等轴测.png) · [分区图](01_Building_Analysis/Preview/07_建筑分区.png) · [立面对读](01_Building_Analysis/Preview/15_四向对读.png) · [水平剖切](01_Building_Analysis/Preview/16_水平剖切.png)

调查副本从根工程另存，仅在副本内隐藏初始三对象，追加 Linker Renderable Bake，添加调查识别色及 01 · 调查视图 集合。重开验证 133 个分块、5,039,828 个地形面、13 台调查相机，无缺失文件图像或外链库。重渲染图 01 与交付图内的原始渲染区逐像素一致。副本 SHA-256 为 `A1587E2AC8EA386A8DEE22D1DFFD8EB3231430B7ED605313E0999AB3A2F3A211`。

### 第一阶段未决项与后续建议

世界坐标不变，+Z 向上，道路 Z = −42。米制比例、地理北向、南侧功能分配、报告厅准确归属、真实棚顶和设备层待核。用地面积反算仅作量级检查，未应用缩放。按方块版来自较新 Blender 文件版本，5.0.1 打开有兼容警告。

经用户确认后，建议优先校准水平与垂直比例，复核关键连接和照片缺口。下一阶段尚未执行，未生成正式建筑或设计规范。
