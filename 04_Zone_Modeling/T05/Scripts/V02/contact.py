"""按上阶段的实体分段复核，叠加实际装配清单，缩小检查阈值。"""
import json,sys
from pathlib import Path
where=Path(__file__).resolve().parents[2]
stage='6';savename=sys.argv[1]
data=json.loads((where/'Evidence/V02/parts.json').read_text('utf8'))
prev=where.parents[1]/'03_Main_Structure'
src=json.loads((prev/'Evidence/geometry.json').read_text('utf8'))
west=json.loads((where.parent/'T06/Evidence/parts3.json').read_text('utf8'))
w1=json.loads((where.parent/'T01/Evidence/V03/parts6.json').read_text('utf8'))
parts=w1['parts']+west['parts']+[v for v in src if '_'.join([v[0],v[1],v[3]]) not in w1['remove'] if '_'.join([v[0],v[1],v[3]]) not in west['remove'] if '_'.join([v[0],v[1],v[3]]) not in data['remove']]+data['parts']
script=(prev/'Scripts/overlap.py').read_text('utf8').replace("json.loads((p/'geometry.json').read_text('utf8'))","parts").replace("p/'overlap.json'","p/(savename+'.json')").replace(">.001,axis=1)",">.00035,axis=1)").replace(">.00015",">.000004").replace(".49321,.06173,.93827",".49321,.03471,.96529,.24433,.74129")
script=script.replace("for i,j in zip(a[ok],b[ok]):","for i,j in zip(a[ok],b[ok]):\n    if not (names[i].startswith('T05_') or names[j].startswith('T05_')):continue")
script=script.replace("p=Path(__file__).resolve().parents[1]/'Evidence'","p=where/'Evidence/V02'")
exec(script)
print('涉及本区候选对',sum(1 for u,v in zip(a[ok],b[ok]) if names[u].startswith('T05_') or names[v].startswith('T05_')))
(e_file:=where/'Evidence/V02'/(savename+'_统计.json')).write_text(json.dumps({'对数':sum(1 for u,v in zip(a[ok],b[ok]) if names[u].startswith('T05_') or names[v].startswith('T05_')),'交叠':len(errors)}),'utf8')
