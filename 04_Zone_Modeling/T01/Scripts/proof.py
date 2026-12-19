"""只供建筑审查的小样索引，原图不动。"""
from PIL import Image,ImageDraw,ImageOps
from pathlib import Path
import re,sys
p=Path(__file__).resolve().parents[1]
r=p.parents[1]/"01_Building_Analysis"
photos={int(i):r/url for i,url in re.findall(r'\| P(\d+) \| .*?\]\((.+?)\)',(r/'Photo_Index.md').read_text('utf8'))}
def proof(files,file,w,h,n):
 from PIL import ImageFont
 title={'阶段对读.jpg':'教学一翼     /     同机位建模前后对照','照片对读.jpg':'教学一翼     /     教学组团实景与模型参照','审阅索引.jpg':'教学一翼     /     29 张建筑审查图'}
 publication=file in title
 gap=16 if publication else 5
 top=115 if publication else 6
 label=48 if publication else 26
 W=w*n+gap*(n+1); H=top+(h+label+gap)*((len(files)+n-1)//n)
 out=Image.new("RGB",(W,H),(26,34,40))
 draw=ImageDraw.Draw(out)
 font=lambda sz:ImageFont.truetype('C:/Windows/Fonts/msyh.ttc',sz)
 if publication:
    draw.text((gap+7,28),title[file],font=font(38),fill='white')
    draw.text((W-gap-10,47),'04     /     T01     ·     v01',font=font(22),fill='#9dcfc7',anchor='ra')
 for j,(a,f) in enumerate(files):
    im=ImageOps.exif_transpose(Image.open(f)).convert('RGB');im.thumbnail((w,h),Image.Resampling.LANCZOS)
    x=gap+j%n*(w+gap);y=top+j//n*(h+label+gap)
    draw.rectangle((x,y,x+w,y+h),fill='#20292f')
    out.paste(im,(x+(w-im.width)//2,y+(h-im.height)//2))
    draw.text((x+4,y+h+label//2),str(a),font=font(21 if publication else 14),fill='#e2ebe9',anchor='lm')
 out.save(p/'Evidence'/file,quality=94,subsampling=0)
if __name__=='__main__':
 if len(sys.argv)==1:
    for letter,seq in [('A',[2,4,6,8,12,18]),('B',[29,60,88])]:
        proof([('P%03d'%i,photos[i]) for i in seq],f'照片组{letter}.jpg',630,430,3)
 else:
    proof([(f.stem[:2],f) for f in sorted((p/sys.argv[1]).glob(sys.argv[2]+'*.png'))],sys.argv[3]+'.jpg',int(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6]))
