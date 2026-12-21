"""F01 文件入口。写盘时保留上一版。"""
from pathlib import Path
import json,hashlib,shutil,sys
p=Path(__file__).resolve().parents[1];r=p.parents[1];e=p/'Evidence';b=p/'Backup';src=r/'真实校园建筑项目.blend'
prev=p.parent/'T04/Project_Building_Zone_T04_v02.blend'
cp=p/'Project_Building_Zone_F01_v01.blend'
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
if __name__=='__main__':
 assert sha(src)==sha(prev)==rd(p.parent/'T04/Evidence/V02/checks.json')['SHA256']
 backup(src,b/'T04_v02.blend')
 for f in [r/'Project_Status.md',r/'README.md',r/'02_Architecture_Bible/Building_Design_Table.md']:backup(f,b/f.name)
 txt=(b/'Project_Status.md').read_text('utf-8-sig')
 txt=txt.replace('T04 v02、T03 v01、T02 v01 待确认','T04 v02、T03 v01、T02 v01 已确认').replace('其余 25 区尚未开始分区建模。','F01 看台及附房正在建模，其余 24 区尚未开始。\n\n## F01 进行中\n\n以已确认的 [T04 v02 备份](04_Zone_Modeling/F01/Backup/T04_v02.blend) 为起点。只处理 F01，保留 C04 桥端与道路。').replace('待确认区域','已确认区域').replace('**暂停在三翼确认点。** 确认后建议接续 C04 桥头的 F01 看台及附房，尚未开始。','三翼已确认，当前接续 F01。')
 (r/'Project_Status.md').write_text(txt,'utf8')
 print('三翼确认，底稿已核验',sha(src))
