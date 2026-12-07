#!/usr/bin/env python3
"""Validate every films/*/scene-spec.json against schema/scene-spec.schema.json. needs: pip install jsonschema
usage: validate_schema.py [--root REPO] [--schema PATH]"""
import sys, os, json, glob, argparse
from jsonschema import Draft202012Validator
ap = argparse.ArgumentParser(); ap.add_argument("--root", default="."); ap.add_argument("--schema", default="skills/apple-video-dna/schema/scene-spec.schema.json"); a = ap.parse_args()
V = Draft202012Validator(json.load(open(os.path.join(a.root, a.schema)))); bad = 0
files = sorted(glob.glob(os.path.join(a.root, "skills/apple-video-dna/films/*/scene-spec.json")))
for f in files:
    errs = list(V.iter_errors(json.load(open(f, encoding="utf-8"))))
    for e in errs: print(f"FAIL  {os.path.relpath(f, a.root)} at {'/'.join(map(str, e.absolute_path)) or '(root)'}: {e.message[:120]}")
    bad += bool(errs)
print(f"{len(files)} scene-specs checked, {bad} failing"); sys.exit(1 if bad or len(files) != 12 else 0)
