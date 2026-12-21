"""T07 文件入口。写盘时保留上一版。"""
from pathlib import Path
import json,hashlib,shutil,sys
p=Path(__file__).resolve().parents[1];r=p.parents[1];e=p/'Evidence';b=p/'Backup';src=r/'真实校园建筑项目.blend'
prev=p.parent/'T07/Project_Building_Zone_T07_v01.blend'
cp=p/'Project_Building_Zone_G01_v01.blend'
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
def log(stage,msg):
 head='# 学校建筑现实化项目进度\n\n第四阶段，九区已确认，含 T07 v01。只做 G01 临街主门。\n\n## G01 '+stage+'\n\n'+msg+'\n\n[开工备份](04_Zone_Modeling/G01/Backup/T07_v01.blend)\n\n## T07 v01 确认归档'
 tail=(b/'Project_Status.md').read_text('utf-8-sig').split('## 当前交接 · T07 v01',1)[1]
 (r/'Project_Status.md').write_text(head+tail,'utf8')
if __name__=='__main__':
 assert sha(src)==sha(prev)==rd(p.parent/'T07/Evidence/checks.json')['SHA256']
 backup(src,b/'T07_v01.blend')
 for q in ('Project_Status.md','Archive_Index.md','README.md','02_Architecture_Bible/Building_Design_Table.md'):backup(r/q,b/Path(q).name)
 log('测量中','核对主门斜街、轴线、门头、校名、侧体与前庭接口。底稿与 T07 确认版一致。')
 print('底稿通过',sha(src))
