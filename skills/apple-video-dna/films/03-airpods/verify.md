# Verify 3: AirPods

Source: study Section 5, p154.

## Build checks (from recipe, part E)

- [ ] Typographic demo: fade word A, build word B with a 2-3 color gradient fill, ~3s total; type, never voice.
- [ ] Respect 30/1 timing: all 1-frame events are 33.3ms; do not reuse 23.976 frame math.
- [ ] Expect metric-invisible cuts on near-white content (3 of 14 in source): QA by viewing (R- MET-01).
- [ ] Near-white field with chromatic edge accents is the category grade; keep it stable within shots.
- [ ] Every probabilistic shot is marked substituted in the build log, not presented as study-faithful.
- [ ] On-screen text is original; product names are not used as instructions.
- [ ] Frame labels: state zero- or one-based; time = (n - base) / rate.

## Edition and erratum text (v5.1, pp1 and 168, verbatim)

```
[PDF page 1]
Apple Video DNA
A frame-accurate study of 12 Apple product films, with a reusable style
library and production templates

18 November 2026 - corrected fifth edition, AirPods erratum (v5.1)

Supersedes v5 and earlier editions. AirPods corrections: pp19-24; edition notes: 1, 168.




Original analysis for technique transfer only. All referenced films are works of Apple Inc. No Apple
media, branding, music, or sequences are reproduced. Product names are on-screen text observed
inside the films.
...
[PDF page 168]
Corrected fifth edition, v5.1, 18 November 2026. Supersedes v5 and earlier editions.
Bounded AirPods erratum, pp19-24: opening-title summaries, table and recipe corrected;
rotation accompanies the dark-to-white shift; no identical-geometry claim remains.
Cover/colophon updated on p1/p168. Rendering methods are unverified; all other v5
content and incomplete coverage status are unchanged. No broader findings added.
The delivered game plan is unaffected. All films remain the property of Apple Inc.;
this document contains analysis and original templates only, no Apple source media.
```

## Scorecard and open items (verbatim, as extracted; open items are carry-forward checks)

```
[PDF page 154]
Film 3 (AirPods) - quality scorecard and open items
     Source access/rights: Apple CDN HLS manifest ; free, no login; VARIANT label.
     Frames: 1286 decoded = 1286 metrics rows, 100% observed; CFR 30/1 (r_frame_rate
     == avg_frame_rate) - the ONLY integer-rate film in the corpus; duration 42.867s.
     Shot partition: 15 shots, half-open; 14 cuts (75, 202, 348, 432, 462, 533, 570, 672, 708,
     846, 961, 1032, 1078, 1140); 3 metric-missed cuts found visually (f462, f1032, f1078);
     f432 corrected from f431 (: f431 last earbud frame, pair 0.598/SSIM 0.9796); all 73
     candidates adjudicated.
     Typography: 'Hola' fades / gradient 'Hello' builds f864-958 - typographic demo, never
     spoken.
     AV offsets: 69 onsets, 77 visual peaks; cut-onset ratio not computed in pack -
     unclaimed; no listening route.
     Method notes: no dense optical flow (phase-correlation translation only); spot OCR; CGI
     INFERRED; 960x540 analysis resolution.
     Coverage: complete=false (standing). Bounded re-review: closed.

Open uncertainties:

  1. Audio content beyond captions is UNKNOWN: no listening route. Music structure, lyrics,
     and sound design beyond VTT cue descriptions are not claimed. Sync claims are
     timestamp proximity only.
  2. Font identity UNKNOWN: headline type is a neo-grotesque sans; no exact font asserted.
  3. Production method INFERRED: product shots appear to be CGI renders (perfect gloss,
     impossible macro float); not verified. No render engine or software claimed.
  4. f780 OCR partial: "A clinical-grade / Hearing Aid feature" wording is OBSERVED-primary;
     OCR returned only fragments due to low-contrast backlit scene.
  5. Metric-missed cuts (f462, f1032, f1078): pixeldiff pct>25% @480p median+6*MAD
     missed three real cuts in white-dominant/low-contrast handoffs. Visual inspection of
     every frame is the cut authority; the candidate list alone undercounts cuts. Note: the cut
     the first viewing pass recorded at f431 was an off-by-one - the real cut is f432, which
     WAS in the candidate list; f431 is the last earbud frame (pair diff 0.598, SSIM 0.9796).
  6. Dancer identity/continuity across shots is OBSERVED as differing (hairstyle f533 vs
     earlier); whether one or multiple performers is UNKNOWN.
  7. 'AirPods Pro 3' product naming comes from the film's own title card (OCR-confirmed),
     not external metadata.
  8. f1100 OCR partial ('Up to 8 hours / ening time with ANC'); full string OBSERVED and
     glitch-resolve mechanism recorded.
```
