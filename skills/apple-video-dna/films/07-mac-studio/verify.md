# Verify 7: Mac Studio

Source: study Section 5, pp158-160.

## Build checks (from recipe, part E)

- [ ] Volleys: 1 word per card (max 2), hard advances, ~78% of cuts within +-100ms inclusive of onsets.
- [ ] Spec stack: 1-2 frame card advances; numerals 3-6x qualifier scale; sentence case.
- [ ] Flash insert: exactly 1 frame, own shot, full return to previous content (f79 pattern).
- [ ] UI vignettes: originally-designed comps on black, accent-keyed; in-shot animation is content, not cuts.
- [ ] Dark-on-dark cuts evade detectors (f190 lesson): QA by viewing.
- [ ] Legal: reproduce verbatim including punctuation state (no trailing period where the source has none).
- [ ] Every probabilistic shot is marked substituted in the build log, not presented as study-faithful.
- [ ] On-screen text is original; product names are not used as instructions.
- [ ] Frame labels: state zero- or one-based; time = (n - base) / rate.

## Scorecard and open items (verbatim, as extracted; open items are carry-forward checks)

```
[PDF page 158]
Film 7 (Mac Studio) - quality scorecard and open items
    Source access/rights: product-page VARIANT of YouTube target; free, no login.
    Frames: 1860 decoded = 1860 metrics rows, range [1,1860]; CFR 24000/1001; duration
    77.578s.
    Shot partition: 55 shots, half-open [1,1861); 54 hard cuts; instant reframe f1256; flash
    insert f79 banked as own 1-frame shot ; in-shot push-through ~f431-434; f190 evaded
    both thresholds (dark-on-dark).
    Typography: word volleys (max 2 words/card); spec-stack builds f1579-1603, 'MORE'

[PDF page 159]
     f1534. Legal line verified with NO trailing period (uncertainties.md line 18, f1820).
     AV offsets: 247 onsets (10ms rule incl. level>0.03); 42/54 boundaries within 100ms
     inclusive; VTT 45 raw / 33 deduped; no listening route.
     Corrections carried: v2 fixed wrong f78-80 card-entrance description + generation-
     artifact tails in 3 md files.
     Coverage: complete=false (standing). Bounded re-review: closed.

Open uncertainties:

corrections applied (this revision)

     f78-80 re-viewed and re-banked: type card f78 / single-frame emboss flash insert f79 /
     type card f80-87. The earlier "card entrance animation" description was wrong. Shots
     split to [78,79) [79,80) [80,88) per the corpus single-frame taxonomy (iphone-17e black-
     beat precedent); counts now 55 shots / 54 cuts; all three boundaries metric-flagged
     (pairdiffs 91.3 / 92.3 / 92.4).
     story_beats outro legal line aligned to the verified f1820 reading (no trailing period).
     analysis.md, recreation_recipe.md, uncertainties.md rewritten clean after accidental
     generation-artifact tails; whole pack re-scanned for contamination.

INFERRED (labeled in deliverables)

     App identities in demo vignettes: the node editor (S20, f520-551) is ComfyUI-STYLE
     (INFERRED; 'Save Image' node visible, app not named); the timeline (S22, f569-603) is
     Final-Cut-Pro-STYLE magnetic timeline (INFERRED, not named); the code editor and AI
     prompt UI (S18, S41) are unidentified editor/chat surfaces (INFERRED screen-capture-
     style scenes, possibly fully synthetic renders).
     CGI labels: warp tunnels (S16, S31), smoke kaleidoscope (S26), particle/circuit/block
     sequences (S36-S37), mecha (S45-S46) are labeled INFERRED CGI; no render-engine
     claims are made.
     Audience and desired feeling in analysis.md Q1 are HYPOTHESIZED; all messaging
     claims are OBSERVED from type cards.

Verified corrections made at banking (the first viewing pass ledger vs final)

     Boundary moved: block-grid cut 997 -> 996 (f996 already the block grid; f997
     brightening is in-shot).
     Boundary removed: 809 ('AND'->'AND EVERYTHING' is a word-addition reflow, not a
     swap).
     Boundaries added at banking: 520 (TRAIN->node editor), 938 ('UP'->'TO' swap), 1256
     (instant-reframe punch-in).
     the first viewing pass 'metrics miss' notes corrected: 611, 1222, 1419, 1747, 1783 all
     exceeded at least one global threshold; the only true metrics-missed boundary is f190
     (pairdiff 15.6 vs threshold 24.7).
     Legal line reads 'Up to 2x faster SSD as compared to previous generation Mac Studio'
     with no visible trailing period (dim grey; verified on full frame f1820 after tesseract
     returned empty).

KNOWN LIMITATIONS (standing, corpus-wide)

     No listening route: audio claims are measured onsets + official VTT captions only; music
     beyond 'Upbeat electronic music' and 'Wow'/'Whoa' captions stays UNKNOWN. Sync

[PDF page 160]
     findings are timestamp proximity, never perceptual judgments.
     No dense optical flow: motion descriptions come from viewing + global/residual metrics
     at 480p.
     OCR is spot OCR (tesseract --psm 11) at 960x540 decoded analysis resolution; small UI
     text (code lines, node-graph fields, timeline labels) is only partially legible - verbatim
     small-text claims are limited to what was read on full frames.
     This film is the apple.com product-page VARIANT of the YouTube target (source.json
     provenance; Apple media CDN manifest).
     The f431-434 push-through-hole into the 3D 'CODE' space is banked as an in-shot
     seamless transition inside S17 [388,444) per the first viewing pass partition; a stricter
     reading could split S17 - flagged for independent verification judgment.
     f519 small-box perception from the first viewing pass grids was a paste artifact; f516-
     519 are identical clean TRAIN frames (verified).

NEEDS CLOSER INSPECTION (non-blocking)

     Full verbatim of the AI prompt (S41): OCR confirms 'Build a SwiftUI control panel in
     ContentView that visualizes the joint angles of the humanoid robot with live sliders, ...'
     but the tail is cut off in-frame; rows claim only the observed prefix.
     Code-editor listing (S18) partial transcription only (see ocr.json).
     Whether the word-stack scroll (S42) contains additional words between flagged
     entrances (scroll is continuous; entrances at ~f1110/1112/1123/1130 verified).
```
