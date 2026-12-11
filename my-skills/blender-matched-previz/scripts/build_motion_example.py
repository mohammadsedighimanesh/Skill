# Run: blender -b --factory-startup --python build_motion.py -- <SCENE e.g. S07> <still|anim> <tmpdir> [SH001,SH002]
# still: renders frame 1 of each shot to <tmpdir>/still/<id>.png
# anim : saves 12_بلندر/E001_LOC01_<SCENE>_motion.blend (one bpy scene per shot) and renders all frames to <tmpdir>/frames/<id>/
import bpy, sys, os, re, importlib
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import motion_lib as ML
EP = r"G:\Movie\04_قسمت‌ها\دسته_01_نخستین_شاهان_و_پیدایش_تمدن\E001_کیومرث_و_سیامک"
SEQ = {'S07': '07_S07_هشدار_سروش', 'S08': '08_S08_خبر_و_آماده_شدن', 'S13': '14_S13_خبر', 'S14': '15_S14_آغاز_سوگ'}
a = sys.argv[sys.argv.index('--') + 1:]
scene, mode, tmp = a[0], a[1], a[2]
only = set(a[3].split(',')) if len(a) > 3 else None
mod = importlib.import_module('shots_' + scene)

def dur(sh):
    t = open(os.path.join(EP, '05_سکانس‌ها', SEQ[scene], sh, 'تنظیمات.txt'), encoding='utf-8').read()
    return float(re.search(r'مدت ساخت: (\d+)', t).group(1))

bpy.ops.wm.read_factory_settings(use_empty=True)
blank = bpy.context.scene
built = []
for sh, fn in mod.SHOTS.items():
    if only and sh not in only:
        continue
    S = fn(f"{scene}-{sh}", dur(sh))
    built.append((sh, S))
if mode == 'anim' and not only:
    for t in ('motion_lib.py', 'build_motion.py', f'shots_{scene}.py'):
        tx = bpy.data.texts.new(t); tx.write(open(os.path.join(HERE, t), encoding='utf-8').read())
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(EP, '12_بلندر', f'E001_LOC01_{scene}_motion.blend'))
for sh, S in built:
    sc = S.sc
    if mode == 'still':
        sc.frame_end = 1
        sc.render.filepath = os.path.join(tmp, 'still', f'{sh}_')
    else:
        os.makedirs(os.path.join(tmp, 'frames', f'{scene}-{sh}'), exist_ok=True)
        sc.render.filepath = os.path.join(tmp, 'frames', f'{scene}-{sh}', 'f_')
    bpy.ops.render.render(animation=True, scene=sc.name)
