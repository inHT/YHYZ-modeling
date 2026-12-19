# 建筑区域检索表

[带编号总图](Preview/07_建筑分区.png) · [无标注总平面](Preview/06_总平面.png) · [水平剖切](Preview/16_水平剖切.png) · [尺寸及证据](Building_Analysis_Report.md)

共 32 个调查单元。编号用于定位，楼栋名称和顺序不等同于官方楼号。上为 +Y，右为 +X，下文东南西北均为图面称呼。主门朝外指向 −X、−Y。单位为 BU。G 为入口广场，L 为西侧公共建筑，T 为教学，S 为南翼，H 为室内体育，F 为室外运动，R 为就餐，D 为居住，C 为连接部位。

![区域总图](Preview/07_建筑分区.png)

## 从编号找到原网格

每行列出检索范围内面数最多的两个对象。A 为主参考及调查工程的 `Linker Renderable Bake` 集合，表中 A 后缀须加前缀 `linker_bake_minecraft_overworld_0_0_0_`。B 列为按方块版中的全名，列出的对象可能是栏杆或家具，供交叉检索。C 中均对应 `Linker World Mesh` 的相应空间子集。

**请用 [A 完整映射](Evidence/zones_1.csv) 或 [B 完整映射](Evidence/zones_2.csv) 查全部对象名**，包括相应框内命中面数和面心 Z 范围。例如 G01 对应 A 中的 `linker_bake_minecraft_overworld_0_0_0_solid_plain_477` 等。先用名称定位，再按世界空间筛选，不能拿整个分块代替楼栋。

|编号|调查单元|X 范围 / Y 范围 / Z 下限|模型层数判读|A 对象后缀|B 对象名|
|---|---|---|---|---|---|
| G01 | 临街主门 | -187…-130 / -66…-11 / -42 | 门架，局部房间待核 | `solid_plain_477`、`cutout_mipped_plain_443` | `quartz_bricks.r-1_0`、`iron_bars.r-1_0` |
| G02 | 轴线前庭 | -159…-78 / -13…129 / -42 | 地面、亭与树阵 | `cutout_mipped_plain_276`、`solid_plain_271` | `birch_leaves.r-1_-1`、`smooth_stone.r-1_-1` |
| L01 | 立春图书馆东段 | -194…-158 / -4…126 / -42 | 多标高，通高段待核 | `solid_plain_523`、`solid_plain_501` | `oak_planks.r-1_-1`、`polished_diorite.r-1_-1` |
| L02 | 西侧低厅 | -238…-194 / 1…124 / -46 | 含下沉空间，分层待核 | `solid_plain_523`、`solid_plain_745` | `oak_planks.r-1_-1`、`iron_bars.r-1_-1.p0` |
| T01 | 教学一翼 | -75…38 / -31…-8 / -41 | 5 层 | `solid_plain_249`、`cutout_mipped_plain_257` | `iron_bars.r-1_0`、`white_concrete.r-1_0` |
| T02 | 教学二翼 | -75…38 / 23…44 / -41 | 5 层 | `solid_plain_82`、`solid_plain_87` | `white_concrete.r-1_-1`、`lectern.r-1_-1` |
| T03 | 教学三翼 | -75…38 / 75…97 / -41 | 5 层 | `solid_plain_87`、`solid_plain_82` | `white_concrete.r-1_-1`、`iron_bars.r-1_-1.p0` |
| T04 | 教学四翼 | -75…38 / 129…152 / -41 | 5 层 | `solid_plain_0`、`solid_plain_120` | `iron_bars.r-1_-1.p0`、`white_concrete.r-1_-1` |
| T05 | 教学东侧通廊 | 17…39 / -30…152 / -41 | 5 层接口 | `solid_plain_87`、`solid_plain_249` | `white_concrete.r0_-1.p0`、`polished_diorite.r0_-1` |
| T06 | 教学门厅及西廊 | -82…-39 / -9…130 / -41 | 约 3 层，局部通高 | `solid_plain_87`、`solid_plain_120` | `white_concrete.r-1_-1`、`polished_diorite.r-1_-1` |
| T07 | 三座庭院 | -52…18 / -8…129 / -42 | 地面及架空层待核 | `cutout_mipped_plain_9`、`cutout_mipped_plain_12` | `iron_bars.r-1_-1.p0`、`oak_leaves.r-1_-1` |
| S01 | 南组团一翼 | -137…-51 / -111…-67 / -41 | 5 层 | `solid_plain_459`、`solid_plain_485` | `white_concrete.r-1_0`、`iron_bars.r-1_0` |
| S02 | 南组团二翼 | -102…-18 / -169…-125 / -41 | 5 层 | `solid_plain_719`、`solid_plain_703` | `white_concrete.r-1_0`、`iron_bars.r-1_0` |
| S03 | 南组团三翼 | -46…37 / -227…-183 / -41 | 5 层 | `solid_plain_920`、`cutout_mipped_plain_915` | `white_concrete.r-1_0`、`iron_bars.r-1_0` |
| S04 | 南组团折廊 | -63…77 / -218…-29 / -41 | 多层，5 道主要楼面 | `solid_plain_459`、`solid_plain_904` | `white_concrete.r-1_0`、`smooth_quartz_slab.r-1_0` |
| S05 | 端部塔体 | 65…79 / -219…-205 / -41 | 局部突起，层数待核 | `solid_plain_904`、`solid_plain_907` | `smooth_quartz_stairs.r0_0`、`white_concrete.r0_0` |
| H01 | 立夏体育馆 | -16…89 / -165…-60 / -47 | 池厅与球馆两主层，局部夹层待核 | `cutout_mipped_plain_681`、`solid_plain_667` | `chain.r0_0`、`white_concrete.r0_0` |
| F01 | 看台及附房 | 46…72 / -31…153 / -42 | 基座、台阶、顶构 | `solid_plain_56`、`solid_plain_228` | `smooth_quartz_slab.r0_-1`、`white_concrete.r0_-1.p0` |
| F02 | 跑道及内场 | 68…194 / -54…190 / -42 | 地面 | `solid_plain_432`、`cutout_mipped_plain_167` | `grass_block.r0_-1`、`warped_fence.r0_0` |
| F03 | 东侧球场 | 191…230 / 7…193 / -42 | 地面与围网 | `solid_plain_413`、`solid_plain_614` | `warped_fence.r0_-1`、`iron_bars.r0_-1` |
| F04 | 南侧球场 | 101…180 / -214…-50 / -42 | 地面与围网 | `solid_plain_432`、`solid_plain_904` | `warped_fence.r0_0`、`iron_bars.r0_0` |
| R01 | 立秋餐厅候选 | -105…-18 / 200…287 / -41 | 3 组主楼面 | `solid_plain_134`、`solid_plain_148` | `white_concrete.r-1_-1`、`oak_fence.r-1_-1` |
| D01 | 公寓一栋 | 6…110 / 193…228 / -41 | 6 层 | `solid_plain_38`、`solid_plain_6` | `white_concrete.r0_-1.p0`、`barrel.r0_-1` |
| D02 | 公寓二栋 | 111…212 / 193…228 / -41 | 6 层 | `solid_plain_208`、`solid_plain_399` | `white_concrete.r0_-1.p1`、`barrel.r0_-1` |
| D03 | 公寓三栋 | 6…110 / 257…292 / -41 | 6 层 | `solid_plain_175`、`solid_plain_150` | `white_concrete.r0_-1.p0`、`barrel.r0_-1` |
| D04 | 公寓四栋·短翼 | 111…178 / 257…292 / -41 | 6 层 | `solid_plain_193`、`solid_plain_358` | `white_concrete.r0_-1.p1`、`white_concrete.r0_-1.p0` |
| D05 | 公寓五栋 | 6…110 / 321…356 / -41 | 6 层 | `solid_plain_355`、`solid_plain_352` | `white_concrete.r0_-1.p0`、`barrel.r0_-1` |
| C01 | 西侧折线连廊 | -190…-96 / 124…253 / -42 | 单层有盖路径 | `cutout_mipped_plain_111`、`cutout_mipped_plain_504` | `iron_bars.r-1_-1.p0`、`deepslate_tile_slab.r-1_-1` |
| C02 | 教学至餐厅短廊 | -65…-54 / 150…205 / -42 | 单层有盖路径 | `solid_plain_120`、`solid_plain_0` | `white_concrete.r-1_-1`、`smooth_quartz_stairs.r-1_-1` |
| C03 | 生活区连廊 | -24…117 / 150…330 / -42 | 低廊，分段核对 | `solid_plain_148`、`solid_plain_0` | `white_concrete.r0_-1.p0`、`barrel.r0_-1` |
| C04 | 看台跨路连接 | 36…51 / 5…119 / -42 | 三处跨接候选 | `cutout_mipped_plain_9`、`solid_plain_56` | `iron_bars.r0_-1`、`white_concrete.r0_-1.p0` |
| C05 | 桥及侧向通路 | -220…-130 / 155…250 / -46 | 地面，通行角色待核 | `cutout_mipped_plain_276`、`solid_plain_536` | `iron_bars.r-1_-1.p0`、`gray_concrete.r-1_-1` |

