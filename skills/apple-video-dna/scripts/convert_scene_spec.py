#!/usr/bin/env python3
"""PDF section C scene-spec.json -> build.spec.json (this engine).
usage: convert_scene_spec.py SCENE_SPEC.json OUT_BUILD_SPEC.json [--copy COPY.json] [--fps N/D]
COPY.json (optional) supplies words the study's JSON does not carry, keyed by scene id:
  {"volley": ["One","small","box.","Giant","claims."], "spec_stack": [["2x","speed"],["48","count"]],
   "endcard": {"logo":"Brand","legal":"verbatim legal line"}}
Rules: frames = round(span_s x fps) at boundaries; dur_f = difference. Scenes are mapped by type/id keywords (docs/workflow.md table).
Anything the study JSON does not give is left as a visible "[NEED: ...]" bracket, never invented. Unmapped or probabilistic scenes become
labelled gradient placeholders with "substituted" set. All colours/easings the converter adds are tagged "assumed" in expect.palette."""
import sys, json, re, argparse
ap = argparse.ArgumentParser(); ap.add_argument("src"); ap.add_argument("out"); ap.add_argument("--copy"); ap.add_argument("--fps"); ap.add_argument("--shotlist", help="part B shotlist JSON: [{id, dur_f|dur_s, tag, source_page}] overrides the outline spans (scene-spec is only the skeleton)")
a = ap.parse_args()
sp = json.load(open(a.src)); copy = json.load(open(a.copy)) if a.copy else {}
tb = a.fps or sp.get("timebase", "24000/1001")
if "/" in tb: n, d = map(int, tb.split("/"))
else: n, d = int(float(tb)), 1
fps = n/d; rf = lambda s: round(s*fps)
SHOT = {x["id"]: x for x in json.load(open(a.shotlist))} if a.shotlist else {}
TAGS = ("MEASURED", "OBSERVED", "INFERRED")   # the study's own tags: carried through, never upgraded
def prov(sc, sid):
    """Per-scene provenance. Study tags/pages come from the shotlist or the scene-spec; anything this script adds is STAND-IN."""
    src = SHOT.get(sid, {}); t = src.get("tag") or sc.get("tag")
    return {"timing": {"tag": t if t in TAGS else "UNTAGGED-FROM-OUTLINE", "source_page": src.get("source_page", sc.get("source_page"))},
            "visuals": {"tag": "STAND-IN"}}
def kind(sc):
    """Type string wins when present (ids repeat across films with different meanings, e.g. 'restate' = word cards in film 5 but a held take in film 9).
    Ids are used only when the scene has no type. Unknown -> footage (substitute)."""
    ty, i = str(sc.get("type", "") or "").lower(), str(sc.get("id", "")).lower()
    if i == "endcard" or "lockup" in ty: return "end"
    if i == "black_beat": return "black"
    if ty:
        if "word card" in ty: return "word"
        if "word transformation" in ty or "type-on" in ty: return "type"
        if ty == "build": return "stack"
        if "ui" in ty: return "ui"          # 'isolated UI on black', 'in-shot-ui'
        return "footage"
    if i in ("spec_stack",): return "stack"
    if i in ("volley", "title"): return "word"
    if i in ("typographic_demo", "intro_overlay"): return "type"
    if i in ("ui_vignettes", "ui_vignette", "vignette", "splitview"): return "ui"
    return "footage"   # includes 'context' (film 3) and 'create' (film 4): live/creative vignettes per their templates, probabilistic
GRAD = {"gradient": {"colors": ["#050507", "#2b2f3a", "#8a93a6"], "angle": 30, "blob": {"x": .55, "y": .45, "r": .16, "k": .6, "color": "#dfe6f5"}}}
out = {"_label": f"Derived from {a.src}. Placeholders and [NEED] brackets mark everything the study JSON does not supply.",
       "size": [1920, 1080], "fps": [n, d], "seed": 7, "theme": {"fg": "#f5f5f7", "grain": 0.012},
       "source_timebase": sp.get("timebase"), "scenes": [], "expect": {"strings": [], "palette": {"#f5f5f7": "assumed", "#000000": "assumed", "#86868b": "assumed"}}}
