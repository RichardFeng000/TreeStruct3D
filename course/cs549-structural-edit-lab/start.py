"""Portable local launcher; no pip or npm packages required."""
from pathlib import Path
import argparse, os, shutil, subprocess, sys
root=Path(__file__).resolve().parent
parser=argparse.ArgumentParser(description='Start TreeStruct3D Alpha 2')
parser.add_argument('--port',type=int,default=8768)
args=parser.parse_args()
blender=os.environ.get('TREESTRUCT3D_BLENDER') or shutil.which('blender')
if not blender and Path('/Applications/Blender.app/Contents/MacOS/Blender').is_file():
    os.environ['TREESTRUCT3D_BLENDER']='/Applications/Blender.app/Contents/MacOS/Blender'
    blender=os.environ['TREESTRUCT3D_BLENDER']
if not blender:
    sys.exit('Blender not found. Install Blender 5.0.0 and set TREESTRUCT3D_BLENDER to its executable.')
print(f'Open http://127.0.0.1:{args.port}/ in a desktop browser. Ctrl+C stops the server.',flush=True)
try:
    raise SystemExit(subprocess.call([sys.executable,str(root/'visual_validation/algorithm/model_playground.py'),'--dataset',str(root/'demo_assets/ArmChair_seed0'),'--dataset-label','Generated ArmChair','--port',str(args.port),'--render-timeout','120'],cwd=root))
except KeyboardInterrupt:
    pass
