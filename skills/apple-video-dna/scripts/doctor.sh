#!/usr/bin/env bash
# Environment check. Prints PASS/FAIL/OPT per tool. Exit 1 only if a REQUIRED tool is missing.
bad=0
req(){ if eval "$2" >/dev/null 2>&1; then echo "PASS  $1 ($(eval "$3" 2>&1 | head -1))"; else echo "FAIL  $1  -> $4"; bad=1; fi; }
opt(){ if eval "$2" >/dev/null 2>&1; then echo "PASS  $1 (optional, $(eval "$3" 2>&1 | head -1))"; else echo "OPT   $1 missing (optional) -> $4"; fi; }
req ffmpeg "ffmpeg -version" "ffmpeg -version" "install from ffmpeg.org or your package manager"
req "ffmpeg libx264" "ffmpeg -hide_banner -encoders | grep -q libx264" "echo present" "use an ffmpeg build with --enable-libx264"
req "ffmpeg aac encoder" "ffmpeg -hide_banner -encoders | grep -q ' aac '" "echo present" "native aac ships with ffmpeg"
req ffprobe "ffprobe -version" "ffprobe -version" "ships with ffmpeg"
req python3 "python3 -c 'import sys;assert sys.version_info>=(3,9)'" "python3 -V" "install Python 3.9+"
req "Pillow+numpy" "python3 -c 'import PIL,numpy'" "python3 -c 'import PIL,numpy;print(\"Pillow\",PIL.__version__,\"numpy\",numpy.__version__)'" "pip install pillow numpy"
if ls "$(dirname "$0")/../fonts"/Inter-Bold.ttf >/dev/null 2>&1; then echo "PASS  Inter font (OFL)"; else echo "OPT   Inter font missing -> run scripts/fetch_fonts.sh (falls back to Liberation/DejaVu)"; fi
CH="$(command -v google-chrome || command -v chromium || command -v chromium-browser || true)"
opt "Chrome/Chromium" "[ -n '$CH' ]" "$CH --version" "needed only for the HTML renderer (scripts/html_frames.py)"
opt "playwright (python)" "python3 -c 'import playwright'" "python3 -c 'import playwright;print(\"installed\")'" "pip install playwright (use your system Chrome via executable_path; no browser download needed)"
opt "Blender" "command -v blender" "blender --version" "only for 3D product placeholders"
exit $bad
