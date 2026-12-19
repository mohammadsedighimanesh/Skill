"""In UE 5.9 Python Editor on an empty project. Use a new content path."""
from pathlib import Path
import unreal as u,json,datetime,math
base=Path(__file__).resolve().parent/'transfer'
data=json.loads((base/'layout.json').read_text())
if not u.SystemLibrary.get_engine_version().startswith('5.9.'):raise RuntimeError('Expected UE 5.9')
dest='/Game/Room_'+datetime.datetime.now().strftime('%Y%m%d_%H%M%S')
level=u.get_editor_subsystem(u.LevelEditorSubsystem)
if not level.new_level(dest+'/Shot'):raise RuntimeError('New level failed')
actors=u.get_editor_subsystem(u.EditorActorSubsystem)
manager=u.InterchangeManager.get_interchange_manager_scripted()
source=manager.create_source_data(str(base/'Room.glb'))
params=u.ImportAssetParameters()
params.set_editor_property('is_automated',True)
if not manager.import_scene(dest+'/Meshes',source,params):raise RuntimeError('Scene import failed')
def spawn(cls,name,row):
 def axis(k):
  v=row[k];l=math.sqrt(sum(x*x for x in v));return u.Vector(*(x/l for x in v))
 rotation=u.MathLibrary.make_rot_from_xz(axis('forward'),axis('up'))
 o=actors.spawn_actor_from_class(cls,u.Vector(*row['position']),rotation)
 o.set_actor_label(name)
 return o
c=data['camera']
if any(c['shift']):raise RuntimeError('Match lens shift before comparison')
cam=spawn(u.CineCameraActor,'Match',c)
comp=cam.get_cine_camera_component()
film=comp.get_editor_property('filmback')
film.set_editor_property('sensor_width',c['sensor'])
film.set_editor_property('sensor_height',c['sensor']*data['resolution'][1]/data['resolution'][0])
comp.set_editor_property('filmback',film)
comp.set_editor_property('current_focal_length',c['lens'])
comp.set_editor_property('current_aperture',c['fstop'])
focus=comp.get_editor_property('focus_settings')
focus.set_editor_property('manual_focus_distance',c['focus_cm'])
comp.set_editor_property('focus_settings',focus)
for n,r in data['lights'].items():
 o=spawn(u.RectLight,n,r);l=o.get_component_by_class(u.RectLightComponent)
 l.set_editor_property('source_width',r['size_cm'])
 l.set_editor_property('source_height',r['size_cm'])
 l.set_light_color(u.LinearColor(*r['color'],1))
 o.tags=['Blender_W_'+str(r['watts'])]
 l.set_intensity(r['watts']*10)
actors.set_selected_level_actors([cam])
level.save_current_level()
u.EditorAssetLibrary.save_directory(dest)
u.log('REVIEW ONLY: verify scene orientation, exposure, light units and aperture before Movie Render Queue')
