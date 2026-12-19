from pathlib import Path
import numpy as np, bpy,sys,json
sys.path.insert(0,str(Path(__file__).parent))
from survey_scene import base,src,work,load,make_cam,setup,rgb
for i in [1,2,3]:
    s=load(i)
    setup(s)
    s.display.render_aa='5'
    s.display.shading.show_object_outline=False
    coords=np.load(work/f'geo{i}.npz')['c']
    palette=np.array([rgb(x) for x in ['acc6c8','eeeae2','c9cfbe','b2bbba','7a9daf','486575','244668','ce8762']])
    colors=np.searchsorted([-43,-41.9,-39,-34,-25,-16,-8],coords[:,2])
    start=0
    for idx,name,vc,n,ec,col,mat in json.loads((src/f'{i}_audit.json').read_text('utf8'))['rows']:
        m=s.objects[name].data
        attr=m.color_attributes.new(name='高度',type='BYTE_COLOR',domain='CORNER')
        attr.data.foreach_set('color',np.repeat(palette[colors[start:start+n]],4,axis=0).ravel())
        m.color_attributes.active_color_index=list(m.color_attributes.keys()).index(attr.name)
        m.update()
        start+=n
    assert start==len(colors)
    for label,spec in [('plan',('高程顶视',(-5,60,-22),(0,0,1),530,1060,1260)),('detail',('高程近景',(-5,60,-26),(1,-.5,.67),310,1420,860))]:
        s.camera=make_cam(s,s.collection,spec)
        s.render.resolution_x,s.render.resolution_y=spec[-2:]
        s.render.filepath=str(src/f'{i}_{label}.png')
        bpy.ops.render.render(write_still=True)
