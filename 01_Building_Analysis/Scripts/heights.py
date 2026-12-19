import json,numpy as np,collections
from pathlib import Path
base=Path(__file__).resolve().parents[1]
a=np.load(base/'Work/geo2.npz')
x,y,z=a['c'].T
nz=a['n'][:,2]
idx=a['idx']
area=a['a']
names=np.array([v['name'].split('.')[0] for v in json.loads((base/'Evidence/2_scene.json').read_text('utf8'))['rows']])
def report(key,l,r,b,t,extra=True):
    m=(x>=l)&(x<r)&(y>=b)&(y<t)&(z>=-48)&extra
    surf=m&(nz>.99)&(area>.48)
    heights,counts=np.unique(z[surf],return_counts=True)
    popular=sorted(zip(counts,heights),reverse=True)[:12]
    print(key,f'{z[m].max():g}', ' '.join(f'{h:g}({c})' for c,h in sorted(popular,key=lambda el:el[1]) if c>=15))
    if key.startswith('*'):
        for c,h in sorted(popular,key=lambda el:el[1]):
            mm=surf&(z==h)
            print('%g'%h,[(str(names[k]),v) for k,v in collections.Counter(idx[mm]).most_common(3)])
    if key.startswith('!'):
        w=m&(z>-35)
        u=(x[w]+y[w])/2**.5
        v=(x[w]-y[w])/2**.5
        print('对角宽度',np.ptp(u),np.ptp(v))
if __name__=='__main__':
    for p in [('!门',-192,-130,-65,-10),('*图西',-240,-194,0,125),('图东',-194,-159,0,125),('前广场',-159,-75,0,125),('教学',-66,18,-30,-8),('教学中',-66,18,24,45),('后廊',18,37,-30,150),('前廊',-71,-51,0,120),('看台',48,71,-29,151),('*菱形',-104,-18,200,286),('!菱形',-104,-18,200,286),('宿舍',7,109,193,228),('短宿舍',112,177,258,292),('宿舍连廊',12,20,152,194),('餐厅连廊',-62,-55,151,201),('南翼',-135,-58,-109,-68),('南翼二',-100,-21,-168,-126),('南翼三',-45,34,-226,-184),('南接',-60,-51,-68,-30),('斜廊',-31,-16,-130,-96,abs(x-y-35)<100),('*体育',-15,88,-164,-61,(x-y>130)&(x+y>-115)),('!体育',-15,88,-164,-61,(x-y>130)&(x+y>-115)),('西连',-187,-175,125,163),('运动场',72,192,-55,190)]:
        report(*p)