## 边界及接口

- 表为调查窗口，含左端不含右端，面心 Z 含下限。部分窗口另用 [空间过滤条件](Scripts/zones.py) 限制斜向或分段通廊。窗内可能包括相邻檐口、树木、栏杆与道路。计数不可相加作为总面数，切分前还需核对墙轴和接缝。
- T01–04 按 Y 从小到大编号。T05 与四翼东端重叠，T06 含门厅、圆形采光顶和两段低廊。T07 按 Y 约 7、61、113 依次定位三座室外庭院。西侧采光中庭属于 T06。东侧 C04 需分别核对三处跨路标高。
- S01–03 依次向东南错位，S04 与三翼接头和 S05 塔体重叠。沿斜边的连续格栅及跨车行道的门洞属于连接界面。H01 以体育馆主体为主，池底在普通地面以下，单独保留到 Z = −47。
- D01/D02 为临跑道一排，D03/D04 为中排，D05 为最北一排。短翼在 D04。C03 含公寓西侧纵廊、餐厅横接段及两组公寓间短廊。D01–05 不能按五座完全相同的楼处理。
- C01 从图书馆北端折向 R01，C02 从 T04 西端通向 R01，C05 是西侧桥及道路候选。G01 为主门。C05 不据此认定为开放校门。停车、围栏、水岸作为场地参照，未推断为新增建筑。
- L01 与 L02 在 X 约 −194 处相接，低厅内的阶梯座席和上方或相邻阅读空间有垂向关系，取框会重叠楼层。室内归属须结合剖面复核。

[主参考与版本差异](Model_Comparison.md) · [本地原图索引](Photo_Index.md) · [外部来源](Reference_Source_List.md)
