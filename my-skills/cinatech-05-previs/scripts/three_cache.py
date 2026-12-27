"""Blender -b FILE -P three_cache.py -- NEW_DIR FIRST LAST CAMERA
Tag visible fixed-topology meshes ct_preview=static or dynamic and set ct_color (linear RGB).
One shot per cache. Never writes to the .blend. No modifiers with changing topology.
"""
import bpy as b,json,numpy as np,sys
from pathlib import Path
out,first,last,camera=sys.argv[sys.argv.index("--")+1:]
s=b.context.scene
cam=s.objects[camera]
a,z=int(first),int(last)
if a>=z or cam.type!="CAMERA": raise ValueError("invalid shot")
s.frame_set(a)
root=Path(out).resolve()
root.mkdir(parents=True,exist_ok=False)
groups={k:[o for o in s.objects if o.type=="MESH" and o.get("ct_preview")==k and not o.hide_render] for k in ("static","dynamic")}
static,dyn=groups.values()
if not static or not dyn: raise ValueError("tag both static and dynamic groups")
def color(name):
    rgb=b.data.objects[name].get("ct_color",(.35,.35,.35))
    if isinstance(rgb,str): rgb=list(map(float,rgb.split(",")))
    if len(rgb)!=3 or not all(0<=c<=1 for c in rgb): raise ValueError("invalid ct_color")
    return sum(round(255*c**(1/2.2))<<n for c,n in zip(rgb,(16,8,0)))
dg=b.context.evaluated_depsgraph_get()
def data(o,first):
 me=o.data;v=np.empty(len(me.vertices)*3,'f');me.vertices.foreach_get('co',v);m=np.array(o.matrix_world,dtype='f')
 v=v.reshape(-1,3)@m[:3,:3].T+m[:3,3]
 if not first:return v
 me.calc_loop_triangles();f=np.empty(len(me.loop_triangles)*3,np.int32);me.loop_triangles.foreach_get('vertices',f)
 return v,f
def initial(obs,prefix):
 vs=[];fs=[];col=[];offset=0
 for ob in obs:
  o=ob.evaluated_get(dg)
  v,f=data(o,True)
  if not len(v):continue
  vs.append(v);fs.append(f+offset);offset+=len(v)
  c=color(o.name);col.append(np.tile(np.array([c>>16,c>>8&255,c&255],'B'),(len(v),1)))
 print(prefix,offset,flush=True);np.concatenate(vs).tofile(root/(prefix+'v.bin'));np.concatenate(fs).tofile(root/(prefix+'f.bin'));np.concatenate(col).tofile(root/(prefix+'c.bin'))
initial(static,'s');initial(dyn,'d')
sizes=[len(o.evaluated_get(dg).data.vertices) for o in dyn]
frames=[]
for i in range(z-a+1):
 s.frame_set(a+i);dg=b.context.evaluated_depsgraph_get()
 c=cam.evaluated_get(dg);proj=c.calc_matrix_camera(dg,x=1920,y=1080)
 frames.append(dict(frame=a+i,world=list(np.array(c.matrix_world).T.flatten()),proj=list(np.array(proj).T.flatten()),lens=c.data.lens,fps=s.render.fps/s.render.fps_base))
 if any(len(o.evaluated_get(dg).data.vertices)!=n or o.hide_render for o,n in zip(dyn,sizes)): raise ValueError('changing topology/visibility')
 v=np.concatenate([data(o.evaluated_get(dg),False) for o in dyn])
 assert v.nbytes==(root/'dv.bin').stat().st_size
 v.tofile(root/('%d.bin'%i))
 if i%24==0:print('export',i,flush=True)
(root/'motion.json').write_text(json.dumps(frames,default=float))
