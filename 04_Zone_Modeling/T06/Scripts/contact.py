"""按上阶段的实体分段复核，叠加实际装配清单，缩小检查阈值。"""
import json,sys
from pathlib import Path
where=Path(__file__).resolve().parents[1]
stage,savename=sys.argv[1:3]
data=json.loads((where/'Evidence'/('parts'+stage+'.json')).read_text('utf8'))
prev=where.parents[1]/'03_Main_Structure'
src=json.loads((prev/'Evidence/geometry.json').read_text('utf8'))
parts=[v for v in src if '_'.join([v[0],v[1],v[3]]) not in data['remove']]+data['parts']
script=(prev/'Scripts/overlap.py').read_text('utf8').replace("json.loads((p/'geometry.json').read_text('utf8'))","parts").replace("p/'overlap.json'","p/(savename+'.json')").replace(">.001,axis=1)",">.00035,axis=1)").replace(">.00015",">.000004").replace(".49321,.06173,.93827",".49321,.03471,.96529,.24433,.74129")
script=script.replace("for i,j in zip(a[ok],b[ok]):","for i,j in zip(a[ok],b[ok]):\n    if not (names[i].startswith('T06_') or names[j].startswith('T06_')):continue")
exec(script)
