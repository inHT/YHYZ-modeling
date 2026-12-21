"""按上阶段的实体分段复核，叠加实际装配清单，缩小检查阈值。"""
import json,sys
from pathlib import Path
q=sys.argv[1];where=Path(__file__).resolve().parents[1]
savename=sys.argv[2];where=where.parent/q
out=where/'Evidence';prior=where.parent/'T04/Evidence/V02'
data=json.loads((out/'parts.json').read_text('utf8'))
prev=where.parents[1]/'03_Main_Structure'
src=json.loads((prev/'Evidence/geometry.json').read_text('utf8'))
west=json.loads((where.parent/'T06/Evidence/parts3.json').read_text('utf8'))
w1=json.loads((where.parent/'T01/Evidence/V03/parts6.json').read_text('utf8'))
east=json.loads((prior/'T05_parts.json').read_text('utf8'))
changes=[west,w1,east]+[json.loads(((prior if zone=='T04' else where.parent/zone/'Evidence')/'parts.json').read_text('utf8')) for zone in ['C04','T04','T03','T02','F01']]+[json.loads((where.parent/'T07/Evidence'/a).read_text('utf8')) for a in ['parts.json','interface.json']] +[json.loads((where.parent/z/'Evidence/parts.json').read_text('utf8')) for z in (['G01'] if q=='L01' else ['G01','L01'])]+[data]
omit={n for g in changes for n in g['remove']}
parts=[v for v in src if '_'.join([v[0],v[1],v[3]]) not in omit]+[v for g in changes for v in g['parts']]
script=(prev/'Scripts/overlap.py').read_text('utf8').replace("json.loads((p/'geometry.json').read_text('utf8'))","parts").replace("p/'overlap.json'","p/(savename+'.json')").replace(">.001,axis=1)",">.000001,axis=1)").replace("area>.00015","area>.000001").replace(".49321,.06173,.93827",".49321,.03471,.96529,.24433,.74129")
script=script.replace("for i,j in zip(a[ok],b[ok]):","for i,j in zip(a[ok],b[ok]):\n    if not (names[i].startswith(qzone+'_') or names[j].startswith(qzone+'_') or names[i].rsplit('.',1)[0] in changed or names[j].rsplit('.',1)[0] in changed):continue")
script=script.replace("p=Path(__file__).resolve().parents[1]/'Evidence'","p=out")
changed=set()
qzone=q
exec(script.split('chk=set()')[0])
print('涉及本区候选对',sum(1 for u,v in zip(a[ok],b[ok]) if names[u].startswith(qzone+'_') or names[v].startswith(qzone+'_') or names[u].rsplit('.',1)[0] in changed or names[v].rsplit('.',1)[0] in changed))
(e_file:=out/(savename+'_统计.json')).write_text(json.dumps({'对数':sum(1 for u,v in zip(a[ok],b[ok]) if names[u].startswith(qzone+'_') or names[v].startswith(qzone+'_') or names[u].rsplit('.',1)[0] in changed or names[v].rsplit('.',1)[0] in changed),'交叠':len(errors)}),'utf8')
