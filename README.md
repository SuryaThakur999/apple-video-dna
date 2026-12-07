<p align="center">
  <img src="assets/hero.gif" alt="A 15 second workflow output: word cards, three UI vignettes, a spec stack and an end card for an invented product called Kiln" width="560" />
</p>

<h1 align="center">Apple Video DNA</h1>

<p align="center">
  <em>198 pages of frame-accurate study across 12 Apple films, as skills your coding agent can run.</em>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/license-MIT-3776AB?style=flat" alt="MIT license">
  <img src="https://img.shields.io/badge/cost-%240-0ea47a?style=flat" alt="Free tools only">
  <img src="https://img.shields.io/badge/film%20types-12-5b5bd6?style=flat" alt="12 film types">
  <img src="https://img.shields.io/badge/Python-3.10+-3776AB?style=flat&logo=python&logoColor=white" alt="Python 3.10+">
  <img src="https://img.shields.io/badge/ffmpeg-required-lightgrey?style=flat" alt="ffmpeg required">
  <img src="https://img.shields.io/badge/no%20API%20keys-%E2%9C%93-5b5bd6?style=flat" alt="No API keys">
</p>

<p align="center"><sub><a href="#quick-start">Quick start</a> · <a href="#examples">Examples</a> · <a href="#how-it-works">How it works</a> · <a href="#the-12-film-types">12 film types</a> · <a href="#what-it-does-and-does-not-do">Limits</a> · <a href="#whats-in-the-repo">Files</a> · <a href="#license">License</a></sub></p>

Give your coding agent a product and one line about it. It builds a 15 second launch film that follows the shot grammar of one of 12 studied Apple films: cut rhythm, type hierarchy, entrance timing, UI handling, end card. The words, product and assets are yours.

The hero above is a real output of this workflow for an invented product. The footage is generated placeholder gradients.

## Examples

These are the author's Yoki films, included to show the target style. They are not outputs of this skill's render engine. The Kiln hero above remains the engine-output demo. Select a preview to open the supplied MP4.

### Full production example: "There's a line in your numbers"

