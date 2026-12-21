"""复核分层截面候选对。逐类列明焊接、插接及收边部位，所有原始命中记录保留。"""
from base import *
import re,collections
def kind(n):
 return n.split('_')[1]+'_'+re.sub(r'[0-9_.]|南幅|北幅','',n.split('_')[-1])
def classify(a,b):
 a,b=sorted((a,b))
 if (a,b)==('GD_座后柱','GD_座后横档') or (a,b)==('IS_梯扶手','IS_梯扶手柱') or (a,b)==('LF_坡道扶手','LF_坡道扶手柱') or (a.startswith('CB_') and b.startswith('CB_') and '栏顶' in a+b):return '栏杆与扶手相贯'
 if a=='RD_DR合页' and b in ['RD_DR框料','RD_DR铰接翼'] or (a,b)==('RD_DR拉手','RD_DR支架'):return '门铰与拉手固定点'
 if (a,b)==('BR_柱脚肋','BR_钢管柱身') or a=='BR_钢管柱身' and b in ('RF_前斜撑','RF_后斜撑'):return '柱脚肋板和斜撑接柱'
 if a.startswith('RF_') and b.startswith('RF_'):
    v=set([a[3:],b[3:]])
    valid=set('下弦斜撑 下弦横管 悬挑底弦 抗风斜撑 吊管 前斜撑 折檩管 后斜撑 后钢管 横下弦 山形上弦 承脊管 斜腹管 端斜管 端侧立管 端直管 灯吊座 直腹管 钢柱套管 脊托 谷桁弦 端侧下弦'.split())
    if v<=valid and v!={'端侧立管','端直管'}:return '桁架相贯与节点固定'
 if a=='BR_钢管柱身' and b=='DR_沟箍座':return '雨管箍接柱'
 if a.startswith('DR_') and b.startswith('DR_') and any(c in a+b for c in ['接管套','落水管','箍座']):return '雨管转接与套箍'
 if a.startswith('DR_') and b in ('RF_折檩管','SK_折棚前扣管','SK_折棚后扣管'):return '天沟与檐口连接'
 if a in ('RF_悬挑底弦','RF_折檩管','RF_脊托') and b in ('SK_折棚','SK_折棚檐口底线'):return '棚边与桁架接点'
 if a.startswith('SK_') and b.startswith('SK_') and any(c in a+b for c in ('扣管','拼缝','脊封管')):return '膜面拼合与檐口包边'
 return '其余'
raw=rd(e/'finalcontact.json')
count=rd(e/'finalcontact_统计.json')
report={'版号':sha(b/'06_完稿.blend'),'初筛对数':count['对数'],'截面交叠对数':len(raw),'跨区':[],'其余':[],'重复':[]}
pairs=collections.Counter()
groups=collections.Counter()
for row in raw:
 a,b0=row[:2]
 if not (a.startswith('F01_') and b0.startswith('F01_')):
    report['跨区'].append(row);continue
 u,v=sorted((kind(a),kind(b0)))
 name=classify(u,v)
 if name=='其余':report['其余'].append(row)
 pairs[name+' / '+u+' + '+v]+=1
 groups[name]+=1
# 按世界坐标顶点集合逐一排查完全重叠的独立实体。
seen={}
for code,fl,zt,n,c,ss in rd(e/'parts.json')['parts']:
 for idx,(xyz,ff) in enumerate(ss):
    hash0=hashlib.sha256(str(sorted(tuple(round(x,5) for x in pt) for pt in xyz)).encode()).hexdigest()
    if hash0 in seen:report['重复'].append([seen[hash0],[fl,n,idx]])
    seen[hash0]=[fl,n,idx]
report.update(连接类别=groups,构件对=pairs)
print('外区/未归类/重复',len(report['跨区']),len(report['其余']),len(report['重复']),groups)
print(report['其余'][:1],report['重复'][:2])
dump(e/'joints.json',report)
assert not report['跨区'] and not report['其余'] and not report['重复']
