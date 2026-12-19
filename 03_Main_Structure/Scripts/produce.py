"""按当前主体表重新装配、重开并输出工作台及白模预览，不改根工程。"""
import sys,runpy
from pathlib import Path
def stage(f,args):
    sys.argv=['blender','--',*args.split()]
    runpy.run_path(str(Path(__file__).parent/(f+'.py')),run_name='__main__')
stage('build','Main_Structure')
stage('verify','candidate')
stage('render','Main_Structure 100 01 02 03 04 05 06 07 08 09 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 r06 r01 r08')
stage('clay','Main_Structure 100 01 08 14 16 07 11 12 09 10 13 15 17 18 19 20 21 22')
