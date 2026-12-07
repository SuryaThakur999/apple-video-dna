# Free build workflow: scene-spec to 1080p MP4

Everything here was run on Linux with ffmpeg 8.1.3, Python 3.10, Pillow 12.3, numpy 2.2, Google Chrome 157 and Playwright 1.65 (Python). No paid API, account or subscription. Commands are copied from runs that passed.

## 0. Setup (once)
```bash
pip install pillow numpy            # required
pip install playwright              # optional, HTML renderer only. Uses your installed Chrome, no browser download
scripts/fetch_fonts.sh              # Inter (SIL OFL) into fonts/. Falls back to Liberation/DejaVu if offline
scripts/doctor.sh                   # PASS/FAIL per tool. Exit 1 only if a required tool is missing
```

## 1. Timebase
Work in integer frames, never seconds. The study's films are 24000/1001 (23.976) except iPhone Air and iPhone Duo (30000/1001) and AirPods Pro 3 (30/1). MacBook Air is 24000/1001. Set `"fps": [24000, 1001]` in the spec to match the film you follow. Seconds = frame x 1001/24000. Study timings are marked approximate there, so round to the nearest frame and keep the study's own frame-label convention note (zero- or one-based) next to any number you copy.

## 2. Asset plan (choose per shot, record the choice in the report)
| Shot kind | Free path | Deterministic? |
|---|---|---|
| Type cards, kinetic words, spec stacks, end card, legal line | `render.py` scene types `word`, `type`, `stack`, `endcard`, or `html_frames.py` for CSS/SVG type | Yes |
| UI vignettes (editor, graph, timeline, cards) | `render.py` scene `ui`, or HTML/CSS via `html_frames.py` | Yes |
| Product/hero footage | 1) the user's own clip (`"bg": {"clip": "path.mp4"}`), 2) free stock the user licenses (Pexels/Pixabay/Wikimedia Commons: read each license, keep credits), 3) generated gradient placeholder (`"bg": {"gradient": ...}`), labeled as placeholder | Clip and gradient: yes |
| Held morph chains, live action, hands, product CGI, macro with real materials | Probabilistic. No free deterministic tool makes these. See substitution path below | No |
| Audio | `sound.py` synth bed, or the user's own / CC0 track via `AUDIO_IN=` | Synth: yes |

### Substitution path for probabilistic shots
1. Ask once: does the user have footage, a render, or a generator they already use (local open model, their own subscription)? If yes, import the clip as `"bg": {"clip": ...}` and keep the DNA timing around it.
2. If not, replace the shot with the closest deterministic stand-in: gradient plus soft glow (`push` for the slow move), or a type-led version of the same beat. Set `"substituted": "<shot id>: reason"` in the scene (free text, ignored by the renderer) and list every substitution in the verifier report.
3. Never name a substituted shot as the original technique. A gradient with a glow is a placeholder, not a macro shot.

## 3. Write the spec
One JSON file, scenes play back to back, each with `dur_f` (frames). Hard cuts are scene boundaries. Template E recipes and scene-spec JSON in the film folders map onto these scene types:

| scene `type` | key fields |
|---|---|
| `footage` | `bg` (`gradient` / `clip` / `solid`), `push [z0,z1]`, `overlays[]`, `flash_f`, `fade_in_f`, `fade_out_f` |
| `word` | `text`, `size` px, `enter_f`, `rise` (fraction of height), `track` |
| `type` | `lines[]`, `size`, `letter_stagger_f`, `enter_f` (per-letter entrance) |
| `stack` | `rows[{big,small}]`, `stagger_f`, `big`, `small` px |
| `ui` | `code[]` typed lines, `cps`, `accent`, `progress` |
| `endcard` | `logo`, `legal`, `fade_f` |

### Frame conversion (PDF scene-spec -> build.spec.json)
`scene-spec.json` is the study's section C verbatim and gives `span_s` in seconds with a `timebase`. The build spec needs integer frames:
```
boundary_f = round(span_s_start x fps)        fps = 24000/1001 = 23.976 (default; read "timebase" from the scene-spec)
dur_f      = boundary_f(end) - boundary_f(start)
```
Round the boundaries, then subtract, so rounding error never accumulates and the total equals round(duration_s x fps) (15 s -> 360 frames). fps is 24000/1001 for all films except iPhone Air and iPhone Duo (30000/1001) and AirPods Pro 3 (30/1). MacBook Air is 24000/1001. Film 7 check: 1.3 s -> frame 31, 4.05 s -> 97, 15 s -> 360. The example spec uses 31 / 65 / 120 / 42 / 36 / 66 because its volley and UI beats were set by hand, so it is a slightly different cut plan from the pure conversion. Study timings are approximate, so a one-frame difference is within the source's own precision.

