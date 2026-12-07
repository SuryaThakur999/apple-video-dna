# Verify 1: Mac mini

Source: study Section 5, pp152-153.

## Build checks (from recipe, part E)

- [ ] Morph chain: 4-6 state-to-state interpolations, 10-20 frames each, all inside one take; expect pair-diff invisibility on some transitions - QA by viewing, not detectors (corpus rule R-MET-01).
- [ ] The one cut: anchor match cut - hold logo shape/position constant across the boundary (mac-mini f857 pattern, anchor-matchcut-f857.json).
- [ ] End card: static lockup + one verbatim legal line.
- [ ] Do NOT bank smoke-on-twos cadence or text entrances as cuts (mac-mini's 60 adjudicated mimics).
- [ ] Every probabilistic shot is marked substituted in the build log, not presented as study-faithful.
- [ ] On-screen text is original; product names are not used as instructions.
- [ ] Frame labels: state zero- or one-based; time = (n - base) / rate.

## Scorecard and open items (verbatim, as extracted; open items are carry-forward checks)

```
[PDF page 152]
Film 1 (Mac mini) - quality scorecard and open items

      Source access/rights: Apple CDN HLS manifest via the film library; free, no login;
      VARIANT label per corpus precedent.
      Frames: 909 decoded = 909 metrics rows, full-rate, 100% visually observed; CFR
      24000/1001 (r_frame_rate == avg_frame_rate); duration 37.913s.
      Shot partition: [1,857) + [857,910), half-open, finalized; ONE confirmed cut f857 (anchor
      match cut on logo, anchor-matchcut-f857.json); all 60 candidates adjudicated no-cut
      (incl. smoke-on-twos f786-794, text entrance f814/815).
      Metadata consistency: PASS. Transcript/OCR: fine text verified only via single-frame
      reads at 960x540 (M6 chip, front ports); smaller strings below OCR capability -
      unclaimed.
      Transitions: all candidates adjudicated via adjudications.json. Motion/color: analysis at
      960x540; grade stable within take.
      AV offsets: 75 onsets (10ms RMS, main16k.wav); sync = timestamp proximity only; no
      listening route.
      Citations: frame-anchored; render-engine claims none; CGI/live-action INFERRED.
      Coverage: complete=false (standing). Bounded re-review: closed.

Open uncertainties:

Per the study brief: UNKNOWN tags, no invented measurements.

  1. Dense optical flow: NOT COMPUTED (no flow library). Global translational motion +
     foreground residual ARE computed per pair (motion-480.json, phase correlation,
     translation-only model; rotation/zoom unmodeled). CAVEAT: translations with a low
     correlation peak are unreliable - especially in fast-texture and smoke intervals - and are
     not evidence of camera moves; treat low-peak rows as UNKNOWN direction. Other
     motion description is OBSERVED language.
  2. Perceptual delta COMPUTED (ssim-480.json); Lab summaries COMPUTED (lab-960.json,
     decoded analysis resolution 960x540; decoder-side bt709->sRGB not color-managed).
     Systematic text-change detection NOT COMPUTED. frames.jsonl base metrics remain
     color-unmanaged sRGB.
  3. Gradual transitions (dissolve/wipe): cannot be excluded inside shot 1 without optical
     flow; all 53 pixel-diff candidates adjudicated NO CUT but that test is insensitive to slow
     blends.
  4. Audio content: no listening route, so nothing perceptual is claimed. transcript.json =
     official Apple English VTT captions from the film's own HLS manifest (source-of-truth
     words incl. narrated spec claims and SFX markers); music beyond caption descriptions
     ("upbeat electronic music") remains UNKNOWN. av_sync.json links cue times to
     observed visual beats by timestamp proximity, not perceptual sync.
  5. Variant identity: film studied as a named VARIANT from official Apple pages+manifests;
     end-card copy ("Mac mini / with M6", legal line) transcribed as OBSERVED on-frame text
     of this variant; official status not inferred from CDN hosting alone; canonical-release
     identity not independently verified.

[PDF page 153]
  6. Fonts: on-frame typefaces NOT identified.
  7. f857 transition: hard cut with logo position/scale held = anchor match cut; whether a
     zoom is involved is NOT established.
  8. Object-level continuous keyframe tracks: not built; motion_events.json lists discrete
     observed events only.
  9. SDR/HDR: source is bt709 SDR 10-bit; any HDR master variant unknown.
 10. Software used to produce the film: UNKNOWN, never claimed.
```
