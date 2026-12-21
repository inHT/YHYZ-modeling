"""F01 文件入口。写盘时保留上一版。"""
from pathlib import Path
import json,hashlib,shutil,sys
p=Path(__file__).resolve().parents[1];r=p.parents[1];e=p/'Evidence';b=p/'Backup';src=r/'真实校园建筑项目.blend'
prev=p.parent/'F01/Project_Building_Zone_F01_v01.blend'
cp=p/'Project_Building_Zone_T07_v01.blend'
def sha(f):
 h=hashlib.sha256()
 with f.open('rb') as a:
    for d in iter(lambda:a.read(4194304),b''):h.update(d)
 return h.hexdigest()
def rd(f):return json.loads(f.read_text('utf-8-sig'))
def dump(f,v):f.write_text(json.dumps(v,ensure_ascii=False,indent=1),'utf8')
def backup(f,g):
 if not g.exists():shutil.copyfile(f,g)
 assert sha(f)==sha(g)
def log(label,msg):
 f=r/'Project_Status.md'
 body=f.read_text('utf-8-sig').split('## F01 确认归档',1)[-1]
 head='# 学校建筑现实化项目进度\n\n第四阶段，已确认 8 区，包括 F01 v01。仅 T07 三院进行中。\n\n## T07 '+label+'\n\n'+msg+'\n\n[开工备份](04_Zone_Modeling/T07/Backup/F01_v01.blend) · [过程文件](04_Zone_Modeling/T07/Backup/)\n\n## F01 确认归档'
 f.write_text(head+body,'utf8')
if __name__=='__main__':
 assert sha(src)==sha(prev)==rd(p.parent/'F01/Evidence/checks.json')['SHA256']
 backup(src,b/'F01_v01.blend')
 for f in [r/'Project_Status.md',r/'README.md',r/'02_Architecture_Bible/Building_Design_Table.md']:backup(f,b/f.name)
 log('测量与界面复查','底稿为已确认的 F01 v01。核对院地、四翼与 T06 东口，下一步实测院界。')
 print(sha(src))
