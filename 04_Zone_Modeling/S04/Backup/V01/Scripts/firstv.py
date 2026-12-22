"""保留审核首版、测量以及出图。"""
from base import *
v=b/'V01';first=p/'Project_Building_Zone_S04_v01.blend'
assert sha(src)==sha(first)==rd(e/'checks.json')['SHA256']
for t in [e,p/'Scripts',p/'Preview']:
 out=v/t.name;out.mkdir(exist_ok=True,parents=True)
 for file in t.iterdir():
    if file.is_file():backup(file,out/file.name)
backup(r/'Project_Status.md',v/'Project_Status.md')
log('角部复查','首次重开和校核已通过。放大预览发现转角柱间空缝，保留 v01 工程和原图，补做临空边连续检查。')
print('已保留',v)
