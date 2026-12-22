**非官方项目声明**

本项目为个人独立创作的校园建筑三维可视化项目，使用 Blender 及 AI 辅助技术进行制作，旨在探索建筑数字化重建、三维建模与视觉艺术表现。

本项目以现实校园建筑为参考，部分建筑结构、尺寸、材质及环境细节经过艺术化处理和合理推断，不保证与现实情况完全一致，不可作为实际测绘、工程施工或导航依据。

本项目并非学校官方项目，与学校不存在官方合作、委托或授权关系，亦不代表学校立场。

公开版本不包含有意收集或披露的师生个人隐私、非公开安防信息及其他敏感校园信息。

如相关权利人认为本项目涉及其合法权益，请联系作者进行核实与处理。

---

# 余杭一中建模仿真项目

根据已有 Minecraft 地图导出模型，结合现场照片与公开资料，在 Blender 中重建余杭第一中学（杭州二中余杭学校）的校园建筑，并推进到可继续编辑的三维可视化工程。建模与文档整理过程中使用了 AI 辅助。

当前公开仓库对应本地工作区 `YHYZ-modeling`。工程仍在进行中：第一至第三阶段已完成，第四阶段分区建模已完成 17 / 32 区，其中 13 区已确认，4 区待确认。

![第三阶段整体白模](03_Main_Structure/Preview/白模_01_整体等轴测.png)

## 当前进度

进度以 [Project_Status.md](Project_Status.md) 和实际工程文件为准。

| 阶段 | 内容 | 状态 |
|---|---|---|
| 1 | 原始建筑分析与结构调查 | 已完成 |
| 2 | 建筑设计规划与 Architecture Bible | 已完成 |
| 3 | 建筑主体结构现实化重建 | 已完成 |
| 4 | 指定建筑区域的分区建模 | T06、T01 v03、T05 v02、C04 v01 已确认，T04 v02、T03 v01、T02 v01、F01 v01 已确认，T07 v01 已确认，G01 v01 已确认，L01 与 L02 v01 已确认，G02 v01 已确认，S04 v02 和 S01、S02、S03 v01 待确认 |
| 5 | 建筑立面与真实构造细节 | 未开始 |
| 6 | 真实材质、UV 与纹理制作 | 未开始 |
| 7 | 校园环境、自然光照与最终渲染 | 未开始 |
| 8 | 最终质量检查与项目交付 | 未开始 |

已确认的第四阶段分区：

- [T06 教学门厅及西廊](04_Zone_Modeling/T06/T06_Progress_Report.md)
- [T01 教学一翼 v03](04_Zone_Modeling/T01/T01_Progress_Report_v03.md)
- [T05 教学东侧通廊 v02](04_Zone_Modeling/T05/T05_Progress_Report_v02.md)
- [C04 看台跨路平台 v01](04_Zone_Modeling/C04/C04_Progress_Report.md)

已确认 [T04 v02 西梯及北端墙修订](04_Zone_Modeling/T04/T04_Progress_Report_v02.md)、[T03 教学三翼](04_Zone_Modeling/T03/T03_Progress_Report.md) 和 [T02 教学二翼](04_Zone_Modeling/T02/T02_Progress_Report.md)。[F01 看台及附房](04_Zone_Modeling/F01/F01_Progress_Report.md) 已确认。[T07 三院](04_Zone_Modeling/T07/T07_Progress_Report.md) 已确认。可看[三院总览](04_Zone_Modeling/T07/Evidence/三院总览.jpg)、[南院下行梯](04_Zone_Modeling/T07/Evidence/南院下行梯.jpg)、[实景对读](04_Zone_Modeling/T07/Evidence/实景对读.jpg)和[预览索引](04_Zone_Modeling/T07/Evidence/审阅索引.jpg)。独立检查点保留在本机。

[G01 临街主门](04_Zone_Modeling/G01/G01_Progress_Report.md) 已确认。可看[主门总览](04_Zone_Modeling/G01/Evidence/主门总览.jpg)、[实景对读](04_Zone_Modeling/G01/Evidence/实景对读.jpg)、[门洞实测](04_Zone_Modeling/G01/Evidence/门洞实测.jpg)和[预览索引](04_Zone_Modeling/G01/Evidence/审阅索引.jpg)。

当前主工程包含立春图书馆 [L01 东馆](04_Zone_Modeling/L01/L01_Progress_Report.md) 与 [L02 低厅](04_Zone_Modeling/L02/L02_Progress_Report.md)，均已确认。可看[两馆总览](04_Zone_Modeling/L02/Evidence/两馆总览.jpg)、[剖切平面](04_Zone_Modeling/L02/Evidence/两馆平面.jpg)、[东馆对照](04_Zone_Modeling/L01/Evidence/实景对读.jpg)及[低厅内景](04_Zone_Modeling/L02/Evidence/西厅内景.jpg)。低厅功能和座席数是建模推定。

[G02 轴线前庭 v01](04_Zone_Modeling/G02/G02_Progress_Report.md) 已确认。可查看[轴线前庭](04_Zone_Modeling/G02/Evidence/前庭总览.jpg)、[实景对读](04_Zone_Modeling/G02/Evidence/实景对读.jpg)、[步行与日夜](04_Zone_Modeling/G02/Evidence/步行与日夜.jpg)和[40 张预览索引](04_Zone_Modeling/G02/Evidence/审阅索引.jpg)。

