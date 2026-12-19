"""制作第二版并按相同相机实际复渲。"""
import sys,runpy
from pathlib import Path
def stage(f,args):
    sys.argv=['blender','--',*args.split()]
    runpy.run_path(str(Path(__file__).parent/(f+'.py')),run_name='__main__')
stage('build','Review')
stage('render','Review 40 01 06 08 14 16 19 23 r06')
stage('clay','Review 48 01 08 14 16 11')
