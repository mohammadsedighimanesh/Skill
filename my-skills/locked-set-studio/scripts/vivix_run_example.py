# Example Vivix run script (paid; run only after the owner's explicit yes for THIS clip).
# Project helper modules vxb/strict live in the session scratchpad of the project; key file is never printed.
# Run it only through the video gate:  python -B ~/.claude/skills/cinatech-07-video/scripts/gated_run.py EPISODE -- python this_script.py EPISODE
import sys, subprocess, pathlib
_gate = pathlib.Path.home()/'.claude/skills/cinatech-07-video/scripts/gated_run.py'
if len(sys.argv) < 2 or subprocess.run([sys.executable, '-B', str(_gate), sys.argv[1], '--check']).returncode:
    sys.exit('BLOCKED: give the episode folder; stages 0 to 6 must be locked before any Vivix clip')
import vxb, strict; vxb.STRICT = strict.HARD + vxb.STRICT
P=("LOCKED CAMERA FOR ALL 5 SECONDS: NO zoom, NO push-in, NO pull-back, NO pan, NO stretch, NO cut. "
   "The window, curtains, bed, drawings, bookshelf, basket and door stay at exactly the same pixel position and size in every frame. "
   "<0-1.5s action> <1.5-3.5s action> <3.5-5s action> No dissolve, no morph, nothing appears or disappears.")
vxb.run(  # your own Vivix client; API key read from your own file, never printed
    'CLIPID','FIRST_real_last_frame_of_previous_clip.png','LAST_keyframe_on_same_room.png',5,P)