南组三翼已完成，待确认。可看[三翼总览](04_Zone_Modeling/S03/Evidence/三翼总览.jpg)和[南组鸟瞰](04_Zone_Modeling/S03/Preview/26_南组鸟瞰.png)，分栋报告见[S01 躬耕楼①](04_Zone_Modeling/S01/S01_Progress_Report.md)、[S02 躬耕楼②](04_Zone_Modeling/S02/S02_Progress_Report.md)、[S03 躬耕楼③](04_Zone_Modeling/S03/S03_Progress_Report.md)。三栋有独立检查点，主工程对应 S03 累计版。

[S04 南折廊 v02](04_Zone_Modeling/S04/S04_Progress_Report.md) 已完成，待确认。可查看[南折廊总览](04_Zone_Modeling/S04/Evidence/南折廊总览.jpg)、[车口定位](04_Zone_Modeling/S04/Evidence/车口定位.jpg)、[转角复查](04_Zone_Modeling/S04/Evidence/转角复查.jpg)和[36 张预览](04_Zone_Modeling/S04/Evidence/审阅索引.jpg)。

## 打开工程

1. 安装 [Git LFS](https://git-lfs.com/)，再克隆本仓库。根工程 `真实校园建筑项目.blend` 通过 LFS 存储。
2. 使用 **Blender 5.0.1** 打开根目录下的 [`真实校园建筑项目.blend`](真实校园建筑项目.blend)。整个正式建模都在这一份工程中进行。
3. 场景中保留一份隐藏的原始 Minecraft 参照。分区可用对应视图层单独检查，例如「南三翼 · 合看」「S01 · 单区检查」「S02 · 单区检查」「S03 · 单区检查」「S04 · 单区检查」「G02 · 单区检查」「立春图书馆 · 两区合看」「L01 · 单区检查」「L02 · 单区检查」「G01 · 单区检查」「T07 · 单区检查」「F01 · 单区检查」「T04 · 单区检查」「C04 · 单区检查」「T05 · 单区检查」「T01 · 单区检查」。T04 与 T05 共用北端墙保留在 T05 集合，可在 ViewLayer 中选择相机 Z04_35_北端方格封墙查看接缝。

克隆示例：

```bash
git lfs install
git clone https://github.com/inHT/YHYZ-modeling.git
cd YHYZ-modeling
git lfs pull
```

## 仓库里有什么

公开版本保留文档、脚本、阶段预览、检查记录，以及当前根工程。下列内容只留在本地，不进入本仓库：

- `游戏地图现实参考图片/`：现场与航拍参考图
- 各中间阶段、备份与分区检查点 `.blend`
- 三份 Minecraft 导出源文件

因此，克隆后可以直接打开当前根工程并阅读各阶段报告；若要复现第一阶段对三份源模型的对照，需要本地另备原始导出文件。

## 目录结构

```text
YHYZ-modeling/
├── README.md
├── AGENTS.md
├── MASTER PROMPT.md          # 项目总控与质量标准
├── PROMPTS_1-8.md            # 八个阶段的任务说明
├── Project_Status.md         # 当前进度与交接记录
├── 额度中断与任务恢复规则.md
├── 真实校园建筑项目.blend    # 当前根工程
├── 01_Building_Analysis/     # 第一阶段调查、分区与预览
├── 02_Architecture_Bible/    # 第二阶段设计规范、材质计划与执行计划
├── 03_Main_Structure/        # 第三阶段主体白模报告与预览
└── 04_Zone_Modeling/         # 第四阶段分区报告、脚本与预览
    ├── T06/
    ├── T01/
    ├── T05/
    ├── C04/
    ├── T04/
    ├── T03/
    ├── T02/
    ├── F01/
    ├── T07/
    ├── G01/
    ├── L01/
    ├── L02/
    ├── G02/
    ├── S01/
    ├── S02/
    ├── S03/
    └── S04/
```

## 阅读顺序

1. [MASTER PROMPT.md](MASTER%20PROMPT.md)：目标、资料优先级与设计边界
2. [Project_Status.md](Project_Status.md)：当前做到哪一区、哪些结论已被后续修订取代
3. [01_Building_Analysis/Building_Analysis_Report.md](01_Building_Analysis/Building_Analysis_Report.md)：空间结构、分区与比例线索
4. [02_Architecture_Bible/Architecture_Bible.md](02_Architecture_Bible/Architecture_Bible.md)：造型控制值与统一设计语言
5. [03_Main_Structure/Structure_Progress_Report.md](03_Main_Structure/Structure_Progress_Report.md)：主体白模范围
6. 第四阶段已完成分区的报告，以及对应 `Preview/` 图

米制数值是可视化控制值。项目没有竣工图或实测轴网，不能据此施工。

## 预览

| 调查等轴测 | 主体白模 | 教学门厅 T06 |
|---|---|---|
| ![调查等轴测](01_Building_Analysis/Preview/01_等轴测.png) | ![主体白模](03_Main_Structure/Preview/白模_01_整体等轴测.png) | ![T06 广场正望](04_Zone_Modeling/T06/Preview/01_广场正望.png) |

| 教学一翼 T01 | 东侧通廊 T05 |
|---|---|
| ![T01 从南院望教学翼](04_Zone_Modeling/T01/Preview/V03/01_从南院望教学翼.png) | ![T05 开放梯口](04_Zone_Modeling/T05/Preview/V02/47_二翼开放入口.png) |

更多对照图见各阶段 `Preview/` 与 `Evidence/` 目录。

## 环境

- Blender 5.0.1
- Git LFS（克隆根工程时需要）
- 阶段脚本为 Blender Python，位于各阶段 `Scripts/` 目录
