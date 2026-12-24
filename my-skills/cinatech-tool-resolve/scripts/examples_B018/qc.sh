# usage: qc.sh final.mp4
F="$1"; D=G:/Movie/E001_tools_lab_1540/v27_resolve_B018_T04; Q=$D/qc; RAW=G:/Movie/E001_tools_lab_1540/v26_READY_B018/take_720p_flash_T04/B018_720p_flash_T04.mp4
ffprobe -v error -count_frames -show_entries stream=codec_name,width,height,nb_read_frames,r_frame_rate,duration,color_space,sample_rate -of csv=p=0 "$F"
ffmpeg -hide_banner -i "$F" -af ebur128=framelog=quiet:peak=true -vn -f null - 2>&1 | grep -E 'I:|LRA:|Peak:' | tr -s ' ' | tr '\n' ' '; echo
ffmpeg -hide_banner -i "$F" -vf "blackdetect=d=0.04:pix_th=0.02,freezedetect=n=-60dB:d=0.2" -an -f null - 2>&1 | grep -E "black_start|freeze_start" | head
ffmpeg -v error -y -i "$F" -vf "select='not(mod(n,16))',scale=640:-1,tile=4x5" -frames:v 1 $Q/sheet_final.jpg
ffmpeg -v error -y -i "$F" -vf "select='between(n,98,130)*not(mod(n,4))',crop=560:330:1360:300,tile=3x3" -frames:v 1 $Q/ghost_check.jpg
ffmpeg -v error -y -i "$F" -vf "select='between(n,212,218)',scale=640:-1,tile=4x2" -frames:v 1 $Q/cut_check.jpg