report = []
for sc in sp["scenes"]:
    if not sc.get("span_s"):
        report.append(f"EVENT {sc.get('id')} ({sc.get('type','')}): no span in the study JSON, kept as an event marker on the previous scene, not given frames")
        if out["scenes"]: out["scenes"][-1].setdefault("events", []).append(sc)
        continue
    s0, s1 = sc["span_s"]; b0, b1 = rf(s0), rf(s1); dur = b1 - b0
    if sc.get("id") in SHOT:
        sh = SHOT[sc["id"]]; dur = sh["dur_f"] if "dur_f" in sh else rf(sh["dur_s"]); b1 = b0 + dur
    if dur <= 0: report.append(f"SKIP {sc.get('id')}: zero frames"); continue
    k = kind(sc); sid = sc.get("id", k); c = copy.get(sid); base = {"id": sid, "dur_f": dur, "source_scene": sc, "prov": prov(sc, sid)}
    if k == "word":
        words = c or [f"[NEED: copy for {sid}]"]; cnt = len(words); per = max(1, dur//cnt)
        for i, w in enumerate(words):
            df = per if i < cnt-1 else dur - per*(cnt-1)
            out["scenes"].append({"type": "word", "id": f"{sid}_{i}", "dur_f": df, "text": w, "size": 260, "enter_f": min(5, df), "rise": .03, "source_scene": sc if i == 0 else sid, "prov": prov(sc, sid)}); out["expect"]["strings"].append(w)
        report.append(f"{sid}: word -> {cnt} cards over {dur} f ({b0}-{b1})")
    elif k == "type":
        lines = c or [f"[NEED: copy for {sid}]"]; out["scenes"].append({**base, "type": "type", "lines": lines, "size": 120}); out["expect"]["strings"] += lines
        report.append(f"{sid}: type {dur} f; stretch/reflow effects need the HTML path or layers")
    elif k == "stack":
        rows = [{"big": r[0], "small": r[1]} for r in c] if c else [{"big": "[NEED]", "small": f"[NEED: copy for {sid}]"}]
        out["scenes"].append({**base, "type": "stack", "rows": rows, "stagger_f": max(1, round(dur/(len(rows)*4)))})
        for r in rows: out["expect"]["strings"] += [r["big"], r["small"]]
        report.append(f"{sid}: stack {dur} f")
    elif k == "ui":
        cnt = int(sc.get("count", 1)); per = dur//cnt
        for i in range(cnt):
            df = per if i < cnt-1 else dur - per*(cnt-1)
            out["scenes"].append({"type": "ui", "id": f"{sid}_{i}", "dur_f": df, "code": (c[i] if c else [f"[NEED: ui copy {i}]"]), "cps": 1.1, "progress": True, "source_scene": sc if i == 0 else sid, "prov": prov(sc, sid)})
        report.append(f"{sid}: ui -> {cnt} vignette(s), code-drawn placeholder windows, NOT the film's real UI")
    elif k == "end":
        c = c or {}; legal = c.get("legal", sc.get("legal", "[NEED: legal line verbatim]")); logo = c.get("logo", "[NEED: brand]")
        out["scenes"].append({**base, "type": "endcard", "logo": logo, "legal": legal, "size": 90}); out["expect"]["strings"] += [logo, legal]
        report.append(f"{sid}: endcard {dur} f; legal line verbatim from copy/study, trailing period untouched")
    elif k == "black":
        out["scenes"].append({**base, "type": "footage", "bg": {"solid": "#000000"}}); report.append(f"{sid}: black hold {dur} f")
    else:
        out["scenes"].append({**base, "type": "footage", "bg": GRAD, "push": [1.0, 1.08],
                              "substituted": f"{sid} ({sc.get('type','')}): probabilistic or unmapped shot replaced by gradient placeholder; supply a clip to replace"})
        report.append(f"SUBSTITUTE {sid} ({sc.get('type','')}) {dur} f -> gradient placeholder")
if SHOT: report.append("timing taken from shotlist for: " + ", ".join(k for k in SHOT if any(x.get("id") == k for x in sp["scenes"])))
untagged = [x["id"] for x in out["scenes"] if x.get("prov", {}).get("timing", {}).get("tag") == "UNTAGGED-FROM-OUTLINE"]
if untagged: report.append(f"WARN {len(untagged)} scene(s) have timing only from the 15s outline, no study tag (use --shotlist from template part B): {', '.join(dict.fromkeys(untagged))}")
tot = sum(s["dur_f"] for s in out["scenes"]); want = rf(sp.get("duration_s", sp["scenes"][-1]["span_s"][1]))
report.append(f"total {tot} frames, expected round(duration_s x fps) = {want}" + ("" if tot == want else "  <-- MISMATCH, study spans do not tile the duration"))
if "color" in sp: out["expect"]["study_color_note"] = sp["color"]   # kept verbatim; hex values only if the study gives them
json.dump(out, open(a.out, "w"), indent=1, ensure_ascii=False)
print("\n".join(report))
