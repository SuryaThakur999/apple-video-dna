# Verify 12: iPhone Duo

Source: study Section 5, pp166-168.

## Build checks (from recipe, part E)

- [ ] Physical transforms: rigged object or morph plate, 10-20 frames per posture change, in- shot (no cut).
- [ ] Day-night cycle: key-light dim + face grade shift to red night mode + restore, all inside one held shot; keep consecutive-pair deltas small (ramp, not jump).
- [ ] Capture flash: exactly 1 frame, in-shot, small-region pulse (duo f4109-4111, pair 2.85).
- [ ] Hard cuts: place at scene/energy changes only; back half of the piece may be cut-driven.
- [ ] End card: wipe-in wordmark, legal appears 2 frames later, static hold; repeat cards keep legal byte-identical.
- [ ] QA: expect sub-threshold real cuts on white-card/similar-scene pairs (duo f4102/f4570/f5383); verify boundaries by viewing strips, never detectors alone (R-MET-01).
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
[PDF page 166]
Film 12 (iPhone Duo) - quality scorecard and open items
    Source access/rights: Apple CDN HLS manifest via the film library; free, no login;
    VARIANT label per corpus precedent.

[PDF page 167]
     Video ID: iphone-duo; sha256
     4fea0be4345357c16cfe1ea2d36f69630a495284b2cae1dc2a77589e0e7e40c8.
     Frames: 5442 decoded = 5442 metrics rows, range [1,5442], no dropped/duplicated
     indices; fps 30000/1001; duration 181.615s (manifest value, unified per independent
     verification); codec hevc 1920x1080; decoded analysis resolution 960x540, verbatim
     crops 1429x804.
     Shot partition: half-open [1,5443), contiguous, asserted no gaps/overlaps; 55 shots / 54
     boundaries: 18 hard cuts (f1735, 2642, 2757, 3054, 3110, 3191, 3335, 3459, 3740,
     3804, 3876, 4102, 4134, 4246, 4570, 4707, 5066, 5383) + 36 continuous transitions.
     Metadata consistency: PASS.
     Transcript/OCR confidence: 30 verbatim entries (26 crop-verified at 42 targets + 4
     native-verified 2026-11-18); resolved 2026-11-18 native pass: now-playing player
     'Threads'/'ear'/3:05; camera-mode 3rd label 'SIRI' (observed pixels); opening lock 9:41
     verified f40/f70. VTT 113 raw / 84 deduped.
     Transitions: 525 union exceedance frames in 115 clusters all anchored/adjudicated; 3
     documented sub-threshold events (flash f4109-4111 pair 2.85; dissolve SWAP f5278-
     5279 pair 6.18; logo cut f5383 pair 2.16). 3 of 18 cuts below BOTH metric thresholds
     (f4102 0.57, f4570 2.00, f5383 2.16); f3740 pair-missed (7.02), SSIM-caught (0.403).
     Metric-miss lesson banked (R-MET-01).
     Motion classification sanity: in-shot unfolds/folds, UI builds, SWAPs, orbits/pans classed
     as content events; SWAPs f4916/f5006/f5279 + flash f4109 banked in-shot, not cuts.
     Color samples: 960x540; day-night stand-clock lighting cycle f5066-5144 verified (red
     night-mode f5105+, 'WED 1' + 6:30 AM alarm).
     AV offsets: 335 onsets; 6/18 hard cuts within 100ms; cue-to-onset median delta 0.117s;
     no listening route.
     Clock audit: 20 verified 9:41 sightings (16 crop-verified + 4 added/upgraded 2026-11-18
     native pass: opening lock f40/f70, home status bar f2161, zigzag array f3048); lock-
     screen sightings all 'Wed Apr 1'; posture chain verified (f322-336, f2275-2293, f5194+).
     Citations: frame-anchored; 227 the first viewing pass sheets (pa000-pa226) + 42 crops.
     Render-engine claims: none. CGI/live-action mix observed; specific engine never
     claimed.
     Recreation distinctness: Phase 11 template film12 uses independent assets; posture-
     chain grammar translated, not copied.
     Coverage: complete=false (standing). Temporal resolution ~33ms at 29.97.
     Bounded re-review: closed. Corpus audit: standing limitations above are the carried
     open items.

