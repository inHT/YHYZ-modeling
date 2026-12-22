"""南折廊版本、路径、备份和中断记录。"""
from pathlib import Path
import sys,json,shutil,hashlib
p=Path(__file__).resolve().parents[1];e=p/'Evidence';b=p/'Backup';w=p.parent;r=w.parent;ls=w/'L01/Scripts'
src=r/'真实校园建筑项目.blend';prev=w/'G02/Project_Building_Zone_G02_v01.blend';cp=p/'Project_Building_Zone_S04_v02.blend'
def sha(f):return hashlib.file_digest(f.open('rb'),'sha256').hexdigest()
def read(f):return f.read_text('utf-8-sig')
def rd(f):return json.loads(read(f))
def dump(f,v):f.write_text(json.dumps(v,ensure_ascii=False,indent=1),'utf8')
def backup(f,to):
 if not to.exists():shutil.copyfile(f,to)
 assert sha(f)==sha(to)
def log(t,msg):
 old=read(b/'Project_Status.md').split('## 当前交接 · G02 轴线前庭')[1]
 (r/'Project_Status.md').write_text('# 学校建筑现实化项目进度\n\n第四阶段已确认十三个区域，包括 G02。本轮只处理 S04 南折廊。\n\n## S04 · '+t+'\n\n'+msg+'\n\n[开工前前庭工程](04_Zone_Modeling/S04/Backup/G02_v01.blend)\n\n## G02 已确认归档\n'+old,'utf8')
if __name__=='__main__':
 for path in [e,b,p/'Preview']:path.mkdir(exist_ok=True)
 assert sha(src)==sha(prev)==rd(w/'G02/Evidence/checks.json')['SHA256'] and not cp.exists()
 for f in [r/'Project_Status.md',r/'README.md',r/'Archive_Index.md',r/'02_Architecture_Bible/Building_Design_Table.md']:backup(f,b/f.name)
 backup(src,b/'G02_v01.blend')
 log('开工','G02 已确认。本轮仅建 S04 南折廊。已核对根工程和 G02 独立版，正在复核直段、折角、跨度和翼楼接口。')
 print(sha(src))