[![Yoki production film: There's a line in your numbers](assets/yoki-production-line-in-your-numbers.gif)](examples/yoki-films/yoki-production-line-in-your-numbers.mp4)

The author's Yoki production film: 37 seconds of dark navy and orange typography with large-number motion graphics. It shows the target style and is not output from this skill's engine. [Open the 720p MP4](examples/yoki-films/yoki-production-line-in-your-numbers.mp4).

**Time saved, projection, not a measurement.** Assumptions: a 15–40 second typographic production film takes a motion designer roughly 40–80 hours by hand across design, type animation, easing, renders and revision rounds; with these skills, producing the same structure takes 1–2 hours of steering; at three films a week, that implies roughly 100–200+ hours saved weekly. These are planning estimates, not measured results, and the total depends on the film, source assets and review process.

| First film to latest | Blue gradient typography | Bold color typography |
| --- | --- | --- |
| [![Yoki: first film to latest](assets/yoki-first-film-to-latest.gif)](examples/yoki-films/yoki-first-film-to-latest.mp4) | [![Yoki: blue gradient typography](assets/yoki-blue-gradient-typography.gif)](examples/yoki-films/yoki-blue-gradient-typography.mp4) | [![Yoki: bold color typography](assets/yoki-bold-color-typography.gif)](examples/yoki-films/yoki-bold-color-typography.mp4) |

The first film-to-latest comparison is 10 seconds (480 by 592, H.264/AAC); the blue-gradient typography film is 14 seconds (720 by 896, H.264/AAC); the bold-color typography film is about 16 seconds (720 by 896, H.264/AAC). The GIFs are reduced preview versions; the MP4s are preserved unchanged.

---

## Quick start

You need ffmpeg, Python 3.10+ and an agent that can read files and run shell commands (Claude Code, Codex CLI, Cursor agent).

**Option 1: install the skill**

```bash
git clone https://github.com/SuryaThakur999/apple-video-dna
cp -r apple-video-dna/skills/apple-video-dna ~/.claude/skills/   # Codex: ~/.codex/skills, Cursor: .cursor/skills
cd ~/.claude/skills/apple-video-dna
pip install pillow numpy jsonschema
bash scripts/fetch_fonts.sh && bash scripts/doctor.sh
```

Then ask your agent: *make a product film for <product>*.

**Option 2: paste one prompt.** Copy the block from [PROMPT.md](skills/apple-video-dna/PROMPT.md) into your agent and fill in the product. It clones the repo and follows the skill. Setup for other agents is in [INSTALL.md](skills/apple-video-dna/INSTALL.md).

## How it works

1. **Intake.** The agent asks for product, claim, film type (or "pick"), your assets, brand colors and the legal line. Every default it fills in is logged as a stand-in.
2. **Route.** It picks one of the 12 films by behavior, using [routing-table.md](skills/apple-video-dna/references/routing-table.md).
3. **Read in full.** Every role reads that film's source extract, frame grid, guide, elements, template, recipe and verify notes before writing anything.
4. **Seven roles, in order.** [Director, Story Writer, Type and Color, Motion and UI, Builder, Verifier, Finisher](skills/apple-video-dna/agents). The Verifier is a fresh context that built nothing.
5. **Build.** `scripts/build.sh` renders 1080p H.264 with a synthetic sound bed using ffmpeg and Pillow. No paid API.
6. **Verify and fix.** Cut times, strings, palette, first frame and type size order are audited against the film's shot list. At most two fix rounds, then the report lists whatever still fails.

Every value in a spec carries a provenance label: OBSERVED, MEASURED, INFERRED (only where the study itself says so), STAND-IN (our substitute, with the reason) or NOT_RECORDED.

## The 12 film types

| # | Film | Grammar | Best for | Type cards drawn |
|---|---|---|---|---|
| 01 | [Mac mini](skills/apple-video-dna/films/01-mac-mini/GUIDE.md) | One held morph-chain take, one match cut onto a legal card | Small static object; value is capability, not interface | 2 of 2 |
| 02 | [MacBook Air](skills/apple-video-dna/films/02-macbook-air/GUIDE.md) | Screen-as-scene with content bridges and isolated UI on black | UI and feature demo with real screen content | 3 of 17 |
| 03 | [AirPods](skills/apple-video-dna/films/03-airpods/GUIDE.md) | Typographic build around a small object and a case ritual | Tiny accessory, 30/1 timebase | 0 of 15 |
| 04 | [iPad Air](skills/apple-video-dna/films/04-ipad-air/GUIDE.md) | Rotated-shot UI presentation, match cuts, stylus strokes | Creative tablet with feature list | 2 of 35 |
| 05 | [iPhone 17e](skills/apple-video-dna/films/05-iphone-17e/GUIDE.md) | Fastest narrative cut cadence, word cards, black beats | Comedy or lifestyle short with beat-locked cuts | 10 of 84 |
| 06 | [iPad mini](skills/apple-video-dna/films/06-ipad-mini/GUIDE.md) | Slow, push-into-screen and match-morph transitions | Premium small device with seamless scene links | 1 of 22 |
| 07 | [Mac Studio](skills/apple-video-dna/films/07-mac-studio/GUIDE.md) | Word volleys, spec stack, accent-keyed UI vignettes on black | Pro product bought on spec comparison | 32 of 55 |
| 08 | [iPhone 18 Pro](skills/apple-video-dna/films/08-iphone-18-pro/GUIDE.md) | Impossible-claim open, teardown and assembly bookends, process as proof | Long flagship with many capture scenarios | 1 of 128 |
| 09 | [iPhone Air](skills/apple-video-dna/films/09-iphone-air/GUIDE.md) | White-void hero, levitation, one-frame punch reframes | Slim or light product, one idea carried long | 0 of 41 |
| 10 | [Apple HomeView](skills/apple-video-dna/films/10-homeview/GUIDE.md) | One morning story, device UI in household use | Home product shown through people | 1 of 106 |
| 11 | [MacBook Neo](skills/apple-video-dna/films/11-macbook-neo/GUIDE.md) | One take, morph chain, 4 hard cuts | Transformation-chain product on white void | 2 of 50 |
| 12 | [iPhone Duo](skills/apple-video-dna/films/12-iphone-duo/GUIDE.md) | Posture show-and-tell, cut-driven back half | Product defined by physical transformation | 0 of 55 |

"Type cards drawn" is how many shots in that film the workflow can draw as typographic replicas from the study's quoted on-screen text, out of all shots in the film. Zero means the study quotes almost no on-screen text for that film. We do not invent text to raise the number.

## What it does and does not do

Read this before you expect a copy of any film.

- **Exact from the study:** end cards, word and type cards, spec stacks, code-drawn UI vignettes, hard cuts, black beats, one-frame flashes, exact quoted strings and shot timing from each film's shot list.
- **Substituted:** held takes, morphs, match cuts, content bridges, live action, macros and product footage. They become labelled gradient placeholders unless you supply clips. The converters list every substituted shot.
- **Typographic replica is only meaningful for Film 7 (32 of 55 shots) and Film 5 (10 of 84).** The other ten films are mostly placeholder footage plus an end card. Only Film 7 is built end to end.
- **Letters default.** The workflow keeps each film's text structure and uses your own words, set in \`build.spec.json\`. It does not reuse Apple's literal strings in your film. To see the study's own strings, run \`scripts/shots_to_spec.py replica\`. That mode draws them verbatim from each film's \`elements.json\` for study only, not for your film.
- **Colors, fonts, easing and gradients are STAND-INS.** The study gives colors in words, not hex, so every hex is assumed. The font is Inter, a free lookalike, and its license ships in [fonts/OFL.txt](skills/apple-video-dna/fonts/OFL.txt). Easing curves are assumed.
- **Not implemented yet.** The per-film fields `cut_style`, `transform`, `screen`, `states`, `pulse_pct` and `transitions` are kept in the specs but do not drive effects. The effects ledger is text, not wired into layers. The hierarchy ledger is the study's wording, not a ranking, and is empty for 374 of 610 shots.
- **The audit proves** strings, palette, first frame and type size order. It does not prove the film looks like Apple's.
- **Length.** Template builds are 15 seconds. A 30 second film is a manual path from the template's part A.
- **Not tested** on a physical iPhone or in Safari. Sound is a synthetic bed, not designed audio.

Full list: [limits.md](skills/apple-video-dna/docs/limits.md).

This is an independent study project. It is not affiliated with or endorsed by Apple. It does not use Apple names, logos, music or exact sequences.

## What's in the repo

```
skills/apple-video-dna/
  SKILL.md            the skill your agent loads
  INSTALL.md  PROMPT.md
  agents/             the 7 roles
  films/NN-name/      per film: GUIDE, source extract, frame grid, elements, shot list, scene spec, template, recipe, verify notes
  style/  references/ rules, patterns, counterexamples, routing table, copy rules
  schema/             scene-spec schema
  scripts/            render, audit, verify, converters, coverage and link checks
  examples/  docs/  fonts/
proof/coverage-matrix.csv   586 rows: each finding, its source line and where it maps
```

CI (`.github/workflows/validate.yml`) checks that every film folder is complete, that all 12 scene specs match the schema, that no coverage row is empty, that every path the skill names exists, and that all 12 films build a template and replica spec and render.

## License

MIT, see [LICENSE](LICENSE). Inter is under the SIL Open Font License 1.1, see [fonts/OFL.txt](skills/apple-video-dna/fonts/OFL.txt).
