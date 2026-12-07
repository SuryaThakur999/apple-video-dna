# Counterexamples (study 3.5)

Source: pp130-132. Index: CE-01 p130, CE-02 p130, CE-03 p130, CE-04 p131, CE-05 p131, CE-06 p131, CE-07 p131, CE-08 p131, CE-09 p131, CE-10 p132

```
[PDF page 130]
3.5 Counterexamples

Corpus COUNTEREXAMPLES (Phase 10, v1)

Contradictions that bound every rule. Each lists the naive claim, the falsifying evidence, and
the corrected rule. All 12 films pack-verified 2026-11-18 (records-level; native checks only
where marked).

CE-01 "Apple films cut fast"

Falsified by: mac-mini (1 cut in 38s), macbook-neo (4 cuts in 221.7s). Cut count spans 1 to 127
boundaries across the corpus. Correct rule: R-RHY-01 - rhythm is a per-film intent choice.

CE-02 "Apple cuts on the beat"

Falsified by: macbook-neo 0/4 hard cuts near onsets; iphone-air 16/40; apple-homeview
32/105; iphone-duo 6/18. Correct rule: R-AUD-02 - onset locking is a per-film creative choice;
report the ratio, never the universal.

CE-03 "The font is SF Pro"

Falsified by: method limit - fonts cannot be authoritatively named from decoded 960x540
frames; verification banned family-name claims across films 9-12. Correct rule: R-TYP-05 -
describe weight/case/scale; mark family names INFERRED.

[PDF page 131]
CE-04 "In-shot color change = hue animation or a grade cut"

Falsified by: macbook-neo closed_profile_dim slow-dim beat (pack-verified); 0/12 films cycle
hue. (An earlier precise ramp claim 'f03669-91, 208->175' was not found in the pack -
withdrawn 2026-11-18.) Correct rule: R-COL-02/03 - change comes from motion, blocking,
content, material, and slow ramps.

CE-05 "All films lock cuts to music onsets"

Falsified by the spread in CE-02 plus iphone-17e (224 onsets at regular 0.25-0.26s spacing =
rhythmic bed, but card timing is typographic, not onset-locked per card). Correct rule: R-AUD-
02; also R-AUD-01 (onsets + VTT only, no listening).

CE-06 "9:41 appears in every Apple film"

Falsified by: apple-homeview - zero 9:41 sightings; story-diegetic clocks run 7:03 -> 7:30. Also
iphone-17e (zero 9:41; story clocks 7:00 alarm / iMessage 2:30 PM / 2:57 status / 3:28 lock /
6:31 status, native-verified 2026-11-18) and ipad-air (zero 9:41; status bar '1:20 PM, Mon Mar
2' f730+, pack-observed). Correct rule: R-SIG-01 - 9:41 is strong (6/12 verified present (duo
20; neo 6; air 4 lock screens f1000/1667/1690/1955 + 2 CGI hero f3753/f3780; 18-pro 2; mini
1 status bar f1155+; macbook-air menu-bar clock 'Wed Apr 1 9:41 AM' in screen content
f162/f173-176/f514/f602-621), 6/12 checked with zero 9:41 (sweep 2026-11-18): 3/12 carry
story-time clocks instead (apple-homeview 7:03->7:30; iphone-17e native-verified from
recovered official media: 7:00 StandBy alarm f1415, 6:31 status f1392 w/ 'Mar 2-Apr 1, 2026',
3:28 lock f1378/f1382 w/ date 'Wed Apr 1' soft-focus, 2:57 status f1334, iMessage 'Today 2:30
PM' f1315, Fitness+ ':25'/'05:30' f453, wall-clock time-lapse ~12:05->~12:40 f476+, voice-
memo '0:03'; ipad-air status bar '1:20 PM, Mon Mar 2' f730+, pack-observed, not native re-
verified), 3/12 no clocks in pack OCR/observed records (mac-mini, airpods, mac-studio -
records-level check at 960x540 analysis decode, not native sweeps); Dated reads are 'Wed
Apr 1' except iphone-air's CGI hero, which reads 'Tue Apr 1'.) but verify per film, never
assume.

CE-07 "A black frame means a cut"

Falsified by: iphone-duo's verified in-shot dissolve SWAP f5278-5279 (not a cut) and black-
frame-adjacent cut f3740 vs iphone-17e one-frame black beats with hard resumes (cuts,
carried forward, unverified). The earlier '5 duo black beats' claim was withdrawn 2026-11-18.
Correct rule: R-TR-06 - the resume edge, not the black frame, decides the species.

CE-08 "Boundary detectors catch every cut"

Falsified by: iphone-duo f4102, f4570, f5383 below BOTH metric thresholds; f3740 pair-missed
but SSIM-caught; macbook-neo f5064 below pair threshold; JPEG-noise false snap; airpods 3
visually-found metric-missed cuts (f462, f1032, f1078, pack-verified); mac-studio f190 evaded
both thresholds (dark-on-dark, pack-verified); iphone-18-pro 9 boundaries at/below pair
threshold, 3 missed by BOTH metrics (226, 2197, 3697, pack-verified). Correct rule: R-MET-01
- sheet observation + sub-threshold event documentation + both-ways exceedance check.

CE-09 "In-shot UI/screen change = cut"

Falsified by: routine page curls, window drags, app switches inside held device shots
(macbook-air, apple-homeview). Correct rule: R-UI-05 - content motion is not a boundary.

[PDF page 132]
CE-10 "Coverage can be declared complete"

Falsified by: standing limitation - coverage.json stays complete:false for every film; CGI labels
INFERRED; 960x540 is decoded analysis resolution, not delivery resolution; audio is measured,
not listened. Correct rule: carry resolution/no-listening/inferred-label limits into every synthesis
and generation spec.
```
