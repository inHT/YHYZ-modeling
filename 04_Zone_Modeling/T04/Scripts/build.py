"""从 T01 v03 的最终实体表提取可复用模块，独立重算本翼的接口。仅生成命令行指定的一翼。"""
from pathlib import Path
import sys,json,numpy as np,copy
base=Path(__file__).resolve().parent
q=sys.argv[1];assert q in ('T04','T03','T02')
d=base.parents[1];out=d/q/'Evidence'
sys.path.insert(0,str(d/'T01/Scripts'))
sys.argv=[sys.argv[0],'4']
from design import *
import design as lib
exec((d/'T01/Scripts/corridor.py').read_text('utf-8-sig').split('entry=')[0])
q0=q
def read(f):return json.loads(f.read_text('utf8'))
def full(t):return '_'.join([t[0],t[1],t[3]])
orig=read(prev/'Evidence/geometry.json')
upd=read(d/'T01/Evidence/V03/parts6.json')
prior={full(t):t for t in orig if t[0]==q}
src=[t for t in orig if t[0]=='T01' and full(t) not in upd['remove']]+upd['parts']
assert len(src)==2022 and len(prior)==58
dy={'T04':116.07,'T03':76.65,'T02':38.69}[q]
assert abs(min(a[1] for a in prior[q+'_F01_楼板'][5][0][0])-S-dy)<.00001
rows={};linked={};kept=[]
def reg(t,use=True):
 b=copy.deepcopy(t);b[0]=q
 for a in b[5]:a[0]=(np.asarray(a[0])+[0,dy,0]).round(6).tolist()
 key=full(b)
 assert key not in rows and key not in kept,key
 if key in prior and b==prior[key]:kept.append(key);return
 rows[key]=b
 if use:linked[key]=full(t)
def skip(f,n):
 if n.startswith(('RA1段','南折','折廊口','双层下框','廊下实板','浅色板端','双分层线','梁底横框','廊面竖框','框架柱')):return True
 if f=='RF' and n.startswith(('雨落4','沟端板','沟外翻边','北檐沟底')):return True
 if q=='T02':
    if n in ('雨落1立管','雨落1管箍','雨落1箍座','雨落1集水座'):return True
    if f in ('F01','F02','F03'):
        if n.startswith('教室01_') and not n.split('_')[1].startswith(('W1','DR1','廊窗','内窗板','教室边梁','跨中梁')):return True
        if n in ('教室02_侧白框','教室02_横收头','教室02_屏衬','教室02_竖片'):return True
    if f=='F04' and n in ('教室01_侧白框','教室01_框下槛','教室02_侧白框','教室02_横收头','教室02_屏衬','教室02_竖片'):return True
 if q=='T03':
    if n=='西口台阶':return True
    if f in ('F02','F03') and n.startswith(('西廊台板','西侧板端','悬挑承托','西台外栏','西台返栏','通风山墙')):return True
 if q!='T04' and n in ('教室05_侧白框','教室05_侧壁'):return True
 if q=='T04':
    if n.startswith(('西廊门洞','西廊头框','教室外墙','梯间W2_','雨落4立管','雨落4管箍','雨落4箍座','雨落4集水座')):return True
    if f=='F01' and n.startswith(('教室05_','外廊内墙','梯厅廊墙','梯厅踢脚','廊侧踢脚','梯端')):return True
    if f=='F02' and n in ('教室05_框下槛','教室05_侧白框'):return True
 return False
for t in src:
 if not skip(t[1],t[3]):reg(t)
# 不照搬 T01 通向南折廊的缺口。下三层分别对准 T06 端口，四五层连续围合。
def subtract(lo,hi,holes):
 line=lo
 for a,b in sorted(holes):
    if a>line:yield line,min(hi,a)
    line=max(line,b)
 if line<hi:yield line,hi
def jamb(n,l,r,y,z,h):
 for a in [l-.043,r]:B(n+'侧边',a,a+.043,y-.034,y,z,z+h)
 B(n+'上框',l-.043,r+.043,y-.034,y,z+h,z+h+.075,'钢')
def panel(n,a,b,l,r,z,h,c='墙'):
 if b>a+.0001 and r>l+.0001 and h>z:B(n,a,b,l,r,z,h,c)
def gapband(n,l,r,y1,y2,z,h,holes,c):
 for a,b in subtract(l,r,holes):panel(n,a,b,y1,y2,z,h,c)
