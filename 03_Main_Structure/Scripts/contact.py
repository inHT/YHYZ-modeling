"""将 Blender 原始渲染等比排入核图索引，不改色。"""
from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import sys
p=Path(__file__).resolve().parents[1]
e=p/'Evidence'
def contact(files,file,width,hh,n=2):
    out=Image.new('RGB',(width*n,(hh+36)*((len(files)+n-1)//n)),(246,246,244))
    dr=ImageDraw.Draw(out)
    for j,path in enumerate(files):
        x=j%n*width;y=j//n*(hh+36)
        img=Image.open(path);img.thumbnail((width-14,hh),Image.Resampling.LANCZOS)
        out.paste(img,(x+(width-img.width)//2,y+(hh-img.height)//2))
        dr.text((x+10,y+hh+3),path.stem.replace('初检_','').replace('_','  '),font=ImageFont.truetype('C:/Windows/Fonts/msyhbd.ttc',18),fill='#204852')
    out.save(file,quality=94)
if __name__=='__main__':
    folder=p/'Preview' if 'final' in sys.argv else e
    files=sorted(folder.glob('[0-2][0-9]_*.png' if folder!=e else '初检_[0-2][0-9]*.png'))
    for j in range(0,len(files),8):
        contact(files[j:j+8],e/(('验收' if folder!=e else '过程')+str(j//8)+'.jpg'),650,385)
    print(len(files))
