"""只供建筑审查的小样索引，原图不动。"""
from PIL import Image,ImageDraw,ImageOps
from pathlib import Path
import re,sys
p=Path(__file__).resolve().parents[1]
r=p.parents[1]/"01_Building_Analysis"
photos={int(i):r/url for i,url in re.findall(r'\| P(\d+) \| .*?\]\((.+?)\)',(r/'Photo_Index.md').read_text('utf8'))}
def proof(files,file,w,h,n):
 out=Image.new("RGB",(w*n,(h+26)*((len(files)+n-1)//n)),(36,39,44))
 draw=ImageDraw.Draw(out)
 for j,(a,f) in enumerate(files):
    im=ImageOps.exif_transpose(Image.open(f));im.thumbnail((w-3,h))
    x=j%n*w;y=j//n*(h+26)
    out.paste(im,(x+(w-im.width)//2,y));draw.text((x+4,y+h),str(a),fill='white')
 out.save(p/'Evidence'/file,quality=94)
if __name__=='__main__':
 if len(sys.argv)==1:
    for j,seq in enumerate([[2,23,87,4],[24,25,26,28],[5,9,18,27,29,50,52,12]]):
        proof([(i,photos[i]) for i in seq],f'P{j}.jpg',760 if j<2 else 480,525 if j<2 else 310,2 if j<2 else 3)
    proof([(i,f) for i in ['14','16','08'] for f in (p.parents[1]/'03_Main_Structure/Preview').glob('白模_'+i+'*.png')]+[('MC',next((r/'Preview').glob('13_*.png')))],'prev.jpg',670,400,2)
 else:
    proof([(f.stem[:2],f) for f in sorted((p/sys.argv[1]).glob(sys.argv[2]+'*.png'))],sys.argv[3]+'.jpg',int(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6]))
