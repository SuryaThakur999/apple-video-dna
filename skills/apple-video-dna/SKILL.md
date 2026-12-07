---
name: apple-video-dna
description: Makes a 15-second product film for the user's website or product in the structure of Apple's launch films, using free tools only. Covers 12 film types (Mac mini, MacBook Air, AirPods, iPad Air, iPhone 17e, iPad mini, Mac Studio, iPhone 18 Pro, iPhone Air, HomeView, MacBook Neo, iPhone Duo). Use when the user asks for a product film, launch video, promo or Apple-style ad. Matches what the study documents and labels everything else. Never copies Apple names, logos, words, music or exact sequences.
license: MIT
metadata:
  author: Surya Thakur
  version: "0.1.0"
---

# Apple Video DNA

Builds an original film whose structure follows one of 12 studied Apple films: shot grammar, cut rhythm, type hierarchy, entrance timing, UI handling, end card. The words, product and assets are the user's.

Exact where the study measured or observed. Labeled where it did not. Every value carries a provenance: OBSERVED, MEASURED, INFERRED (only when the study itself says inferred), STAND-IN (our substitute, with a logged reason) or NOT_RECORDED (the study says unknown or is silent). We never mark something INFERRED ourselves. No font names, curves or colors the study did not give.

## Setup
`<skill>` is the folder holding this file. Follow `INSTALL.md` step 3, then run `bash <skill>/scripts/doctor.sh`. It checks ffmpeg, Python with Pillow and numpy, and fonts. Playwright and Chrome are optional (HTML renderer only). If a tool is missing, say so in the report. Do not claim a step you could not run.

## Run it
1. **Intake.** Ask for: product, one-line claim, length (15s is built end to end; 30s is a manual path from the template's part A, say so if asked), film type or "pick", assets the user owns, website URL (if the film is for a site), brand colors and logo, required legal line text, aspect ratio and resolution (default 1920x1080, 16:9). Ask only what is missing. Every default is written to the report as STAND-IN with the reason.
2. **Route.** Read `references/routing-table.md`. Pick the film by behavior (grammar and intent). `style/category-styles.md` helps, but the study leaves some films unassigned (AirPods is one). For an unassigned film, route by behavior and say so in the brief.
3. **Load in full (hard step).** Before any role writes anything, every role that writes or checks must read, in full, from `films/<NN-name>/`: `source-extract.md`, `frame-grid.md`, `GUIDE.md`, `elements.json`, `template.md`, `recipe.md`, `verify.md`. Roles 01, 04 and 06 also read `style/rules.md` (including R-MET-01), `style/counterexamples.md` and `reconciliation.md`. GUIDE.md is a condensed summary and is not enough. A role that has not read both source files in full must say so and stop.
4. **Roles in order** (`agents/`): 01 Director, 02 Story Writer, 03 Type and Color Spec Writer, 04 Motion and UI Spec Writer, 05 Builder, 06 Verifier, 07 Finisher. One agent can play several; the Verifier must be a fresh context that built nothing.
5. **Specs.** `scene-spec.json` is the film's template section C, copied unchanged and kept as the reference. No role writes or edits it. Validate it against `schema/scene-spec.schema.json`. `shotlist.json` (template part B, tagged) is the timing source for the build. Everything adapted to the user (words, colors, timing, resolution) goes in `build.spec.json` only. Every value there has `provenance` and `source_page`.
6. **Build.** `bash <skill>/scripts/build.sh build.spec.json out.mp4`. Probabilistic shots (morph chains, live action) are placeholders unless the user supplies footage or a generator. Mark them.
7. **Verify.** Verifier runs `scripts/verify.py`, a contact sheet, the film's `verify.md` and the coverage check (`proof/coverage-matrix.csv` rows for this film, finding to video-type map, no empty row): letters (structure), colors, effects, hierarchy, cut times against shotlist.json, legal line, no Apple branding. Samples 10+ facts against the source files.
8. **Fix, max two rounds.** Finisher fixes only the open list. A fresh Verifier reruns. After two rounds, stop.
9. **Finish text.** Follow `references/copy-rules.md`: humanizer and no-slop pass on all on-screen text and the README.
10. **Report.** Film type and why, provenance counts, defaults used, substitutes, unresolved FAILs (listed, never hidden), verifier verdict, files delivered. Never say the film passed if any FAIL is open.

## Never
- Apple's literal strings, names, logos, slogans, music, silhouettes or exact sequences.
- "Apple cuts fast" or any universal. Rhythm is per film.
- Pixel-parity claims. The study reviewed frames at 960x540 and thumbnails, selectively.