### PDF scene type -> engine type
Section C ids repeat across films with different meanings ("restate" is word cards in film 5 and a held take in film 9), so the converter classifies by the scene's `type` string first and uses the `id` only when there is no type. Verified against all 12 films' scene-spec.json.

| Rule (in order) | Engine scene |
|---|---|
| id `endcard`, or type contains "lockup" (film 1 `card`) | `endcard` |
| id `black_beat` | `footage`, solid black (film 5: 1 frame) |
| type contains "word card" | `word` (one card per copy word) |
| type "word transformation" or "type-on" (films 3, 11) | `type`, or `layers`/HTML path for stretch and reflow |
| type "build" | `stack` |
| type contains "ui" ("isolated UI on black", "in-shot-ui") | `ui` (code-drawn placeholder window, not the film's real UI) |
| any other type (held-take, morph, match-cut, content-bridge, montage, physical-transform, etc.) | `footage`, SUBSTITUTE: user clip or labeled gradient |
| no type: `spec_stack` | `stack` |
| no type: `volley`, `title` | `word` |
| no type: `typographic_demo`, `intro_overlay` | `type` (intro_overlay is text over device footage: use `layers` over a clip) |
| no type: `ui_vignettes`, `ui_vignette`, `vignette`, `splitview` | `ui` |
| no type: anything else (`context`, `create`, `hook`, `hero`, `restate`, `macro_*`, ...) | `footage`, SUBSTITUTE. Film 3 `context` and film 4 `create` are live-action vignettes in their templates |
| scene with `span_s` null (film 8 `match_beam`) | no frames; kept as an event on the previous scene |

Substituted shots per film (converter run on the extractor's 12 files; the scene-spec outline gives no per-shot detail, so the real count is higher once source-extract and the template B shotlist are used):
1 Mac mini: chain. 2 MacBook Air: hook, 2 content bridges, device_hold, hero. 3 AirPods: macro_hook, context, component_macro, ritual, hero. 4 iPad Air: create, escalation_reveal, rotated, precision_macro, restate. 5 iPhone 17e: montage_A, montage_B. 6 iPad mini: world_A, 2 match-morphs, dive_in, hero. 7 Mac Studio: macro_teaser, hero_flash. 8 iPhone 18 Pro: teardown, 2 montages, morph, assembly_swaps (+ match_beam event). 9 iPhone Air: hook, proof montage, restate. 10 HomeView: hook, proof montage, restate. 11 MacBook Neo: hook_spin, morph_A, dim_room, return. 12 iPhone Duo: closed_hook, unfold, stand_daynight, halffold_capture, refold.
Fully deterministic scenes per film (type/UI/stack/endcard) are small: type and end cards for every film, plus word volleys in 5 and 7, spec stack in 7, vignettes in 2, 11, 12. That is the honest ceiling for a no-footage build.

Provenance and timing: the outline's `span_s` is a 15 s skeleton, not a shotlist. Pass template part B via `--shotlist` so timing comes with the study's own tag (MEASURED / OBSERVED / INFERRED) and page; those tags are carried unchanged, never upgraded. Scenes timed only from the outline are marked `UNTAGGED-FROM-OUTLINE` and the converter warns. Everything this kit generates (gradients, code windows, synth sound, Inter, easings) is `STAND-IN`. Film 5 (iPhone 17e): the scene-spec's card length is contradicted by the study (3-14 frames per card, reconciliation row 9), so take word-card timing from the shotlist and montage data, not from the outline.

Easing names: `linear`, `out`, `inout`, `soft` (cubic-bezier, defined in `render.py`). These curves are assumptions. The study says exact easings are unverified, so do not claim they match Apple.

Fonts: Inter is a free lookalike. The study cannot confirm Apple's typeface from frames and neither can this workflow.

## 4. Build
```bash
scripts/build.sh examples/studio-15s-placeholder/spec.json out.mp4
# own music instead of the synth bed:
AUDIO_IN=music.wav scripts/build.sh spec.json out.mp4
```
`build.sh` runs `render.py` (frames piped raw into ffmpeg, libx264 High, yuv420p, BT.709 tagged, CRF 18), `sound.py` (WAV), then muxes AAC-LC 192k 48 kHz stereo with `-movflags +faststart -tag:v avc1`, then runs `verify.py`. That is the Safari/iOS/QuickTime-safe contract: H.264 High + AAC-LC in MP4, `avc1` tag, moov atom up front. 15 s at 1080p took about 65 s on a 2-core sandbox.

Preview a few frames without encoding:
```bash
python3 scripts/render.py spec.json x --png /tmp/frames --frames 250:260
```
Partial or scene-only previews are the fast loop. Do the full build only when the frames look right.

### HTML path (optional)
When a shot needs CSS/SVG/variable-font type:
```bash
python3 scripts/html_frames.py examples/html-type-demo/page.html /tmp/h.mp4 --frames 48
```
The page must expose `window.seek(frame, fps)` and compute all state from the frame number. No `requestAnimationFrame`, CSS animations or `Date.now()`, or the output stops being frame-accurate. Then mux audio the same way as `build.sh` (`ffmpeg -i v.mp4 -i a.wav -c:v copy -c:a aac ...`). Tested here: 48 frames, 24000/1001, 48 packets out.

### Optional: Takt as a renderer
github.com/SuryaThakur999/Takt (MIT) renders text-driven films in the browser from a brief. Its README says it exports AAC only when the browser has an AAC encoder (desktop Chrome/Edge do) and otherwise falls back to Opus in MP4, which Safari and QuickTime do not play. Remux with `ffmpeg -i in.mp4 -c:v copy -c:a aac out.mp4`. I read the README. I did not run Takt in this task, so this workflow does not depend on it and does not vouch for its output.

## 5. Verify
```bash
scripts/verify.py spec.json out.mp4          # ffprobe checks: codec, profile, pix_fmt, size, exact fps, frame count == sum(dur_f), avc1, BT.709, AAC-LC, 48 kHz, faststart, A/V length
scripts/contact-sheet.sh out.mp4 contact.png 6 12   # every 12th frame, frame number burned in; open it and look
```
`verify.py` proves the file meets the delivery contract and the spec's frame count. It does not prove the film looks right. The Verifier agent still has to read the contact sheet against the film's style rules and scorecard.

Audio check: `ffmpeg -i out.mp4 -af ebur128=peak=true -f null -`. The synth bed measured -26.8 LUFS integrated on the example. That is quiet. Raise `audio.peak` or supply your own track if you need broadcast loudness.

## 6. Hand-off
Deliver: `out.mp4`, `spec.json`, `contact.png`, verifier output, and a list of substituted shots. File size: grain makes H.264 expensive (the 15 s example is 28 MB at CRF 18). Lower `theme.grain` or raise `crf` to shrink it.

## 7. Letter, colour, effect and hierarchy fidelity (layers scene + audit)
"Match the study" is implemented as: exact wherever the study measured or observed it, labeled stand-in where it did not. The study states that fonts are unnamed, easings unverified and frames were reviewed at 960x540. So the engine never invents a font name, curve or hex value.

- `layers` scene (`scripts/layers.py`): free-form elements with `role` (primary / secondary / tertiary), exact `text`, per-letter colour (`letter_colors`, `color_runs`), per-letter entrance, keyframes for opacity/x/y/scale/rotation/blur/tracking with per-segment easing, blur, glow, shadow, rects and lines, z-order. Example: `examples/layers-demo/spec.json`.
- `expect` block in the spec holds what the study gives, copied verbatim: `strings` (exact on-screen text), `palette` (`#hex: measured | observed | assumed`), `first_frame` per element, `hierarchy_min_ratio`.
- Manifest + audit:
```bash
python3 scripts/render.py spec.json out.mp4 --manifest manifest.json   # per-frame log of every drawn element, size, colours, alpha, effects
python3 scripts/audit.py spec.json manifest.json                       # exit 1 on any FAIL
```
`audit.py` checks per frame: every drawn string is in the study string list and each expected string appears fully visible at least once; every colour used is in the study palette; primary > secondary > tertiary text sizes by the ratio; WCAG contrast on solid backgrounds; first-visible frame per element. It prints every `assumed` colour, every easing and the font as STAND-IN, so nothing assumed reads as study-exact. Tested: passes on the demo; fails when a string is changed, when the hierarchy is inverted, and when a first-frame expectation is off by one.
- Not covered by audit: whether the colour or motion matches the real film pixel for pixel (the study gives observations, not full pixel truth), gradient backgrounds, UI window contents. The Verifier reads the contact sheet for those.

## 8. Converter: study section C -> build spec
```bash
python3 scripts/convert_scene_spec.py films/07-mac-studio/scene-spec.json build.spec.json --copy copy.json
```
Reads `timebase`, `duration_s`, `scenes[].span_s/id/type`, maps by the section 3 table, converts spans to frames by the rounding rule, and prints a report. It adds `[NEED: ...]` brackets for any copy the study JSON does not carry (supply words in `copy.json` by scene id), labels gradient placeholders as `substituted`, and checks that the total equals round(duration_s x fps). Tested on Film 7's section C (`examples/convert-film7/`): 360/360 frames, 2 shots substituted, 1 volley split into 5 cards, 1 UI scene into 3 vignettes, render produced 360 frames. Per-film extras (`cut_style`, `transform`, `screen`, `states`, `pulse_pct`, `transitions`) are preserved in `source_scene` but not yet turned into effects: that is hand work in a `layers` scene until each film is mapped.
