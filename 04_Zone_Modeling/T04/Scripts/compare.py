"""不改变原图比例，以相近视角对读教学组团。"""
from pathlib import Path
import sys
sys.argv=[__file__,'T02']
exec((Path(__file__).parent/'boards.py').read_text('utf-8-sig').split("if q=='ALL':")[0])
sheet(3130,1328,'教学组团    /    西侧航拍对照','从门厅向东看，左为北。两图视角、焦距不同。对读四翼间距、门厅和采光井位置，周边场地与绿化不在本轮建模范围。')
for j,(f,cap) in enumerate([(p.parent/'游戏地图现实参考图片'/phot['P004'],'01    P004   /   现场航拍'),(e/'合院71_西侧四翼.png','02    Blender   /   三翼完成后的根工程')]):
 x=52+j*1527
 txt(x,230,cap,33,blue,True)
 drawpic(f,x,298,1496,842)
 txt(x,1192,('由左至右    教学四翼    ·    教学三翼    ·    教学二翼    ·    教学一翼','T04     /     T03     /     T02     /     T01                   T06 门厅与环廊位于中间两翼之间')[j],29,teal,True)
 txt(x,1260,('可见四组灰色翼坡和三处反向连接坡，西侧门厅高于首层入口。','各翼屋顶延续到东侧，三层连廊围合西侧。后方场地和外围建筑保留主体模型。')[j],24,grey)
save('四翼实景对读')
