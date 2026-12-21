"""独立检查点写盘后保存恢复信息。"""
from base import *
memo=r/'Project_Status.md'
s=memo.read_text('utf-8-sig')
info=rd(e/'checked.json')
assert '## F01 进行中' in s and sha(cp)==info['sha']
msg=f"""## F01 进行中

F01 v01 几何已保存为 [独立检查点](04_Zone_Modeling/F01/{cp.name})，SHA-256 为 `{info['sha']}`。从 [三翼确认备份](04_Zone_Modeling/F01/Backup/T04_v02.blend) 开工。按 P003 还原九峰白棚、两端附房、中央台、蓝红座席，保留 C04 与 F01 看台平台。完稿重开检查 4,978 项通过，见 [检查记录](04_Zone_Modeling/F01/Evidence/checked.json)。交接前核对 verified.json、regression.json、根文件哈希及 40 张正式预览，无需重建同一批构件。

## T04 v02 及三翼确认归档"""
s=s.split('## F01 进行中')[0]+msg+s.split('## 当前工程与交接',1)[1]
s=s.replace('是本次核验的同一版本','在三翼交接时为同一版本')
memo.write_text(s,'utf8')
print('恢复位置已写入')
