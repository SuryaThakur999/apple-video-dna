# proof/coverage-matrix.csv

One row per study finding. Machine-checked by `scripts/check_coverage.py` in CI.

| column | meaning |
|---|---|
| finding | the finding in one line, in the study's words where possible |
| film | one of the 12 folder slugs (01-mac-mini ... 12-iphone-duo) |
| source_file | repo path where the finding is recorded (e.g. skills/apple-video-dna/films/07-mac-studio/source-extract.md) |
| source_line | integer line number inside source_file |
| video_type_map | repo path, optionally `#anchor`, of where the finding is mapped to video types (e.g. skills/apple-video-dna/style/category-styles.md#product-launch). The anchor must match a heading or an id |

Rules the check enforces: exact header; no empty cell; film is a known slug; source_file exists and source_line is within it; video_type_map file exists and its anchor is found; every film has at least one row. It checks that references resolve. It cannot check that a row's claim is true: the verifier reads the rows.
(install path: copy ci/validate.yml to .github/workflows/validate.yml)

## Required ids and scope
The gate also requires every id defined in the style files to appear in some `finding` cell: all 33 R-ids (style/rules.md), P-01 to P-10, CE-01 to CE-10 and CAT-A/B/C. Deleting the only row that names an id fails the check. CI floor: at least 40 rows per film.

`video_type_map` currently points at `skills/apple-video-dna/references/routing-table.md`. A rule or finding that names no film applies to all 12 films; give it a row under each film, or under the film the verifier chose as its representative, and say so in the finding text.

## Known ambiguity
Film 7 (Mac Studio) shot S1 carries `source_page` 56 in `shotlist.json` and `elements.json`. The study's row text for that shot appears on pages 48, 51 and 55, so 56 is ambiguous. The value is kept as extracted.
