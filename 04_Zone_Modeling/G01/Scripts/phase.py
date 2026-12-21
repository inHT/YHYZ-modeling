from base import *
tag=sys.argv[-1]
file=b/(tag+'.blend')
assert file.is_file() and file.stat().st_size>200000000
dump(e/(tag+'.json'),dict(sha=sha(file),layout=rd(e/'layout.json')))
log('建模与复查','最新过程节点 ['+tag+'](04_Zone_Modeling/G01/Backup/'+tag+'.blend)。保留原四柱和后阶，侧房折墙、门洞、悬挑门楣按实景复建。已加三组题字、街前广场与门岗附属，已重排窗边细碎面、门脚与题壁挂接，正在重开验收。待重开测线、回测、出图与交接。')
print(tag,sha(file))
