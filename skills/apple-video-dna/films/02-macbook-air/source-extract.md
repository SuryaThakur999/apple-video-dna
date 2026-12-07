# Source extract: film 2 chapter (pp11-19)

Verbatim from the 168-page study with page markers. Line breaks as extracted.

```
[PDF page 11]
Film 2: MacBook Air

Creative summary and breakdown

Evidence tags: MEASURED = computed from decoded frames/audio; OBSERVED = visually
read at 960x540 decoded analysis resolution; INFERRED = reasoned from the two; UNKNOWN
= not established. Nothing here claims listening, fonts, or production software.

Form

[PDF page 12]
     1080 frames, 23.976 fps CFR, 45.045 s (MEASURED, source.json). 16 confirmed hard
     cuts, 17 shots (MEASURED pair diffs + OBSERVED adjudication of all 86 candidates;
     shots.json).
     Unlike mac-mini (one continuous take), this film is CUT-DRIVEN: fast montage of real-
     world desk setups, screen-recorded UI and motion-graphics title builds, bracketed by a
     bedroom intro and a studio end card.
     Content continuity across cuts (REVISED): 5 of 16 cuts are content handoffs - f109->110
     (THRML shop zoom-into-screen), f276->277 (push-into-screen into the collage), f359-
     >360 (pull-back reveal: fullscreen collage shown to be the laptop screen), f397->398
     ('UP TO 9X' window zoom-into-fullscreen), f901->902 ('Great ideas' document zoom-
     into-fullscreen, caret continuous). 4 cuts are same-scene reframings; 7 are content
     swaps (adjudications.json, anchor rects with tolerances). No mac-mini-f857-style logo
     anchor match cut observed. Prior NEGATIVE claim revoked - high pair diff does not
     disprove content continuity.
     Continuous zooms inside shots (not cuts): push-in f277-281, zoom-out reveal f510,
     menu-bar zoom f602, zoom-out f870, slow drift f902-915 (OBSERVED;
     motion_events.json).

Motion

     Global translation per pair: MEASURED (motion-480.json, FFT phase correlation at
     480x270, translation-only; low-peak translations unreliable on fast screen content, not
     camera-move evidence).
     Camera language OBSERVED: static/settled real-world shots (bedroom, studio); close-
     ups of hands typing/trackpad; rapid push into screen collage; pull-back to real world
     (f360); slow push-in during photo-grid re-layout (f929-960).
     Object events OBSERVED: window drags with page curl (f360-397), Magnetic Mask
     analysis counter (f452-509), zoom-out reveal (f510), title builds (f514-531, f654-683,
     f723-765, f813-853), laptop levitation with detaching shadow and thinness rotation
     (f961-1016), 'with M5' text addition (f1037).

Color and light

     MEASURED aggregates in visual_dna.json (luma at 960x540, color-unmanaged sRGB;
     Lab conversion not color-managed - gap map).
     OBSERVED: warm residential interiors (lamp light, wood) framing cooler sky-blue
     product; saturated screen content (cyan Keynote slide, orange-red 'UP TO 9X',
     green/turquoise volcano footage); white typewriter card mid-film; white title text on the
     end card.

Typography and text claims (OBSERVED on-frame text; font identification
UNKNOWN)

     'THE NEW MACBOOK AIR' (Keynote build f212-225); 'UP TO 9X' + 'FASTER AI
     PERFORMANCE' (f388-441); 'AI Magnetic Analysis' + 0-100% counter (f452-509); 'UP TO
     18 HOURS OF BATTERY LIFE' (f514-531); 'Starting at 16GB of unified memory' (f654-
     683); 'AND 512GB OF STORAGE' (f723-765, OCR-confirmed f745); 'Great ideas / start
     here' typewriter (f813-853, OCR-confirmed); end title 'The new MacBook Air' (f982+) +
     legal line (battery life varies by use and configuration; performance testing against
     specific MacBook Air systems with M1; results approximate; apple.com/macbook-air -
     OBSERVED, fragment OCR-confirmed f990/f1050); 'with M5' added f1037.

[PDF page 13]
      Claims inventory for Phase 8: performance ("UP TO 9X", "FASTER AI PERFORMANCE",
      M5), battery ("UP TO 18 HOURS OF BATTERY LIFE"), memory ("Starting at 16GB of
      unified memory"), storage ("AND 512GB OF STORAGE"), product name/generation ("The
      new MacBook Air" / "with M5").

Audio and AV

      MEASURED only: audio-onsets.json (94 RMS peaks, main16k.wav, 16 kHz, p90 fence -
      sustained music defeats the median+6*MAD fence used on mac-mini; method stated in
      file), av_sync.json (123 visual peaks; numeric nearest-onset deltas; caption-cue
      alignment by timestamp proximity).
      Official VTT captions (transcript.json, source-of-truth words): song identified by caption
      as "Let's Start" by Fela Kuti (5.16-8.421s); [CROWD CHEERING] 24.154-26.049s aligns
      with observed soccer on tv.apple.com; [MESSAGE RECEIVED TONE] 26.049-27.499s
      aligns with observed Messages banner onset f624 (t=25.984s = (624-1)*1001/24000,
      0.065s before cue start). Music content beyond caption descriptions: UNKNOWN (no
      listening).

Phase 8 - master story/behavior questions (verbatim questions, evidence-tagged
answers)

Q1. Audience, product, single core promise, likely desired feeling? Product: the new
MacBook Air with M5 (OBSERVED: end title f982/f1037; 'THE NEW MACBOOK AIR' Keynote
build f212-225; 'M5' chip window f301-310). Core promise (stated): 'Do more faster with M5'
(OBSERVED f293-365) backed by quantified claims: 'UP TO 9X' AI (f388+), 'UP TO 18 HOURS
OF BATTERY LIFE' (f531+), 'Starting at 16GB of unified memory' (f683+), 'AND 512GB OF
STORAGE' (f723+). Audience: INFERRED - creative-prosumer laptop buyers: the demo
workload is a small apparel brand (THRML) spanning design tools, Lightroom, Illustrator,
Keynote, FCP, Motion (creature animation), GarageBand, Messages, Safari/tv.apple.com.
Desired feeling: INFERRED - effortless speed and lightness (the laptop literally floats at f961-
1016).

Q2. First 0-3 seconds? Question/tension? Why watch beyond 3s? f1-77 (0.000-3.170s):
a lived-in bedroom; a silver MacBook lid on a wooden desk; a man leans in (OBSERVED). The
first caption line 'Let's start what we have come into the room to do' (0.08-3.333s,
transcript.json) plays over this approach - caption audio-text identifies intent while the screen
is still closed (withholding the product's screen). Visual tension: the closed lid is about to open.
Cut f78 at 3.212s to an ECU of the eyes raises intimacy exactly at the 3s line (MEASURED cut
+ OBSERVED content). INFERRED: the viewer stays to see what the laptop does.

Q3. Beat-by-beat narrative arc? Hook: bedroom approach f1-77. Premise: a real person at
a real desk, work beginning (ECU eyes f78-90, side-angle desk f91-109). Demonstration
montage: design-tool collage and title build (f110-250), physical interaction close-ups (f251-
276), Mission Control collage with 'Do more faster with M5' (f277-359). Escalation: quantified
claims - 'UP TO 9X' (f398-441), FCP AI Magnetic Mask analysis (f441-509) with zoom-out reveal
(f510), 'UP TO 18 HOURS OF BATTERY LIFE' (f514-576). Life-texture: soccer + message banner
(f576-638), memory/storage claims (f652-780), desktop productivity collage (f781-812).
Payoff: typewriter card 'Great ideas / start here' (f813-870). Resolution: studio walk-through
(f916-960), levitation thinness metaphor (f961-1016), end title 'The new MacBook Air' + 'with
M5' (f982-1080). CTA: NONE observed beyond the apple.com/macbook-air reference inside the
legal line (OBSERVED negative evidence).

[PDF page 14]
Q4. Where does proof enter? Through demonstrated software behavior: Magnetic Mask 'AI
Magnetic Analysis' counter 0-100% (f452-509) as visible AI work; tier lists, font pickers, clocks,
maps, photo edits in the collage (f110-359) as breadth. Through quantified on-frame claims:
'UP TO 9X' (AI), 'UP TO 18 HOURS' (battery), '16GB unified memory', '512GB OF STORAGE' -
each substantiated by the end-card legal line (performance testing against specific MacBook
Air systems with M1; results approximate) (OBSERVED). Through physical interaction: typing,
trackpad gestures, Force Touch close-ups (f251-276, f639-651). Through the thinness proof:
floating rotation showing the thin edge and two USB-C ports (f961-1016).

Q5. What is withheld, simplified, delayed, repeated? Cognitive-load control?
Withheld: price, ports count (until the f961 rotation), any spec sheet format, any spoken spec
(captions carry only song lyrics and SFX tags - transcript.json). Delayed: the product name
until f212 (Keynote build) and the end title until f982; 'with M5' until f1037 (39% and 91%
through the film respectively, MEASURED frame math). Simplified: one claim per title build;
each claim gets its own screen (9X, battery, memory, storage). Repeated: the desk-with-
laptop tableau (bedroom f1, side angle f91, top-down f889, studio f916+) and the 'Great ideas
/ start here' phrase (typewriter f813-853, screen in top-down f889, fullscreen f902-915) - the
film's verbal motif. Cognitive-load control: hard cuts chunk the montage into single-idea shots;
long holds (typewriter card 57 frames, end card 99 frames) give rest after dense sequences.

Q6. Which details create premium restraint, clarity, confidence? Claims appear inside
the work itself (Keynote slide, FCP title, design file) rather than as ad supers (OBSERVED). The
end card holds static for 44 frames (f1037-1080, MEASURED) with no fade-out and no Apple
logo card - the film ends still. Legal substantiation is present but small (f982+). The levitation
beat sells thinness without a single word (f961-1016). Warm lived-in sets (posters, mugs,
lamps) humanize rather than spectacle-ize. INFERRED: confidence shows in letting the UI run
at real speed (analysis counter takes 58 frames).

Q7. What works only for this format/category? Counterexamples? Format-specific
(INFERRED): a laptop's value IS screen content, so the film can be 70% screen recordings - the
opposite restraint from mac-mini's 34 textless seconds for a headless desktop. The levitation
metaphor works because the category promise is lightness. Within-film caution: the collage
shots (f110-359, f781-812) are the densest cognitive intervals; more density would break
readability. Cross-category counterexamples: UNKNOWN until corpus phases compare the
other 10 remaining films (per master rule 8, no Apple-wide generalization from two videos).

Q8. How would the same principle work for a completely new brand, product, copy,
soundtrack, assets? INFERRED mechanism: open in a real space with a real person
approaching the product; demonstrate the product doing believable work at real speed; state
each quantified claim once, inside the context of use; repeat one verbal motif as the film's
spine; end with a physical metaphor for the product's core attribute, then a static name card.
Production software remains UNKNOWN; recipe in recreation_recipe.md.

Open limits

See uncertainties.md and gap-map.md. Dense optical flow, systematic text-change detection,
loudness/tempo, color-managed Lab: UNKNOWN, not waived. the first viewing pass complete
(1080/1080 observed) but NOT a film pass: independent verification owed through main.

Source and coverage proof

      Source: official Apple stream for Apple CDN manifest: macbook-air-product-tpl-us-2026
      (free HLS manifest, no login; same film as published on Apple's YouTube channel;

[PDF page 15]
       VARIANT label). File hash sha256:fa1ba34df596dca2...
       Codec/geometry: hevc 1920x1080; timebase 24000/1001; duration 45.045 s; frames
       decoded: 1080; metric rows for every decoded frame (full rate).
       Coverage flag: complete = false (standing bounded-pass convention).
       Audio: main16k.wav pcm_s16le 16kHz mono, 45.056s vs video 45.045s; video file 0
       audio streams (HLS separate-audio packaging, source.json). No listening; measured-
       only.

Chronological shot table

#   Frames      Time     Dur    Content                                                                         Exit
    [start,end) (s)      (s)                                                                                    boundary
1   [1,78)      0.0-     3.21   OBSERVED: lived-in bedroom, silver MacBook lid (Apple logo) on wooden  hard_cut
                3.212           desk, THOMPSON 7 jersey poster; man leans in, hands on deck; warm lamp
                                light; static-to-settle camera
2   [78,91)     3.212-   0.54   OBSERVED: ECU man's eyes/nose, warm key light frame right, shallow              hard_cut
                3.754           depth; subtle eye movement, gaze down
3   [91,110)    3.754-   0.79   OBSERVED: side angle open MacBook on desk; overlapping app windows              hard_cut
                4.546           (text doc, 'About', purple panel, THRML 'Shop' $15.00); hands at trackpad
4   [110,251)   4.546-   5.88   OBSERVED: full-frame screen: THRML Website Design tool; Mission Control         hard_cut
                10.427          collage (tier list, fonts, clocks/alarms, map, Lightroom, Illustrator poster,
                                Keynote); Keynote build types 'THE NEW MACBOOK AIR' f212-225 on
                                'Air.key' cyan-cloud slide
5   [251,258)   10.427- 0.29    OBSERVED: typing close-up on backlit keyboard, natural light                    hard_cut
                10.719
6   [258,266)   10.719- 0.33    OBSERVED: right hand on trackpad close-up; taps, scroll gesture                 hard_cut
                11.053
7   [266,277)   11.053- 0.46    OBSERVED: low side angle from behind keyboard; typing; screen edge              hard_cut
                11.511          shows bright gradient image
8   [277,360)   11.511- 3.46    OBSERVED: rapid push into Mission Control collage: many windows incl 'Do hard_cut
                14.973          more faster with' + M5 chip PingPong animation (M5chip-
                                PingPong_v06_02) and red creature animation playback
9   [360,398)   14.973- 1.58    OBSERVED: pull-back to real-world desk, collage now within screen; giant        hard_cut
                16.558          hand drags windows (page curl); 'UP TO 9X' window scales toward
                                fullscreen
10 [398,639)    16.558- 10.05 OBSERVED: fullscreen design tool 'Up_to_9x.pxd': 'UP TO 9X' + 'FASTER AI          hard_cut
                26.61         PERFORMANCE' builds f398-441; FCP editor 'Trailrunner_v07.final'
                              Magnetic Mask AI Magnetic Analysis 0->100% f452-509; ZOOM-OUT
                              REVEAL f510 (overlay -> true color volcano footage); 'UP TO 18 HOURS OF
                              BATTERY LIFE' word build f514-531; glitch; tv.apple.com soccer Safari
                              panel f576+; menu-bar zoom f602; Rob Messages banner f624-637
11 [639,652)    26.61-   0.54   OBSERVED: trackpad close-up, fingers tap/drag; photo thumbnail strip on         hard_cut
                27.152          screen edge
12 [652,781)    27.152- 5.38    OBSERVED: wide desktop split: FCP 'UP TO 18 HOURS OF' over true-color           hard_cut
                32.532          volcano + Safari tv.apple.com + Rob banner; 'Starting at 16GB of unified
                                memory' build f654-683; GarageBand sticky cascade; THRML Moodboard
                                curl f703-712; 'AND 512GB OF STORAGE' build f723-765 (scrolls off top)
13 [781,871)    32.532- 3.75    OBSERVED: dense desktop collage (Reminders checklist, Numbers $1,552            hard_cut
                36.286          income, Calendar swoop f785, singer card f793); white document panel
                                f805; white wipe f809-812; typewriter 'Great ideas / start here' f813-853,
                                hold; zoom-out f870

14 [871,889)    36.286- 0.75    OBSERVED: ECU man's mouth/chin, short beard; warm interior; subtle lip          hard_cut
                37.037          motion
15 [889,902)    37.037- 0.54    OBSERVED: top-down sky-blue MacBook Air on desk, hands on                       hard_cut
                37.579          keyboard/trackpad; screen shows 'Great ideas start here' doc with
                                calendar strip + image panel
16 [902,916)    37.579- 0.58    OBSERVED: fullscreen cropped document text ('t ideas / rt here'), blue          hard_cut
                38.163          caret; slow drift; blue selection covers 'here' f905-915

[PDF page 16]
17 [916,1081)   38.163- 6.88   OBSERVED: studio room wide: man walks past desk (red articulated lamp,         film_end
                45.045         pencil cup, books, '6:15 p.m.' poster); MacBook Air photo-grid re-layout
                               f917-928, push-in f929-960; laptop RISES and floats f961-980, rotates to
                               thinness profile (two USB-C ports); title 'The new MacBook Air' + legal line
                               f982; laptop exits top ~f1016; 'with M5' added f1037; static end-card hold
                               to f1080 (no fade-out, no Apple logo card)


Story mechanism (beats)

      bedroom approach (f1-78, 0.0-3.212s): OBSERVED: lived-in bedroom, closed silver
      MacBook on wood desk (THOMPSON 7 jersey poster); man leans in, hands on deck
      ECU eyes (f78-91, 3.212-3.754s): OBSERVED: extreme close-up eyes, warm key right,
      gaze down (CUT f78)
      desk side angle (f91-110, 3.754-4.546s): OBSERVED: side-angle open MacBook;
      overlapping app windows incl THRML Shop $15.00 (CUT f91)
      design-tool collage + title build (f110-251, 4.546-10.427s): OBSERVED: THRML
      Website Design tool; Mission Control collage (tier list, fonts, clocks/alarms, map,
      Lightroom, Illustrator poster); Keynote 'Air.key' build types 'THE NEW MACBOOK AIR'
      f212-225 (CUT f110)
      typing close-up (f251-258, 10.427-10.719s): OBSERVED: hands typing on backlit
      keyboard (CUT f251)
      trackpad close-up (f258-266, 10.719-11.053s): OBSERVED: hand on trackpad, tap +
      scroll (CUT f258)
      low side typing (f266-277, 11.053-11.511s): OBSERVED: low side angle behind
      keyboard, gradient on screen edge (CUT f266)
      M5 collage (f277-360, 11.511-14.973s): OBSERVED: rapid push into Mission Control
      collage; 'Do more faster with M5'; M5 chip PingPong window f301-310; red creature
      animation (CUT f277)
      giant hand pull-back (f360-398, 14.973-16.558s): OBSERVED: pull-back to real desk;
      giant hand drags windows with page curl; 'UP TO 9X' window scales up (CUT f360)
      UP TO 9X build (f398-452, 16.558-18.81s): OBSERVED: fullscreen design file
      'Up_to_9x.pxd'; 'UP TO 9X' + 'FASTER AI PERFORMANCE' builds; corner tags [MAC]/[AIR]
      (CUT f398)
      AI Magnetic Analysis + zoom-out reveal (f452-514, 18.81-21.396s): OBSERVED: FCP
      'Trailrunner_v07.final' Magnetic Mask analysis 0-100% (f452-509); zoom-out reveal f510
      - selection overlay context, true footage color green ridge/turquoise lake (CORRECTED)
      battery claim + glitch (f514-576, 21.396-23.982s): OBSERVED: 'UP TO 18 HOURS OF
      BATTERY LIFE' word-by-word build f514-531; glitch effect; holds
      soccer + message banner (f576-639, 23.982-26.61s): OBSERVED: tv.apple.com
      soccer in Safari; menu-bar zoom f602; Messages banner 'Rob: That's craaaaazyyy' f624-
      637
      trackpad photo strip (f639-652, 26.61-27.152s): OBSERVED: trackpad close-up, photo
      thumbnail strip on screen (CUT f639)
      desktop split + memory/storage claims (f652-781, 27.152-32.532s): OBSERVED:
      FCP + Safari split; 'Starting at 16GB of unified memory' build f654-683; GarageBand
      sticky cascade; THRML Moodboard curl f703-712; 'AND 512GB OF STORAGE' build f723-
      765 (CUT f652)
      productivity collage + white wipe (f781-813, 32.532-33.867s): OBSERVED:
      Reminders checklist, Numbers ($1,552 income), Calendar swoop f785, singer card f793;
      white document panel f805; white wipe f809-812 (CUT f781)
      typewriter card (f813-871, 33.867-36.286s): OBSERVED: 'Great ideas / start here'
      typed char-by-char f813-853; hold; zoom-out f870 (text entrance, no cut at f813)
      ECU mouth (f871-889, 36.286-37.037s): OBSERVED: extreme close-up man's

[PDF page 17]
      mouth/chin, subtle lip motion (CUT f871)
      top-down sky-blue Air (f889-902, 37.037-37.579s): OBSERVED: top-down sky-blue
      MacBook Air, hands on keyboard/trackpad; screen shows 'Great ideas start here' doc
      (CUT f889)
      text selection (f902-916, 37.579-38.163s): OBSERVED: fullscreen cropped document
      text; blue selection covers 'here' f905-915 (CUT f902)
      studio, levitation, end title (f916-1081, 38.163-45.045s): OBSERVED: studio room
      (red lamp, '6:15 p.m.' poster); photo-grid re-layout f917-960; laptop levitation +
      thinness rotation f961-1016; title 'The new MacBook Air' + legal line f982; 'with M5'
      added f1037; static hold to f1080 - no fade-out, no Apple logo card (CUT f916)

Original recreation recipe

A builder following this gets the observed structure, timing and styling. Tags as in analysis.md.
This is a recipe from observation, not a claim about how Apple made the film (production
software: UNKNOWN).

Timeline skeleton (MEASURED frame math: t=(N-1)*1001/24000 s; shots.json)

  1. f1-77 (0.000-3.170s) Bedroom: closed silver laptop on wood desk, warm lamp, jersey
     poster; owner leans in. Caption lyric line 1 plays (transcript.json).
  2. f78-90 (3.212-3.712s) CUT to ECU eyes, warm key from right.
  3. f91-109 (3.754-4.504s) CUT to side-angle open laptop; overlapping app windows (doc,
     About, THRML Shop).
  4. f110-250 (4.546-10.385s) CUT to full-screen design tool; Mission Control collage (tier list,
     fonts, clocks, map, Lightroom, Illustrator); Keynote build types 'THE NEW MACBOOK AIR'
     f212-225.
  5. f251-257 CUT typing close-up, backlit keyboard.
  6. f258-265 CUT trackpad close-up, tap + scroll.
  7. f266-276 CUT low side-angle typing.
  8. f277-359 (11.496-14.932s) CUT + rapid push into collage: 'Do more faster with M5' +
     M5 chip animation window; creature animation playback.
  9. f360-397 (14.973-16.516s) CUT to pull-back: real desk, collage inside screen; giant hand
     drags windows (page curl); 'UP TO 9X' window scales up.
 10. f398-638 (16.557-26.559s) CUT to fullscreen design file 'Up_to_9x.pxd': 'UP TO 9X' +
     'FASTER AI PERFORMANCE' builds; FCP 'Trailrunner_v07.final' Magnetic Mask 'AI
     Magnetic Analysis' 0-100% (f452-509); zoom-out reveal f510 (selection overlay over
     volcano footage); 'UP TO 18 HOURS OF BATTERY LIFE' build f514-531; glitch;
     tv.apple.com soccer panel f576; menu-bar zoom f602; Messages banner 'Rob: That's
     craaaaazyyy' f624-637 ([CROWD CHEERING] and [MESSAGE RECEIVED TONE] caption
     cues align here, transcript.json).
 11. f639-651 CUT trackpad close-up with photo strip.
 12. f652-780 (27.110-32.449s) CUT to wide desktop split: FCP + Safari + banner; 'Starting
     at 16GB of unified memory' build f654-683; GarageBand sticky cascade; THRML
     Moodboard page curl f703-712; 'AND 512GB OF STORAGE' build f723-765.
 13. f781-812 CUT to dense collage: Reminders, Numbers, Calendar swoop f785, singer card
     f793; white document panel; white wipe f809-812.
 14. f813-870 (33.825-36.202s) Typewriter 'Great ideas / start here' char-by-char f813-853;
     hold; zoom-out f870. NO CUT at f813 - text enters on the white panel.
 15. f871-888 CUT to ECU man's mouth.
 16. f889-901 CUT to top-down sky-blue MacBook Air on desk, screen shows the same
     document.

[PDF page 18]
 17. f902-915 CUT to fullscreen cropped text; blue selection covers 'here' f905-915.
 18. f916-960 (38.121-39.956s) CUT to studio room: man walks past desk (red lamp, '6:15
     p.m.' poster); laptop screen photo-grid re-layout; push-in f929-960; man exits ~f933.
 19. f961-1016 (40.002-42.292s) Laptop RISES off desk (shadow detaches), floats, rotates to
     thinness profile (thin edge, two USB-C ports), exits top ~f1016.
 20. f982-1036 Title 'The new MacBook Air' + small legal line over the scene (f982,
     t=40.877s).
 21. f1037-1080 (43.168-44.961s) 'with M5' added below (no cut); static hold to film end. NO
     fade-out, NO Apple logo card (OBSERVED negative evidence).

Styling rules (OBSERVED)

     Real-world sets: warm lamp-lit bedroom and studio; wood desks; personal props (jersey
     poster, mugs, pencil cups, sticky notes, '6:15 p.m.' poster).
     Product: silver MacBook (bedroom/side angles) and sky-blue MacBook Air (top-down
     f889, studio f916+).
     Screen content: saturated, busy, real-app UI at real speed; claims appear as documents
     inside the apps.
     Title cards: white type ('The new MacBook Air' / 'with M5') over live scene; small legal
     line at bottom.
     Cuts: 16 hard cuts, no dissolves observed; transitions inside shots are continuous zooms
     or UI builds. Cut continuity classes (REVISED, ; adjudications.json
     content_continuity_review): 5 are content handoffs with screen<->fullscreen continuity
     (f109->110, f276->277, f359->360, f397->398, f901->902 - anchors below), 4 are
     same-scene reframings (f77->78, f90->91, f257->258, f265->266), 7 are content swaps
     (f250->251, f638->639, f651->652, f780->781, f870->871, f888->889, f915->916). No
     mac-mini-f857-style logo-scale/position anchor match cut observed. A builder should
     PRESERVE the 5 handoffs: the illusion is that the camera dives into (or pulls out of) the
     laptop screen, so the pre-cut screen content must match the post-cut fullscreen content.
     Text: sans-serif (font NOT identified); claims in app-specific styles (italic orange-red 'UP
     TO 9X' with speed lines; white typewriter text).

Measured anchors to hit

     Cut frames (MEASURED): 78, 91, 110, 251, 258, 266, 277, 360, 398, 639, 652, 781, 871,
     889, 902, 916 (pair_mean_abs_diff_480p per cut in adjudications.json).
     Content-handoff anchors (OBSERVED, repair; prior NEGATIVE claim revoked - high pair
     diff does not disprove content continuity). Bboxes are xyxy at 960x540, tolerance
     +-20px:
     f109->110 zoom-into-screen: THRML shop page on laptop screen bbox [380,25,810,400]
     -> same page fullscreen; scale ~2.23.
     f276->277 push-into-screen: bright gradient on screen edge bbox [730,0,960,539] ->
     gradient + window collage fullscreen (continuous zoom runs f277-281).
     f359->360 pull-back reveal: fullscreen collage -> revealed as laptop screen bbox
     [640,10,960,260]; scale ~0.33 ('Do more faster with' + M5 chip windows legible on both
     sides).
     f397->398 zoom-into-screen: 'UP TO 9X' window on screen bbox [330,20,860,330] ->
     same graphic fullscreen in design file 'Up_to_9x.pxd'; scale ~1.81.
     f901->902 zoom-into-screen: 'Great ideas start here' document on screen bbox
     [400,5,560,50] -> same document fullscreen with blue caret continuous.
     Audio: place measured onsets per audio-onsets.json; caption cue windows in

[PDF page 19]
      transcript.json; numeric visual-peak proximity in av_sync.json (not perceptual guidance).
```
