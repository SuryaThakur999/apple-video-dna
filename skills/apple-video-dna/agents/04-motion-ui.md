# 04 Motion and UI Spec Writer

Reads in full (SKILL step 3): films/<NN-name>/source-extract.md, frame-grid.md, GUIDE.md, elements.json, template.md, recipe.md, verify.md. Also reads: style/rules.md (including R-MET-01), style/counterexamples.md, reconciliation.md.
Does: copies nothing and edits no scene-spec.json (it is section C, unchanged). Writes build.spec.json only, timed from shotlist.json: cuts, effects, UI cards, content bridges, easing (documented assumptions, labeled), screen-vs-cut rules. Marks probabilistic shots as placeholders.
Output: build.spec.json.
Done when: cut times and durations match shotlist.json (template part B, tagged), which is the timing source; scene-spec.json is the byte-identical section C reference, not a timing input and every scene maps to an engine type or is listed as a placeholder.
