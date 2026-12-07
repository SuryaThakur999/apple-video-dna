#!/usr/bin/env python3
"""Repo coverage gate. Stdlib only. usage: check_coverage.py [--root REPO] [--matrix proof/coverage-matrix.csv] [--min-rows-per-film N]
Checks (exit 1 on any failure):
 1. 12 film folders under skills/apple-video-dna/films/, each with the required files and a parseable scene-spec.json
 2. scene-spec spans tile duration_s (null-span events allowed), timebase present
 3. proof/coverage-matrix.csv: exact header, no empty cell in any row, film is a known slug, source_file exists,
    source_line is an integer within the file, video_type_map points to an existing file (optional #anchor must match a heading or id in it)
 4. every film has at least N rows (default 40, the CI floor)
 5. required ids: every R-id defined in style/rules.md (33), P-01..P-10 (patterns.md), CE-01..CE-10 (counterexamples.md), CAT-A/B/C
    (category-styles.md) must appear in at least one matrix `finding` cell. The id sets are read from the style files and their sizes are
    asserted (33/10/10/3), so deleting a matrix row for an id fails, and so does a style file that silently loses an id.
Matrix columns: finding, film, source_file, source_line, video_type_map"""
import sys, os, csv, json, re, argparse
FILMS = ["01-mac-mini","02-macbook-air","03-airpods","04-ipad-air","05-iphone-17e","06-ipad-mini","07-mac-studio","08-iphone-18-pro","09-iphone-air","10-homeview","11-macbook-neo","12-iphone-duo"]
REQ = ["GUIDE.md","template.md","scene-spec.json","prompt.txt","recipe.md","verify.md","source-extract.md","frame-grid.md","elements.json","shotlist.json"]
COLS = ["finding","film","source_file","source_line","video_type_map"]
ap = argparse.ArgumentParser(); ap.add_argument("--root", default="."); ap.add_argument("--matrix", default="proof/coverage-matrix.csv"); ap.add_argument("--min-rows-per-film", type=int, default=40)
a = ap.parse_args(); R = a.root; fails = []
def F(m): fails.append(m)
FD = os.path.join(R, "skills/apple-video-dna/films")
for f in FILMS:
    d = os.path.join(FD, f)
    if not os.path.isdir(d): F(f"missing film folder {f}"); continue
    for r in REQ:
        p = os.path.join(d, r)
        if not os.path.isfile(p) or os.path.getsize(p) == 0: F(f"{f}/{r} missing or empty")
    sp = os.path.join(d, "scene-spec.json")
    if os.path.isfile(sp):
        try:
            j = json.load(open(sp, encoding="utf-8"))
            if "timebase" not in j or "duration_s" not in j or not j.get("scenes"): F(f"{f}/scene-spec.json lacks timebase/duration_s/scenes")
            else:
                prev = 0.0
                for s in j["scenes"]:
                    if not s.get("id"): F(f"{f} scene without id")
                    if s.get("span_s") is None: continue
                    if abs(s["span_s"][0] - prev) > 1e-6: F(f"{f} scene {s.get('id')} starts at {s['span_s'][0]} but previous ended at {prev}")
                    prev = s["span_s"][1]
                if abs(prev - j["duration_s"]) > 1e-6: F(f"{f} scenes end at {prev}, duration_s {j['duration_s']}")
        except Exception as e: F(f"{f}/scene-spec.json does not parse: {e}")
mp = os.path.join(R, a.matrix); counts = {f: 0 for f in FILMS}
if not os.path.isfile(mp): F(f"{a.matrix} missing")
else:
    rows = list(csv.reader(open(mp, encoding="utf-8", newline="")))
    if not rows or [c.strip() for c in rows[0]] != COLS: F(f"matrix header must be exactly {COLS}")
    for n, row in enumerate(rows[1:], 2):
        if not any(c.strip() for c in row): F(f"matrix line {n}: blank row"); continue
        if len(row) != len(COLS): F(f"matrix line {n}: {len(row)} cells, need {len(COLS)}"); continue
        for c, v in zip(COLS, row):
            if not v.strip(): F(f"matrix line {n}: empty {c}")
        fi, fl, sf, sl, vm = [c.strip() for c in row]
        if fl and fl not in FILMS: F(f"matrix line {n}: unknown film {fl!r}")
        elif fl: counts[fl] += 1
        if sf:
            p = os.path.join(R, sf)
            if not os.path.isfile(p): F(f"matrix line {n}: source_file not found: {sf}")
            elif sl:
                if not sl.isdigit(): F(f"matrix line {n}: source_line must be an integer, got {sl!r}")
                else:
                    nl = sum(1 for _ in open(p, encoding="utf-8", errors="replace"))
                    if not 1 <= int(sl) <= nl: F(f"matrix line {n}: source_line {sl} outside {sf} (1-{nl})")
        if vm:
            path, _, anchor = vm.partition("#"); p = os.path.join(R, path)
            if not os.path.isfile(p): F(f"matrix line {n}: video_type_map file not found: {path}")
            elif anchor:
                txt = open(p, encoding="utf-8", errors="replace").read()
                slug = lambda h: re.sub(r"[^a-z0-9 -]", "", h.lower()).strip().replace(" ", "-")
                heads = {slug(m.group(1)) for m in re.finditer(r"^#+\s+(.*)$", txt, re.M)}
                if anchor not in heads and f'"{anchor}"' not in txt and f"id={anchor}" not in txt: F(f"matrix line {n}: anchor #{anchor} not found in {path}")
    for f, c in counts.items():
        if c < a.min_rows_per_film: F(f"film {f} has {c} matrix rows, need >= {a.min_rows_per_film}")
    findings = " \n".join(r[0] for r in rows[1:] if r)
    def ids(path, pat):
        p = os.path.join(R, "skills/apple-video-dna/style", path)
        return sorted(set(re.findall(pat, open(p, encoding="utf-8").read()))) if os.path.isfile(p) else []
    for label, path, pat, want in (("R", "rules.md", r"\bR-[A-Z]+-\d+\b", 33), ("P", "patterns.md", r"\bP-\d{2}\b", 10), ("CE", "counterexamples.md", r"\bCE-\d{2}\b", 10), ("CAT", "category-styles.md", r"\bCAT-[ABC]\b", 3)):
        got = ids(path, pat)
        if len(got) != want: F(f"{path} defines {len(got)} {label}-ids, gate expects {want}")
        for i in got:
            if not re.search(r"(?<![A-Z0-9-])" + re.escape(i) + r"(?![A-Za-z0-9-])", findings): F(f"required id {i} (from {path}) appears in no matrix finding")
for m in fails[:80]: print("FAIL  " + m)
if len(fails) > 80: print(f"... and {len(fails)-80} more")
print(f"rows per film: {counts}")
print("COVERAGE " + ("FAIL (%d)" % len(fails) if fails else "PASS")); sys.exit(1 if fails else 0)
