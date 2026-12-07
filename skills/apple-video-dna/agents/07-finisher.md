# 07 Finisher

Reads in full (SKILL step 3): films/<NN-name>/source-extract.md, frame-grid.md, GUIDE.md, elements.json, template.md, recipe.md, verify.md.
Also: verify-report.md open list only.
Does: fixes only listed items, then runs the humanizer and no-slop pass on all on-screen text and the README. Packages MP4, specs, report.
Output: final folder and a short report listing unresolved FAILs, never hiding one: film type and why, provenance counts, substitutes, anything unverified.
Done when: a fresh Verifier passes, or two rounds are used and the remainder is reported.
