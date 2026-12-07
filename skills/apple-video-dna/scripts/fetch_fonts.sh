#!/usr/bin/env bash
# Fetch Inter (SIL OFL 1.1) into ./fonts. Free lookalike only; Apple's typeface is not redistributable.
# Falls back to system fonts if offline (render.py searches the list in font_candidates()).
set -e
cd "$(dirname "$0")/.."
mkdir -p fonts
if [ ! -f fonts/Inter-Bold.ttf ]; then
  curl -fsSL -m 60 -o fonts/inter.zip https://github.com/rsms/inter/releases/download/v4.0/Inter-4.0.zip \
   && unzip -oq fonts/inter.zip 'extras/ttf/Inter-Bold.ttf' 'extras/ttf/Inter-SemiBold.ttf' 'extras/ttf/Inter-Regular.ttf' -d fonts/tmp \
   && mv fonts/tmp/extras/ttf/*.ttf fonts/ && rm -rf fonts/tmp fonts/inter.zip \
   || echo "WARN: Inter download failed, falling back to system fonts"
fi
ls fonts
