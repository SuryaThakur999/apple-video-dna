# Atomic rules (study 3.3)

Source: pp119-128. 33 rules.

## Index

| Rule | Page |
|---|---|
| R-RHY-01 | p119 |
| R-RHY-02 | p120 |
| R-TYP-01 | p120 |
| R-TYP-02 | p120 |
| R-TYP-03 | p120 |
| R-TYP-04 | p121 |
| R-TYP-05 | p121 |
| R-UI-01 | p121 |
| R-UI-02 | p121 |
| R-UI-03 | p122 |
| R-UI-04 | p122 |
| R-UI-05 | p122 |
| R-TR-01 | p122 |
| R-TR-02 | p123 |
| R-TR-03 | p123 |
| R-TR-04 | p123 |
| R-TR-05 | p123 |
| R-TR-06 | p124 |
| R-TR-07 | p124 |
| R-TR-08 | p124 |
| R-TR-09 | p124 |
| R-COL-01 | p125 |
| R-COL-02 | p125 |
| R-COL-03 | p125 |
| R-COL-04 | p125 |
| R-AUD-01 | p126 |
| R-AUD-02 | p126 |
| R-END-01 | p126 |
| R-END-02 | p126 |
| R-END-03 | p127 |
| R-SIG-01 | p127 |
| R-STR-01 | p127 |
| R-MET-01 | p128 |

## Full text (verbatim)

