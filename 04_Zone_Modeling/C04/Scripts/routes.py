"""从求值后的完整场景发射测线。使用桥头两侧、环栏和看台侧的真实命中对象。"""
plan=json.loads((e/'layout.json').read_text('utf8'))
errors=[];records=[];soffit=[]
U=(0,0,1);D=(0,0,-1);X=(1,0,0);Y=(0,1,0)
def check(note,x,y,z,direction,length,goal='',value=None,tol=.00025):
 start=Vector((x,y,z))
 ok,pt,nrm,idx,obj,matrix=s.ray_cast(dg,start,Vector(direction),distance=length)
 dist=round((pt-start).length,6) if ok else None
 name=obj.name if ok else ''
 row=[note,round(x,6),round(y,6),round(z,6),list(direction),name,dist,goal,value]
 records.append(row)
 if (goal and goal not in name) or (not goal and ok) or (value is not None and (not ok or abs(value-dist)>tol)):errors.append(row)
 return dist
for bc,(W,E,u,v,m,w) in enumerate(plan['桥'],1):
 for y in np.linspace(u+.64,v-.64,23):
    for x in [W-.025,W-.003,W+.003,W+.019,W+.075,W+.142,W+.15,W+.25,E-.25,E-.15,E-.142,E-.075,E-.019,E-.003,E+.003,E+.025]:
        key='桥端平台' if x<W else '看台平台' if x>E else '跨路桥面'
        check('端部齐平',x,y,6.24,D,.8,key,.59)
    for z in (5.71,7.18,7.94):
        if bc==2 and (43.83<y<44.31 or 49.13<y<49.61):
            check('既有挑台柱东面',27.49,y,z,(-1,0,0),.88,'T05_F02_桥口2挑台承柱',.58)
        else:check('西端通行',26.74,y,z,X,.75)
        check('东端通行',34.56,y,z,X,.75)
 for y in [u+.77,u+1.39,u+2.18,m,v-2.18,v-1.39,v-.77]:
    if bc==2 and y==m:continue
    for z in (5.71,6.32,7.18,7.94):check('贯穿桥面',26.7,y,z,X,8.65)
    for x in np.linspace(W+.21,E-.21,59):
        check('通行标高',x,y,6.2,D,.79,'跨路桥面',.55)
        check('桥面净高',x,y,5.652,U,2.298)
 if bc==2:
    for y in (43.22,43.64,44.5,45.1,48.34,48.94,49.8,50.22):
        for z in (5.71,7.18,7.94):check('挑台柱两旁通行',25.61,y,z,X,2.64)
    for x in [27.48,27.92,34.13,34.56]:
        for z in (5.71,7.18,7.94):check('环孔侧通行',x,u+.68,z,Y,w-1.36)
 for x in np.linspace(27.75,34.30,23):
    for y in np.linspace(u+.11,v-.11,int(w/.24)+2):
        # 统一自路面上方起测。含洞口透空和两端边梁。
        check('车道净空',x,y,.025,U,4.824)
    for y in (u+.48,m if bc!=2 else m-6.57,v-.48):
        soffit.append(check('梁底标高',x,y,.08,U,5.,'C04_',4.77))
 for yy in [u+.56,m,v-.56]+([m-3.65,m+3.65] if bc==2 else []):
    check('西端牛腿',27.115,yy,1.20,U,4.,'西端混凝土牛腿',3.025)
for x in np.linspace(27.75,34.30,21):
 for z in (.034,1.62,3.52,4.848):check('南北纵通',x,-20,z,Y,129)
for y in [5.32,6.14,7.03,40.52,41.60,42.55]:
 for z in (.51,1.32,2.39):check('附房踏步前',34.25,y,z,X,.77)
for no,x,y in plan['支承']:
 check('柱面',33.06,y,1.75,X,1.81,'柱身',x-.235-33.06)
 check('柱基',33.06,y,.13,X,1.81,'石基',x-.258-33.06)
for j,side,y,xx in plan['外缘']:
 sg=1 if side=='南' else -1
 for x in xx:check('外缘立柱',x,y+sg*.19,6.78,(0,-sg,0),.21,'栏柱',.17)
 for a,b in zip(xx,xx[1:]):
    for t in [.09,.5,.91]:
        x=a+(b-a)*t
        check('直栏扶手',x,y,7.25,D,.46,'扶手',.30)
        check('直栏玻璃',x,y+sg*.19,6.78,(0,-sg,0),.21,'玻璃',.182)
        check('实板',x,y+sg*.19,6.18,(0,-sg,0),.21,'实板',.105)
cx,cy=plan['中心']
for k,a,b,x,y,pitch in plan['孔沿']:
 for x0,y0,partname in [(x,y,'弧玻璃'),(a,b,'内环立夹')]:
    normal=Vector(((x0-cx)/2.55**2,(y0-cy)/4.38**2,0)).normalized()
    check('环口防护',x0-normal.x*.16,y0-normal.y*.16,6.39,normal,.19,partname,.152,.001)
    check('弧栏顶高',x0,y0,7.25,D,.5,'弧栏连续扶手',.30)
for angle in np.linspace(0,np.pi*2,192,endpoint=False):
 x=cx+2.55*np.cos(angle);y=cy+4.38*np.sin(angle)
 check('椭圆内缘透空',cx+.985*(x-cx),cy+.985*(y-cy),.1,U,7.19)
 check('孔沿环梁',cx+1.024*(x-cx),cy+1.024*(y-cy),.1,U,5.3,'环梁',4.75)
for x in np.linspace(-2.4,2.4,15):
 for y in np.linspace(-4.2,4.2,29):
    if (x/2.55)**2+(y/4.38)**2<.96:check('孔内透空',cx+x,cy+y,.10,U,7.2)
data.update(rays=records,errors=errors,by=dict(collections.Counter(i[0] for i in records)))
print('各类测线',len(records),'问题',len(errors),collections.Counter(i[0] for i in errors),errors[:3])
