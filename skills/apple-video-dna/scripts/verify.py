#!/usr/bin/env python3
"""Check an exported MP4 against the spec and the Safari/iOS-safe delivery contract. Exit 1 on any failure.
usage: verify.py SPEC.json OUT.mp4"""
import sys, json, subprocess
spec = json.load(open(sys.argv[1])); mp4 = sys.argv[2]
fn, fd = spec["fps"]; W, H = spec["size"]; frames = sum(s["dur_f"] for s in spec["scenes"])
pr = json.loads(subprocess.check_output(["ffprobe", "-v", "error", "-count_packets", "-show_streams", "-show_format", "-of", "json", mp4]))
v = next(s for s in pr["streams"] if s["codec_type"] == "video"); a = next(s for s in pr["streams"] if s["codec_type"] == "audio")
head = open(mp4, "rb").read(65536)
checks = [
 ("video codec h264", v["codec_name"] == "h264"), ("profile High", v["profile"] == "High"),
 ("pix_fmt yuv420p", v["pix_fmt"] == "yuv420p"), (f"size {W}x{H}", (v["width"], v["height"]) == (W, H)),
 (f"fps {fn}/{fd}", v["avg_frame_rate"] == f"{fn}/{fd}"), (f"{frames} frames", int(v["nb_read_packets"]) == frames),
 ("tag avc1", v["codec_tag_string"] == "avc1"), ("bt709 tagged", v.get("color_space") == "bt709"),
 ("audio aac LC", a["codec_name"] == "aac" and a["profile"] == "LC"), ("audio 48 kHz", a["sample_rate"] == "48000"),
 ("faststart (moov before mdat)", head.find(b"moov") != -1 and head.find(b"moov") < (head.find(b"mdat") if head.find(b"mdat") != -1 else 10**9)),
 ("audio length within 50 ms of video", abs(float(a["duration"]) - float(v["duration"])) < 0.05),
]
bad = 0
for n, ok in checks: print(("PASS " if ok else "FAIL ") + n); bad += (not ok)
print(f"duration {float(pr['format']['duration']):.3f}s size {int(pr['format']['size'])/1e6:.2f} MB")
sys.exit(1 if bad else 0)
