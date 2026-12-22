"""梁柱节奏按原始折线逐跨放样，内转角与翼端单独排布。"""
F=[0,2,3,4,6,7,8,10,11,12,15,16,17,18]
cols={};bays={}
def trimends(j):
 L=frame(j)[3];a,b=joints(j)
 return max(.075,.68*a+.06)+(.13 if j==0 else .24 if j in (2,6,10) else 0),L-max(.075,-.68*b+.06)-(.13 if j==18 else .24 if j in (4,8) else 0)
for j in F:
    a,b=trimends(j);L=frame(j)[3]
    if j in (0,18):
        m0=abs(Y-pairs[j][0][1])
        # 梁下保持通道，二层以上按照片以主跨边柱分格。
        t0,t1=m0-5.25,m0+5.25
        line=[*lin(a+.35,t0,max(1,ceil((t0-a-.35)/5.7))),*lin(t1,b-.35,max(1,ceil((b-.35-t1)/5.7)))]
        # 近车口端如仅余短跨，连到 T01 已有框架。
        if t0-a<2.7 or j==0:line=line[1:]
        if b-t1<2.7 or j==18:line=line[:-1]
    else:
        free=b-a-.62;line=[(a+b)*.5] if free<1.76 else lin(a+.31,b-.31,max(1,ceil(free/5.83)))
    cols[j]=[(s,.64 if j in (0,18) and abs(abs(s-m0)-5.25)<.01 else .458) for s in line]
    bays[j]=[]
    prev=a
    for s,width in cols[j]:
        if s-width/2-prev>.08:bays[j].append([prev,s-width/2])
        prev=s+width/2
    if b-prev>.08:bays[j].append([prev,b])
    for i,z in enumerate(T[:-1],1):
        axes(j,i);h=z+3.9
        q=band(j,0,.683)
        if j in (0,18) and i==1:
            q=q-rect(m0-4.9,m0+4.9,-1,1)
        poly('边梁'+fmt(j),q,h-.58,h-.23,'瓷')
        for s,width in cols[j]:
            if i==1 and width==.64:continue
            B('外框柱'+fmt(j),s-width*.5,s+width*.5,.10,.64,z,h-.58,'肋' if i>1 else '墙')
            plan['柱'].append([*xyz(j,s,.37),z,h-.58])
            if i==1:
                for u1,u2 in [(s-width*.5,s+width*.5)]:
                    q=rect(u1-.02,u2+.02,.08,.66)-rect(u1,u2,.10,.64)
                    prism('柱脚护边'+fmt(j),q,z,z+.14,'花岗')
# 沿三处教室端墙交接，预留实际通廊口。
for i,z in enumerate(T[:-1],1):
 reset(i)
 for j,(x,hi,y,lo) in enumerate(walls):
    B('翼口门楣',x,x+.212,lo,y,z+3.09,z+3.67,'瓷')
    if j==0:B('翼口侧边',x,x+.212,lo-1.12,lo,z,z+3.67,'墙')
    B('端墙踢脚',x+.212,x+.228,y+.03,hi-(.481 if j in (1,2) and i>1 else .04),z,z+.12,'嵌')
plan['分格']={str(j):cols[j] for j in F}
