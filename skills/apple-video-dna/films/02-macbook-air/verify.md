# Verify 2: MacBook Air

Source: study Section 5, pp153-154.

## Build checks (from recipe, part E)

- [ ] Content bridges: pre/post content must match at 960x540 within +-20px; build both sides from the same asset; cut on the matched pair.
- [ ] In-shot screen animation (drags, curls, app switches) is content, not cuts (R-UI-05).
- [ ] Selection-overlay colors are UI state, not grade (mba lesson: Magnetic Mask red read as color grade).
- [ ] Cut-onset locking: leave unclaimed for this grammar (pack has no stat) - choose deliberately, document choice.
- [ ] Every probabilistic shot is marked substituted in the build log, not presented as study-faithful.
- [ ] On-screen text is original; product names are not used as instructions.
- [ ] Frame labels: state zero- or one-based; time = (n - base) / rate.

## Scorecard and open items (verbatim, as extracted; open items are carry-forward checks)

```
[PDF page 153]
Film 2 (MacBook Air) - quality scorecard and open items
     Source access/rights: Apple CDN HLS manifest ; free, no login; VARIANT label.
     Frames: 1080 decoded = 1080 metrics rows, 100% observed; CFR 24000/1001; duration
     45.045s.
     Shot partition: 17 half-open shots; 16 confirmed hard cuts (78, 91, 110, 251, 258, 266,
     277, 360, 398, 639, 652, 781, 871, 889, 902, 916); all 86 pixeldiff candidates
     adjudicated, zero pending.
     Content handoffs: 5 of 16 cuts (109->110, 276->277, 359->360, 397->398, 901->902),
     tolerance_px_at_960: 20 on every entry (adjudications.json, remeasure bbox
     [380,25,810,400]).
     Corrections carried: f510 red = Magnetic Mask selection overlay (not grade); banner
     timing f624 (0.065s before cue11); prior negative-continuity claim revoked .
     AV offsets: 94 onsets, 123 visual peaks; cut-onset ratio not computed in pack -
     unclaimed; no listening route.
     Coverage: complete=false (standing). Bounded re-review: closed.

Open uncertainties:

     LISTENING: no route exists. All audio claims are MEASURED waveform/onsets + official
     VTT caption text (transcript.json). Music beyond caption descriptions (tempo, mood,
     mix): UNKNOWN.
     AV SYNC: alignment is numeric proximity between measured series and caption
     timestamps + caption-text-vs-observed-content consistency; never perceptual
     verification.
     DENSE OPTICAL FLOW: not computed (tooling absent). Global translation + foreground
     residual only (motion-480.json, translation-only model; low-peak translations unreliable
     on fast screen content).
     SYSTEMATIC TEXT-CHANGE DETECTION: not computed. Text record comes from
     OBSERVED rows + targeted OCR probe (ocr.json); small/stylized strings are OBSERVED-
     only.
     FONT IDENTIFICATION: UNKNOWN, never claimed.
     PRODUCTION SOFTWARE / PIPELINE: UNKNOWN. App UIs shown on screen are observed
     as screen content (Lightroom, Illustrator, Keynote, FCP, GarageBand, Motion-style
     animation, Safari/tv.apple.com, Messages) - this says nothing about how the film itself
     was made.
     COLOR MANAGEMENT: metrics at 960x540 color-unmanaged sRGB; decoder-side Lab
     conversion not color-managed. HDR/master color intent UNKNOWN (source bt709 SDR
     10-bit per source.json).
     PROVENANCE: film identity as the official Apple MacBook Air film rests on official Apple
     pages+manifests (sources.json); official status not inferred from CDN hosting alone.
     'MacBook Air'/'M5' product naming comes from observed on-frame title text, not
     imagery inference.
     VARIANT vs CANONICAL RELEASE: not independently verified (no YouTube comparison;

[PDF page 154]
     bot-gate policy, no circumvention).
     AUDIO/VIDEO DURATION DELTA: 0.011s (source.json) - HLS separate-audio packaging;
     not a sync error claim.
     f510 REVEAL: true footage color (green volcano ridge, turquoise crater lake) confirmed
     at f510; earlier 'red-graded hillside' rows amended in place (amendments arrays in
     observed_rows.jsonl; coverage warning).
     PASS STATUS: the first viewing pass visual coverage complete (1080/1080). NOT a film
     pass - independent verification owed through main; do not mark passed internally.
```
