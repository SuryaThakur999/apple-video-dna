#!/usr/bin/env python3
"""shotlist.json / elements.json -> build.spec.json.
usage:
  shots_to_spec.py template FILM_DIR OUT.json [--copy COPY.json]   15 s template build (your product), timing from template part B rows
  shots_to_spec.py replica  FILM_DIR OUT.json                      full-length type-only replica of the study's measured shots, strings verbatim
Both modes carry the study's tags and source_page unchanged (null stays null: written as "UNTAGGED"), never upgrade them.
What this script generates (colours, fonts, easings, gradients, code windows) is tagged STAND-IN. Frame labels are the study's own
(see glossary for each film's zero/one base); dur_f is a duration so the base does not change it."""
import sys, json, re, os
mode, fd, out = sys.argv[1], sys.argv[2], sys.argv[3]
copy = json.load(open(sys.argv[sys.argv.index("--copy")+1])) if "--copy" in sys.argv else {}
sl = json.load(open(os.path.join(fd, "shotlist.json"))); el = json.load(open(os.path.join(fd, "elements.json")))
n, d = map(int, sl["timebase_fps"].split("/")) if "/" in sl["timebase_fps"] else (int(sl["timebase_fps"]), 1)
fps = n/d; rf = lambda s: max(1, round(s*fps))
GRAD = {"gradient": {"colors": ["#050507", "#2b2f3a", "#8a93a6"], "angle": 30, "blob": {"x": .55, "y": .45, "r": .16, "k": .6, "color": "#dfe6f5"}}}
spec = {"_label": f"{mode} build for {sl.get('film')} from shotlist.json/elements.json. Placeholders and [NEED] brackets mark what the study does not supply.",
        "mode": mode, "size": [1920, 1080], "fps": [n, d], "seed": 7, "theme": {"fg": "#f5f5f7", "grain": 0.012}, "scenes": [],
        "expect": {"strings": [], "palette": {"#f5f5f7": "assumed", "#000000": "assumed"}, "hierarchy_min_ratio": 1.0}}
report = []
def tagv(t): return t if t else "UNTAGGED"
if mode == "template":
    rows = sl["template_15s"]["rows"]; tot = 0
    for r in rows:
        # New shape: ranges already expanded (expanded_from_range), dur_s scalar. Old shape (list dur_s, each=true) still handled.
        m = re.match(r"T(\d+)-(\d+)$", r["id"]); old = bool(m and r.get("each")) and not r.get("expanded_from_range")
        cnt = (int(m.group(2))-int(m.group(1))+1) if old else 1
        ids = [f"T{int(m.group(1))+i}" for i in range(cnt)] if old else [r["id"]]
        dsl = r["dur_s"] if isinstance(r["dur_s"], list) else ([r["dur_s"]] if r["dur_s"] is not None else [])
        txt = r["text"].lower()
        if any(k in txt for k in ("wordmark", "legal", "end card", "lockup")): k = "endcard"
        elif "stack" in txt: k = "stack"
        elif any(k_ in txt for k_ in ("type cards", "volley", "word")): k = "word"
        elif "ui scene" in txt or "ui comp" in txt: k = "ui"
        else: k = "footage"
        for i, sid in enumerate(ids):
            ds = dsl[i] if len(dsl) == len(ids) else (dsl[0] if dsl else None)
            df = r["dur_f"] if r.get("dur_f") and cnt == 1 else (rf(ds) if ds else 1)
            sc = {"id": sid, "dur_f": df, "study_row": r["text"], "prov": {"timing": {"tag": tagv(r.get("tag")), "source_page": r.get("source_page"), "dur_text": r.get("dur_text")}, "visuals": {"tag": "STAND-IN"}}}
            c = copy.get(sid)
            if k == "endcard":
                c = c or {}; sc.update({"type": "endcard", "logo": c.get("logo", "[NEED: brand]"), "legal": c.get("legal", "[NEED: legal line verbatim]")}); spec["expect"]["strings"] += [sc["logo"], sc["legal"]]
            elif k == "stack":
                rows_ = [{"big": a, "small": b} for a, b in c] if c else [{"big": "[NEED]", "small": "[NEED: copy]"}]
                sc.update({"type": "stack", "rows": rows_, "stagger_f": max(1, df//8)}); [spec["expect"]["strings"].extend([x["big"], x["small"]]) for x in rows_]
            elif k == "word":
                w = c if isinstance(c, str) else "[NEED: word]"; sc.update({"type": "word", "text": w, "size": 260, "enter_f": min(5, df), "rise": .03}); spec["expect"]["strings"].append(w)
            elif k == "ui":
                sc.update({"type": "ui", "code": c or ["[NEED: ui copy]"], "cps": 1.1, "progress": True})
            else:
                sc.update({"type": "footage", "bg": GRAD, "push": [1.0, 1.08], "substituted": f"{sid}: {r['text'][:90]}"}); report.append(f"SUBSTITUTE {sid} {df} f: {r['text'][:70]}")
            spec["scenes"].append(sc); tot += df
    rep = f"total {tot} frames = {tot/fps:.2f}s"
    if abs(tot/fps-15) > 0.2: rep += f"  <-- template rows sum to {tot/fps:.2f}s, not 15 s (per-row rounding is under 0.02 s per row), check template part B"
    report.append(rep)
else:
    drawn = []
    for s in el["shots"]:
        w = (s.get("study_wording") or "").lower(); strs = s.get("strings") or []
        is_type = bool(strs) and ("type" in w or "card" in w or "caption" in w) and "macro" not in w and "emboss" not in w
        sc = {"id": s["id"], "dur_f": s["dur_f"], "study_wording": s.get("study_wording"),
              "prov": {"timing": {"tag": tagv(s.get("tag")), "source_page": s.get("source_page"), "frames": f"{s.get('frame_start')}-{s.get('frame_end_exclusive')} (study frame label)"}, "visuals": {"tag": "STAND-IN"}},
              "boundary": s.get("boundary_class"), "bg": {"solid": "#000000"}}
        if is_type:
            giant = "giant" in (s.get("type_words") or []) or "giant" in w; size = 220 if giant else 110
            els = [{"id": f"{s['id']}_{i}", "role": "primary" if i == 0 else "secondary", "kind": "text", "text": t, "size": size if i == 0 else size*0.6, "color": "#f5f5f7",
                    "y": .5 + (i-(len(strs)-1)/2)*0.16, "in_f": 0} for i, t in enumerate(strs)]
            sc.update({"type": "layers", "elements": els}); drawn += strs
        else:
            sc.update({"type": "footage", "substituted": f"{s['id']}: {(s.get('study_wording') or '')[:120]}"})
            sc["bg"] = GRAD if True else sc["bg"]; sc["push"] = [1.0, 1.04]
        spec["scenes"].append(sc)
    spec["expect"]["strings"] = drawn
    spec["expect"]["not_drawn_strings"] = sorted({t for s in el["shots"] for t in (s.get("strings") or [])} - set(drawn))
    sub = sum(1 for s in spec["scenes"] if s["type"] == "footage"); tot = sum(s["dur_f"] for s in spec["scenes"])
    report.append(f"replica: {len(spec['scenes'])} shots, {len(spec['scenes'])-sub} type cards drawn from study strings, {sub} substituted (footage), {tot} frames = {tot/fps:.1f}s")
json.dump(spec, open(out, "w"), indent=1, ensure_ascii=False); print("\n".join(report))
