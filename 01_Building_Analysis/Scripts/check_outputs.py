from pathlib import Path
import json, re,csv,hashlib,urllib.parse
from PIL import Image,ImageChops
base=Path(__file__).resolve().parents[1]
src=base/'Evidence'
def sha(p):
    with p.open('rb') as stream:return hashlib.file_digest(stream,'sha256').hexdigest()
originals=json.loads((src/'originals.json').read_text('utf8'))
for item in originals:assert sha(Path(item['Path'])).upper()==item['Hash']
links=0
for f in [*base.glob('*.md'),base.parent/'Project_Status.md']:
    if not f.is_file():continue
    msg=f.read_text('utf8')
    assert '\ufffd' not in msg and len(msg)>250
    for link in re.findall(r'\]\(([^)]*)\)',msg):
        if link.startswith('https://'):continue
        p=(f.parent/urllib.parse.unquote(link)).resolve()
        assert p.exists(),(f,link)
        links+=1
rows=list(csv.reader((src/'photos.csv').open(encoding='utf-8-sig')))[1:]
assert len(rows)==104 and len(set(o[5] for o in rows))==103
for row in rows:
    assert sha(base.parent/'游戏地图现实参考图片'/row[1])==row[5]
for i in (1,2):
    names={o['name'] for o in json.loads((src/f'{i}_scene.json').read_text('utf8'))['rows']}
    z=list(csv.reader((src/f'zones_{i}.csv').open(encoding='utf-8-sig')))[1:]
    assert all(o[2] in names and int(o[3])>0 for o in z)
    assert len(set(o[0] for o in z))==32
    print('分区命中条数',i,len(z))
for p in src.glob('*.json'):json.loads(p.read_text('utf8'))
files=sorted((base/'Preview').glob('*.png'))
assert len(files)==16
sheet=Image.new('RGB',(1620,2100),'#dde3e4')
for j,p in enumerate(files):
    im=Image.open(p).convert('RGB')
    assert int(p.name[:2])==j+1 and im.width>2000 and im.getextrema()[0][1]-im.getextrema()[0][0]>80
    im.thumbnail((536,345))
    sheet.paste(im,((j%3)*540,(j//3)*350))
for p in [*src.glob('*.png'),*src.glob('*.jpg')]:
    im=Image.open(p); im.load(); assert im.width>=1000
for n in ['01_等轴测','复核']:
    f=base/'Work'/f'{n}.png'
    if f.exists():
        a=Image.open(f).convert('RGB')
        b=Image.open(files[0]).crop((50,175,50+a.width,175+a.height)).convert('RGB')
        assert not ImageChops.difference(a,b).getbbox()
        print('等轴测渲染像素一致',n)
print('本地链接',links,'原件哈希一致',len(originals),'图像原件一致',len(rows),'图纸',len(files))
sheet.save(base/'Work/proof.jpg',quality=88)

