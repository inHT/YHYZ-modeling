"""独立检查点及根工程，均需通过验收。"""
from start import *
def read(n):return json.loads((e/(n+'.json')).read_text('utf8'))
def check(n):
 v=read(n)
 for k in ['changed','topology','非正体积','detached','verticalIssues','obstructions','missing']:
    assert not v[k],(k,len(v[k]),v[k][:2])
 assert v['checks']>920 and len(v['west'])>2000 and v['move']==199
 assert v['图层']['T04 · 单区检查']==2148 and v['图层']['T05 · 单区检查']==4649
 assert not read('overlap') and read('overlap_统计')['交叠']==0
 return v
if __name__=='__main__':
 assert sha(src)==sha(target)==read('before')['sha']
 f=p/'Project_Building_Zone_T04_v02.blend'
 t=check('passed')
 if sys.argv[-1]=='stage':
    assert sha(b/t['file'])==t['sha']
    cp(b/t['file'],f)
 elif sys.argv[-1]=='publish':
    v=check('verified')
    assert v['sha']==sha(f)==t['sha']==read('planes')['sha']
    assert read('planes')['实体数']==v['counts']['连通实体'] and len(read('planes')['分间墙'])==225
    for k in v:
        if k not in ['file','image']:assert v[k]==t[k],k
    tmp=r/'T04_v02_核对.tmp'
    cp(f,tmp);assert sha(src)==sha(target)
    tmp.replace(src);assert sha(src)==v['sha']
 print('已核对',f.name,sha(f))
