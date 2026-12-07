# Corpus findings digest (study 3.1)

Source: pp113-116. Verbatim with page markers.

```
[PDF page 113]
3.1 Corpus findings digest

Apple film corpus - verified production findings digest (12 verified
bounded films)

Purpose: reusable, evidence-anchored production findings for the 10s before-after comparison
style. Every claim below traces to an verified pack; frame anchors are frame numbers in that
film's decoded stream at its stated timebase. Limits are stated per finding - nothing here is a
generic "Apple look" claim.

Scope note: all 12 bounded film checks verified (film 12 iphone-duo closed 2026-11-18 02:40
via independent verification : PASS with standing limitations - see film-12 appendix). Films 1-8
anchors verified against the actual earlier work packs 2026-11-18 (v2.1 pass; see
learning/VERIFICATION.md). Corpus Phase 10 (learning synthesis) delivered 2026-11-18 in
learning/ (STYLE_BIBLE, RULES, PATTERNS, COUNTEREXAMPLES, CATEGORY_STYLES,
REVIEW_QUEUE); corpus-level bounded synthesis re-review closed 2026-11-18; per-edition
delta re-reviews ongoing. Coverage stays complete:false. Films 1-8 details are inherited from
the earlier work's closed packs 's transcript; films 9-12 verified in my own packs.

1. Timebases (MEASURED, per-film ffprobe)

      24000/1001 (23.976): film 7 mac-studio, film 8 iphone-18-pro, film 10 apple-homeview,
      film 11 macbook-neo.
      30000/1001 (29.97): film 9 iphone-air, film 12 iphone-duo (closed).
      Films 1-8 now pack-verified (packs verified 2026-11-18): film 1 mac-mini 24000/1001,
      film 2 macbook-air 24000/1001, film 3 airpods 30/1 (CORRECTION: not 23.976 - a 1-
      frame swap here is 33.3ms), film 4 ipad-air 24000/1001, films 5-8 all 24000/1001 per
      packs/independent verification.
      Production takeaway: never assume 23.976; a 1-frame swap at 29.97 is 33ms, at 23.976
      is 42ms. Timing claims must carry the film's own timebase.

2. Cut-density spectrum (MEASURED, from closed packs)

CORPUS LEDGER (pack-computed, supersedes an earlier provisional count of 494): 610 shots,
598 boundaries = 505 hard cuts + 1 match cut (18-pro f2046) + 1 morph boundary (18-pro
f1254) + 9 seamless (ipad-mini) + 1 fade (homeview f4353) + 81 continuous scene-flow
transitions (neo 45 + duo 36). Per-film: mac-mini 2/1, mba 17/16, airpods 15/14, ipad-air
35/34, 17e 84/83, ipad-mini 22=12+9, mac-studio 55/54, 18-pro 128=125+1+1, air 41/40,
homeview 106=104+1 fade, neo 50=4+45, duo 55=18+36. - Fastest: film 5 iphone-17e -
median shot ~0.6s (0.584s measured from v3 shots.json, 84 shots/67.9s, independent
verification); one-frame black beats with hard resumes are its signature (f633/694/704/714). -
Dense flagship: film 8 iphone-18-pro - 128 shots / 127 boundaries (125 hard cuts, 1 match cut
f2046, 1 morph transition ~f1254) in 172.4s. - Slow long-take: film 6 ipad-mini - 22 shots in
75.3s, median 3.17s, mean 3.42s; 12 hard cuts + 9 seamless scene-change transitions. - Near-
continuous take: film 11 macbook-neo - only 4 hard cuts in 221.7s (f3697/3723/3745/3782),
rhythm carried by morphs and color swaps, NOT cuts. - Takeaway for a 10s comparison:
Apple's own "fast" style is ~0.6s median shots with black beats; the "premium reveal" style is
a single held take with in-shot transformations. Both are verified; pick per intent.

[PDF page 114]
3. Transition taxonomy (all anchors pixel/strip-verified)

     Blur-masked 1-frame color swap: content changes during a single motion-blur frame
     while camera/object "continues". Film 11: f56-57, f66-67, f77-79, f2530-2532, f2558-
     2560, f2620-2622. Film 8: 4-swap color cycle, swap boundaries f4031/4039/4047/4055
     (pink/white/black/blue).
     Discrete 1-frame swap, static camera: film 11 finale f5063-5064 (yellow-green->pink),
     f5073-5074, f5081-5082. WARNING: f5064 sits BELOW the pair-diff threshold - detectors
     miss it; only candidate logging + strip verify caught it.
     Instant swap boundary: film 9 f4233 (end-card snap).
     Match cut: film 8 f2046 (lens beam -> canyon light shaft). Anchor match cut: film 1 mac-
     mini f857 (logo anchor; anchor-matchcut-f857.json in the mac-mini pack).
     Flare-masked match-on-action cut: film 4 ipad-air f555 (flare conceals the cut; f555-
     572).
     Morph transition (one-take dissolve): film 8 ~f1237-1253 X-ray->photographic chassis
     (10 anchor frames); film 8 S19 chip-label morph [781,850) A4->A20 PRO (14 anchor
     frames). Film 6 ipad-mini in-place morphs: f516 cup->ocean, f811 lantern->living room,
     f1086 creature->sand, f1340 mosaic->city; push-into-screen f442/733/1000; push-
     through-window f1374.
     Content handoff (dive-into/pull-out-of-screen): film 2 macbook-air f109->110, f276-
     >277, f359->360, f397->398, f901->902 - REQUIRES pre-cut screen content to match
     post-cut fullscreen content (bboxes measured at 960x540, +-20px tolerance). Builders
     must preserve the match or the illusion breaks.
     Single-frame flash insert: film 7 mac-studio f79 (full return to previous scene content for
     1 frame, banked as own 1-frame shot). Single-frame BLACK BEAT species (hard edges,
     banked as own shot = cut): film 5 iphone-17e f633/694/704/714; film 8 f3697 (own shot
     S116 [3697,3698)). Film 8 f3697 is a black beat, NOT a flash (independent verification).
     Fade-to-black: film 10 f4353 (pair metric 90.85, so metric-visible).
     Word-addition reflows and UI builds/scrolls are IN-SHOT events, not boundaries (corpus
     rule).
     Punch reframes: film 9 f279/839/862 (instant reframes banked as boundaries per
     taxonomy).

4. Metric-miss risk (why thresholds alone undercount)

     Film 10: 3 true cuts below threshold (f2111, f3187, f3882) - continuous lighting/reframe.
     Film 11: f5064 swap below threshold; f245/f3739 were false positives (luminance blip,
     orbit exposure).
     Film 8: 9 true boundaries at/below pair threshold (226, 2046, 2197, 3093, 3167, 3697,
     4031, 4047, 4055), of which 226/2197/3697 evaded BOTH metrics (pack-verified). NOTE:
     1213/1261 were HALLUCINATED the first viewing pass ledger boundaries, killed at
     banking - never cite them.
     Film 9: Verification lesson - a "discrete position snap" candidate (f4237) proved to be
     JPEG noise (pairdiff 0.001); bank boundary claims only with measured discontinuity.
     Control used: exceedance-vs-ledger both-ways check + strip verification of every
     flagged frame + every-frame viewing as authority.

5. Clock signature

     9:41 present (6/12; R-SIG-01): film 12 iphone-duo (20 verified sightings, all 'Wed Apr 1' -
     the largest count; 16 crop-verified + 4 added/upgraded in the 2026-11-18 native pass:

[PDF page 115]
     opening lock f40/f70, home status bar f2161, zigzag array f3048); film 11 macbook-neo
     (6 crop-verified sightings, all 'Wed Apr 1': iPhone lock f1180, Mac menu bar
     f3590/f3645/f4360, iPhone status f4655/f4680); film 9 iphone-air (4 lock screens
     f1000/1667/1690/1955 + 2 CGI hero f3753/f3780, hero dated 'Tue Apr 1'); film 8 iphone-
     18-pro (lock screen 9:41 f693 lab scene and f3934+ end sequence); film 6 ipad-mini
     (status bar '9:41 AM Wed Apr 1' f1155+); film 2 macbook-air (menu-bar clock 'Wed Apr
     1 9:41 AM' in screen content, f162/f173-176/f514/f602-621). 6/12 checked 2026-11-18
     with zero 9:41: film 5 iphone-17e carries native-verified story clocks instead (7:00 alarm
     f1415, 6:31 status f1392 'Mar 2-Apr 1, 2026', 3:28 lock f1378/f1382, 2:57 status f1334,
     iMessage 'Today 2:30 PM' f1315, Fitness+ ':25'/'05:30' f453, wall-clock time-lapse
     ~12:05->~12:40 f476+); film 4 ipad-air status bar '1:20 PM, Mon Mar 2' f730+; films
     1/3/7 (mac-mini, airpods, mac-studio) show no clocks in pack records (960x540 analysis-
     decode OCR + observed rows, not native sweeps). Dated reads are 'Wed Apr 1' except
     iphone-air's CGI hero ('Tue Apr 1').
     9:41 ABSENT in the other six (checked 2026-11-18): story-time clocks instead in apple-
     homeview (7:03->7:30), iphone-17e (native-verified set: 7:00 alarm f1415, iMessage
     2:30 PM f1315, 2:57 status f1334, 3:28 lock f1378/f1382, 6:31 status f1392, wall-clock
     time-lapse f476+) and ipad-air ('1:20 PM, Mon Mar 2' status f730+, pack-observed); no
     clocks in pack records for mac-mini, airpods, mac-studio. Treat 9:41 as a strong-but-not-
     universal signature; verify per film, never assume.

6. Title and end-card conventions (verbatim-verified)

     Type-on title: film 11 'MacBook Neo' f5105-5109; hand wipes title away f5161+
     (physical-hand erasure gag); blob->Apple logo morph f5211-5213.
     Static end card with legal fade-in: film 11 f5253+ (full legal verbatim in pack); film 8
     'iPhone 18 Pro' + disclaimer f4077-4133 static to last frame.
     Legal-line precision matters at verification: film 7's legal line verified with NO trailing
     period ('Up to 2x faster SSD as compared to previous generation Mac Studio') -
     reproduce verbatim including punctuation state.

7. Typography and measurement limits (IMPORTANT for render work)

     Observed style (batch-research anchor, Creator Studio/MacBook study doc): heavy white
     SF-style type on pure black, sentence case, 2-4 words per beat, color only inside the
     effect.
     LIMIT: fonts CANNOT be authoritatively named from 960x540 decoded frames.
     Letterforms are consistent with Apple's SF family but no font-file verification exists; any
     "SF Pro" claim is INFERRED.
     LIMIT: size/tracking measurements are approximate at decoded analysis resolution; the
     macbook-air handoff anchors used bboxes at 960x540 with +-20px tolerance - reuse
     that tolerance, never quote pixel-exact typography.
     Small UI text below decoded resolution stays unclaimed (film 11 'Sticky'So...' occluded
     title downgraded to PARTIAL is the standing example).

8. Audio/sync limits (standing)

     No listening route anywhere: audio = measured onsets + official Apple VTT only; music
     beyond caption credit is UNKNOWN.
     Named tracks from VTT captions: film 8 'Stampede' by Genesis Owusu; film 9 'Lambent
     Rag' by Clark; film 6 'Are You Gonna Find It' by Thandii; film 11 'Presto' by Hark Madley.

[PDF page 116]
      Sync = timestamp proximity only: film 8 90/127 boundaries within 100ms of an onset;
      film 7 42/54; film 9 16/40; film 10 32/105; film 11 0/4 hard cuts (its rhythm rides
      swaps/morphs, not cuts). A 10s before-after should not promise beat-locked cuts as "the
      Apple way" - the corpus shows both onset-locked and non-locked films.
      Film 8 caveat: its audio re-decode verification is a producer-run measurement; the
      independent review of it was documentation/consistency only.

9. Directly reusable for the 10s before-after comparison

      Fast transformation vocabulary that reads in under a second: blur-masked 1-frame swap
      (state/color change hidden in motion blur), discrete 1-frame swap on a static frame,
      punch reframe, single-frame flash insert.
      Slow-reveal vocabulary: single held take + in-shot morph (object transforms while
      camera holds), pull-out-of-screen handoff (needs pre/post content match), type-on title,
      end-card legal fade-in.
      Anti-patterns contradicted by evidence: do not claim dissolves are common (film 9:
      none; film 11: none; films bank dissolves/morphs only where pixel-proven); do not claim
      all Apple films cut on beats; do not name fonts as fact.

Sources: the 12 closed per-film evidence packs (every-frame metrics, shot partitions, OCR,
audio onsets, official Apple captions, adjudication records). All on-screen product names are
observed film content, not verified Apple product facts (VARIANT provenance).

Appendix: film 12 iphone-duo (verified 2026-11-18, PASS with standing limitations)

      Stream: 5442 frames, 30000/1001 (29.97), 181.6s; 55 shots / 54 boundaries.
      18 hard cuts: f1735, 2642, 2757, 3054, 3110, 3191, 3335, 3459, 3740, 3804, 3876,
      4102, 4134, 4246, 4570, 4707, 5066, 5383.
      Metric-miss lesson banked: f4102, f4570, f5383 below BOTH pair and SSIM thresholds
      (white-card/scene-similar pairs); f3740 pair-missed but SSIM-caught. Control = sheet
      observation + documented sub-threshold events (learning/PATTERNS.md P-10).
      SWAPs f4916/f5006/f5279 + single-frame flash f4109 in-shot; 5 black beats with multi-
      frame fade-in resumes = dissolves, NOT cuts (R-TR-06).
      30 story beats; 20 verified 9:41 sightings, all 'Wed Apr 1' (16 crop-verified + 4
      added/upgraded in the 2026-11-18 native pass); 30 verbatim entries; 84 deduped VTT
      cues.
      Audio: 335 onsets (10ms RMS), 6/18 cuts near onsets; no listening route.
      Resolved in the 2026-11-18 native pass: now-playing player 'Threads' / 'ear' / 3:05;
      camera-mode 3rd label 'SIRI' (the earlier 'SLO-MO' read was a downscaled misread;
      implausible as a real camera mode, banked as observed pixels). Carried: 'rear-cam vlog'
      refined to Duo FaceTime outer-display posture.
      Physical posture-swap transitions: f322-336, f2275-2293, f5194+ (R-TR-09); day-night
      stand-clock lighting cycle f5066-5144 (R-COL-04); letter-by-letter end-card entrance
      f5320-5328 (R-TYP-04); legal 'Pre-order 10.16. Available 10.23.' identical across 3 cards.
```
