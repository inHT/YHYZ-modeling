"""仅在原件、开工备份以及联检状态均匹配时，发布已试开的独立检查点。"""
import hashlib,json,shutil,os
from pathlib import Path
p=Path(__file__).resolve().parents[1];e=p/'Evidence';r=p.parents[1]
def sha(f):
 with f.open('rb') as fp:return hashlib.file_digest(fp,'sha256').hexdigest()
def data(n):return json.loads((e/(n+'.json')).read_text('utf8'))
dst=r/'真实校园建筑项目.blend'
old=sha(p/'Backup/T01_v03.blend')
assert old==data('before')['sha']==sha(p.parent/'T01/Project_Building_Zone_T01_v03.blend')==sha(dst)
c=data('candidate')
assert c['sha']==data('last')['sha']==data('planes')['sha'] and not data('overlap')
assert not any(c[k] for k in ['changed','errors','非正体积','missing','topology','detached'])
assert c['outside']==3492 and len(c['stairs'])==1152 and len(c['bridge'])==90
assert c['counts']['连通实体']==data('planes')['实体数'] and not data('planes')['非正体积']
src=p/'Project_Building_Zone_T05_v01.blend'
assert sha(src)==c['sha']
temp=p/'Backup/T05_release.tmp'
with src.open('rb') as a,temp.open('xb') as b:shutil.copyfileobj(a,b)
assert sha(temp)==c['sha'] and sha(dst)==old
os.replace(temp,dst)
assert sha(dst)==sha(src)
print(sha(dst))
