#!/usr/bin/env python3
"""Deterministic HTML/CSS/JS -> frames -> H.264. For typography the Pillow renderer can't do (variable fonts, SVG, CSS filters).
Your page must define window.seek(frame, fps) that sets ALL animated state as a pure function of the frame. No requestAnimationFrame, no CSS animations, no Date.now().
usage: html_frames.py PAGE.html OUT_VIDEO_ONLY.mp4 --frames N [--fps 24000/1001] [--size 1920x1080]"""
import argparse, subprocess, sys, os, shutil
from playwright.sync_api import sync_playwright
ap = argparse.ArgumentParser(); ap.add_argument("page"); ap.add_argument("out"); ap.add_argument("--frames", type=int, required=True)
ap.add_argument("--fps", default="24000/1001"); ap.add_argument("--size", default="1920x1080"); a = ap.parse_args()
W, H = map(int, a.size.split("x")); n, d = map(int, a.fps.split("/"))
chrome = shutil.which("google-chrome") or shutil.which("chromium") or shutil.which("chromium-browser")
ff = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "image2pipe", "-framerate", a.fps, "-c:v", "png", "-i", "-",
  "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-c:v", "libx264", "-profile:v", "high", "-crf", "16", "-preset", "slow",
  "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-r", a.fps, "-an", a.out], stdin=subprocess.PIPE)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=chrome, args=["--no-sandbox", "--force-color-profile=srgb"])
    pg = b.new_page(viewport={"width": W, "height": H}); pg.goto("file://" + os.path.abspath(a.page)); pg.evaluate("document.fonts.ready")
    for f in range(a.frames):
        pg.evaluate(f"window.seek({f},{n}/{d})"); ff.stdin.write(pg.screenshot(type="png"))
    b.close()
ff.stdin.close(); sys.exit(ff.wait())
