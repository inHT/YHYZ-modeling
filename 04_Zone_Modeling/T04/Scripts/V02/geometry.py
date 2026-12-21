"""T04 v02。联动调整西梯、楼板、山墙、通道与北端封墙，只输出本次替换的对象。"""
from pathlib import Path
import sys,copy,json,numpy as np
D=Path(__file__).resolve().parents[3];P=D/'T04';out=P/'Evidence/V02'
sys.path.insert(0,str(D/'T01/Scripts'));sys.argv=['','4']
from design import *
def read(p):return json.loads(p.read_text('utf-8-sig'))
def full(t):return '_'.join([t[0],t[1],t[3]])
def index(t):return {full(o):o for o in t}
def put(f,obj):(out/f).write_text(json.dumps(obj,ensure_ascii=False,separators=(',',':')),'utf8')
s=read(P/'Evidence/parts.json');w=read(D/'T05/Evidence/V02/parts.json')
old=index(s['parts']+[v for v in read(prev/'Evidence/geometry.json') if full(v) in s['keep']])
assert len(old)==2064
old5=index(w['parts'])
assert len(old5)>4000
D0=s['dy'];dx=-4.52
drop=set();add={};moves={};copies={}
def adjust(t,x=0,y=0,z=0):
 a=copy.deepcopy(t)
 a[5]=[[(np.array(v)+[x,y,z]).round(6).tolist(),f] for v,f in a[5]]
 return a
def reg(t):
 k=full(t);assert k not in add,k
 add[k]=t
def keepmove(k,off):
 moves[k]=off
 reg(adjust(old[k],*off))
def band(n,a,b,Y,Z,H,gaps,col='基'):
 q=rect(a,b,Z,H)-union_all([rect(l,r,Z-.01,H+.01) for l,r in gaps])
 if not q.is_empty:patch(n,q,Y-.025,Y,col)
for k,t in old.items():
 f,n=t[1],t[3]
 if f=='RF':continue
 if n.startswith(('梯间中墙','层厅','北上梯段','南返','贴窗半层平台','平台承梁','半层','北行','平台墙裙','平台压边','梯级防滑纹','梯间窄框','梯间框芯','首层梯下封墙','顶层井口封墙','西梯北窗墙','内墙裙接长','压边接长','上行门','下行门','居中门')):
    keepmove(k,[dx,0,0]);continue
 if n in ['格后玻璃','SC1山墙花格']:
    keepmove(k,[0,-4.18,.52]);continue
 if n=='框架柱':
    c=copy.deepcopy(t)
    c[5]=[v for v in t[5] if min(x[1] for x in v[0])<100]
    assert len(c[5])==14
    reg(c);drop.add(k);continue
 if n.startswith(('教餐廊','西分流','分流口转换梁','梯端暗底','梯端SC1','梯间W2_','西廊顶泛水','西廊内泛水','侧墙接长','梯间侧墙','通风山墙','梯厅山墙','梯厅廊墙','梯厅踢脚','教室外墙')) or (n=='楼板' and f!='F01'):drop.add(k)
