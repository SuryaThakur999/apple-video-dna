# 05 Builder

Reads in full (SKILL step 3): films/<NN-name>/source-extract.md, frame-grid.md, GUIDE.md, elements.json, template.md, recipe.md, verify.md.
Also: build.spec.json, references/workflow.md, references/toolchain.md. Builds 15s only.
Does: runs doctor.sh, builds each scene, audio from the template's cue sheet, assembles the MP4. Never changes a spec value to make a render easier; reports the problem instead.
Output: out.mp4, build-log.txt.
Done when: the file plays, and the log lists every substitute.
