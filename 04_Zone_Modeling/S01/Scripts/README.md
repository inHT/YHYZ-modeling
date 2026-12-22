# 南三翼 v01 复核说明

三栋共用此目录的参数化脚本。工作区名为 YHYZ-modeling。以下是已执行的流程，恢复前先读根目录 Project_Status.md 和对应 Evidence 清单。

- 用户选择原模两端双梯、两间大室和小隔间。外立面用可更换的躬耕楼①②③，①低位入口、②内退南门、③转角格片各自独立。S04 待确认，不改其任何几何。S05 未开始。
- base.py、before.py 仅在 S04 v02 交接时执行，保留原始指纹、视图层与旧对象清单。survey.py 提取平面。S01、S02、S03 的零点和长度分别见各自 Evidence/layout.json。
- build.py 读取 modules、rooms、annex、roof、signs 生成各栋 parts.json。contact.py 对各栋和邻接工程作截面检查。最终有效版本为 scanC 及 scanC_统计，scanA 与 scanB 属过程证据。
- assemble.py 为逐栋累加装配。frame.py 只修订本轮相机，三栋最终过程节点依次是 05_机位复核、03_机位复核、02_机位复核。交付文件与各自节点一致。对应检查为 validated.json、validated.csv、verified.json 及 checks.json。S02 的初稿 checked.json 曾查出五片越界横肋，旧版留作对照，不用于交付。
- verify.py 进行来源保护、求值网格、实体支承与射线检查。publish.py 核对统计后留独立版，reopen.py 重开复测。walk.py 对 S03 独立版测三栋，行走初测见 walk_初测.json，按实际门扇与门套、下槛与抹面分开计量后以 walk.json 为准。regression.py 使用 S03 最新独立检查点输入，跨区结果见 S03/Evidence/checkreg.json。
- render.py 以编号选择工程机位。每栋 1 至 10、20、21、23、24 用 Cycles 24 采样，22 号夜景 32 采样。②、③另有 25，③有 26 和 27，均为 24 采样。11 至 19 为工作台，17 至 19 临时封剖面。原图为 S04 v02 中的未深化状态。S01、S02 中更新过的机位需以新角度为准。试光不写回工程。
- 审图时核对 Preview，按 S01、S02、S03 顺序各用 boards.py 生成图版。三栋分别应有 24、25、27 张。report.py 读实际核验数据，handover.py 在检查点、图片、回测、主工程初始校验值相符时完成报告、文档和根工程交接。rootcheck.py 复开根工程后输出 S03/Evidence/root.json。该文件、最终报告和 Project_Status.md 可共同判定交接是否完成。
- 只处理本地文件，未更新云端。任何旧过程节点请保留以便追溯。若需按用户反馈再改，从已验证的累计版和对应数据建立新版本。

