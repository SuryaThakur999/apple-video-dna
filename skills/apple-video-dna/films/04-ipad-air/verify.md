# Verify 4: iPad Air

Source: study Section 5, pp154-155.

## Build checks (from recipe, part E)

- [ ] Escalation->reveal match cut: pre-cut fullscreen content and post-cut screen content must be the same asset, position-matched (content-bridge rule, +-20px at 960x540).
- [ ] Rotated shots: render select shots at 90/180deg inside the 16:9 frame where the use case motivates it; record rotation per shot.
- [ ] Conceal one match-on-action behind a lens flare only if the flare fully covers the action seam (f555 pattern).
- [ ] Overlay text: short promise lines, one idea per card, sentence case.
- [ ] Beware blur-continuation false cuts on swipes (6 false positives in source): QA by viewing.
- [ ] Every probabilistic shot is marked substituted in the build log, not presented as study-faithful.
- [ ] On-screen text is original; product names are not used as instructions.
- [ ] Frame labels: state zero- or one-based; time = (n - base) / rate.

## Scorecard and open items (verbatim, as extracted; open items are carry-forward checks)

```
[PDF page 154]
Film 4 (iPad Air) - quality scorecard and open items
     Source access/rights: Apple CDN HLS manifest ; free, no login; VARIANT label.
     Frames: 1553 decoded = 1553 metrics rows, 100% observed; CFR 24000/1001; duration

[PDF page 155]
     64.774s; hevc 1080p10 bt709.
     Shot partition: 35 shots, half-open; 34 cuts; all 40 pixeldiff candidates adjudicated; 6
     false positives (f561-565 blur continuation, f772 swipe blur); f555 reclassified concealed
     match-on-action through flare; f1171 restored cut.
     Rotated-shot presentation: 90deg f103/f573; 180deg f912/f940/f1195/f1273 (recorded
     per row). Balloons match-cut display reveal f730.
     AV offsets: 278 onsets; cut-onset ratio not computed in pack - unclaimed; no listening
     route.
     Method notes: no dense optical flow; spot OCR; CGI INFERRED; 960x540 analysis
     resolution.
     Coverage: complete=false (standing). Bounded re-review: closed (passed, not whole-
     method sign-off).

Open uncertainties:

     Audio content beyond captions: UNKNOWN. No listening route exists; music
     character beyond the VTT track/artist line ("Beth's Farm" by Jerskin Fendrix) and foley
     labels is not claimed. Sync statements are timestamp proximity, never perceptual.
     CGI vs live-action: INFERRED per shot (x-ray chip shot clearly CGI; product macros
     likely CGI or hybrid). No render-engine claims.
     f1120 OCR fragment: tesseract read "Freedom of Expansion" inside the climbing-
     video frame; likely text within the played-back video, not an overlay. Unresolved;
     overlay wording "All-day-looong battery" is OBSERVED, not OCR-verified.
     Intro title, "Seamless multitasking", "Liquid Retina display", "Just landed":
     OBSERVED at 960x540 but not OCR-verified (stylized type / low contrast / small in-
     screen size). Confidence high from direct viewing, but flagged.
     Exact overlay entrance/exit frames for overlays before f1221 were recorded during
     the first viewing pass viewing at strip granularity; entrance/exit stated with ~ in rows
     where the exact frame was between strips' visible change points.
     Exposure ramp vs fade in tower shot (f1027-1094): recorded as a slow exposure
     ramp; whether it begins from a true black frame or merely deep shadow is not
     distinguished at 960x540.
     Match-zoom anchor at f1273: rotational continuity across the cut is OBSERVED
     (camera roll direction continues); a measured anchor rect per the match-zoom
     addendum was NOT computed (no dense flow). Recorded as observed continuity, not
     measured geometry.
     Rotated presentations: 90°/180° rotation recorded where observed (f103, f573, f912,
     f940, f1195, f1273 shots); rotation values are presentation rotation of the composited
     frame, inferred from content orientation at 960x540.
     Analysis resolution: all viewing/metrics at 960x540 decoded analysis resolution, color-
     unmanaged sRGB; native is 1920x1080. Fine detail claims (small text, textures) are
     bounded by this.
```
