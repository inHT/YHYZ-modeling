"""版本发布。验证检查点的独立重开记录后才切换根工程。"""
from base import *
def inspect(tag):
 v=rd(e/(tag+'.json'))
 for k in ['missing','changed','非正体积','topology','detached','errors']:
    assert not v[k],(tag,k,len(v[k]))
 assert v['横托接触']==[4]*20
 assert len(v['rays'])==4978 and v['counts']['对象']==1330 and v['counts']['新相机']==40
 assert not any(v['counts'][k] for k in ('退化面','开边或绕序','孤点'))
 return v
if __name__=='__main__':
 check=inspect('checked')
 assert sha(src)==sha(prev)==sha(b/'T04_v02.blend')==rd(e/'before.json')['sha']
 final=b/'06_完稿.blend'
 assert sha(final)==check['sha']
 if sys.argv[-1]=='stage':
    backup(final,cp)
    print('独立检查点已保存',cp)
 elif sys.argv[-1]=='publish':
    independent=inspect('verified')
    assert independent['sha']==sha(cp)==check['sha']
    for k in check:
        if k!='file':assert independent[k]==check[k],k
    audits=rd(e/'joints.json')
    assert not audits['其余'] and not audits['跨区'] and not audits['重复'] and audits['版号']==check['sha']
    stage=r/'F01_v01_根工程待核.tmp'
    backup(cp,stage)
    assert sha(src)==sha(prev)
    stage.replace(src)
    print('主文件已保存',sha(src))
