#!/usr/bin/env bash
# usage: build.sh SPEC.json OUT.mp4   -> render video, synth audio, mux H.264 High + AAC-LC, faststart
set -euo pipefail
S="$1"; OUT="$2"; D="$(cd "$(dirname "$0")" && pwd)"; T="$(mktemp -d)"
python3 "$D/render.py" "$S" "$T/v.mp4"
python3 "$D/sound.py" "$S" "$T/a.wav"
AUD="$T/a.wav"; [ -n "${AUDIO_IN:-}" ] && AUD="$AUDIO_IN"   # AUDIO_IN=your_own_music.wav|mp3 replaces the synth bed
ffmpeg -y -v error -i "$T/v.mp4" -i "$AUD" -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -ar 48000 -ac 2 \
  -af "apad,alimiter=limit=0.89" -shortest -movflags +faststart -tag:v avc1 "$OUT"
rm -rf "$T"; python3 "$D/verify.py" "$S" "$OUT"
