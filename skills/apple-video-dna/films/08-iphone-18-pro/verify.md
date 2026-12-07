# Verify 8: iPhone 18 Pro

Source: study Section 5, pp160-162.

## Build checks (from recipe, part E)

- [ ] Match cut: align shape, position, motion vector across the boundary (f2045->2046 pattern).
- [ ] Morphs: 17-69 frame interpolations; bank the morph's END as the boundary frame (f1254 convention).
- [ ] Color-variant swaps: swap inside one motion-blur frame; bank boundaries (f4031/4039/4047/4055 pattern).
- [ ] Black beat: 1 frame, hard edges, own shot (S116 pattern) - distinct from flash inserts.
- [ ] Bookends: teardown opens, assembly closes; callback reprise uses ~1s shots of every earlier world.
- [ ] QA: expect sub-threshold true cuts on dark-on-dark, match-cut, UI-layout, color-swap and near-black content (9 in source, 3 both-metric-missed) - every-frame viewing is the control.
- [ ] Every probabilistic shot is marked substituted in the build log, not presented as study-faithful.
- [ ] On-screen text is original; product names are not used as instructions.
- [ ] Frame labels: state zero- or one-based; time = (n - base) / rate.

## Scorecard and open items (verbatim, as extracted; open items are carry-forward checks)

```
[PDF page 160]
Film 8 (iPhone 18 Pro) - quality scorecard and open items
     Source access/rights: Apple CDN HLS manifest ; product-film VARIANT; free, no login.
     sha256 ba9a77bea3f4a8cc8dc7463e7c138cf995a3c323e4b6230417d81cff512428a6.
     Frames: 4133 decoded = 4133 metrics rows, range [1,4133]; CFR 24000/1001; duration
     172.438s; hevc 1080p10 bt709.
     Shot partition: 128 shots, half-open [1,4134); 127 boundaries = 125 hard cuts (incl. 4
     color-variant swap boundaries f4031/4039/4047/4055 + black-beat f3697 own shot
     S116) + 1 match cut f2045->2046 + 1 morph boundary f1254 (X-ray span ~f1237-
     1253).
     Metric-miss set: 9 boundaries at/below pair threshold (226, 2046, 2197, 3093, 3167,
     3697, 4031, 4047, 4055), 3 missed by both metrics (226, 2197, 3697); hallucinated
     1213/1261 expelled at banking.
     Reads carried as limited: thermal decimals + lock day digit glare-cut; A19 PRO final
     glyph uncertain (0/C); small UI text partially legible.
     Clock: 9:41 twice (S16 [693,756), S123 f3934+ region).
     AV offsets: 602 onsets; 90/127 within 100ms inclusive; VTT 107 raw / 79 deduped; music
     'Stampede' Genesis Owusu (captions); audio refetch correlation 0.9993; no listening
     route.
     Coverage: complete=false (standing). Bounded re-review: closed.

Open uncertainties:

PROVENANCE (load-bearing)

     Source is an Apple CDN HLS manifest via the film library (sources.json); per corpus
     precedent this film is a product-film VARIANT of the YouTube target.
     All on-screen claims ('iPhone 18 Pro', 'A19 PRO', 'A20 PRO', 'Artemis II Mission / Shot on
     iPhone 17 Pro / April 2, 2026', '18 Pro Max', 'IP68', 'Siri AI ...') are OBSERVED FILM

[PDF page 161]
     CONTENT transcribed from frames - they are not verified Apple product facts and do not
     by themselves establish official authorship. Do not cite them outside the pack as
     product facts.

Banking corrections (the first viewing pass ledger vs final)

     Boundary 1213 REMOVED (spurious): pixel strips f1208-1253 show one continuous X-ray
     zoom; the first viewing pass 'radial blur' candidate was in-shot transition blur.
     Boundary 1261 REMOVED (spurious): pixel strip f1254-1328 shows one continuous
     chassis pull-back.
     Boundary 1254 ADDED: morph-transition boundary, first fully photographic frame after
     the ~1237-1253 X-ray->photographic morph.
     All four color-swap boundaries (4031/4039/4047/4055) pixel-confirmed as instant same-
     pose cuts.
     Match-cut f2045->f2046 geometry-verified (CGI beam -> cavern shaft).
     56/56 in-shot exceedance clusters pixel-adjudicated; zero missed cuts.
     WB UI verbatim corrected at banking: actual 'WHITE BALANCE 3800 K' AWB (f03350),
     not the first viewing pass grid guess 'KELVIN/DAYLIGHT'.

Partially legible verbatim (flagged, best-read)

     Thermal monitor readout f00950: '49.6' - decimal digit glare-cut, best-read 6. Readout
     climbs ~46.8 (f919) to ~52.x (f983); intermediate values not transcribed frame-by-
     frame. Side panels and 'COMPARISON' panel on the thermal monitor are illegible at
     960x540 - not claimed.
     Lock screen f03975: '9:41' + 'Wed Apr 1' - day digit partially legible, uncertain.
     A19 PRO left edge code (f00370): 'K3RGI G103M-BGCH' mirrored; final glyph uncertain
     (0/C).
     Waterproof disclaimer (f02590): word 'of' partially obscured; remainder confirmed.
     End-card disclaimer (f04080): first words dim; remainder confirmed.

Observed but NOT claimed verbatim

     Siri message card text (S17), blueprint callout labels and dimension values (S9),
     microscope reticle 'Ø 12.81'/'WINDOWS (3X)' (S50), per-frame aperture values during
     the f/1.4->f/5.6 animation (S67), STYLES intensity values (S90), map UI labels (S14),
     edit-UI labels (S85-S86).

INFERRED (labeled in deliverables)

     CGI labels: silicon city (S11), light trails (S12), X-ray/thermal visualizations (S24-S28,
     S53), vapor sim (S26), light-sheet scan (S57), beam-through-lens (S59) are INFERRED
     CGI; no render-engine claims.
     Audience and desired feeling in analysis.md Q1 are HYPOTHESIZED; messaging claims
     are OBSERVED.

KNOWN LIMITATIONS (standing, corpus-wide)

     No listening route: audio claims are measured onsets + official Apple VTT captions only;
     the named track ('Stampede' by Genesis Owusu) and lyrics come from captions; music
     beyond caption descriptions stays UNKNOWN. Sync findings are timestamp proximity,
     never perceptual judgments.

[PDF page 162]
    No dense optical flow: motion descriptions come from viewing + global/residual metrics
    at 480p.
    Text transcription is by direct full-frame + crop-zoom reading at 960x540 decoded
    analysis resolution; no tesseract pass on this film (direct reads superseded it); small text
    below decoded resolution is not claimed.
    Metric thresholds: 9 true boundaries at/below the pairdiff threshold (226, 2046, 2197,
    3093, 3167, 3697, 4031, 4047, 4055) of which 3 (226, 2197, 3697) evaded both metrics
    - the partition rests on every-frame viewing, not metrics.

NEEDS CLOSER INSPECTION (non-blocking)

    Exact per-frame aperture readout sequence in S67 (values listed in ocr.json are from
    grid observation).
    Whether the f721-755 Siri fine-print disclaimer differs from the S128 Siri AI line.
    The f3697 black beat may carry a single dim frame of content at full 1080p (near-black
    at 960x540); treated as black.
```
