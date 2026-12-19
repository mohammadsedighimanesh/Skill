"""Read-only Blender audit. Run with -P, in interactive Blender for UI-dependent tools."""
import bpy,addon_utils,sys,json
from pathlib import Path
ids={'Blendkit':'blenderkit','Kimodo Bridge':'kimodo_blender_bridge','Mixamo Rig':'mixamo_rig','Flow':'festivity_flow','Parallax Node':'parallax_node','Ucupaint':'ucupaint','PolyQuilt':'PolyQuilt_Fork','AutoTrack':'siemen_lens_blender_autotrack'}
mods={m.__name__:m for m in addon_utils.modules()}
data={'blender':bpy.app.version_string,'background':bpy.app.background,'tools':{}}
for title,key in list(ids.items())+[('Quick Attach Transfer Weight','quick_attach')]:
 hits=[]
 for n,m in mods.items():
  info=m.bl_info
  if (n.split('.')[-1]==key if key!='quick_attach' else 'quickattach' in (info.get('name','')+n).lower().replace(' ','').replace('_','')):
   hits.append(dict(module=n,name=info.get('name'),author=info.get('author'),version=info.get('version'),enabled=addon_utils.check(n)[0],loaded=addon_utils.check(n)[1],origin=m.__file__))
 data['tools'][title]=hits
print("CINATECH_ADDONS",json.dumps(data,ensure_ascii=False))
if '--cine-out' in sys.argv:
 out=Path(sys.argv[sys.argv.index('--cine-out')+1])
 with out.open('x',encoding='utf8') as f:json.dump(data,f,ensure_ascii=False,indent=2)
