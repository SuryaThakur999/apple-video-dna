#!/usr/bin/env bash
# usage: contact-sheet.sh VIDEO.mp4 OUT.png [COLS=6] [EVERY_N_FRAMES=12]
V="$1"; O="$2"; C="${3:-6}"; N="${4:-12}"
ROWS=$(python3 - "$V" "$N" "$C" <<'PY'
import sys,subprocess,math
c=int(subprocess.check_output(["ffprobe","-v","error","-count_packets","-select_streams","v","-show_entries","stream=nb_read_packets","-of","csv=p=0",sys.argv[1]]))
print(math.ceil(math.ceil(c/int(sys.argv[2]))/int(sys.argv[3])))
PY
)
ffmpeg -y -v error -i "$V" -vf "select='not(mod(n\,$N))',scale=320:-1,drawtext=text='%{frame_num}':x=4:y=4:fontcolor=yellow:fontsize=18:box=1:boxcolor=black@0.6,tile=${C}x${ROWS}" -frames:v 1 "$O" && echo "wrote $O (frame number burned in top-left of each tile)"
