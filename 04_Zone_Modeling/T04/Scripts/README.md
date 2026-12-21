# 教学翼共用脚本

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

## T04 v02 专项修订

以 [本次报告](../T04_Progress_Report_v02.md) 和根工程为准。此版本在三翼完成后处理西梯和共用北端墙。接楼检查用 [T04 当前装配表](../Evidence/V02/parts.json)、[T05 当前装配表](../Evidence/V02/T05_parts.json)。T03、T02 数据仍取各区 v01。

- V02 下的 geometry.py、assemble.py 和 views.py 记录局部替换、对象复用和相机。stage.py 只用于当时的版本发布。
- verify.py、routes.py、wire.py、contact.py、regression.py 记录几何、通行和根工程回测。regression.py 使用 root 参数时会先校验本次工程指纹，结果仅适用于本次版本。
- render.py、section.py 生成预览与剖切。plates.py 只排版正式图和原视角对照。checkpkg.py 核验本机工程、开工备份、源文件、预览和复渲。deliver.py 核对本次版号并整理交付文档。
