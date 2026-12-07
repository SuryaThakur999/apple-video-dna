# Study front matter (pp1-6)

Includes "About this study", errata and conventions. Verbatim.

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

[PDF page 2]
About this study
       How the evidence was gathered (and its limits)
1. Catalog progress
2. The films, one by one
       Film 1: Mac mini
       Film 2: MacBook Air
       Film 3: AirPods
       Film 4: iPad Air
       Film 5: iPhone 17e
       Film 6: iPad mini
       Film 7: Mac Studio
       Film 8: iPhone 18 Pro
       Film 9: iPhone Air
       Film 10: Apple HomeView
       Film 11: MacBook Neo
       Film 12: iPhone Duo
3. Style library (corpus learning)
       3.1 Corpus findings digest
       3.2 Style bible
       3.3 Rules (atomic, cited)
       3.4 Patterns
       3.5 Counterexamples
       3.6 Category styles
4. Production templates (generation-ready)
       Template 1: techniques from film 1 (Mac mini)
       Template 2: techniques from film 2 (MacBook Air)
       Template 3: techniques from film 3 (AirPods)
       Template 4: techniques from film 4 (iPad Air)
       Template 5: techniques from film 5 (iPhone 17e)
       Template 6: techniques from film 6 (iPad mini)
       Template 7: techniques from film 7 (Mac Studio)
       Template 8: techniques from film 8 (iPhone 18 Pro)
       Template 9: techniques from film 9 (iPhone Air)
       Template 10: techniques from film 10 (Apple HomeView)
       Template 11: techniques from film 11 (MacBook Neo)
       Template 12: techniques from film 12 (iPhone Duo)
5. Open uncertainties and quality gates
       Film 1 (Mac mini) - quality scorecard and open items
       Film 2 (MacBook Air) - quality scorecard and open items
       Film 3 (AirPods) - quality scorecard and open items
       Film 4 (iPad Air) - quality scorecard and open items
       Film 5 (iPhone 17e) - quality scorecard and open items
       Film 6 (iPad mini) - quality scorecard and open items
       Film 7 (Mac Studio) - quality scorecard and open items
       Film 8 (iPhone 18 Pro) - quality scorecard and open items
       Film 9 (iPhone Air) - quality scorecard and open items
       Film 10 (Apple HomeView) - quality scorecard and open items
       Film 11 (MacBook Neo) - quality scorecard and open items
       Film 12 (iPhone Duo) - quality scorecard and open items

[PDF page 3]
About this study
This document studies 12 official Apple product films frame by frame and turns what they do
into transferable technique: a style library, per-film breakdowns, and ready-to-use production
templates for making original premium product videos. It does not copy Apple's scripts,
music, branding, slogans, product silhouettes, or shot sequences.