Open uncertainties:

  1. Camera mode strip third label (S32/S35): RESOLVED at 1920x1080 native (2026-
     11-18 pass) - 'SIRI' confirmed in BOTH f3535 and f3880 native crops. v019's 'SLO-MO'
     was a 1429x804 misread. 'SIRI' is implausible as a real camera mode, but it is what the
     pixels show (concept render); banked verbatim as observed content.
  2. Now-playing pill (S19 f2098-2161): RESOLVED at native (2026-11-18 pass). Pill
     expands f2098-2104 (blank black when freshly expanded at f2098); mid-hold native
     frames f2110/f2130 show the full player: track 'Threads', artist 'ear' (lowercase, appears
     complete), duration 3:05 (0:00/-3:05 at f2110, 0:01/-3:04 at f2130). Collapses f2158-
     2160.
  3. Opening lock screen (S1 f11-105): RESOLVED at native (2026-11-18 pass) - '9:41' +
     'Wed Apr 1' VERIFIED at f40 and f70 (large lock clock, both frames). v001 f11 is a blank
     fade frame and v002 f105 is post-clock (clock gone pre-unlock); the pack had sampled
     exactly the two clock-free frames. Candidate becomes two confirmed sightings;

[PDF page 168]
     clock_sightings 16 -> 20 (f40, f70, new finding f2161 per item 12, and f3048 upgraded
     from PARTIAL per item 4).
  4. Zigzag array lock screens (S27 f2809-3048): RESOLVED at native (2026-11-18
     pass) - f3048 native shows the complete '9:41' (moderate depth-of-field softness);
     f2900's final digit remains frame-cropped; array date line reads 'Wed Apr' (day digit off-
     frame). The sequence's 9:41 reading is now independently confirmed inside the array
     itself.
  5. Streaming app (S10-S15): service name, title/footer text and lower-third caption
     unverified; described generically (streaming detail page, underwater key art, club-scene
     playback). The playback content reads as a music-video-style plate.
  6. ASSEMBLY article (S6): headline and furniture/food imagery sheet-scale partials; body
     text, 'Made to...' and 'Visit Us' not crop-verified.
  7. Weather temperature discrepancy: sheet-scale '56' at unlock f106 vs crop-verified
     '54' at v007/v008/v009 later in the film. The '56' read is unverified small text; only '54' is
     banked.
  8. Analog clock times (S49/S50): yellow stand clock and red night clock hand positions
     read ~9:41 but are partial (motion blur / dim); the night clock's digital-adjacent reads
     are 'WED 1' + '6:30 AM' alarm only.
  9. CGI labels: white-void VFX (display stack, zigzag array, x-ray internals) INFERRED CGI;
     hand-held/outdoor/lounge scenes read as live-action. No render-engine evidence either
     way.
 10. Audio: no listening route. Onset counts are energy measurements, not perceived beats.
     Music/sound beyond the official VTT caption text UNKNOWN. Measured waveform
     features (2026-11-18 pass, main16k.wav; MEASURED, not heard): integrated loudness
     -19.4 LUFS; loudness range 4.5 LU (-22.3 to -17.8 LUFS); true peak -1.0 dBFS; silence at
     -40 dBFS / >=0.35 s: 0-0.415, 103.226-103.813, 177.886-end (tail); onset-
     autocorrelation periodicity weak (peak 0.057 at 62.5 BPM, harmonic 125.0) - no reliable
     tempo estimate.
 11. 'Wed Apr 1' date: consistent across all verified lock/widget sightings (and matching
     film 11's six 'Wed Apr 1' sightings); April 1 weekday correctness not independently
     verified (observed film content).
 12. Home-screen status bar (shot 20 [2161,2275)): NEW FINDING (2026-11-18 native
     pass) - pack text read 'none' for this hold, but status-bar '9:41' is visible at native at
     f2161 AND f2200. Added to clock_sightings as one per-frame entry (f2161).
 13. Product naming: 'iPhone Duo', 'A20 PRO', 'Duo FaceTime', 'Duo Preview', contacts
     ('Abbey Hendrix', 'Dad', 'Juale Chavez', 'Alex Chapman', 'IND419') and the pre-
     order/availability dates are observed film content from a CDN product film; not verified
     Apple product facts (VARIANT provenance).
```
