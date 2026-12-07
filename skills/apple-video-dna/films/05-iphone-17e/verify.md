# Verify 5: iPhone 17e

Source: study Section 5, pp155-157.

## Build checks (from recipe, part E)

- [ ] Card cadence: ~14 frames/card at 23.976 (0.584s); hard cuts only.
- [ ] Black beats: exactly 1 frame, hard edges both sides; bank as cuts, never as fades.
- [ ] Type: heavy white sans on black, sentence case, one word per card (max two).
- [ ] Beat alignment: aim ~2/3 of cuts within +-100ms inclusive of bed onsets; do not force 100%.
- [ ] Ambiguity watch: sub-second cuts on similar content can sit near thresholds; QA by viewing (4 ambiguous boundaries in source).
- [ ] Every probabilistic shot is marked substituted in the build log, not presented as study-faithful.
- [ ] On-screen text is original; product names are not used as instructions.
- [ ] Frame labels: state zero- or one-based; time = (n - base) / rate.

## Scorecard and open items (verbatim, as extracted; open items are carry-forward checks)

```
[PDF page 155]
Film 5 (iPhone 17e) - quality scorecard and open items

     Source access/rights: Apple CDN HLS manifest ; free, no login; VARIANT label.
     Frames: 1628 decoded, viewed on strips, rows contiguous; 31 contested frames
     rechecked full-res; 24000/1001; duration 67.9s.
     Shot partition: 84 shots / 83 detected cuts, half-open; median shot ~0.6s (0.584
     measured from v3 shots.json, independent verification). One-frame black beats with
     hard resumes f633/694/704/714, banked as cuts.
     Boundary ambiguities carried: f614/f687/f794/f1054 (uncertainties.md).

[PDF page 156]
      AV offsets: 224 onsets, spacing ~0.25-0.29s (median 0.27); 56/83 cuts within 100ms
      inclusive; VTT 36 deduped cues; no listening route.
      Coverage: complete=false (standing). Bounded re-review: closed.

Open uncertainties:

Evidence classes: MEASURED (tool-derived), OBSERVED (viewed), INFERRED, UNKNOWN.
Standing corpus limitations apply: no listening route; no dense optical flow; text from observed
rows + spot OCR (tesseract, spot only); CGI labels INFERRED; all pixel metrics at 960x540 /
480p decoded analysis resolution, never called native; match-zoom and punch-in ambiguities
are OBSERVED-only verdicts.

Boundary uncertainties

      f614 (shot 36 interior): RESOLVED after re-adjudication on full-res f613|f614|f615 - in-
      shot capture event (screen changes capture UI -> captured-photo review state), not a
      cut.
      f687 (shots 41->42): abrupt reframing hand-grip lens macro -> full-frame lens-dial
      macro. Classified cut; a very fast punch-in is not excluded (prior ledger flagged the same
      ambiguity).
      f794 (shots 49->50): edit-mode UI -> closer markup-demo view. Classified cut
      (composition change on full-res pair); punch-in not fully excluded.

      f1054 (shots 57->58): "Apple Intelligence" title entrance is soft-animated from black and
      sits below the pair-diff threshold; boundary placed at first visible content (f1054, mean
      luma 1.7; established by f1055). Placement is definitional, within +-1 f.

      f605: CONFIRMED CUT (caught in re-review). Rows 600-613 carried stale 'bump macro'
      content from an earlier banking pass; full-res f603-f606 shows bump macro -> camera-
      app capture scene at f605 (pixeldiff 96.13%, pair 90.9). Rows 605-624 rewritten;
      partition now 83 cuts / 84 shots.

Content uncertainties

      Music and sound design beyond the official VTT captions (e.g. "♪ Bombastic classical
      music ♪" 62.74-65.39 s): UNKNOWN. No listening route exists; onset/level
      measurements are waveform facts only.
      In-screen small text on several UI demos is legible only at full-res and only in part;
      observed-text rows record only what was read, OCR spots are in ocr.json. The end-card
      legal disclaimer (f1593+) is two lines, small; presence OBSERVED and ramp MEASURED,
      exact wording not transcribed (recommend full-res OCR pass if wording matters).
      The earlier claim of a disclaimer line inside the black beat at f1053 was retracted: full-
      res luma check (max luma 2) shows both f1052 and f1053 fully black.
      CGI vs live-action for studio product shots (e.g. shot 9, shot 35, shot 64) is INFERRED
      from rendering style; no metadata proof.
      Stock/archival inserts (shots 16, 30, 74, 76, 78) are identified by style; licensing
      provenance UNKNOWN.

Coverage caveats

      Contact strips are 960x1080 vertical pairs at 480p-equivalent readability for small text;
      every contested boundary was re-checked on full-res 1080p pairs (crops/ holds one
      before|after pair per cut, 82 files).

[PDF page 157]
      Audio onset detection parameters (10 ms window, rise>=0.02, level>0.03, >=250 ms
      separation) mirror the closed ipad-air pack; 224 onsets. Quiet-texture onsets below the
      rise rule are not enumerated.
      av_sync figures are timestamp proximity only and are not evidence of perceptual sync.
```
