"""仅从已通过测线和实体检查的 T05 v02 发布，原根工程和 v01 必须与备份一致。"""
from pathlib import Path
import os,shutil,hashlib,json
p=Path(__file__).resolve().parents[2];e=p/'Evidence/V02'
def read(k):return json.loads((e/(k+'.json')).read_text('utf8'))
def sha(f):
 with f.open('rb') as b:return hashlib.file_digest(b,'sha256').hexdigest()
a=read('candidate');s=read('source');pl=read('planes')
old=p/'Project_Building_Zone_T05_v01.blend'
dst=p.parents[1]/'真实校园建筑项目.blend';src=p/a['file']
assert s['sha']==sha(old)==sha(dst)==sha(p/'Backup/V02'/old.name)
assert sha(src)==a['sha']==pl['sha']==sha(p/'Backup/V02/03_檐底与接缝.blend')
assert not pl['非正体积'] and len(pl['分间墙'])==675 and pl['实体数']==a['counts']['连通实体']
assert not read('overlap') and read('overlap_统计')['交叠']==0
assert all(not a[k] for k in ['changed','errors','missing','detached','topology','非正体积','保留变化'])
assert len(a['doors'])==20 and len(a['stairs'])==1152 and a['outside']==3492 and a['保留指纹']==4300
assert a['by']['各类测线']['入口全宽净空']==1440 and a['by']['各类测线']['七面坡高']==1064
tmp=p/'Backup/V02/release.tmp'
with src.open('rb') as f,tmp.open('xb') as g:shutil.copyfileobj(f,g)
assert sha(tmp)==a['sha'] and sha(dst)==s['sha']
os.replace(tmp,dst)
assert sha(dst)==sha(src)
print('已同步根工程',sha(dst))