# 西墙与梯段直接贴合，西入口保留门轴所需的实墙边。洞口从北墙延入楼板。
g.region('T04')
L=-51.35;R=-47.57;east=-47.37;edge=-40.88
lo=-46.05;hi=-41.55
# C02 的楼端实际比整条折线包围盒窄，净门线完全收在第一对柱之间。
nl=-44.52;nr=-41.62
for i,z in enumerate(T[:-1],1):
 level(i,z);h=T[i]-.23
 if i>1:
    prism('楼板',rect(A,E,S,N)-rect(L,R,-12.95,N+.01),z-.23,z,'石')
 # 五层侧窗统一移到层厅上方，避开上行梯、扶手及斜墙裙。
 holes=[(-18.87,2.85,0,3.05),(-14.25,2.15,1.22,2.10)]
 wall('通风山墙',S,N,A,.30,z,h,holes,'X')
 wall('梯间侧墙',-15.75,-7.25,-51.53,.18,z,h,[holes[1]],'X')
 B('梯间侧墙',R,east,-15.75,-7.25,z,h)
 B('梯侧窗石槛',-51.563,-51.314,-15.315,-13.185,z+1.22,z+1.252,'陶')
 # 北墙西边和东边贴到半层窗墙。既有教室窗墙和 C03 通道按原线恢复。
 B('西梯北角',-51.53,L,-7.25,nw,z,h)
 rooms=[(m+delta,2.7,.9,2.1) for m in centers[:4 if i==1 else 5] for delta in (-2.19,2.19)]
 if i==1:
    rooms += [(4.91,2.70,.90,2.10),(8.04,2.70,.90,2.10),(11.46,2.62,0,2.84),(-43.07,2.90,0,2.80)]
 else:
    rooms += [(-45.49,2.1,.90,2.10),(-42.77,2.1,.90,2.10)]
 wall('教室外墙',R,E,-7.25,.30,z,h,rooms)
 doors=[(L,-49.55),(-49.37,R)] if i==1 else [(-50.36,-48.56)]
 spans=doors+([(lo,hi)] if i==1 else [(-42.79,-41.69)])
 cuts=[((a+b)/2,b-a,0,2.36 if b<-47 else 2.8 if i==1 else 2.25) for a,b in spans]
 if i>1:cuts.append((-45.17,2.10,1.05,1.85))
 wall('梯厅廊墙',-51.53,edge,cw,.30,z,h,cuts)
 band('梯厅踢脚',-51.53,edge,cw,z,z+.15,spans)
 # 门厅和小房间均有独立的边梁，原来正压入平台的北柱改由梯墙、边垛承接。
 for a,b in [(east,east+.18),(edge-.18,edge)]:
    B('梯东边垛',a,b,-9.245,-8.695,z,h)
 B('梯东横梁',east+.18,edge-.18,-9.245,-8.695,h-.36,h,'梁')
 for a,b in [(east,east+.025),(edge-.025,edge)]:
    for c,d0 in [(-15.75,-9.245),(-8.695,-7.25)]:B('梯东房脚',a,b,c,d0,z,z+.145,'基')
 if i==1:
    for a in [lo,hi-.04]:
        B('教餐廊门口立边',a,a+.04,cw-.016,cw+.30,z,z+2.756,'钢')
    for a in [nl,nr-.04]:
        B('教餐廊北立边',a,a+.04,-7.288,N,z,z+2.756,'钢')
    for a in [nl-.125,nr]:B('教餐廊北返垛',a,a+.125,nw,N,z,h,'瓷')
    B('教餐廊过梁',nl,nr,nw,N,z+2.8,h,'瓷')
    B('教餐廊门口压顶',lo,hi,cw-.016,cw+.30,z+2.756,z+2.8,'钢')
    B('教餐廊北压顶',nl,nr,-7.288,N,z+2.756,z+2.8,'钢')
    B('教餐廊收边槽',lo-.046,hi+.046,cw-.026,cw,z+2.865,z+2.969,'影')
    B('教餐廊门头灯带',lo+.07,hi-.07,cw-.032,cw-.026,z+2.892,z+2.915,'光')
    B('教餐廊接缝盖板',nl+.04,nr-.04,N-.066,N,z,z+.003,'钢')
    B('教餐廊门头槽',nl+.09,nr-.09,nw+.034,N-.034,z+2.72,z+2.756,'铁')
    B('教餐廊门头内灯',nl+.16,nr-.16,nw+.13,N-.13,z+2.71,z+2.72,'光')
    B('教餐廊西端衬板',-47.28,-44.74,nw,nw+.04,z,h,'底')
    for x in mid(-47.28,-44.74,14):
        B('教餐廊西端木格',x-.035,x+.035,nw+.04,nw+.177,z,h,'木')
    for a,b in [(-15.75,-9.245),(-8.695,-7.25)]:
        for x in mid(lo+.06,hi-.06,30):
            if min(abs(x-u) for u in (-45.1,-42.5))<.095:continue
            B('教餐廊顶条',x-.027,x+.027,a,b,h-.087,h,'暖')
        for x in (-45.1,-42.5):
            B('教餐廊灯槽',x-.061,x+.061,a+.12,b-.12,h-.07,h,'铁')
            B('教餐廊灯带',x-.046,x+.046,a+.18,b-.18,h-.08,h-.07,'光')
 else:
    # 房间用途待核，不放臆造的标识或家具。
    door('小房间DR1',-42.24,cw,z,sg=1)
    window('小房间廊窗',-45.17,cw,z+1.05,w=2.1,h=1.85,n=3,facing=-1,lite=.405)
    for j,x in enumerate([-45.49,-42.77]):
        window('小房间北窗'+str(j),x,nw,z+.9,w=2.1,n=3)
        B('小房间内窗板',x-1.09,x+1.09,-7.30,-7.25,z+.861,z+.90,'陶')
        B('小房间外窗板',x-1.09,x+1.09,nw,N+.074,z+.836,z+.90,'陶')
    for a,b in [(east,-46.62),(-44.36,-43.9),(-41.64,edge)]:
        B('小房间外窗壁',a,b,nw,N,z,h,'瓷')
    for a,b in [(-46.62,-44.36),(-43.90,-41.64)]:
        B('小房间窗下墙',a,b,nw,N,z,z+.836,'瓷')
        B('小房间窗头',a,b,nw,N,z+3.1,h,'瓷')
    B('小房间北脚',east+.025,edge-.025,-7.275,-7.25,z,z+.145,'基')
    B('小房间后梁',east+.025,edge-.025,-7.575,-7.25,h-.285,h,'墙')
    for a,b in [(east+.025,-42.79),(-41.69,edge-.025)]:B('小房间南脚',a,b,-15.75,-15.725,z,z+.145,'基')
    if i==2:B('西廊顶泛水',-45.25,-40.9,N,N+.17,4.85,4.915,'钢')

