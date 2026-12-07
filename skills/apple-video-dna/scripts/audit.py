#!/usr/bin/env python3
"""Letter / colour / effect / hierarchy audit of a build spec against its per-frame manifest.
usage: audit.py SPEC.json MANIFEST.json --elements FILM_DIR/elements.json [--partial]   (manifest from: render.py SPEC OUT --manifest MANIFEST)
The spec carries an "expect" block copied from the study (never invented):
 expect.strings   [exact on-screen strings, verbatim, case and punctuation included]
 expect.palette   {"#hex": "measured|observed|assumed", ...}  every colour the study gives; anything else FAILS
 expect.first_frame {"element id": scene-local-or-global frame the element first becomes visible}   optional
 expect.hierarchy_min_ratio  e.g. 1.25 (primary text px / secondary px / tertiary px must step down by at least this)
Provenance: palette entries and easings tagged "assumed" are listed as STAND-IN, never as study-exact.
Exit 1 on any FAIL."""
import sys, json
PART = "--partial" in sys.argv   # slice render: skip "never drawn" checks
spec = json.load(open(sys.argv[1])); man = json.load(open(sys.argv[2])); ex = spec.get("expect")
fails = []; notes = []
if ex is None:
    print("FAIL  spec has no expect block. The audit refuses to pass without study-derived expectations."); print("AUDIT FAIL"); sys.exit(1)
if not ex.get("strings") and spec.get("mode") not in ("template", "demo", "replica"):
    print("FAIL  expect has no strings."); print("AUDIT FAIL"); sys.exit(1)
if not ex.get("strings") and spec.get("mode") == "replica":
    print("NOTE  NOTHING AUDITABLE: this replica draws no study strings (every shot is a substituted placeholder). Strings, colour and hierarchy are unchecked.")
# Study cross-check: expectations are compared with the extractor's elements.json, NOT with the spec alone.
if "--elements" in sys.argv:
    EL = json.load(open(sys.argv[sys.argv.index("--elements")+1]))
    study_strings = {t for sh in EL["shots"] for t in sh.get("strings", [])} | set(EL.get("chapter_strings", []))
    color_words = [c for sh in EL["shots"] for c in sh.get("color_clauses", [])]
    if spec.get("mode") == "template": print("NOTE  template mode: on-screen strings are the user's copy, not study strings; string/study comparison skipped")
    else:
        for t in ex.get("strings", []):
            if t not in study_strings: fails.append(f"expected string {t!r} is not in elements.json (study) for this film")
elif spec.get("mode") not in ("template", "demo"):
    fails.append("--elements FILM_DIR/elements.json is required for replica specs (expect must be checked against the study, not against the spec)"); color_words = []
else: color_words = []
def lum(h):
    h = h.lstrip("#"); c = [int(h[i:i+2], 16)/255 for i in (0, 2, 4)]
    c = [v/12.92 if v <= .03928 else ((v+.055)/1.055)**2.4 for v in c]; return .2126*c[0]+.7152*c[1]+.0722*c[2]
def contrast(a, b):
    la, lb = sorted([lum(a), lum(b)], reverse=True); return (la+.05)/(lb+.05)
frames = sorted(man, key=int); seen_full = set(); first = {}; used_colors = set(); texts = set()
ratio = ex.get("hierarchy_min_ratio", 1.25); order = ["primary", "secondary", "tertiary"]
scene_bg = {s.get("id", s["type"]): (s.get("bg", {}).get("solid")) for s in spec["scenes"]}
for fk in frames:
    fr = man[fk]; vis = [e for e in fr["elements"] if e["kind"] == "text" and e["alpha"] > .5]
    for e in fr["elements"]:
        if e["kind"] == "text":
            texts.add(e["text"]); used_colors.update(e.get("colors", []))
            if e.get("letters_visible") == len(e["text"]) and e["alpha"] > .95: seen_full.add(e["text"])
            first.setdefault(e["id"], int(fk)) if e["alpha"] > .02 or e.get("letters_visible", 0) > 0 else None
            bg = scene_bg.get(fr["scene"])
            if bg and e["alpha"] > .95:
                for c in e.get("colors", []):
                    cr = contrast(c, bg)
                    if cr < 3.0: fails.append(f"frame {fk} '{e['text']}' contrast {cr:.2f} < 3.0 on {bg}")
        elif e["kind"] in ("rect",) and e.get("fill"): used_colors.add(e["fill"].lower())
    by = {}
    for e in vis:
        if e.get("role") in order: by.setdefault(e["role"], []).append(e["size_px"])
    for a, b in zip(order, order[1:]):
        if a in by and b in by and min(by[a]) < ratio*max(by[b]) - 1e-6:
            fails.append(f"frame {fk} hierarchy: {a} {min(by[a])}px not >= {ratio}x {b} {max(by[b])}px")
for s in ex.get("strings", []):
    if PART: continue
    if s not in texts: fails.append(f"expected string never drawn: {s!r}")
    elif s not in seen_full: fails.append(f"string drawn but never fully visible: {s!r}")
for t in texts:
    if spec.get("mode") == "template" and "[NEED" in t: fails.append(f"unfilled placeholder drawn: {t!r}")
    if ex.get("strings") and t not in ex["strings"]: fails.append(f"drawn text not in study strings: {t!r}")
pal = {k.lower(): v for k, v in ex.get("palette", {}).items()}
for c in used_colors:
    if pal and c.lower() not in pal: fails.append(f"colour {c} not in study palette")
for k, v in ex.get("first_frame", {}).items():
    if first.get(k) != v: fails.append(f"element {k} first visible at {first.get(k)}, expected {v}")
standins = [f"colour {c} ({v})" for c, v in pal.items() if v == "assumed"] + [f"easing {k}: assumed" for k in ["out", "inout", "soft"]] + ["font: Inter lookalike (study: typeface unconfirmed)"]
print("COLOUR  the study gives colour as WORDS, not hex. Every hex in this build is an assumed stand-in, none is study-measured." + (f" Study colour clauses seen in elements.json: {len(color_words)}; the Verifier compares them with the drawn colours by eye." if color_words else ""))
print(f"frames audited {len(frames)}; strings drawn {len(texts)}; colours used {sorted(used_colors)}")
for s in standins: print("STAND-IN  " + s)
for f in fails[:40]: print("FAIL  " + f)
print("AUDIT " + ("FAIL" if fails else "PASS")); sys.exit(1 if fails else 0)
