# Verify 9: iPhone Air

Source: study Section 5, pp162-163.

## Build checks (from recipe, part E)

- [ ] Hook and end card: deterministic. 3D turntable or image-sequence orbit; end card = type layer, legal line, GSAP brightness pulse (8% over 2s, ease in-out).
- [ ] Punch reframes: scale keyframes across exactly 1 frame at the cut (33ms at 29.97), never a zoom blur.
- [ ] Captions: slide+fade inside shots, 12-frame in / 12-frame out, never coincident with a boundary.
- [ ] Montage timing: cut on hard boundaries; 40% of cuts may sit within +-100ms inclusive of a music onset (source: 16/40), do not force beat-lock.
- [ ] Grade: per-shot LUT constant, reset at boundaries. No hue animation anywhere.
- [ ] Every probabilistic shot is marked substituted in the build log, not presented as study-faithful.
- [ ] On-screen text is original; product names are not used as instructions.
- [ ] Frame labels: state zero- or one-based; time = (n - base) / rate.

## Scorecard and open items (verbatim, as extracted; open items are carry-forward checks)

```
[PDF page 162]
Film 9 (iPhone Air) - quality scorecard and open items

    Source access/rights: Apple CDN HLS manifest via the film library (sources.json); free, no
    login; labeled VARIANT of the YouTube target. On-screen names are observed film
    content, not verified Apple facts.
    Video ID: iphone-duo-family library id iphone-air; sha256
    68d29e73b7eaae33cadf5ac344e98ceee38ed660c2258e16d0a8727b160fc9de.
    Frames: 4337 decoded = 4337 metrics rows, range [1,4337], no dropped/duplicated
    indices; fps 30000/1001; duration 144.725s (manifest/audio value, unified per
    independent verification); codec hevc 1920x1080 yuv420p10le bt709; decoded analysis
    resolution 960x540.
    Shot partition: half-open [1,4338), contiguous, asserted no gaps/overlaps; 41 shots, 40
    boundaries (all hard-cut class incl. punch reframes f279/839/862 and instant swap
    f4233).
    Metadata consistency: PASS (frames/fps/duration agree across shots.json,
    coverage.json, analysis.md).
    Transcript/OCR confidence: verbatim bank crop-verified; VTT 74 raw / 54 deduped,
    source-of-truth words; named track 'Lambent Rag' Clark from captions.
    Transitions: all 40 boundaries strip/sheet inspected; Verification lesson applied -
    candidate f4237 proven spurious (JPEG noise, pairdiff 0.001) and removed; end card one
    shot [4233,4338).
    Motion classification sanity: f1664/1665 exceedances adjudicated in-shot focus/motion,
    not boundaries.
    Color samples: 960x540 decoded frames; grade claims limited to observed
    stability/reset pattern.
    AV offsets: 234 onsets (10ms RMS rule: rise>=0.02 or 4x median rise, >=250ms
    separation); 16/40 boundaries within 100ms of an onset; cue-to-onset median delta
    0.158s; timestamp proximity only, no listening route.
    Citations: every interpretive claim anchored to frame numbers in pack; this scorecard
    cites coverage.json/shots.json/analysis.md.
    Render-engine claims: none. CGI/inference labels INFERRED.
    Recreation distinctness: Phase 11 template film09 uses independent assets, no Apple
    branding/sequences.
    Coverage: complete=false (standing). Temporal resolution = frame grid ~33ms, not

[PDF page 163]
     0.01s.
     Bounded re-review: closed. If corpus audit wants more: re-verify punch-reframe
     taxonomy against strips f279/839/862.

Open uncertainties:

  1. End-card span f4233-4337: RESOLVED at - banking candidate boundary f4237 proven
     spurious (independent verification computational comparison: identical logo
     position/count/bounds, pairdiff 0.001 = JPEG noise); removed. End card is one shot. My
     strip-based 'position snap' read was a visual misjudgment; measured evidence governs.
  2. S40 edge-on date line (f3900+): RESOLVED at 1920x1080 native (2026-11-18 pass) -
     'Tue Apr 1' fully legible at f3900; no longer resting on S39 reads alone.
  3. f1975 partial date line: RESOLVED at native (2026-11-18 pass) - 'Tue Apr 1' fully
     legible at f1975.
  4. Viewfinder minor labels (S28): RESOLVED at native (2026-11-18 pass, f2700) - the
     smaller status icons are pure glyphs, no text (person-in-frame, flash-auto, grid, aperture
     'f', expand, rotate-crop). No additional text present.
  5. CGI labels (crystal field S16-S17, floating parts S5/S23/S26, X-ray S30, heroes S39-
     S41): INFERRED from texture/motion, no render-engine evidence.
  6. Audio: no listening route. Onset counts are energy measurements, not perceived beats.
     Music beyond VTT ("Lambent Rag" by Clark + [SFX]) UNKNOWN. Measured waveform
     features (2026-11-18 pass, main16k.wav; MEASURED, not heard): integrated loudness
     -18.7 LUFS; loudness range 5.0 LU (-21.3 to -16.3 LUFS); true peak -0.3 dBFS; silence at
     -40 dBFS / >=0.35 s: 143.522-end (tail only); onset-autocorrelation periodicity moderate
     (peak 0.287 at 93.8 BPM, harmonic 187.5) - periodicity estimate, not a verified musical
     tempo.
  7. Color names S14: four lightbox units described as light blue, cream/gold, white/light,
     black — observed color descriptions, not official Apple color names.
  8. Photo subjects S31-S34: described by content (man in rust outfit, man at window,
     mountain spires, woman in yellow dress); identities unknown. S31 corrected at banking
     (man, not "jungle woman").
  9. Audio-video duration delta: audio 144.725 s vs video 144.711 s (14 ms); immaterial
     at 10 ms onset quantization.
```