All referenced films are works of Apple Inc., studied from Apple's own official, freely served
web streams (the same films published on Apple's verified YouTube channel). Source media is
not redistributed; every claim cites the film and frame it comes from. Product names
appearing in this study are on-screen text observed inside the films, not independently
verified Apple product facts.


How the evidence was gathered (and its limits)
      Every frame counted. Each film was decoded in full; every decoded frame got a
      measured row (luminance, color, pixel difference vs the previous frame, and more). Shot
      boundaries were found by detectors and then confirmed or rejected by viewing.
      Frames were viewed at 960x540. Fine text and tiny details are at the edge of
      legibility at that size; anything uncertain is marked as such.
      Evidence tags. MEASURED = computed from decoded frames or audio. OBSERVED =
      read by eye from the frames. INFERRED = reasoned from those two. UNKNOWN = not
      established. Nothing in this study claims a measurement that was not actually made.
      No listening route. The soundtracks were not listened to. Audio findings come from
      measured audio onsets (RMS peaks) and from Apple's own official captions. "Sync"
      means numeric time proximity between a measured onset and a visual event (within
      100 ms, inclusive), not heard synchronization.
      Film-5 corrections, carried forward from the corrected fourth edition (iPhone
      17e). The first three editions described the closing word card of the opening sequence
      as "italic serif". Native-frame inspection shows a heavy oblique (italic) cut of the same
      bold sans; the first "LOT" card carries the same treatment. Two film-5 sequence records
      are also completed from the pack's own per-frame rows: a huge "THOUSANDS" overlay
      enters mid-shot over the photo-pile scene (f1001), and the closing reprise appends
      word-by-word to the full "A WHOLE LOT FOR A LOT LESS" during the slow-motion phone
      drop - an earlier line wrongly placed that closing overlay on the hero shot and end card.
      Film-5 prose shot labels now match the chapter's chronological shot table throughout
      (they previously ran one behind from the storage sequence onward); the utility-blitz and
      price-reprise section spans and the template's climax-reprise duration now match the
      same table. The shot tables, frame ranges and timings were already correct.
      Targeted native-resolution checks, carried forward from the corrected fourth
      edition (18 November 2026). Text readings that stayed uncertain at 960x540 for
      films 9-12 were re-examined on the native 1920x1080 frames; resolutions are marked
      '2026-11-18 native pass' where they appear (chapter 5).
      Measured audio features, carried forward from the corrected fourth edition
      (18 November 2026). For films 9-12, integrated loudness (LUFS), loudness range, true
      peak, silence structure, and onset-autocorrelation periodicity were measured from the
      decoded audio (chapter 5). These are waveform measurements, not listening;
      periodicity figures are estimates, not verified musical tempos.
      New in the fifth edition: clock signature closed and audio bases reconciled (18
      November 2026, later pass). The 9:41 prevalence is now fully checked (12/12):
      iPhone 17e carries native-verified story-time clocks instead of the signature (chapter 2,

[PDF page 4]
film 5 clock audit), iPad Air shows a "1:20 PM, Mon Mar 2" status clock (pack-observed),
and Mac mini/AirPods/Mac Studio show no clocks in their pack OCR/observed records
(records-level check, not native sweeps). The two audio measurement bases are
reconciled: chapter 5's per-film loudness figures come from a 16 kHz mono analysis
render; the original 48 kHz stereo streams measure about 3.2-3.7 LU higher on
integrated loudness (channel summation, verified on both actual inputs); within-film
deltas and loudness ranges are basis-stable.
Coverage is marked complete=false everywhere. This is a standing convention:
the analysis is a bounded pass, and any residual ambiguity frames are listed per film
rather than hidden. It never claims "frame-by-frame complete".
No production guesses. Editing software, render engines, cameras, lenses and font
families are never asserted from appearance. CGI versus footage is labeled INFERRED.
Frame convention. Frame anchors are boundary frames: the first frame of the new
shot. Ranges are half-open [start, end) and partition each film exactly once. Frame
times use each film's measured timebase.
Transition classes are kept distinct. A boundary can be a hard cut, a match cut, a
morph, a seamless scene-flow transition, or a fade. They are never lumped together as
"cuts".

[PDF page 5]
1. Catalog progress

12 films listed / 12 authorized / 12 completed (bounded pass) / 0 blocked.

Film              Source page                                 Duration Frames Timebase      Shots /      Audio
                                                                                            boundaries   onsets
1 Mac mini        https://www.apple.com/mac-mini/             37.913 s   909    24000/1001 2 / 1         75
2 MacBook Air     Apple CDN manifest: macbook-air-product-    45.045 s   1080   24000/1001 17 / 16       94
                  tpl-us-2026
3 AirPods         Apple CDN manifest: airpods-pro-product-    42.867 s   1286   30/1        15 / 14      69
                  tpl-us-2025
4 iPad Air        Apple CDN manifest: ipad-air-product-tpl-   64.774 s   1553   24000/1001 35 / 34       278
                  us-2026
5 iPhone 17e      https://www.apple.com/iphone-17e/           67.900 s   1628   24000/1001 84 / 83       224
6 iPad mini       https://www.apple.com/ipad-mini/            75.284 s   1805   24000/1001 22 / 21       194
7 Mac Studio      https://www.apple.com/mac-studio/           77.578 s   1860   24000/1001 55 / 54       247
8 iPhone 18 Pro   https://www.apple.com/iphone-18-pro/        172.438    4133   24000/1001 128 / 127     602
                                                              s
9 iPhone Air      https://www.apple.com/iphone-air/           144.711    4337   30000/1001 41 / 40       234
                                                              s
10 Apple          https://www.apple.com/apple-homeview/       187.584    4496   24000/1001 106 / 105     273
HomeView                                                      s
11 MacBook        https://www.apple.com/macbook-neo/          221.739    5315   24000/1001 50 / 49       257
Neo                                                           s
12 iPhone Duo     https://www.apple.com/iphone-duo/           181.615    5442   30000/1001 55 / 54       335
                                                              s


Corpus ledger (computed from the per-film shot partitions): 610 shots, 598 boundaries =
505 hard cuts + 1 match cut + 1 morph boundary + 9 seamless scene-flow
transitions + 1 fade + 81 continuous in-shot transitions (cross-check: 610 - 12 films =
598). Per-film: mac-mini 2/1, macbook-air 17/16, airpods 15/14, ipad-air 35/34, 17e 84/83,
ipad-mini 22=12+9, mac-studio 55/54, 18-pro 128=125+1+1, air 41/40, homeview
106=104+1 fade, neo 50=4+45, duo 55=18+36.

Three timebases are present: 24000/1001 (23.976 fps: films 1, 2, 4, 5, 6, 7, 8, 10, 11),
30000/1001 (29.97 fps: films 9, 12), and 30/1 (film 3, AirPods - the only integer-rate film).
Cross-film time comparisons always state the timebase on each side.

Durations above are the measured video-stream values; the manifest/playlist value can differ
by a few hundredths of a second (film 9: video stream 144.711 s, manifest 144.725 s). Exact
per-stream values appear in each film chapter.

[PDF page 6]
2. The films, one by one
```
