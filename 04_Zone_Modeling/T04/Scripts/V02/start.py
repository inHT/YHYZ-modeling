"""从包含已建三翼的根工程制作原样备份，保留旧分区和上次的交付清单。"""
import json,sys,hashlib,shutil
from pathlib import Path
p=Path(__file__).resolve().parents[2];r=p.parents[1];e=p/'Evidence/V02';b=p/'Backup/V02'
def sha(path):
 with path.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
src=r/'真实校园建筑项目.blend'
target=b/'T02_v01.blend'
def cp(s,t):
 if not t.exists():
    with s.open('rb') as a,t.open('xb') as f:shutil.copyfileobj(a,f)
 assert sha(s)==sha(t)
if __name__=='__main__':
 assert sha(src)==json.loads((p.parent/'T02/Evidence/root.json').read_text('utf8'))['sha']==sha(p.parent/'T02/Project_Building_Zone_T02_v01.blend')
 for sub in (e,b,p/'Preview/V02'):sub.mkdir(exist_ok=True)
 cp(src,target)
 for n in ('Project_Status.md','README.md','02_Architecture_Bible/Building_Design_Table.md'):cp(r/n,b/Path(n).name)
 s=(b/'Project_Status.md').read_text('utf-8-sig')
 (r/'Project_Status.md').write_text(s.replace('## 当前工程与交接','## T04 v02 修订中\n\n调整西梯、C02 首层通道、上层小房间及 C03 一侧共用北端墙。当前仍保留三翼完成时的 [开工备份](04_Zone_Modeling/T04/Backup/V02/T02_v01.blend)。\n\n## 当前工程与交接',1),'utf8')
 print(sha(src))
