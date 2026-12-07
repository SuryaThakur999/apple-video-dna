# Verify 10: Apple HomeView

Source: study Section 5, pp163-165.

## Build checks (from recipe, part E)

- [ ] Captions: lower-third slide+fade, 10-frame in/out at 23.976, never at boundaries.
- [ ] UI builds inside screen shots: pre-rendered UI animation comp, swapped in-shot (content event, not a cut).
- [ ] One fade-to-black maximum (8-12 frames), placed before the restatement; no one-frame black beats in this category.
- [ ] Cut rate: montage average ~1.7s/shot; allow in-scene angle changes as cuts.
- [ ] Diegetic clocks: story-consistent times only (e.g. 7:03 -> 7:30 progression), never the launch signature.
- [ ] Every probabilistic shot is marked substituted in the build log, not presented as study-faithful.
- [ ] On-screen text is original; product names are not used as instructions.
- [ ] Frame labels: state zero- or one-based; time = (n - base) / rate.

## Scorecard and open items (verbatim, as extracted; open items are carry-forward checks)

```
[PDF page 163]
Film 10 (Apple HomeView) - quality scorecard and open items
     Source access/rights: Apple CDN HLS manifest via the film library; free, no login;
     VARIANT label per corpus precedent.
     Video ID: apple-homeview; sha256
     aff2b387f3e7726bd178a93234ef9c79c20544f131d195d246c6a172f5943d68.
     Frames: 4496 decoded = 4496 metrics rows, range [1,4496], no dropped/duplicated
     indices; fps 24000/1001; duration 187.584s (manifest/audio value, unified per
     independent verification); codec hevc 1920x1080 yuv420p10le bt709; analysis at
     960x540.
     Shot partition: half-open [1,4497), contiguous, asserted no gaps/overlaps; 106 shots,
     105 boundaries (104 hard cuts incl. in-scene angle change f2521 + punch reframe
     f3187; 1 fade-to-black f4353).
     Metadata consistency: PASS.
     Transcript/OCR confidence: crop-verification corrected the first viewing pass (clock
     '3:10'->7:10; 'Yeahhhhh'->'Yeahhhh'; 'Cooling 70'->'Cooling to 70'; unverifiable reads
     dropped/downgraded: 'apple ba', 'STAR PATRIOT 81' -> partial). VTT 134 raw / 105
     deduped.

[PDF page 164]
     Transitions: metric-miss boundaries f2111/3187/3882 strip-confirmed true cuts; f3342
     off-by-one corrected to f3341 (pair 71.27 vs 0.94); fade f4353 classified separately from
     cuts.
     Motion classification sanity: pan-blur clusters and capture-like motions adjudicated in-
     shot.
     Color samples: 960x540; warm domestic grade observed; no hue cycling.
     AV offsets: 273 onsets (same 10ms rule); 32/105 boundaries within 100ms; cue-to-onset
     median delta 0.112s; no listening route; audio from explicit 'English Audio' Main Audio
     2ch playlist.
     Clock audit: zero 9:41 sightings; story clocks 7:03->7:30 all crop-verified (7:03 recipe,
     7:05 calendar, 7:10 calls, 7:12 Messages, 7:21 thermostat, 7:29->7:30 end).
     Citations: frame-anchored throughout pack.
     Render-engine claims: none.
     Recreation distinctness: Phase 11 template film10 forbids 9:41 in this category,
     independent assets.
     Coverage: complete=false (standing). Temporal resolution ~42ms at 23.976.
     Bounded re-review: closed. Corpus audit may re-check the 3 metric-miss cuts against
     strips.

Open uncertainties:

  1. Jersey full text (S73 f2830, S96 f3680): PARTIAL, final at 1920x1080 native (2026-
     11-18 pass) - f2830 shows 'STAR PATRI' clearly, then the line is physically occluded by
     the held cereal box; f3680 shows 'TAR PAT' with backpack-strap occlusion. A large
     numeral sits below but only its top is visible (unconfirmed). The occlusion is physical, not
     a resolution limit; the first viewing pass's 'STAR PATRIOT 81' stays dropped.
  2. Recognition setup labels (S65 f2500): PARTIAL, final at native (2026-11-18 pass) -
     'Recognition Required to Open Me' and 'Use Personal Devic' occluded at f2500, but the
     full 'Use Personal Device' button was already pack-verified at shot 66 (f2521-2546; also
     f2540: 'Recognizing...' + 'Keep looking at this screen until you're recognized.'). Only the
     first line's trailing word(s) after 'Open Me' remain occluded.
  3. Music search typed query (S88): CONFIRMED at native (2026-11-18 pass) -
     f3348/f3355 at 1920x1080: search field empty, placeholder 'Artists, Songs, Lyrics, and
     More', tabs 'Apple Music' / 'Library', recently searched 'Worldwide' / 'Song · Snööper'.
     'apple ba' stays dropped.
  4. CGI labels: end-card device renders and any CG inserts are INFERRED from
     texture/motion, no render-engine evidence. Most of the film is live-action kitchen/interior
     photography.
  5. Audio: no listening route. Onset counts are energy measurements, not perceived beats.
     Music beyond VTT caption descriptions ('Energetic percussive music' + [SFX])
     UNKNOWN. Dialogue content is known only through VTT captions. Measured waveform
     features (2026-11-18 pass, main16k.wav; MEASURED, not heard): integrated loudness
     -19.3 LUFS; loudness range 7.2 LU (-23.9 to -16.7 LUFS); true peak -2.0 dBFS; silence at
     -40 dBFS / >=0.35 s: 0-1.604, 161.454-162.237, 164.449-165.164, 181.255-end (tail);
     onset-autocorrelation periodicity moderate (peak 0.234 at 72.1 BPM, harmonic 144.2) -
     periodicity estimate, not a verified musical tempo.
  6. People identities: family members described by appearance/role only
     (mom/dad/kids/'Brooks' caller); names beyond on-screen text unknown.
  7. Audio-video duration delta: audio 187.584 s vs video 187.481 s (~103 ms); audio tail
     extends past last frame; immaterial at 10 ms onset quantization.
  8. '2028' balloons (S1 f100): gold balloon numerals in device photo read as '2028' at
     crop zoom; decorative prop detail, low stakes if misread.

[PDF page 165]
  9. Product naming: 'HomeView', 'Siri AI', 'HomeView software version 27.2' are observed
     film content from a CDN product film; not verified Apple product facts (VARIANT
     provenance).
```
