#!/usr/bin/env python3
"""Link check. Stdlib only. usage: check_links.py [--root REPO]
Fails if a path named in SKILL.md, INSTALL.md, PROMPT.md or agents/*.md does not exist. A path resolves against, in order:
the skill folder, the repo root, or a film folder (per-film file names such as GUIDE.md). Files the build creates are listed in GENERATED.
Also fails if the files the skill is expected to ship are missing: references/copy-rules.md, schema/scene-spec.schema.json, agents/01..07."""
import os, re, sys, glob, argparse
ap = argparse.ArgumentParser(); ap.add_argument("--root", default="."); a = ap.parse_args()
R = a.root; S = os.path.join(R, "skills/apple-video-dna"); fails = []
GENERATED = {"build.spec.json", "out.mp4", "manifest.json", "contact.png", "copy.json", "replica.spec.json"}
MUST = ["SKILL.md", "INSTALL.md", "PROMPT.md", "references/copy-rules.md", "references/routing-table.md", "schema/scene-spec.schema.json",
        "fonts/OFL.txt", "scripts/doctor.sh", "scripts/build.sh", "scripts/verify.py"] + [f"agents/{n}" for n in
        ["01-director.md","02-story-writer.md","03-type-color.md","04-motion-ui.md","05-builder.md","06-verifier.md","07-finisher.md"]]
for m in MUST:
    if not os.path.isfile(os.path.join(S, m)): fails.append(f"expected file missing: {m}")
if os.path.exists(os.path.join(R, "ARCHITECT-DESIGN.md")) or glob.glob(os.path.join(R, "**/ARCHITECT-DESIGN.md"), recursive=True): fails.append("ARCHITECT-DESIGN.md must not ship")
docs = [os.path.join(S, "SKILL.md"), os.path.join(S, "INSTALL.md"), os.path.join(S, "PROMPT.md")] + sorted(glob.glob(os.path.join(S, "agents/*.md")))
films = sorted(glob.glob(os.path.join(S, "films/*/")))
for d in docs:
    if not os.path.isfile(d): continue
    txt = open(d, encoding="utf-8").read()
    toks = set(re.findall(r"`([^`\s]+)`", txt)) | set(re.findall(r"\]\(([^)\s#]+)\)", txt))
    for t in toks:
        t = t.strip().rstrip(",.;:")
        if t.startswith("<skill>/"): t = t[len("<skill>/"):]
        if t.startswith(("http", "~", "$", "-", ".claude", ".cursor", ".agents")) or "<" in t or "*" in t or "=" in t: continue
        if not re.search(r"\.(md|json|py|sh|csv|txt)$", t) and not t.endswith("/"): continue
        if os.path.basename(t) in GENERATED: continue
        ok = any(os.path.exists(os.path.join(b, t)) for b in (S, R, os.path.join(S, "references"), os.path.join(S, "style"))) or any(os.path.exists(os.path.join(f, t)) for f in films)
        if not ok: fails.append(f"{os.path.relpath(d, R)}: dangling reference `{t}`")
print("\n".join("FAIL " + f for f in fails) if fails else "LINKS PASS"); sys.exit(1 if fails else 0)
