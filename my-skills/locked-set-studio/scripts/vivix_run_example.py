# Example Vivix run script (paid; run only after the owner's explicit yes for THIS clip).
# Project helper modules vxb/strict live in the session scratchpad of the project; key file is never printed.
import vxb, strict; vxb.STRICT = strict.HARD + vxb.STRICT
P=("LOCKED CAMERA FOR ALL 5 SECONDS: NO zoom, NO push-in, NO pull-back, NO pan, NO stretch, NO cut. "
   "The window, curtains, bed, drawings, bookshelf, basket and door stay at exactly the same pixel position and size in every frame. "
   "<0-1.5s action> <1.5-3.5s action> <3.5-5s action> No dissolve, no morph, nothing appears or disappears.")
vxb.run(  # your own Vivix client; API key read from your own file, never printed
    'CLIPID','FIRST_real_last_frame_of_previous_clip.png','LAST_keyframe_on_same_room.png',5,P)
