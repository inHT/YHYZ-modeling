"""用最终根工程临时架设航拍对照机位，只出图，不保存场景或灯光。"""
from pathlib import Path
import sys
base=Path(__file__).resolve().parent
draft=sys.argv[-1]=='draft'
f=(base/'render.py').read_text('utf-8-sig')
sys.argv=['sky','--','T02','root','35' if draft else '100','0' if draft else '48','航拍试' if draft else '合院','71','72']
new="""def survey(n,label,loc,at,focus,wh,shift=0):
    md=bpy.data.cameras.new(label);md.lens=focus;md.clip_end=800;md.shift_y=shift
    cam=bpy.data.objects.new('Z02_%02d_'%n+label,md);s.collection.objects.link(cam)
    cam.location=loc;cam.rotation_euler=(Vector(loc)-Vector(at)).to_track_quat('Z','Y').to_euler()
    cam['宽'],cam['高']=wh;cam['隔离']=False
survey(71,'西侧四翼',(-162,44.66,84),(-18,44.66,10.4),30.1,(3200,1400),-.018)
survey(72,'北侧双廊',(-98,208,99),(-15,57,11),43.0,(2860,1860),-.019)
for i in map(int,ids):"""
f=f.replace('for i in map(int,ids):',new).replace("if int(samples):light.color=(1,.93,.82)","if int(samples):light.color=(1,.93,.82);sun.rotation_euler=Vector((1,-.54,-1.37)).to_track_quat('-Z','Y').to_euler();s.view_settings.exposure=-.02")
exec(compile(f,'render.py','exec'))
