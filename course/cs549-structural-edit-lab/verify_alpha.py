"""Functional acceptance checks against a running Alpha 2, no third-party packages."""
import argparse,json,time,urllib.request,hashlib,platform
from pathlib import Path
parser=argparse.ArgumentParser();parser.add_argument('--port',type=int,default=8768);args=parser.parse_args()
r=Path(__file__).resolve().parent;o=r;base=f'http://127.0.0.1:{args.port}'
def render(width,fault=False):
 params={'part_param|boxy_base_frame|width':width,'part_param|boxy_base_frame|fault':fault}
 req=urllib.request.Request(base+'/api/render',data=json.dumps({'source':'dataset','model':'ArmChair_seed0/ArmChair_seed0','params':params}).encode(),headers={'Content-Type':'application/json'})
 t=time.perf_counter();result=json.load(urllib.request.urlopen(req,timeout=180));result['http_seconds']=time.perf_counter()-t
 data=urllib.request.urlopen(base+result['url']).read();assert data[:4]==b'glTF';assert hashlib.sha256(data).hexdigest()==result['glb_sha256'];assert result['cached'] is False
 assert result['validation']['params']['boxy_base_frame']['width']==width
 return result
runs=[]
for name,width,fault in [('default',1,False),('narrow',.8,False),('wide',1.2,False),('fault',1.2,True),('recovery',1.2,False)]:
 res=render(width,fault);res['case']=name;v=res['validation'];print(name,v['passed'],v['frame_dimensions'],flush=True)
 assert v['passed']==(4 if fault else 5),v
 if fault:assert [p['label'] for p in v['pairs'] if not p['passed']]==['Seat cushion']
 runs.append(res)
assert len({x['execution_id'] for x in runs})==len(runs)
assert len({x['glb_sha256'] for x in runs[:3]})==3
base_dims=runs[0]['validation']['frame_dimensions']
for run,factor in [(runs[1],.8),(runs[2],1.2)]:
 dims=run['validation']['frame_dimensions'];assert abs(dims[0]/base_dims[0]-factor)<1e-5
 assert all(abs(dims[i]-base_dims[i])<1e-5 for i in [1,2])
assert runs[2]['glb_sha256']==runs[4]['glb_sha256']
for path,needle in [('/','Change the shape.'),('/alpha.js','glb_sha256' if False else 'execution_id'),('/vendor/three.module.min.js','three')]:
 assert needle in urllib.request.urlopen(base+path).read().decode()
(o/'verification-alpha2.json').write_text(json.dumps({'machine':platform.platform(),'date':'2026-11-08','scope':'Fresh Blender executions; no renderer timing included in HTTP measurements','runs':runs,'assertions':['five normal pairs pass','width changes X only','three distinct variant GLBs','fault fails only seat pair','recovery exactly restores wide GLB','unique execution IDs','returned checksum matches downloaded GLB']},indent=2))
print('ALL ACCEPTANCE CHECKS PASSED',flush=True)
