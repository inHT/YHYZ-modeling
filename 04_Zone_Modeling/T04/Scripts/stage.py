"""只标记当前获准的教学翼。下次从每个区域的证据与备份接续。"""
from pathlib import Path
import sys,json,hashlib,shutil
base=Path(__file__).resolve().parent;d=base.parents[1];r=d.parent
q,mode=sys.argv[1:3];seq=['T04','T03','T02']
assert q in seq
pre=('C04' if q=='T04' else seq[seq.index(q)-1])
p=d/q;back=p/'Backup';e=p/'Evidence';prev=d/pre/('Project_Building_Zone_'+pre+'_v01.blend')
project=r/'真实校园建筑项目.blend';path=p/('Project_Building_Zone_'+q+'_v01.blend')
status=r/'Project_Status.md';init=d/'T04/Backup/C04_Project_Status.md'
def sha(f):
 with f.open('rb') as fp:return hashlib.file_digest(fp,'sha256').hexdigest()
def copy(a,b):
 if not b.exists():
    with a.open('rb') as src,b.open('xb') as out:shutil.copyfileobj(src,out)
 assert sha(a)==sha(b)
def read(tag):return json.loads((e/(tag+'.json')).read_text('utf8'))
def save(t):
 f=r/'教学翼进度_暂存.md'
 assert not f.exists()
 f.write_text(t,encoding='utf-8')
 f.replace(status)
if mode=='start':
 assert sha(project)==sha(prev)
 if q!='T04':
    assert not p.exists()
    for sub in ('Backup','Evidence','Preview','Scripts'):(p/sub).mkdir(parents=True)
    copy(status,back/(pre+'_Project_Status.md'))
 copy(project,back/(pre+'_v01.blend'))
 old=init.read_text('utf-8-sig')
 old=old[old.index('## 当前工程与交接'):].replace('## 当前工程与交接','## C04 交接归档').replace('[校园根工程](真实校园建筑项目.blend)','[C04 交接备份](04_Zone_Modeling/T04/Backup/C04_v01.blend)').replace('v01 待确认','v01 已确认').replace('停在 C04，等待用户确认。','用户已确认 C04 v01。')
 old=old.replace('C04 v01 已确认 → **F01** → T02 → T03 → T04','C04 v01 已确认 → T04 → T03 → T02 → F01')
 old=old.replace('用户确认 C04 后，建议只做 **F01 看台及附房**。','按用户本轮指定顺序先做三栋教学翼。待三翼确认后，建议只做 **F01 看台及附房**。')
 save('# 学校建筑现实化项目进度\n\n更新于 2026-12-19。第四阶段已确认 T06、T01 v03、T05 v02 和 C04 v01。用户指定 T04 → T03 → T02，各自保存并检查。当前仅处理 '+q+'。当前[根工程](真实校园建筑项目.blend)已核对为 '+pre+' v01，见 [开工备份](04_Zone_Modeling/'+q+'/Backup/'+pre+'_v01.blend)。\n\n'+old)
 print('开工',q,sha(project));sys.exit()
assert sha(prev)==sha(back/(pre+'_v01.blend'))==read('before')['sha']
def check(v):
 for k in ('changed','保留变化','missing','verticalIssues','obstructions','非正体积','topology','detached'):assert not v[k],(k,len(v[k]),v[k][:1])
 assert v['counts']['对象']==v['图层'][q+' · 单区检查'] and v['共用']==len(read('parts')['links'])
 assert v['checks']>600 and len(v['west'])>=1450
 assert not read('overlap') and read('overlap_统计')['交叠']==0
if mode=='stage':
 v=read(sys.argv[3]);check(v)
 assert sha(p/'Backup'/v['file'])==v['sha']
 copy(p/'Backup'/v['file'],path)
 print('独立版',q,sha(path));sys.exit()
v=read('verified');check(v);assert sha(path)==v['sha']
if mode=='publish':
 assert sha(project)==sha(prev)
 pending=r/(q+'_已核.tmp')
 copy(path,pending);assert sha(project)==sha(prev)
 pending.replace(project)
 assert sha(project)==v['sha']
 txt=status.read_text('utf-8-sig')
 save(txt.replace('当前仅处理 '+q+'。当前[根工程](真实校园建筑项目.blend)已核对为 '+pre+' v01','已保存 ['+q+' 独立版](04_Zone_Modeling/'+q+'/'+path.name+')，当前[根工程](真实校园建筑项目.blend)为 '+q+' v01，预览与报告继续核对'))
 print('更新成功',sha(project))
