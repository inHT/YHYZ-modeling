from pathlib import Path
from PIL import Image,ImageDraw,ImageFont,ImageOps
import hashlib,csv
base=Path(__file__).resolve().parents[1]
src=base.parent/'游戏地图现实参考图片'
files=sorted(src.iterdir(),key=lambda p:p.name.lower())
out=base/'Evidence'
font=ImageFont.truetype('msyhbd.ttc',19)
seen={}
with (out/'photos.csv').open('w',encoding='utf-8-sig',newline='') as f:
    writer=csv.writer(f)
    writer.writerow(['编号','源文件','像素','EXIF时间','字节','SHA256','重复于'])
    for idx,p in enumerate(files):
        if idx%12==0:
            page=Image.new('RGB',(1600,1320),'#17232d')
            draw=ImageDraw.Draw(page)
        im=Image.open(p)
        time=im.getexif().get(306,'')
        im.draft('RGB',(500,350))
        im=ImageOps.exif_transpose(im)
        im.thumbnail((396,398))
        x,y=(idx%4)*400,(idx%12//4)*440
        page.paste(im,(x+(400-im.width)//2,y+(400-im.height)//2))
        key=f'P{idx+1:03}'
        draw.text((x+10,y+402),key+'   '+p.stem[:21],font=font,fill='white')
        h=hashlib.sha256(p.read_bytes()).hexdigest()
        writer.writerow([key,p.name,str(Image.open(p).size),time,p.stat().st_size,h,seen.get(h,'')])
        seen.setdefault(h,key)
        if idx%12==11 or idx==len(files)-1:
            page.crop((0,0,1600,y+440)).save(out/f'index_{idx//12+1:02}.jpg',quality=92)
print(len(files),len(seen))
