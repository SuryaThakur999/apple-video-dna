# Build kit (free tools only)

Docs: `docs/workflow.md` (steps and commands), `docs/limits.md` (what free tooling cannot do). Scripts in `scripts/`. Run `scripts/doctor.sh` first.

## What this kit can build, stated plainly
- Deterministic and drawn from the study: end cards, word cards, type builds, spec stacks, code-drawn UI vignettes, hard cuts, black beats, 1-frame flashes, exact on-screen strings from `elements.json`, frame-exact timing from `shotlist.json`.
- Everything else is substituted by a labelled gradient placeholder or your own clip: held takes, morphs, match cuts, content bridges, live action, macros, montages, physical transforms. The converters list every substituted shot.
- Per-film extras in the section C outlines (`cut_style`, `transform`, `screen`, `states`, `pulse_pct`, `transitions`) are preserved under `source_scene` and are NOT turned into effects yet. This is the current ceiling. Do not describe a build as matching a film beyond: end cards, type/UI scenes and timing.
- Colour: the study gives colour in words, not hex. Every hex used is an assumed stand-in. The audit says so on every run. Font is Inter (lookalike), easings are assumed.

## Two build modes from the extractor's data
```bash
scripts/shots_to_spec.py template skills/apple-video-dna/films/07-mac-studio build.spec.json --copy copy.json   # 15 s film for your product; timing from template part B rows
scripts/shots_to_spec.py replica  skills/apple-video-dna/films/07-mac-studio replica.spec.json                  # full-length type-only replica, strings verbatim from elements.json
scripts/render.py replica.spec.json out.mp4 --manifest manifest.json
scripts/audit.py replica.spec.json manifest.json --elements skills/apple-video-dna/films/07-mac-studio/elements.json
```
The replica's `expect` is generated from `elements.json` (study strings with source_page), and `audit.py --elements` re-checks it against the file itself, so editing the spec and its expect together still fails. Audit refuses to pass when `expect` is missing.

## Keep out of git
`__pycache__/`, `*.mp4`, `contact.png`, `fonts/*.ttf` (run `scripts/fetch_fonts.sh`). See `.gitignore`.