def south(i,z):
 level(i,z);h=T[i]-.23;bottom=T[i]-.6
 major=q=='T03'
 interface=(-51.53,-29.20 if major else -46.73)
 open1=[(-50.22,-47.25)] if i<=3 else []
 if major and i<=3:open1.append((-43.80,-37.96))
 if i==1:open1.append((-18.947,-14.327))
 for j,(a,b) in enumerate(subtract(A+.30,E,open1)):
    fence('外廊RA1段'+str(j+1),a,b,-20.24,z)
 parts=[-50.53,-46.23,-44.16,-37.60]+columns[4:]
 # 退至廊板内侧的门厅区域。栏侧、楼板、横向封边按实际贴合线截止。
 for x in parts:
    blade('框架柱',x,-20.77,z,.55,.55,bottom,'墙')
    y=S if x<interface[1] and i<=4 else S-.083
    B('廊面竖框',x-.275,x+.275,y,S+.125,z,bottom,'墙')
 # 西侧廊梁在贴墙柱中心上方收口。
 for x in [-50.94,(-40.455 if q=='T04' and i==1 else -42.13)]:
    blade('框架柱',x,-8.97,z,.55,.55,h,'墙')
 for a,b in open1:
    if i<=3 and a<-22:
        B('接廊不锈钢压边',a,b,S,S+.041,z,z+.003,'钢')
 cut=[interface] if i<=3 else []
 gapband('梁底横框',A+.30,13.023,S-.083,S+.10,bottom,h,cut,'瓷')
 # 东廊角部已有双分层线，外框按其真实轮廓退口。
 B('梁底横框',13.062,E,S,S+.1,bottom,h,'瓷')
 for lo,hi in [(0,.043),(.111,.185),(.253,.37)]:B('梁底转角',13.023,13.062,S-.083,S+.1,bottom+lo,bottom+hi,'瓷')
 for off in (.043,.185):B('梁底内衬',13.023,13.062,S,S+.10,bottom+off,bottom+off+.068,'瓷')
 if cut:B('接廊内封梁',*interface,S,S+.1,bottom,h,'瓷')
 gapband('浅色板端',A+.30,13.062,S-.083,S,h,T[i],cut,'瓷')
 for off in [.043,.185]:gapband('双分层线',A+.30,13.023,S-.124,S-.083,bottom+off,bottom+off+.068,cut,'墙')
 if i in (2,4):
    for a,b in zip(parts,parts[1:]):
        for l,r in subtract(a+.275,b-.275,open1+([(-43.885,-37.875)] if major and i==2 else [])):
            panel('双层下框',l,r,S if a<interface[1] else S-.083,S+.19,z,z+.33)
 if i==4:
    # 仅在教学翼板侧抬边，绕开三层连廊女儿墙。
    for a,b in subtract(A+.30,interface[1],[(x-.275,x+.275) for x in parts]):
        panel('接廊挡水石',a,b,S,S+.072,z+.33,z+.395,'陶')
for i,z in enumerate(T[:-1],1):south(i,z)
# 沿用 T05 既有的角斗、移位弯头及落管，沟底止在真实切线。
level('RF',19.95)
y1=N+.86
holes=union_all([oval(x,y1+.131,.055,.055,24) for x in (-52.03,-28.93,-7.03)])
prism('北檐沟底',rect(A-.955,12.634,y1,y1+.262)-holes,20.062,20.092,'铁')
B('沟外翻边',A-.955,12.634,y1+.262,y1+.291,20.062,20.287,'顶')
B('沟端板',A-.955,A-.926,y1,y1+.262,20.092,20.27,'铁')
if q!='T04':
 # 东廊已具有角部立管及其托座，外框按支架断面和转角横线逐层留槽。
 holes=union_all([rect(12.886,12.918,v,v+.048) for v in [1.28,5.02,8.92,12.82,16.72,19.32]])
 for i,z in enumerate(T[:-1],1):
    level(i,z);t=T[i];h=t-.23
    edge=rect(13.062,13.14,t-.60,t)
    for off in (.043,.185):edge|=rect(13.023,13.062,t-.60+off,t-.60+off+.068)
    for a,b in [(2.92,4.19),(12.69,E)]:
        plate=rect(a,b,z,t)-holes-edge
        patch('教室05_侧白框',plate,N,N+.115,'墙')
        patch('教室05_外缘',plate-rect(13.062,E,z,t),N+.115,N+.19,'墙')
    for a in [3.99,12.69]:patch('教室05_侧壁',rect(a,a+.2,z,h)-holes,nw,N,'瓷')
exec(compile((base/(q+'.py')).read_text('utf-8-sig'),q+'.py','exec'))
assert q==q0
for key,ss in g.C.items():
 reg([*key,[[a,b] for a,b in ss]],False)
out.mkdir(exist_ok=True,parents=True)
obj=dict(parts=list(rows.values()),remove=sorted(set(prior)-set(kept)),links=linked,keep=kept,dy=dy,zone=q)
(out/'parts.json').write_text(json.dumps(obj,ensure_ascii=False,separators=(',',':')),'utf8')
print(q,'保留',len(kept),'链接',len(linked),'本翼定制',len(rows)-len(linked),'撤换',len(obj['remove']))
