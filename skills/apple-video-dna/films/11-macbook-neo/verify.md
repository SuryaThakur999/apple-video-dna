# Verify 11: MacBook Neo

Source: study Section 5, pp165-166.

## Build checks (from recipe, part E)

- [ ] Blur-masked swaps: swap content inside exactly one heavy motion-blur frame (42ms at 23.976); adjacent frames continuous.
- [ ] Discrete swaps: swap on a held static frame; expect pair-metric invisibility (neo f5064 was below pair threshold) - QA by frame diff ledger, not detectors.
- [ ] Morphs: 10-20 frame interpolations between matched states.
- [ ] Dim-room contrast beat: the ONLY hard cuts in the piece (2-3), grouped.
- [ ] Type-on title ~5 frames; erasure gag = animated hand layer wiping letters (~20 frames).
- [ ] Grade: constant within the flow; slow dim ramps allowed (closed_profile_dim beat attested; keep ramps sub-threshold per consecutive pair).
- [ ] Every probabilistic shot is marked substituted in the build log, not presented as study-faithful.
- [ ] On-screen text is original; product names are not used as instructions.
- [ ] Frame labels: state zero- or one-based; time = (n - base) / rate.

## Scorecard and open items (verbatim, as extracted; open items are carry-forward checks)

```
[PDF page 165]
Film 11 (MacBook Neo) - quality scorecard and open items
     Source access/rights: Apple CDN HLS manifest via the film library; free, no login;
     VARIANT label per corpus precedent.
     Video ID: macbook-neo; sha256
     ec5ac1bfecc48e65e2d9f2bf2c02d10d0b83eae7115c8c07279737b75b95fc27.
     Frames: 5315 decoded = 5315 metrics rows, range [1,5315], no dropped/duplicated
     indices; fps 24000/1001; duration 221.739s (manifest/audio value, unified per
     independent verification); codec hevc 1920x1080 yuv420p10le bt709; analysis at
     960x540.
     Shot partition: half-open [1,5316), contiguous, asserted no gaps/overlaps; 50 shots / 49
     boundaries, but ONLY 4 hard cuts (f3697/3723/3745/3782, dim-room sequence, strip-
     verified); 45 boundaries are continuous scene-flow transitions. Never quote as 49 cuts.
     Metadata consistency: PASS. Note: earlier draft appendix duration/onset values stale
     (onsets 386 -> pack 257, independent verification-recounted and confirmed 2026-11-18
     02:41).
     Transcript/OCR confidence: 11 verbatim entries crop-verified at 17 targets; the first
     viewing pass corrections locked ('OPENING NIGHT'->'Opening Night Checklist'; '6 Week
     Soccer...' is ChatGPT not Notes; iPhone lock->HOME screen f4680; 'Sticky's' PARTIAL).
     VTT 125 raw / 90 deduped.
     Transitions: 69 exceedance clusters (244 union frames) all adjudicated (cluster
     definition: contiguous exceedance frames grouped; of these, 65 are classed in-shot
     events in analysis.md, the remainder being the 4 hard cuts + named swaps/blips -
     independent verification reconciliation): blur-masked swaps f57/66/77/2531/2560/2621,
     discrete finale swaps f5064/5074/5082, cleared blips f245/f3739, remainder in-shot
     events. No metric-missed true cuts.
     Motion classification sanity: white-void CGI flow; morphs/spins/key-rain/confetti/screen-
     video/window-slides all classed in-shot.
     Color samples: 960x540; colorway accents; closed_profile_dim beat verified (exact ramp
     values candidate-only).
     AV offsets: 257 onsets; 0/4 hard cuts within 100ms of onset - edit is NOT onset-locked;
     cue-to-onset median delta 0.184s; [KNOCKS] captions align with knock demos
     f262+/f2719+; no listening route.
     Clock audit: 6 crop-verified 9:41 sightings, all 'Wed Apr 1' (f1180 lock; f3590/3645/4360
     menu bar; f4655/4680 status bar).
     Citations: frame-anchored throughout.
     Render-engine claims: none. CGI nature is observed (white-void studio look), labeled
     INFERRED where relevant.
     Recreation distinctness: Phase 11 template film11 uses independent assets; single-take
     grammar translated, not copied.
     Coverage: complete=false (standing). Temporal resolution ~42ms.
     Bounded re-review: closed. Corpus audit: re-verify the 4 hard cuts against strips if
     desired; resolve nothing further on onsets (257 closed).

Open uncertainties:

  1. 'Sticky'So...' title (S41 f4711+): PARTIAL, final at 1920x1080 native (2026-11-18
     pass) - f4720 native: the title is occluded by an overlapping in-screen window plus

[PDF page 166]
    motion blur at every checked frame; occlusion is physical, not a resolution limit. Only
    'Sticky'So' verified; the first viewing pass's 'Sticky's' stays downgraded.
 2. TAICHI IN THE PARK detail (S27 f3325+): RESOLVED at native (2026-11-18 pass,
    f3330) - CTA button 'REGISTER NOW' verified; hero subtext verified: 'An ancient mind-
    body exercise that utilizes slow movement and controlled breath for mental relaxation
    and physical strength. Beginners welcome!'; URL 'neighborhoodparks.net'; nav 'About |
    Classes | Join the Club | Contact'.
 3. CRAFTED SOAPS products (S39 f4349+): RESOLVED at native (2026-11-18 pass,
    f4360) - column pairing verified: 'Sandalwood' SCENTED CANDLE -> candle -> $13.00 /
    7.2 OZ; 'Amber' HAIR OIL -> dropper bottle -> $16.00 / 7 FL OZ; 'Bergamot' (category
    label occluded by Messages window) -> pump bottle -> $12.00 / 12.5 FL OZ; 4th column
    (name occluded by Messages window) -> jar -> $11.00 / 3 FL OZ (size partially frame-
    cut). Bottle label text partially legible ('SANTALUM ALBUM', 'CITRUS BERGAMIA', 'ROSA
    DAMASCENA').
 4. ChatGPT response body (S30 f3637+): RESOLVED at native (2026-11-18 pass) -
    f3655 shows the deepest streamed state: prompt 'Give me a 6 week soccer training
    program.'; first paragraph 'Here's a complete 6-Week Soccer Training Program designed
    for preseason or performance development. It progresses from aerobic base -> strength
    & power -> speed & match intensity.'; heading '6-Week Soccer Training Program';
    subhead 'Weekly Structure (4-5 Days/Week)'; bullets 'Day 1 - Strength + Acceleration',
    'Day 2 - Conditioning + Technical', 'Day 3 - Rest or' (truncated mid-stream at shot end;
    f3675 already shows the next scene). Sidebar conversation titles also legible (Soccer
    Training Program, 6-Week Soccer Program, Soccer Fitness Program Design, Quinceañera
    Gift Ideas, Coffee Consumption Advice, Bass vs Guitar Ease, Cinematographer Role
    Explained, State Capitals List, Rug Stain Cleaning Tips, Flight Time to Europe, Language
    Study Tips, Best pizza Oakland).
 5. CGI labels: the entire film reads as CGI studio craft; labels are INFERRED from
    texture/motion/impossible physics (morphs, key rain). Screen-content videos
    (convertible, underwater woman, man behind bars, soccer) read as live-action plates. No
    render-engine evidence either way.
 6. Audio: no listening route. Onset counts are energy measurements, not perceived beats.
    Music beyond the VTT caption credit ('Presto' by Hark Madley) and [KNOCKS] captions
    UNKNOWN. Measured waveform features (2026-11-18 pass, main16k.wav; MEASURED,
    not heard): integrated loudness -19.0 LUFS; loudness range 8.8 LU (-25.8 to -17.0 LUFS);
    true peak -1.6 dBFS; silence at -40 dBFS / >=0.35 s: 219.902-end (tail only); onset-
    autocorrelation periodicity weak (peak 0.081 at 170.5 BPM, subharmonic 85.2) - no
    reliable tempo estimate.
 7. App identity in montage (S26-S29): design app, DAW and video editor shown
    without readable app names; described generically (design app / DAW / video editor).
    Finder and ChatGPT are named on screen (menu bar / window chrome).
 8. 'Wed Apr 1' date: consistent across all 6 clock sightings; April 1 weekday correctness
    not independently verified (observed film content).
 9. Product naming: 'MacBook Neo', 'A18 PRO', colorway names are observed film content
    from a CDN product film; not verified Apple product facts (VARIANT provenance). Color
    names (silver/pink/navy/yellow-green) are descriptive labels, not official colorway
    names.
```
