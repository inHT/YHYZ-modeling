"""南三翼分区文件和交接。"""
from pathlib import Path
import sys,hashlib,shutil,json
s=Path(__file__).resolve().parents[1];w=s.parent;r=w.parent;sc=s/'Scripts'
zones=['S01','S02','S03'];d=r/'03_Main_Structure';b=s/'Backup';e=s/'Evidence'
src=r/'真实校园建筑项目.blend'
def cp(z):return w/z/('Project_Building_Zone_'+z+('_v02' if z=='S04' else '_v01')+'.blend')
def sha(f):
 with f.open('rb') as f0:return hashlib.file_digest(f0,'sha256').hexdigest()
def read(f):return f.read_text('utf-8-sig')
def rd(f):return json.loads(read(f))
def dump(f,v):f.write_text(json.dumps(v,ensure_ascii=False,indent=1),'utf8')
def backup(f,to):
 if not to.exists():shutil.copyfile(f,to)
 assert sha(f)==sha(to)
def status(msg):
 (r/'Project_Status.md').write_text('# 学校建筑现实化项目进度\n\n## 南组三翼 · 进行中\n\n用户指定 S01、S02、S03。G02 已确认，保留 S04 待确认状态。开工版本见 [S04 v02](04_Zone_Modeling/S01/Backup/S04_v02.blend)。\n\n'+msg+'\n\n## 开工前交接\n\n'+read(b/'Project_Status.md').split('\n',1)[1],'utf8')
if __name__=='__main__':
 assert sha(src)==sha(cp('S04'))==rd(w/'S04/Evidence/checks.json')['SHA256']
 for z in zones:
    assert not cp(z).exists()
    for k0 in ['Backup','Evidence','Preview']:(w/z/k0).mkdir(parents=True,exist_ok=True)
 for file in [r/'Project_Status.md',r/'Archive_Index.md',r/'README.md',r/'02_Architecture_Bible/Building_Design_Table.md']:backup(file,b/file.name)
 backup(src,b/'S04_v02.blend')
 status('已核验并备份 S04，正在检查三翼与折廊交接。')
