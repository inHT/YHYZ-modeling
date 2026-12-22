from base import *
old=next((p/'Preview').glob('36_*.png'))
new=next(e.glob('复36_*.png'))
if sha(old)!=sha(new):
 backup(old,e/'试36_门厅补光.png')
 shutil.copyfile(new,old)
assert sha(new)==sha(old)
