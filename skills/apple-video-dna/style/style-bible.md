# Style bible (study 3.2)

Source: pp116-119. Verbatim with page markers.

```
[PDF page 116]
3.2 Style bible

Apple film corpus - STYLE BIBLE (Phase 10, v1)

Status: verified 2026-11-18. All 12 films' frame anchors verified against the per-film evidence
packs. Every rule traces to RULES.jsonl. On-screen product names are observed film content
(VARIANT provenance), not verified Apple product facts.

[PDF page 117]
1. Film skeleton

Hook -> claim illustrated by hardware or human proof -> restatement -> restrained end card.
Observed across all 12 films (earlier draft OBSERVED; consistent with all 8 inherited pack
analyses checked this pass). Each film makes claims land visually: the proof is shown, not told.
Restraint at the end: static or gently pulsing end card with legal fine print, no call-to-action
shout.

2. Cut rhythm is a per-film choice, not a house rule

The corpus spans 1 cut in 37.9s (mac-mini, pack-verified) to 127 boundaries in 172.4s (iphone-
18-pro, pack-verified) to 4 cuts in 221.7s (macbook-neo). iphone-17e: 84 shots in 67.9s, 83
detected cuts, median shot ~0.6s (0.584s measured from v3 shots.json, independent
verification). NEVER claim "Apple cuts fast" or "Apple cuts on beats" as a universal. Pick
rhythm per intent: fast montage for comedy/energy, held take with in-shot transformation for
premium reveal. (rules R-RHY-01, R-RHY-02; counterexample CE-01, CE-02)

3. Typography

      Word-by-word builds with hierarchical scale: qualifiers small, numerals/keywords giant
      (mac-studio f00056/f00091, hard 1-frame card advances).
      Word-card cut openings (iphone-17e first 3.5s: A / WHOLE / LOT / FOR / A / LOT / LESS).
      Build-and-teardown: assemble a sentence word by word, then deconstruct in reverse
      (airpods-pro).
      Text passes through the product as transformation (airpods 'Hola'->'Hello').
      Letter-by-letter entrance with motion blur on end card (iphone-duo f5320-5328).
      In-scene feature captions slide/fade within the shot and never mark a cut (apple-
      homeview).
      Fonts CANNOT be authoritatively named from decoded frames; letterforms consistent
      with Apple's SF family but any 'SF Pro' claim is INFERRED. Sentence case, heavy white
      type on black, 2-4 words per beat. (rules R-TYP-01..05; counterexample CE-03)

4. UI presentation

      Screen-as-scene rhythm: cut to a device screen, let content animate in-shot, cut back
      out.
      Isolated UI on black, color-keyed to the film's accent system (iphone-18-pro stylized
      editor scenes, mac-studio code/node/timeline vignettes S18/S20/S22, pack-verified).
      UI stays anchored to the device: cards expand from the phone's own top edge (iphone-
      18-pro f00738); camera UI shown in hand, then the result fills frame (input -> active
      state -> result at larger scale; iphone-duo f3459-3804).
      Content-bridge: fullscreen content becomes the same content on a device screen and
      back (macbook-air 5 content handoffs f109/276/359/397/901 - boundary frames
      f110/277/360/398/902 - verified; ipad-air balloons match-cut reveal f730, pack-verified).
      REQUIRES pre/post content match: bboxes measured at 960x540 with +-20px tolerance
      (film-2 closure, verified) or the illusion breaks.
      In-shot screen-content changes (page curls, window drags, app switches) are routine
      and NOT cuts. (rules R-UI-01..05)

5. Motion and transitions (taxonomy, all anchors pixel/strip-verified)

      Blur-masked 1-frame swap: content changes during a single motion-blur frame

[PDF page 118]
      (macbook-neo x6 f57/66/77/2531/2560/2621; iphone-18-pro instant color-variant swap
      boundaries f4031/4039/4047/4055, pack-verified).
      Discrete 1-frame swap on a static frame (macbook-neo finale f5064/5074/5082; f5064
      BELOW pair threshold).
      Match cut (iphone-18-pro f2045->2046, pack-verified; mac-mini f857 logo anchor, pack-
      verified; ipad-air concealed match-on-action through flare f555, pack-verified.
      Flare-masked match-on-action (ipad-air f555).
      Morph chain replacing cutting (mac-mini 37.9s single-cut film, pack-verified 909 frames
      1 cut f857; ipad-mini 9 seamless transitions incl. 4 match-morphs f516/811/1086/1340,
      verified; iphone-18-pro X-ray->chassis morph span ~f1237-1253 with boundary f1254 +
      69-frame chip-label morph S19 [781,850), verified).
      Rotation-continuity: several shots presented rotated within the 16:9 frame (ipad-air
      90deg f103/f573, 180deg f912/f940/f1195/f1273, pack-verified).
      Black beats: hard edges into black (iphone-duo uses 5 with multi-frame fade-in resumes
      = dissolves, not cuts; iphone-17e one-frame black beats with hard resumes = cuts).
      Single-frame flash insert (mac-studio f79 underside-emboss flash between type cards,
      pack-verified ; iphone-duo f4109-4111 in-shot capture flash). Note: iphone-18-pro f3697
      is a black beat, not a flash.
      Punch reframes banked as boundaries (iphone-air f279/839/862).
      Physical product transformation as transition: fold/unfold/posture swaps (iphone-duo
      f322-336, f2275-2293, f5194+). (rules R-TR-01..09)

6. Color and light

      Grade resets at cut boundaries, stable within shots; each film owns an accent system
      (macbook-neo colorways; mac-studio purple/copper/teal; airpods near-white with
      chromatic ring edges).
      Within-shot change comes from motion, blocking, screen content, material reveals and
      slow grade ramps - NOT hue cycling. No film cycles hue frame by frame. Macbook-neo
      has a pack-verified closed_profile_dim beat (slow in-shot dim); the specific earlier claim
      'luminance 208->175 over f03669-91, 22 sub-threshold pairs' was NOT found in the
      pack and is downgraded to candidate (R-COL-02).
      Lighting as narrative: iphone-duo stand-clock beat runs a full day-night cycle (bright
      yellow face -> dim -> red night-mode -> restore, f5066-5144). (rules R-COL-01..03;
      counterexample CE-04)

7. Audio-sync limits (standing)

No listening route anywhere: audio = measured onsets (10ms RMS windows) + official Apple
VTT only. Onset counts, ALL pack-verified 2026-11-18: mac-mini 75, macbook-air 94, airpods
69, ipad-air 278, iphone-17e 224, ipad-mini 194, mac-studio 247, iphone-18-pro 602, iphone-
air 234, apple-homeview 273, macbook-neo 257, iphone-duo 335. (earlier draft appendix
conflicts resolved to packs: 520->273, 489->234, 386->257, 142->94, 87->247.) iphone-17e
onset spacing ~0.25-0.29s, median 0.27s (rhythmic bed, independent verification). Cut-to-
onset within 100ms, pack-verified: iphone-18-pro 90/127, mac-studio 42/54, iphone-17e 56/83,
ipad-mini 14/21, iphone-air 16/40, apple-homeview 32/105, iphone-duo 6/18, macbook-neo 0/4
hard cuts. mba/airpods/mac-mini/ipad-air cut-onset ratios not computed in packs. Both onset-
locked and non-locked films exist; never promise beat-locked cuts as 'the Apple way'. Music
credits from captions: 'Stampede' Genesis Owusu (18-pro), 'Lambent Rag' Clark (air), 'Are You
Gonna Find It' Thandii (mini), 'Presto' Hark Madley (neo). (rules R-AUD-01..02; counterexample
CE-05)

[PDF page 119]
8. End cards and titles

      Type-on title (macbook-neo f5105-5109, pack-verified) optionally followed by a physical-
      hand erasure gag (f5161-5184, pack-verified).
      Static product wordmark + legal fine print, held to last frame (iphone-18-pro f4077-
      4133; iphone-duo f5321+ and logo card f5383+).
      Legal lines are verbatim-precise including punctuation state (mac-studio: no trailing
      period).
      iphone-duo dates the product: 'Pre-order 10.16. Available 10.23.' inside legal, identical
      across 3 cards. (rules R-END-01..03)

9. Clock signature

9:41 is a strong-but-not-universal signature. Pack-verified present: iphone-18-pro (2 sightings:
lock screen S16 [693,756), pink phone wakes in assembly finale S123), macbook-neo (6
sightings, all 'Wed Apr 1'), iphone-duo (20 verified sightings; lock-screen sightings all carry
'Wed Apr 1'), ipad-mini (status bar '9:41 AM Wed Apr 1' f1155+), iphone-air (4 lock screens
f1000/1667/1690/1955 + 2 CGI hero f3753/f3780, hero dated 'Tue Apr 1'), macbook-air (menu-
bar clock 'Wed Apr 1 9:41 AM' in screen content, f162/f173-176/f514/f602-621). ABSENT:
apple-homeview (story-time clocks 7:03->7:30). Prevalence 6/12 verified present (duo 20; neo
6; air 4 lock screens f1000/1667/1690/1955 + 2 CGI hero f3753/f3780; 18-pro 2; mini 1 status
bar f1155+; macbook-air menu-bar clock 'Wed Apr 1 9:41 AM' in screen content f162/f173-
176/f514/f602-621), 6/12 checked with zero 9:41 (sweep 2026-11-18): 3/12 carry story-time
clocks instead (apple-homeview 7:03->7:30; iphone-17e native-verified from recovered official
media: 7:00 StandBy alarm f1415, 6:31 status f1392 w/ 'Mar 2-Apr 1, 2026', 3:28 lock
f1378/f1382 w/ date 'Wed Apr 1' soft-focus, 2:57 status f1334, iMessage 'Today 2:30 PM'
f1315, Fitness+ ':25'/'05:30' f453, wall-clock time-lapse ~12:05->~12:40 f476+, voice-memo
'0:03'; ipad-air status bar '1:20 PM, Mon Mar 2' f730+, pack-observed, not native re-verified),
3/12 no clocks in pack OCR/observed records (mac-mini, airpods, mac-studio - records-level
check at 960x540 analysis decode, not native sweeps). Dated reads are 'Wed Apr 1' except
iphone-air's CGI hero, which reads 'Tue Apr 1'. Verify per film; never assume. (rule R-SIG-01;
counterexample CE-06)

10. Search by desired outcome

      Introduce a hero product: held white-void take + physical rotation + in-shot colorway
      swaps (R-TR-01/02, R-RHY-02).
      Reveal a UI feature: in-hand input -> active state -> fullscreen result (R-UI-03); isolated
      UI on black keyed to accent (R-UI-02).
      Make color pop: stable grade + accent system, change via material/light not hue cycling
      (R-COL-01/03).
      Sound-led transition: onset proximity is a choice, see R-AUD-02; caption-verified sound
      gags exist ([KNOCKS] synced to knock demos, macbook-neo f262+/f2719+).
      Quiet end card: static wordmark + legal fade-in, gentle brightness pulse (R-END-02).
      Premium lighting: single-source soft key in white void; slow grade ramps within the take
      (R-COL-02).
```