# 东侧仅变更与 T04 共用的五层端墙。窄格和栏杆撤换，另一组沿用原宽窗。
g.region('T05')
for k,t in old5.items():
 if t[3].startswith(('北端窄','北端山墙','北端转柱','北转角接板','北端额','北端分层线','北端廊','北端白带','北端板贴面','北端板腰线')):drop.add(k)
a=14.761125;b=a+4.20
for i,z in enumerate(T[:-1],1):
 level(i,z);h=T[i]-.23
 key=f'T05_F{i:02d}_北端宽SC1方孔'
 panel=adjust(old5[key],a-21.41)
 panel[3]='北端西SC1方孔';reg(panel)
 copies[full(panel)]=[key,a-21.41]
 wall('北端山墙',13.14,27.01,N-.30,.30,z,h,[(a+2.1,4.2,.89,1.86),(23.51,4.2,.89,1.86)])
 B('北端板腰线',13.14,27.01,N,N+.012,h,T[i],'墙')
 # 隔墙轴线投影在一个格孔的中心，玻璃左右分开。中间衬板封住墙尾，格栅不断线。
 for x1,x2 in [(a,17.90),(18.16,b)]:B('北端西内嵌玻璃',x1,x2,N-.252,N-.244,z+.89,z+2.75,'窗')
 for xl,xr in [(a,17.90),(18.16,b)]:
    # 内侧压框固定玻璃，在原分隔墙处留出收头位置。
    opening=rect(xl,xr,z+.89,z+2.75)
    patch('北端西内压框',opening-opening.buffer(-.034,join_style=2),N-.284,N-.252,'铁')
 B('北端隔墙收头',17.90,18.16,N-.30,N-.267,z+.89,z+2.75,'墙')
 B('北端隔墙深衬',17.90,18.16,N-.267,N-.244,z+.89,z+2.75,'青')
for k,ss in g.C.items():
 t=adjust([*k,ss],0,D0); reg(t)
assert all(k in old or k in old5 for k in drop)
assert all(k not in old and k not in old5 or k in drop or k in moves for k in add)
put('delta.json',dict(remove=sorted(drop),move=moves,copy=copies,parts=list(add.values())))
for q,pri,orig in [('T04',s,old),('T05',w,old5)]:
 u=copy.deepcopy(pri)
 keep=u.get('keep',[])
 rec=[k for k in keep if k in drop]
 if 'keep' in u:u['keep']=[k for k in keep if k not in drop]
 u['remove']=sorted(set(u['remove'])|set(rec))
 u['parts']=[t for t in u['parts'] if full(t) not in drop and full(t) not in moves]+[t for t in add.values() if t[0]==q]
 if q=='T04':u['links']={k:v for k,v in u['links'].items() if k not in drop}
 put('parts.json' if q=='T04' else 'T05_parts.json',u)
 print(q,'撤换',sum(k.startswith(q) for k in drop),'保留平移',len(moves) if q=='T04' else 0,'结果',len(u['parts'])+len(u.get('keep',[])))
