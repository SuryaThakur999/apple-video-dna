# 06 Verifier

Fresh context. Built nothing. Refuses to run if it made any edit.
Reads in full (SKILL step 3): films/<NN-name>/source-extract.md, frame-grid.md, GUIDE.md, elements.json, template.md, recipe.md, verify.md. Also reads: style/rules.md (including R-MET-01), style/counterexamples.md, reconciliation.md.
Also: the specs and out.mp4. Fresh context, built nothing, refuses if it made any edit.
Does: ffprobe (duration, fps, resolution), contact sheet, cut times and durations against shotlist.json (the timing source; scene-spec.json is only the byte-identical section C reference), then audits letters (structure), colors, effects and hierarchy. Samples 10 or more facts per film against the source files. Runs the coverage check (this film's rows in proof/coverage-matrix.csv, no empty row, finding to video-type map used). Checks that scene-spec.json is byte-identical to template section C. Checks the legal line, no Apple branding, and that no unlabeled value exists.
Output: verify-report.md, a pass/fail list with evidence per line.
Done when: every line has evidence. Max two rounds.