```
[PDF page 119]
3.3 Rules (atomic, cited)

R-RHY-01 - Cut rhythm is chosen per film, spanning 1 cut/38s to 127
boundaries/172s; rhythm encodes intent

[PDF page 120]
    Category: structure/rhythm; kind: observation; confidence: high; transferability: high
    Trigger: choosing pacing for a new film
    Recipe: match rhythm to intent: fast card montage for energy/comedy (iphone-17e
    median shot ~0.6s, 0.584 measured from v3 shots.json), held take with in-shot
    transformation for premium reveal (mac-mini 1 cut/37.9s, macbook-neo 4 cuts/221.7s)
    Source refs: packs: mac-mini 1 cut/37.9s; macbook-neo 4 cuts/221.7s; iphone-18-pro
    127 boundaries/172.4s; iphone-17e 84 shots/67.9s (all pack-verified 2026-11-18)
    Prevalence: 12/12 (each film picks one regime); counterexamples: CE-01, CE-02
    Verification: partial: films 9-12 anchors pack-verified 2026-11-18; films 1-8 anchors
    pack-verified 2026-11-18

R-RHY-02 - In-shot transformation replaces cutting for premium reveals

    Category: structure/rhythm; kind: observation; confidence: high; transferability: high
    Trigger: hero product reveal
    Recipe: hold the take; transform content via physical swap, morph, or UI animation
    inside the shot; cut only for scene/energy change
    Source refs: macbook-neo in-shot blur-masked colorway swaps + morph chain; iphone-
    duo posture swaps f322-336/f2275-2293/f5194+; mac-mini 38s morph chain via earlier
    draft; apple-homeview in-shot captions
    Prevalence: 4/12 primary (neo, mini, homeview, duo); present elsewhere as accent;
    counterexamples:
    Verification: partial: films 9-12 anchors pack-verified 2026-11-18; films 1-8 anchors
    pack-verified 2026-11-18

R-TYP-01 - Word-by-word builds with hierarchical scale: qualifiers small,
numerals/keywords giant

    Category: typography; kind: observation; confidence: high; transferability: high
    Trigger: spec or claim card sequence
    Recipe: advance word cards 1 frame at a time (hard 1-frame advances observed); scale
    the numeral or keyword 3-6x the qualifier; sentence case, heavy weight
    Source refs: mac-studio word volleys + spec-stack builds f1579-1603, 'MORE' f1534
    (pack-verified; earlier f00056/f00091 anchors not verified, dropped); iphone-17e word-
    card montage 84 shots/67.9s (pack-verified)
    Prevalence: 3/12; counterexamples:
    Verification: pack-verified 2026-11-18 (films 1-8 packs via independent verification)

R-TYP-02 - Build-and-teardown: sentence assembled word by word, then
deconstructed in reverse

    Category: typography; kind: observation; confidence: medium; transferability: medium
    Trigger: closing or thesis statement
    Recipe: assemble words in reading order; teardown reverses the build path
    Source refs: airpods 'Hola'->gradient 'Hello' typographic translation f864-958 (pack-
    verified; demonstrated typographically, never with speech)
    Prevalence: 1/12 primary; counterexamples:
    Verification: pack-verified 2026-11-18 (films 1-8 packs via independent verification)

R-TYP-03 - In-scene feature captions slide/fade within the shot and
never mark a cut

[PDF page 121]
    Category: typography; kind: observation; confidence: high; transferability: high
    Trigger: feature callout during live-action or product shot
    Recipe: caption enters with slide+fade inside the shot, holds, exits in-shot; boundary
    metrics stay flat
    Source refs: apple-homeview pack (captions in-shot); iphone-duo feature captions
    f0480/f1390/f2132/f2187/f2503/f3256/f5093
    Prevalence: 3/12; counterexamples:
    Verification: partial: films 9-12 anchors pack-verified 2026-11-18; films 1-8 anchors
    pack-verified 2026-11-18

R-TYP-04 - End-card entrance claimed as letter-by-letter with motion
blur is UNVERIFIED; pack records a wipe-in (duo f5321+ wordmark,
f5323+ legal)

    Category: typography; kind: inference - UNVERIFIED candidate; confidence: low;
    transferability: medium
    Trigger: end-card title build
    Recipe: do not bank a letter-by-letter build without strip/crop evidence; verified duo
    behavior: end card wipes in f5321+, legal appears f5323+, then holds static
    Source refs: iphone-duo passa-log pa221 f5321+/f5323+ (wipe-in, verified); letter-by-
    letter claim downgraded 2026-11-18
    Prevalence: 1/12; counterexamples:
    Verification: UNVERIFIED candidate - do not use in generation spec

R-TYP-05 - Fonts cannot be authoritatively named from decoded frames;
claims of SF Pro are inferred

    Category: typography; kind: observation (of limit); confidence: high; transferability: high
    Trigger: any font claim
    Recipe: describe weight/case/scale only; mark any family name INFERRED; sentence
    case, 2-4 words per beat is the safe observable
    Source refs: verification correction films 9-12 (font naming banned)
    Prevalence: 12/12 (method rule); counterexamples: CE-03
    Verification: pack-verified 2026-11-18 (films 9-12)

R-UI-01 - Screen-as-scene rhythm: cut to device screen, let content
animate in-shot, cut back out

    Category: ui; kind: observation; confidence: high; transferability: high
    Trigger: UI demo beat
    Recipe: cut in on device; hold while screen content animates (drags, curls, app switches
    are NOT cuts); cut out
    Source refs: macbook-air f109/276/359/397/901 via earlier draft; iphone-duo shots with
    in-shot UI
    Prevalence: 6/12; counterexamples:
    Verification: partial: films 9-12 anchors pack-verified 2026-11-18; films 1-8 anchors
    pack-verified 2026-11-18

R-UI-02 - Isolated UI on black, color-keyed to the film accent system

    Category: ui; kind: observation; confidence: high; transferability: high
    Trigger: feature walkthrough needing focus

[PDF page 122]
    Recipe: drop environment; float UI on black; tint edges/highlights with film accent
    (purple/copper/teal mac-studio; near-white airpods)
    Source refs: mac-studio stylized UI vignettes S18/S20/S22 (pack-verified); iphone-18-pro
    stylized editor scenes (pack-verified generally; Cinematic-editor specifics not re-verified)
    Prevalence: 3/12; counterexamples:
    Verification: pack-verified 2026-11-18 (films 1-8 packs via independent verification)

R-UI-03 - Camera UI shown in hand, then the captured result fills frame
(input -> active state -> result at larger scale)

    Category: ui; kind: observation; confidence: high; transferability: high
    Trigger: camera/capture feature beat
    Recipe: show in-hand camera UI with control state; transition to the just-captured
    photo/video at full frame; anchor UI cards to the device edge
    Source refs: iphone-duo rear-cam sequence bounded by hard cuts f3459/f3804 (pack-
    verified)
    Prevalence: 3/12; counterexamples:
    Verification: partial: films 9-12 anchors pack-verified 2026-11-18; films 1-8 anchors
    pack-verified 2026-11-18

R-UI-04 - Content-bridge: fullscreen content becomes the same content
on a device screen and back

    Category: ui; kind: observation; confidence: high; transferability: high
    Trigger: handoff between world and device
    Recipe: match content position across the boundary: bboxes measured at 960x540 with
    +-20px tolerance (film-2 closure, verified); identical content pre/post is mandatory
    Source refs: macbook-air content handoffs f109/276/359/397/901 (verified; boundary
    frames f110/277/360/398/902); ipad-air balloons match-cut reveal f730 (pack-verified)
    Prevalence: 3/12; counterexamples:
    Verification: pack-verified 2026-11-18 (films 1-8 packs via independent verification)

R-UI-05 - In-shot screen-content changes (page curls, window drags, app
switches) are routine and not cuts

    Category: ui; kind: observation; confidence: high; transferability: high
    Trigger: classifying boundaries
    Recipe: treat UI animation inside a held device shot as content motion, not a cut; only
    bank a cut on scene change
    Source refs: macbook-air via earlier draft; apple-homeview pack
    Prevalence: 5/12; counterexamples:
    Verification: partial: films 9-12 anchors pack-verified 2026-11-18; films 1-8 anchors
    pack-verified 2026-11-18

R-TR-01 - Blur-masked 1-frame swap: content changes during a single
motion-blur frame

    Category: transitions; kind: observation; confidence: high; transferability: high
    Trigger: colorway/content swap on held product take
    Recipe: inject one heavy motion-blur frame; swap content inside it; adjacent frames
    read as continuous motion
    Source refs: macbook-neo x6 (f57/66/77/2531/2560/2621); iphone-18-pro instant color-

[PDF page 123]
    variant swap boundaries f4031/4039/4047/4055 (pack-verified)
    Prevalence: 2/12 primary; counterexamples:
    Verification: partial: films 9-12 anchors pack-verified 2026-11-18; films 1-8 anchors
    pack-verified 2026-11-18

R-TR-02 - Discrete 1-frame swap on a static frame can fall below pair-
detection thresholds

    Category: transitions; kind: observation; confidence: high; transferability: medium
    Trigger: static-frame content swap
    Recipe: swap on a held frame; verify with exceedance-vs-ledger both-ways check since
    pair metrics can miss it (neo f5064)
    Source refs: macbook-neo f5064/5074/5082 finale swaps
    Prevalence: 1/12 observed; counterexamples:
    Verification: partial: films 9-12 anchors pack-verified 2026-11-18; films 1-8 anchors
    pack-verified 2026-11-18

R-TR-03 - Match cut: shape/motion carries across a scene change

    Category: transitions; kind: observation; confidence: high; transferability: high
    Trigger: scene change that must feel inevitable
    Recipe: align shape, position and motion vector across the boundary (lens beam-
    >canyon shaft 18-pro f2046; logo anchor mac-mini f857)
    Source refs: iphone-18-pro f2045->2046 (pack-verified); mac-mini f857 logo anchor
    (pack-verified); ipad-air f555 concealed match-on-action through flare (pack-verified)
    Prevalence: 3/12; counterexamples:
    Verification: pack-verified 2026-11-18 (films 1-8 packs via independent verification)

R-TR-04 - Morph chain replaces cutting for continuous reveal

    Category: transitions; kind: observation; confidence: high; transferability: medium
    Trigger: world-joining or X-ray transformation
    Recipe: interpolate over 10-20 frames between matched states (mini world-joins
    f516/811/1086/1340; 18-pro X-ray->chassis ~f1237-1253; mac-mini 38s chain)
    Source refs: ipad-mini 4 match-morphs (completion frames): cup->ocean ~f516;
    lantern->living room span ~f807-810 completes ~f811; creature->sand first full canyon
    ~f1086; mosaic->city ~f1333-1340 (story_beats.json, verification); iphone-18-pro X-ray-
    >chassis morph span ~f1237-1253 with boundary f1254 + 69-frame chip-label morph
    S19 [781,850) (verified); mac-mini 909-frame single-cut film (pack-verified)
    Prevalence: 3/12; counterexamples:
    Verification: pack-verified 2026-11-18 (films 1-8 packs via independent verification)

R-TR-05 - Rotated-shot presentation: shots presented rotated within the
16:9 frame as a device-story device

    Category: transitions; kind: observation; confidence: high; transferability: high
    Trigger: reframe during a camera move
    Recipe: present select shots rotated 90/180deg inside the 16:9 frame where the device
    story motivates it (ipad-air verified set)
    Source refs: ipad-air rotated-shot presentation: 90deg f103/f573, 180deg
    f912/f940/f1195/f1273 (pack-verified)
    Prevalence: 1/12 observed; counterexamples:

[PDF page 124]
    Verification: pack-verified 2026-11-18 (films 1-8 packs via independent verification);
    note: earlier work claim 'rotation-continuity cuts' (earlier draft) retired as unverified -
    rule redefined to pack-verified rotated-shot presentation (verification D2)

R-TR-06 - Black beats split into two species: hard-edge one-frame black
= cut; multi-frame fade resume = dissolve. NOTE: 18-pro f3697 belongs
to this rule (black beat), not to flash inserts.

    Category: transitions; kind: observation; confidence: high; transferability: high
    Trigger: black transition
    Recipe: check the resume edge: 1-frame hard resume banks as cut boundary (iphone-
    17e); multi-frame fade-in is a dissolve and does NOT bank as a cut (iphone-duo 5 black
    beats)
    Source refs: iphone-17e one-frame black beats f633/694/704/714 with hard resumes,
    banked as cuts (verified); iphone-18-pro single-frame black beat f3697 (own shot S116,
    sub-threshold, viewing-caught; independent verification reclassified from flash to black
    beat); iphone-duo dissolve SWAP f5278-5279 + black-frame-adjacent cut f3740 (pack-
    verified)
    Prevalence: 2/12; counterexamples:
    Verification: partial: duo examples pack-verified (dissolve SWAP + black-adjacent cut);
    17e species carried forward, unverified; withdrawn 5-black-beats claim removed

R-TR-07 - Single-frame flash insert as accent

    Category: transitions; kind: observation; confidence: high; transferability: high
    Trigger: punctuation on a reveal or gag
    Recipe: insert exactly one flash frame (mac-studio f79; 18-pro f3697); flashes inside a
    shot are not cuts
    Source refs: mac-studio f79 single-frame underside-emboss flash between type cards
    (pack-verified, ; iphone-duo f4109-4111 in-shot capture flash (pack-verified); NOTE: 18-
    pro f3697 removed from this rule by independent verification - it is a black beat (R-TR-
    06), not a flash
    Prevalence: 3/12; counterexamples:
    Verification: pack-verified 2026-11-18 (films 1-8 packs via independent verification)

R-TR-08 - Punch reframes can be banked as boundaries when they
reframe the scene

    Category: transitions; kind: observation; confidence: high; transferability: medium
    Trigger: same-scene scale change
    Recipe: bank a boundary when the punch changes framing materially (iphone-air
    f279/839/862); verify against strips to avoid false cuts from metric noise
    Source refs: iphone-air f279/839/862 pack
    Prevalence: 1/12 observed; counterexamples:
    Verification: partial: films 9-12 anchors pack-verified 2026-11-18; films 1-8 anchors
    pack-verified 2026-11-18

R-TR-09 - Physical product transformation (fold/unfold/posture swap) as
transition

    Category: transitions; kind: observation; confidence: medium; transferability: medium
    Trigger: form-factor demo

[PDF page 125]
    Recipe: transform the object in-shot across 10-20 frames; posture swaps read as
    product capability, not edit (duo f322-336, f2275-2293, f5194+)
    Source refs: iphone-duo f322-336/f2275-2293/f5194+
    Prevalence: 1/12; counterexamples:
    Verification: pack-verified 2026-11-18 (films 9-12)

R-COL-01 - Grade resets at cut boundaries, stable within shots; each film
owns an accent system

    Category: color; kind: observation; confidence: high; transferability: high
    Trigger: grading a new film
    Recipe: hold grade constant within a shot; reset at boundaries; pick 2-3 accents per film
    (neo colorways; studio purple/copper/teal; airpods near-white)
    Source refs: earlier draft color section; mac-studio/macbook-neo/airpods packs via
    earlier draft
    Prevalence: 8/12; counterexamples:
    Verification: partial: films 9-12 anchors pack-verified 2026-11-18; films 1-8 anchors
    pack-verified 2026-11-18

R-COL-02 - Within-shot change comes from motion, blocking, screen
content, material reveals and slow grade ramps; slow ramps can sit
below detection thresholds

    Category: color; kind: observation; confidence: high; transferability: high
    Trigger: in-shot mood shift
    Recipe: ramp luminance slowly (neo background 208->175 over f03669-91, every pair
    sub-threshold); use material/light reveals instead of grade jumps
    Source refs: macbook-neo closed_profile_dim beat (pack-verified existence); specific
    claim "luminance 208->175 over f03669-91, 22 frames" NOT found in pack -
    downgraded to candidate 2026-11-18; earlier draft color section (carried forward,
    unverified)
    Prevalence: 4/12; counterexamples: CE-04
    Verification: partial: slow-ramp mechanism attested (closed_profile_dim beat); exact
    frame span/values UNVERIFIED candidate

R-COL-03 - No hue cycling anywhere in the corpus

    Category: color; kind: observation; confidence: high; transferability: high
    Trigger: temptation to animate hue
    Recipe: do not cycle hue frame by frame; color change happens via material, light, or
    content swap
    Source refs: earlier draft color section (12/12 absence)
    Prevalence: 0/12 exhibit it; counterexamples:
    Verification: partial: films 9-12 anchors pack-verified 2026-11-18; films 1-8 anchors
    pack-verified 2026-11-18

R-COL-04 - Lighting as narrative: a full day-night cycle inside one
product beat

    Category: color; kind: observation; confidence: medium; transferability: medium
    Trigger: ambient/standby feature story
    Recipe: run bright -> dim -> night-mode color shift -> restore inside the held shot (duo

[PDF page 126]
    stand clock f5066-5144: yellow face, dim, red night mode, restore)
    Source refs: iphone-duo f5066-5144
    Prevalence: 1/12; counterexamples:
    Verification: pack-verified 2026-11-18 (films 9-12)

R-AUD-01 - Audio claims limited to measured onsets (10ms RMS) +
official Apple VTT; no listening route exists

    Category: audio-sync; kind: observation (of limit); confidence: high; transferability: high
    Trigger: any audio claim
    Recipe: report onset counts and VTT-verified text only; never describe timbre, mix, or
    subjective sound; music credits from captions
    Source refs: films 9-12 pack audio provenance notes; earlier draft audio section
    Prevalence: 12/12 (method rule); counterexamples:
    Verification: pack-verified 2026-11-18 (films 9-12)

R-AUD-02 - Cut-to-onset locking varies by film and is a creative choice,
not a house rule

    Category: audio-sync; kind: observation; confidence: high; transferability: high
    Trigger: deciding whether to cut on beats
    Recipe: choose per intent (all pack-verified 2026-11-18): 18-pro 90/127; mac-studio
    42/54; 17e 56/83; mini 14/21; air 16/40; homeview 32/105; duo 6/18; neo 0/4 hard cuts.
    17e onset spacing median 0.27s.
    Source refs: earlier draft audio-sync table; films 9-12 audio-onsets.json
    Prevalence: 12/12 measured; counterexamples: CE-05
    Verification: partial: films 9-12 anchors pack-verified 2026-11-18; films 1-8 anchors
    pack-verified 2026-11-18

R-END-01 - Restrained end card: static or gently pulsing wordmark with
legal fine print, held to last frame

    Category: end-cards; kind: observation; confidence: high; transferability: high
    Trigger: film ending
    Recipe: static product wordmark; legal in small type; optional slow brightness pulse; no
    shout CTA
    Source refs: iphone-18-pro end card S128 (pack-verified); iphone-duo f5321+/f5383+
    (pack-verified); mac-studio quiet logo end card w/ one legal line (pack-verified)
    Prevalence: 10/12; counterexamples:
    Verification: partial: films 9-12 anchors pack-verified 2026-11-18; films 1-8 anchors
    pack-verified 2026-11-18

R-END-02 - Legal lines are verbatim-precise including punctuation state

    Category: end-cards; kind: observation; confidence: high; transferability: high
    Trigger: reproducing legal text
    Recipe: capture legal exactly (mac-studio: no trailing period); keep text verbatim-stable
    across repeated cards (duo identical legal across 3 cards)
    Source refs: mac-studio legal line verified with NO trailing period (film-7 v2 closure,
    verified); iphone-duo identical legal across 3 cards (pack-verified)
    Prevalence: 2/12 measured; counterexamples:
    Verification: partial: films 9-12 anchors pack-verified 2026-11-18; films 1-8 anchors

[PDF page 127]
    pack-verified 2026-11-18

R-END-03 - Title cards may use playful destruction after the type-on
(hand erasure gag)

    Category: end-cards; kind: observation; confidence: high; transferability: low
    Trigger: playful film ending
    Recipe: type-on title (neo f5105-5109), then physical-hand erasure (f5161+)
    Source refs: macbook-neo f5105-5109/f5161+
    Prevalence: 1/12; counterexamples:
    Verification: pack-verified 2026-11-18 (films 1-8 packs via independent verification)

R-SIG-01 - 9:41 clock is strong but not universal; verify per film

    Category: signature; kind: observation; confidence: high (for the rule itself);
    transferability: high
    Trigger: any clock or lock-screen render
    Recipe: render 9:41 only after verifying the film's own convention; homeview uses story-
    time clocks (7:03->7:30); neo and duo pair 9:41 with 'Wed Apr 1'
    Source refs: iphone-18-pro S16 [693,756) + S123 (pack-verified); macbook-neo 6
    sightings (pack-verified); iphone-duo 20 sightings (pack-verified); ipad-mini status bar
    '9:41 AM Wed Apr 1' f1155+ (pack-verified, verification); iphone-air 4 lock screens
    f1000/1667/1690/1955 + 2 CGI hero f3753/f3780 'Tue Apr 1' (pack-verified); macbook-
    air menu-bar 'Wed Apr 1 9:41 AM' f162/f173-176/f514/f602-621 (pack-observed); apple-
    homeview 0 (pack-verified)
    Prevalence: 6/12 verified present (duo 20; neo 6; air 4 lock screens
    f1000/1667/1690/1955 + 2 CGI hero f3753/f3780; 18-pro 2; mini 1 status bar f1155+;
    macbook-air menu-bar clock 'Wed Apr 1 9:41 AM' in screen content f162/f173-
    176/f514/f602-621), 6/12 checked with zero 9:41 (sweep 2026-11-18): 3/12 carry story-
    time clocks instead (apple-homeview 7:03->7:30; iphone-17e native-verified from
    recovered official media: 7:00 StandBy alarm f1415, 6:31 status f1392 w/ 'Mar 2-Apr 1,
    2026', 3:28 lock f1378/f1382 w/ date 'Wed Apr 1' soft-focus, 2:57 status f1334, iMessage
    'Today 2:30 PM' f1315, Fitness+ ':25'/'05:30' f453, wall-clock time-lapse ~12:05-
    >~12:40 f476+, voice-memo '0:03'; ipad-air status bar '1:20 PM, Mon Mar 2' f730+,
    pack-observed, not native re-verified), 3/12 no clocks in pack OCR/observed records
    (mac-mini, airpods, mac-studio - records-level check at 960x540 analysis decode, not
    native sweeps). Dated reads are 'Wed Apr 1' except iphone-air's CGI hero, which reads
    'Tue Apr 1'.; counterexamples: CE-06
    Verification: partial: films 9-12 anchors pack-verified 2026-11-18; films 1-8 anchors
    pack-verified 2026-11-18; clock sweep 2026-11-18 closed 12/12 (17e story clocks
    native-verified f453/f1315/f1334/f1378/f1382/f1392/f1415 from recovered official media;
    1/3/4/7 via pack OCR+observed records, not native sweeps)

R-STR-01 - Hook -> claim illustrated by hardware or human proof ->
restatement -> restrained end card

    Category: structure; kind: observation; confidence: high; transferability: high
    Trigger: overall film architecture
    Recipe: open with the hook in <5s; prove each claim visually; restate; end quietly
    Source refs: earlier draft OBSERVED (all films)
    Prevalence: 12/12; counterexamples:
    Verification: partial: films 9-12 anchors pack-verified 2026-11-18; films 1-8 anchors

[PDF page 128]
      pack-verified 2026-11-18

R-MET-01 - Some real cuts are invisible to both pair and SSIM metrics;
sheet observation + documented sub-threshold events is the control

      Category: method; kind: observation (of method); confidence: high; transferability: high
      Trigger: boundary banking
      Recipe: run exceedance-vs-ledger both-ways check; strip-verify flagged candidates;
      bank only measured discontinuity, label marginal ones candidates
      Source refs: iphone-duo f4102/f4570/f5383 sub-both-thresholds, f3740 pair-missed
      SSIM-caught; Verification lesson (strip-read snap = JPEG noise)
      Prevalence: films 9-12 practice; counterexamples:
      Verification: pack-verified 2026-11-18 (films 9-12)
```
