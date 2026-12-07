# Source extract: film 11 chapter (pp91-101)

Verbatim from the 168-page study with page markers. Line breaks as extracted.

```
[PDF page 91]
Film 11: MacBook Neo

Creative summary and breakdown

Film: macbook-neo (Apple CDN HLS product film, VARIANT of the YouTube target — see
source.json). 5315 frames, 24000/1001 fps (23.976), 221.739 s. hevc 1920x1080 yuv420p10le
bt709. sha256 ec5ac1bfecc48e65e2d9f2bf2c02d10d0b83eae7115c8c07279737b75b95fc27.
Decoded analysis resolution: 960x540 (never "native").

Structure

[PDF page 92]
50 shots, 49 boundaries — but only 4 hard cuts (f3697, f3723, f3745, f3782), all inside the
dim-room sequence and all strip-verified. The other 45 boundaries are 'continuous' scene-flow
transitions: film 11 is a white-void CGI studio film built as a near-continuous camera flow held
together by in-shot morphs, color swaps, window slides and camera moves. Partition half-open
[start,end), contiguous, asserted no gaps/overlaps. Do not quote as 49 cuts — quoting 50
shots as 49 editorial cuts would misrepresent the film's single-take design language.

Viewing

the first viewing pass: every frame 1-5315 viewed as 222 labeled full-frame grid sheets
(pa000-pa221) at 960x540. Banking: exceedance-vs-ledger both-ways check (69 exceedance
clusters reconciled against the first viewing pass candidate log in both directions), 15 strip
reads at every flagged boundary/candidate, 17 crop-zoom verbatim reads at text targets.

Banking corrections vs the first viewing pass ledger

      'OPENING NIGHT' poster (f3247+) corrected: it is the Notes doc 'Opening Night
      Checklist' + Mail from 'Chad Benjamin Porter' (crop f3260).
      '6 Week Soccer Training Program' (f3637) corrected: it is a ChatGPT app conversation
      — prompt 'Give me a 6 week soccer training program.' -> response '6-Week Soccer
      Training Program' (crops f3590/f3645). the first viewing pass's 'Notes header f3577'
      claim withdrawn; the scene is ChatGPT throughout.
      'iPhone lock screen 9:41 f4685+' corrected: it is the iPhone home screen (crop f4680);
      no second lock screen. The lock screen sighting is f1180 only.
      'Sticky's' (f4711+) downgraded to PARTIAL 'Sticky'So...' — title occluded by an
      overlapping window (crop f4720); occlusion confirmed physical (in-screen window +
      motion blur) at 1920x1080 native f4720, 2026-11-18 pass.
      f3745 upgraded from 'possible cut (lighting change)' to confirmed hard cut (strip:
      screen content AND scene change).
      Candidates cleared: f245 (white-void luminance blip), f3739 (orbit/exposure shift) — no
      boundary.
      9 in-shot color swaps confirmed: 6 blur-masked (f56-57, f66-67, f77-79, f2530-2532,
      f2558-2560, f2620-2622) + 3 discrete 1-frame finale swaps (f5063-5064, f5073-5074,
      f5081-5082). The f5064 swap sits BELOW the pair threshold — strip-verified only;
      threshold-only detection misses it.

Metrics

      pair mean-abs-diff @480p: median 3.938, MAD 2.7055, threshold med+6MAD = 20.1715
      -> 210 exceedances.
      SSIM perceptual delta @480p: median 0.06621, MAD 0.05594, threshold 0.40185 -> 55
      exceedances.
      Union: 244 frames; 4 on hard-cut frames, 5 on continuous segment starts, 235 in-shot in
      65 events (all adjudicated: color swaps, morphs, key rain, confetti, spins w/ blur,
      orbits/pans, screen-content video, window/UI builds).
      Motion events (foreground residual after global translation compensation): 92 events,
      threshold 17.696 (see motion_events.json).

Story beats (31)

intro_color_spin → thinness_profile → material_knock_1 → slab_finish → closed_profile_dim →
keyboard_glow → ribbon_to_keyboard → orb_out_of_screen → orb_to_chip →

[PDF page 93]
key_rain_lockscreen → trackpad_rocket → touch_id_appstore → ports_and_ball →
bubble_morphs → screen_video_cars → color_spin_2 → knock_2_particles → a18_pro_chip →
creative_apps_montage → web_and_editor → chatgpt_demo → dim_room_cut_sequence →
pinch_chip_flips → icon_row_to_dock → hero_and_grid → soaps_messages → iphone_handoff →
sticky_and_tiling → close_paper_glyph → finale_swaps → title_and_endcard. See
story_beats.json for spans and per-shot VTT cue overlap.

Signature morph chain (the film's DNA): ribbon -> keyboard grid -> orb pulled out of screen ->
orb -> chip -> key rain -> lock screen -> rocket out of screen -> ball -> bubble -> chain ->
glow dot -> pinch -> chip -> icon row -> Dock -> paper wings -> blob -> Apple logo.

Text

Verbatim bank in ocr.json (11 shot-level entries, all crop-verified at 17 crop targets). Headline
verbatim: lock screen '9:41' + 'Wed Apr 1'; 'Pocket Yoga' / 'Rainfrog, LLC' / '$2.99' / 'One-time
charge' / 'Done'; 'A18 PRO'; 'LUCKY CHARMS' + 'NEW EXHIBIT'/'SPECIAL OFFER'; 'Opening
Night Checklist'; 'TAICHI IN THE PARK'; 'BOOKSHOPPE' 'Welcome! Employee Portal'; 'A Night at
the Planetarium'; 'NEARBY MARKET SOCIAL MEDIA PLANNING' + 'NEARBY MARKET' ('POP-UP',
'TICKETS ON SALE'); ChatGPT 'Give me a 6 week soccer training program.' -> '6-Week Soccer
Training Program'; 'CRAFTED SOAPS' (crafted-soaps.com) + Messages 'Aga'; 'Image Archive'
(image-archive.com) + flower mantis caption + 'Image ID: 2125550179'; iPhone home 'San
Francisco 54° Partly Cloudy' + 'Marina Green, San Francisco, CA'; title 'MacBook Neo'; full end-
card legal ('Recycled content relative to overall mass; excludes Apple accessories. Battery life
varies by use and configuration. Stream Fountain of Youth and Pluribus on Apple TV. Apple TV,
Apple Music, and Apple Arcade require a subscription.').

Clock signature

9:41 PRESENT throughout — 6 crop-verified sightings, all with date 'Wed Apr 1': f1180 (iPhone
lock), f3590 + f3645 (Mac menu bar, ChatGPT scene), f4360 (Mac menu bar, CRAFTED SOAPS
scene), f4655 (iPhone status bar, Image Archive), f4680 (iPhone status bar, home screen).
Contrast with film 10 (apple-homeview): no 9:41, story-time clocks 7:03->7:30.

Audio

No listening route. main16k.wav analysis render from the same HLS manifest (221.739 s video
duration). 257 energy onsets (see audio-onsets.json — raw onset list included with this pack
per standing instruction). VTT: 125 raw cues, 90 deduplicated; opens 'An amazing all-new Mac
at a surprising price.'; music credited in captions as 'Presto' by Hark Madley; [KNOCKS] sound
captions align with the two knock demos (f262+ and f2719+). Cue-to-onset median delta
0.184 s; 0/4 hard cuts within 100 ms of an onset — the film's edit is not onset-locked at hard
cuts (color swaps and morphs, not cuts, carry its rhythm). Timestamp proximity only — no
beat-sync or audible-character claims.

Provenance

Apple CDN HLS manifest via the film library (sources.json). Product-film VARIANT labeling per
corpus precedent. On-screen product/spec claims (incl. 'MacBook Neo', 'A18 PRO', 'Pocket
Yoga' pricing) are OBSERVED FILM CONTENT, not verified Apple product facts. CGI labels
INFERRED. coverage.json stays complete:false; independent verification decides any "passed"
marking.

[PDF page 94]
Source and coverage proof

       Source: official Apple stream for https://www.apple.com/macbook-neo/ (free HLS
       manifest, no login; same film as published on Apple's YouTube channel; VARIANT label).
       File hash sha256:ec5ac1bfecc48e65...
       Codec/geometry: hevc 1920x1080 yuv420p10le bt709; timebase 24000/1001; duration
       221.739 s; frames decoded: 5315; metric rows for every decoded frame (full rate).
       Coverage flag: complete = false (standing bounded-pass convention).
       Audio: 257 onsets (10ms-quantized onsets (see audio-onsets.json)); audio from the
       same HLS manifest (main16k.wav analysis render)

Chronological shot table

#   Frames      Time      Dur     Content                                                Exit boundary
    [start,end) (s)       (s)
1   [1,49)      0.0-      2.002   white void studio; silver MacBook lid (Apple logo)     film_start
                2.002             enters f11-12; two hands rotate/tilt it
2   [49,97)     2.002-    2.002   hands spin device with motion blur; colorway           continuous (in-shot blur-masked
                4.004             cycles silver->pink->navy->yellow-green during         color swaps (strip-verified):
                                  single blur frames                                     silver->pink f56-57, pink->navy
                                                                                         f66-67, navy->yellow-green f77-
                                                                                         79)
3   [97,145)    4.004-    2.002   yellow-green device tilted flat; edge-on thin          continuous
                6.006             profile presented; hand opens lid f135-138;
                                  screen shows yellow-green stripe wallpaper
                                  matching body
4   [145,241)   6.006-    4.004   open yellow MacBook hold; hands withdraw f157-         continuous
                10.01             162; hand re-enters f204, tilts/lifts; device lifted
                                  out of frame f220-224; white void
5   [241,361)   10.01-    5.005   white void; dark gray thin slab/panel slides in        continuous
                15.015            from left f254-258; hands tap/knock on slab
                                  f262+ (VTT [KNOCKS] 11.7-13.4s aligns, ~f280-
                                  321); two hands grip/slide/tilt slab; lighting
                                  brightens ~f358
6   [361,505)   15.015-   6.006   slab now bright silver (lighting); edge-on             continuous
                21.021            rotations; flat panel fills frame f433+; hand
                                  strokes flat lid f475-481; hands lift/tilt closed
                                  MacBook
7   [505,601)   21.021-   4.004   closed MacBook held at angle, thin side profile;       continuous
                25.025            slow rotate as lighting dims; laptop opened 45-
                                  90deg ~f577-600 and placed down, screen
                                  dark/off
8   [601,721)   25.025-   5.005   open MacBook dark screen; hands enter holding          continuous
                30.03             translucent MAGENTA GLOWING keyboard
                                  component f625-628; room darkens; unit rotated,
                                  keys glowing; blue-white glow top edge ~f706+

9   [721,841)   30.03-    5.005   hands stretch glowing ribbon (purple/blue         continuous
                35.035            gradient band) f721+; ribbon taut over dark deck;
                                  laid on deck ~f828 and glow unfolds into full
                                  glowing key grid (ribbon->keyboard morph f828-
                                  840)
10 [841,961)    35.035-   5.005   screen ON with gradient-orb wallpaper f841      continuous
                40.04             (screen-on moment); dark scene brightens ~f889-
                                  912; hand pinches orb OUT of screen f913-916;
                                  orb becomes physical ball, floats off
11 [961,1081)   40.04-    5.005   teal orb beside laptop; orb floats away; hand          continuous
                45.045            closes ~f997 holding small white/silver CHIP (orb-
                                  >chip in hand); chip rotated/presented; laptop w/

[PDF page 95]
                                 wallpaper slides in f1053+; hands clasp
12 [1081,1177) 45.045-   4.004   laptop sinks away; gray keycap rain begins            continuous
               49.049            f1085+; keycaps tumble/drift in white void;
                                 colorful device row rises at bottom f1172+;
                                 iPhone lock screen rises into frame f1174+
13 [1177,1297) 49.049-   5.005   iPhone lock screen w/ big clock behind raining        continuous
               54.054            keycaps; device row below; keycaps settle; hands
                                 place individual keycaps; keyboard assembles,
                                 complete ~f1272
14 [1297,1369) 54.054-   3.003   hand slides over keyboard/trackpad; close-up          continuous
               57.057            finger taps trackpad repeatedly f1321+; camera
                                 rises toward top view f1345+
15 [1369,1513) 57.057-   6.006   pull back; dark screen wakes ~f1377 to starfield;     continuous
               63.063            striped rocket animation f1381+ w/ blue planet;
                                 rocket exits screen right edge f1480-1483 and
                                 floats in void beside laptop (screen->world
                                 morph); explodes into confetti burst ~f1501-1504
16 [1513,1585) 63.063-   3.003   confetti spreads; camera pans right across            continuous
               66.066            keyboard; hand wipes confetti aside f1574-1580;
                                 screen wakes ~f1579 w/ pastel purple/green
                                 circle pattern
17 [1585,1705) 66.066-   5.005   keyboard close-up hold w/ circle pattern on           continuous
               71.071            screen; finger enters f1645, presses round top-
                                 right Touch ID key repeatedly; camera pushes
                                 into screen f1681+; photo card pops ~f1695


18 [1705,1777) 71.071-   3.003   App Store purchase sheet UI demo; camera drifts       continuous
               74.074            across sheet; Touch ID fingerprint icon at sheet
                                 bottom; sheet slides away ~f1767
19 [1777,1969) 74.074-   8.008   side-view silver laptop, blob wallpaper; hand         continuous
               82.082            types f1807+; left side shows 2x USB-C ports +
                                 headphone jack f1825+; typing ends ~f1875;
                                 camera dollies along side; silver reflective sphere
                                 rolls in f1921+; hand grabs it f1951
20 [1969,2089) 82.082-   5.005   ball turns translucent/iridescent (silver->purple-    continuous
               87.087            >green) f1969+; two hands stretch bubble; splits
                                 into multi-bubble chain f2024+; compressed back
                                 to single bubble f2047-2055; bubble drifts up,
                                 camera follows
21 [2089,2185) 87.087-   4.004   macro: tiny bubble bead rolls along black top         continuous
               91.091            bezel f2113+; room goes dark ~f2139; bubble
                                 becomes small blue glowing dot w/ faint trail; dot
                                 drifts down-right, shrinks, exits
22 [2185,2473) 91.091-   12.012 live-action-style video rises from black ~f2192:       continuous
               103.103          blue/white classic convertible on cobblestones,
                                playing on laptop screen; camera orbits; hands
                                stretch perforated honeycomb metal strip f2243-
                                2280; car video continues (couple driving,
                                columned square, dark sedans); hand rests on lid
                                f2451+, lid closed by f2472
23 [2473,2713) 103.103- 10.01    closed silver laptop lifted/rotated showing Apple     continuous (in-shot blur-masked
               113.113           logo; spun in hands, colorway cycles silver->navy-    color swaps (strip-verified):
                                 >pink->yellow-green during blur frames; tossed        silver->navy ~f2531, navy-
                                 hand-to-hand; tilted to thin side profile             >pink ~f2560, pink->yellow-
                                                                                       green ~f2621)
24 [2713,2881) 113.113- 7.007    second hand knocks on lid f2719+ (knock demo        continuous
               120.12            2); thumb tap f2731+ knocks tiny particles/bits off
                                 lid; bits bounce/roll, stand upright as tiny pins;
                                 pins vanish ~f2797; laptop set flat f2857; hands
                                 withdraw f2873
25 [2881,3073) 120.12-   8.008   small dark chip emerges at front edge f2899+;         continuous

[PDF page 96]
               128.128           bounces, floats up f2917+; grows to reveal text;
                                 hand catches f2985, flips chip between fingers;
                                 laptop slides back f3009; chip lands on lid, tips off
                                 f3035, caught f3041; other hand opens laptop
                                 f3068-3072, screen wakes
26 [3073,3265) 128.128- 8.008    screen: colorful design app w/ vibrant poster;          continuous
               136.136           hand drags/resizes image; dark-mode Finder grid
                                 f3145+; notification popup f3177+; dark DAW w/
                                 colored track lanes f3212; chat window slides in
                                 f3237; doc side-by-side grows f3241+
27 [3265,3337) 136.136- 3.003    desert offroad game window opens f3274,                 continuous
               139.139           expands fullscreen f3280; motorbike/buggy
                                 canyon gameplay; game window slides out f3321;
                                 poster window appears f3325
28 [3337,3409) 139.139- 3.003    website montage continues; video-player/editor          continuous
               142.142           window slides in right f3379, grows fullscreen
29 [3409,3564) 142.142- 6.465    video editor: soccer clip on sand pitch, right          continuous
               148.607           inspector panel; hands typing/trackpad; clip
                                 scrolls, sun flare; editor slides left ~f3563
30 [3564,3697) 148.607- 5.547    ChatGPT app window expands on blob wallpaper            continuous
               154.154           f3567+ (CORRECTED from the first viewing pass
                                 'Notes'): user prompt, response generates;
                                 FaceTime/video-call window slides in f3662+;
                                 person w/ hat+sunglasses on call; laptop on gray
                                 surface
31 [3697,3723) 154.154- 1.084    OVERHEAD top-down: hands typing; screen shows cut (CUT f3696->f3697: hard
               155.238           Messages + FaceTime split                     cut, frontal->overhead angle
                                                                               change (strip-verified))
32 [3723,3745) 155.238- 0.918    dim room; laptop screen plays underwater-woman cut (CUT f3722->f3723: hard cut
               156.156           video; camera slow orbit; subtle exposure shift to dim room (strip-verified))
                                 ~f3739 (metric blip, cleared - no boundary)
33 [3745,3782) 156.156- 1.543    dim room; laptop screen shows bright window-            cut (CUT f3744->f3745: hard cut
               157.699           blinds scene; orange ball beside; hand pinch            (strip-verified; the first viewing
                                 gesture                                                 pass 'possible cut/lighting
                                                                                         change' upgraded to
                                                                                         confirmed))
34 [3782,3841) 157.699- 2.461    dim room; screen shows man behind window-bars           cut (CUT f3781->f3782: hard cut
               160.16            reaching out; room brightens f3793+; laptop             (strip-verified))
                                 rises/floats; hand reaches in
35 [3841,3943) 160.16-   4.254   white void; hand pinch-gesture close-up f3823+;         continuous
               164.414           small blue chip appears between fingers f3849
                                 (pinch->chip in-shot morph); chip held, slight
                                 rotation, blue face w/ image
36 [3943,4043) 164.414- 4.171    chip rotates f3943+, flips to black face w/ white       continuous
               168.585           Apple logo f3946+; flips back to blue face f4014-
                                 4018
37 [4043,4177) 168.585- 5.589    yellow-green laptop edge enters f4043+; hand            continuous
               174.174           lowers chip, sets it on desk f4081; chip multiplies
                                 into row of app-icon chips f4092+
                                 (Messages/Phone/Notes/Apple TV/Music/App
                                 Store/Safari...); row complete ~18 icons f4152;
                                 row lifts to screen bottom f4160+, icons become
                                 Dock
38 [4177,4345) 174.174- 7.007    hero frontal yellow-green laptop, green-yellow   continuous
               181.181           wallpaper + Dock; hand exits; Launchpad-like app
                                 grid opens f4245+, persists, closes f4335; blank
                                 white window opens f4342
39 [4345,4513) 181.181- 7.007    CRAFTED SOAPS site loads f4349; Messages chat           continuous
               188.188           panel slides in f4351; hands typing; chat scrolls;
                                 camera slow push/zoom; camera whips right off
                                 laptop f4507-4512

[PDF page 97]
40 [4513,4697) 188.188- 7.674    hand holds iPhone w/ same Messages thread             continuous
               195.862           (continuity); thumb scrolls; Image Archive app
                                 opens f4591 (flower mantis card); card scrolls;
                                 phone rotates f4669-4672, app zooms out to
                                 home screen f4673+; phone rotates flat f4690+,
                                 set down
41 [4697,4795) 195.862- 4.087    yellow laptop enters f4697+; 'Sticky' site on         continuous
               199.95            screen w/ plant card panel; hands type
42 [4795,4909) 199.95-   4.755   windows tile/split-screen animation f4795+;           continuous
               204.704           hands typing; chat panel + app grid; blue header
                                 panel f4840+
43 [4909,4963) 204.704- 2.252    hand swipes window f4897-4908, pushes lid             continuous
               206.957           closed f4909-4914 (lid close 2); overhead closed
                                 yellow laptop; hands adjust, pinch edges f4944+

44 [4963,5017) 206.957- 2.252    white paper wings bloom from laptop f4963+            continuous
               209.209           (paper unfold morph); wings fold back, retract to
                                 plain laptop f4986+; white square glyph rises on
                                 lid f4993+, blooms to shapes f4999-5007, fades
45 [5017,5064) 209.209- 1.96     hands re-enter f5018+, pinch corner f5023+,       continuous
               211.169           laptop spins on desk f5031+; settles, hands frame
                                 it
46 [5064,5105) 211.169- 1.71     finale color swap sequence on held laptop: yellow- continuous (in-shot discrete 1-
               212.879           green -> pink (f5064) -> navy (f5074) -> silver    frame color swaps (strip-
                                 (f5082); hands and framing static throughout       verified, static camera/hands):
                                                                                    yellow-green->pink f5063-5064,
                                                                                    pink->navy f5073-5074, navy-
                                                                                    >silver f5081-5082; f5064 swap
                                                                                    below metric threshold)
47 [5105,5161) 212.879- 2.336    silver laptop held; slides out right f5105-5110;      continuous
               215.215           'MacBook Neo' title types on f5105-5109,
                                 centered on gradient; bg slowly darkens; hand
                                 rises from bottom f5148+
48 [5161,5211) 215.215- 2.085    hand swipes across title f5161+, wiping letters       continuous
               217.3             away; gray blob appears f5170+; hand pinches
                                 blob f5179+, holds pinched gray circle
49 [5211,5253) 217.3-    1.752   hand opens f5211-5213 revealing Apple logo            continuous
               219.052           (blob->Apple logo morph); hand points/taps logo
                                 f5215+; gestures around it
50 [5253,5316) 219.052- 2.628    legal fine print fades in f5253+; Apple logo + fine   continuous
               221.68            print end card hold w/ gentle brightness pulse;
                                 film ends f5315


Story mechanism (beats)

      intro_color_spin (1,97)): white-void studio; silver lid enters f11-12; blur-masked color
      swaps cycle silver->pink->navy->yellow-green f57/66/77 (strip-verified)
      thinness_profile (97,241)): edge-on thin profile; lid opens f135-138, yellow-green
      stripe wallpaper matches body; device lifted out f220-224
      material_knock_1 (241,361)): dark slab slides in f254-258; knock demo f262+ aligning
      w/ VTT [KNOCKS] 11.7-13.4s; lighting brightens f358
      slab_finish (361,505)): silver slab/panel edge-on rotations; flat-lid strokes f475-481
      closed_profile_dim (505,601)): thin side profile rotate as lighting dims; opened and
      placed, dark screen f577-600
      keyboard_glow (601,721)): translucent magenta glowing keyboard component f625-
      628; dark room; blue-white glow f706+
      ribbon_to_keyboard (721,841)): glowing ribbon stretched f721+, laid on deck ~f828,
      unfolds into glowing key grid (morph)

[PDF page 98]
orb_out_of_screen (841,961)): screen on (orb wallpaper) f841; hand pinches orb OUT
of screen f913-916; orb becomes physical
orb_to_chip (961,1081)): orb floats; hand closes ~f997 holding chip; chip presentation;
laptop slides in f1053+
key_rain_lockscreen (1081,1297)): keycap rain f1085+; device row rises f1172+;
iPhone lock screen '9:41' + 'Wed Apr 1' f1174+ (crop f1180); keyboard self-assembles to
~f1272
trackpad_rocket (1297,1585)): trackpad taps; screen wakes f1377 starfield; striped
rocket anim f1381+; rocket exits screen f1480-1483 (screen->world morph), confetti
burst f1501-1504; hand wipes confetti f1574-1580; screen wakes f1579 pastel circles
touch_id_appstore (1585,1777)): Touch ID key presses f1645+; App Store sheet
'Pocket Yoga' '$2.99' 'One-time charge' 'Done' (crop f1720); sheet dismiss f1767
ports_and_ball (1777,1969)): typing f1807+; 2x USB-C + headphone jack f1825+;
silver sphere rolls in f1921+, grabbed f1951
bubble_morphs (1969,2185)): ball->iridescent bubble f1969+; bubble->chain f2024+;
chain->single f2047-2055; bezel macro f2113+; room darkens f2139; bubble->glow dot,
exits
screen_video_cars (2185,2473)): convertible video rises f2192 (screen-content); orbit;
honeycomb strip unroll f2243-2280; lid close f2451-2472
color_spin_2 (2473,2713)): closed-lid spin swaps silver->navy f2531, navy->pink
f2560, pink->yellow-green f2621 (strip-verified); thin profile
knock_2_particles (2713,2881)): knock demo 2 f2719+; particles knocked off lid
f2731+, stand as pins, vanish f2797; set down f2857
a18_pro_chip (2881,3073)): chip emerges f2899+; floats up f2917+; 'A18 PRO' reveal
f2941+ (crop f2950); catch f2985; flips; laptop opened f3068-3072
creative_apps_montage (3073,3337)): 'LUCKY CHARMS' poster design app (crop
f3090); Finder grid f3145+; DAW lanes f3212; 'Opening Night Checklist' + Mail f3247+
(crop f3260); desert offroad game f3274-3321; 'TAICHI IN THE PARK' f3325 (crop f3330)
web_and_editor (3337,3564)): 'BOOKSHOPPE' f3336 (crop f3340); 'A Night at the
Planetarium' f3343+ (crop f3346); 'NEARBY MARKET' f3350+ (crop f3355); soccer video
editor f3379-3563
chatgpt_demo (3564,3697)): ChatGPT app: 'Give me a 6 week soccer training
program.' -> '6-Week Soccer Training Program' (crops f3590/f3645); menu clock 'Wed
Apr 1 9:41 AM'; FaceTime window f3662+
dim_room_cut_sequence (3697,3841)): the film's only 4 hard cuts: overhead
Messages+FaceTime typing f3697; dim room underwater video f3723; window-blinds
screen + orange ball + pinch f3745; man-behind-bars video f3782; brighten/float
f3793+
pinch_chip_flips (3841,4043)): pinch->chip morph f3849; chip flips to black Apple-logo
face f3943-3946, back to blue f4014-4018
icon_row_to_dock (4043,4177)): chip set down f4081; multiplies into app-icon row
f4092+ (~18 icons f4152); row->Dock morph f4160+
hero_and_grid (4177,4345)): hero frontal yellow-green w/ Dock; Launchpad-like grid
f4245-4335
soaps_messages (4345,4513)): 'CRAFTED SOAPS' site f4349 + Messages chat 'Aga'
f4351+ (crop f4360; menu clock 9:41); whip pan f4507-4512
iphone_handoff (4513,4697)): iPhone w/ same Messages thread; 'Image Archive' app
f4591 (crop f4655, status 9:41); home screen f4673+ (crop f4680, status 9:41, Weather
SF 54°, Find My Marina Green); set down f4690+
sticky_and_tiling (4697,4909)): 'Sticky'So...' site f4697+ (PARTIAL, occluded); window
tiling/split-screen f4795+; typing

[PDF page 99]
      close_paper_glyph (4909,5064)): lid close 2 f4909-4914; paper wings bloom f4963+,
      retract f4986+; lid glyph anim f4993-5007; spin on desk f5031+
      finale_swaps (5064,5105)): discrete 1-frame swaps yellow-green->pink f5064 (below
      metric threshold, strip-verified), pink->navy f5074, navy->silver f5082; static
      camera/hands
      title_and_endcard (5105,5316)): 'MacBook Neo' title types on f5105-5109; hand wipes
      title f5161+; blob->Apple logo morph f5211-5213; legal print f5253+ (crop f5260
      verbatim); end card to f5315

Original recreation recipe

50 shots, half-open [start,end), t = (f-1)*1001/24000. ONLY 4 hard cuts (S31-S34,
f3697/3723/3745/3782); 45 boundaries are continuous in-shot scene-flow transitions
(morphs/swaps/camera moves) - the film is designed as a near-continuous take.

#    Frames      t (s)     Dur     Type Content
                           (s)
S1   [1,49)      0.000-    2.002   start   white void studio; silver MacBook lid (Apple logo) enters f11-12; two hands
                 2.002                     rotate/tilt it
S2   [49,97)     2.002-    2.002   flow    hands spin device with motion blur; colorway cycles silver->pink->navy-
                 4.004                     >yellow-green during single blur frames
S3   [97,145)    4.004-    2.002   flow    yellow-green device tilted flat; edge-on thin profile presented; hand opens
                 6.006                     lid f135-138; screen shows yellow-green stripe wallpaper matching body
S4   [145,241)   6.006-    4.004   flow    open yellow MacBook hold; hands withdraw f157-162; hand re-enters f204,
                 10.010                    tilts/lifts; device lifted out of frame f220-224; white void
S5   [241,361)   10.010-   5.005   flow    white void; dark gray thin slab/panel slides in from left f254-258; hands
                 15.015                    tap/knock on slab f262+ (VTT [KNOCKS] 11.7-13.4s aligns, ~f280-321); two
                                           hands grip/slide/tilt slab; lighting brightens ~f358
S6   [361,505)   15.015-   6.006   flow    slab now bright silver (lighting); edge-on rotations; flat panel fills frame
                 21.021                    f433+; hand strokes flat lid f475-481; hands lift/tilt closed MacBook
S7   [505,601)   21.021-   4.004   flow    closed MacBook held at angle, thin side profile; slow rotate as lighting dims;
                 25.025                    laptop opened 45-90deg ~f577-600 and placed down, screen dark/off
S8   [601,721)   25.025-   5.005   flow    open MacBook dark screen; hands enter holding translucent MAGENTA
                 30.030                    GLOWING keyboard component f625-628; room darkens; unit rotated, keys
                                           glowing; blue-white glow top edge ~f706+
S9   [721,841)   30.030-   5.005   flow    hands stretch glowing ribbon (purple/blue gradient band) f721+; ribbon taut
                 35.035                    over dark deck; laid on deck ~f828 and glow unfolds into full glowing key
                                           grid (ribbon->keyboard morph f828-840)
S10 [841,961)    35.035-   5.005   flow    screen ON with gradient-orb wallpaper f841 (screen-on moment); dark
                 40.040                    scene brightens ~f889-912; hand pinches orb OUT of screen f913-916; orb
                                           becomes physical ball, floats off
S11 [961,1081)   40.040-   5.005   flow    teal orb beside laptop; orb floats away; hand closes ~f997 holding small
                 45.045                    white/silver CHIP (orb->chip in hand); chip rotated/presented; laptop w/
                                           wallpaper slides in f1053+; hands clasp
S12 [1081,1177) 45.045-    4.004   flow    laptop sinks away; gray keycap rain begins f1085+; keycaps tumble/drift in
                49.049                     white void; colorful device row rises at bottom f1172+; iPhone lock screen
                                           rises into frame f1174+
S13 [1177,1297) 49.049-    5.005   flow    iPhone lock screen w/ big clock behind raining keycaps; device row below;
                54.054                     keycaps settle; hands place individual keycaps; keyboard assembles,
                                           complete ~f1272
S14 [1297,1369) 54.054-    3.003   flow    hand slides over keyboard/trackpad; close-up finger taps trackpad
                57.057                     repeatedly f1321+; camera rises toward top view f1345+
S15 [1369,1513) 57.057-    6.006   flow    pull back; dark screen wakes ~f1377 to starfield; striped rocket animation
                63.063                     f1381+ w/ blue planet; rocket exits screen right edge f1480-1483 and floats
                                           in void beside laptop (screen->world morph); explodes into confetti burst
                                           ~f1501-1504
S16 [1513,1585) 63.063-    3.003   flow    confetti spreads; camera pans right across keyboard; hand wipes confetti

[PDF page 100]
                66.066                   aside f1574-1580; screen wakes ~f1579 w/ pastel purple/green circle
                                         pattern
S17 [1585,1705) 66.066-   5.005   flow   keyboard close-up hold w/ circle pattern on screen; finger enters f1645,
                71.071                   presses round top-right Touch ID key repeatedly; camera pushes into screen
                                         f1681+; photo card pops ~f1695
S18 [1705,1777) 71.071-   3.003   flow   App Store purchase sheet UI demo; camera drifts across sheet; Touch ID
                74.074                   fingerprint icon at sheet bottom; sheet slides away ~f1767
S19 [1777,1969) 74.074-   8.008   flow   side-view silver laptop, blob wallpaper; hand types f1807+; left side shows
                82.082                   2x USB-C ports + headphone jack f1825+; typing ends ~f1875; camera
                                         dollies along side; silver reflective sphere rolls in f1921+; hand grabs it
                                         f1951
S20 [1969,2089) 82.082-   5.005   flow   ball turns translucent/iridescent (silver->purple->green) f1969+; two hands
                87.087                   stretch bubble; splits into multi-bubble chain f2024+; compressed back to
                                         single bubble f2047-2055; bubble drifts up, camera follows
S21 [2089,2185) 87.087-   4.004   flow   macro: tiny bubble bead rolls along black top bezel f2113+; room goes dark
                91.091                   ~f2139; bubble becomes small blue glowing dot w/ faint trail; dot drifts
                                         down-right, shrinks, exits
S22 [2185,2473) 91.091-   12.012 flow    live-action-style video rises from black ~f2192: blue/white classic
                103.103                  convertible on cobblestones, playing on laptop screen; camera orbits; hands
                                         stretch perforated honeycomb metal strip f2243-2280; car video continues
                                         (couple driving, columned square, dark sedans); hand rests on lid f2451+,
                                         lid closed by f2472
S23 [2473,2713) 103.103- 10.010 flow     closed silver laptop lifted/rotated showing Apple logo; spun in hands,
                113.113                  colorway cycles silver->navy->pink->yellow-green during blur frames;
                                         tossed hand-to-hand; tilted to thin side profile
S24 [2713,2881) 113.113- 7.007    flow   second hand knocks on lid f2719+ (knock demo 2); thumb tap f2731+
                120.120                  knocks tiny particles/bits off lid; bits bounce/roll, stand upright as tiny pins;
                                         pins vanish ~f2797; laptop set flat f2857; hands withdraw f2873
S25 [2881,3073) 120.120- 8.008    flow   small dark chip emerges at front edge f2899+; bounces, floats up f2917+;
                128.128                  grows to reveal text; hand catches f2985, flips chip between fingers; laptop
                                         slides back f3009; chip lands on lid, tips off f3035, caught f3041; other hand
                                         opens laptop f3068-3072, screen wakes
S26 [3073,3265) 128.128- 8.008    flow   screen: colorful design app w/ vibrant poster; hand drags/resizes image;
                136.136                  dark-mode Finder grid f3145+; notification popup f3177+; dark DAW w/
                                         colored track lanes f3212; chat window slides in f3237; doc side-by-side
                                         grows f3241+
S27 [3265,3337) 136.136- 3.003    flow   desert offroad game window opens f3274, expands fullscreen f3280;
                139.139                  motorbike/buggy canyon gameplay; game window slides out f3321; poster
                                         window appears f3325
S28 [3337,3409) 139.139- 3.003    flow   website montage continues; video-player/editor window slides in right
                142.142                  f3379, grows fullscreen
S29 [3409,3564) 142.142- 6.465    flow   video editor: soccer clip on sand pitch, right inspector panel; hands
                148.607                  typing/trackpad; clip scrolls, sun flare; editor slides left ~f3563
S30 [3564,3697) 148.607- 5.547    flow   ChatGPT app window expands on blob wallpaper f3567+ (CORRECTED from
                154.154                  the first viewing pass 'Notes'): user prompt, response generates;
                                         FaceTime/video-call window slides in f3662+; person w/ hat+sunglasses on
                                         call; laptop on gray surface
S31 [3697,3723) 154.154- 1.084    CUT    OVERHEAD top-down: hands typing; screen shows Messages + FaceTime
                155.238                  split
S32 [3723,3745) 155.238- 0.918    CUT    dim room; laptop screen plays underwater-woman video; camera slow orbit;
                156.156                  subtle exposure shift ~f3739 (metric blip, cleared - no boundary)
S33 [3745,3782) 156.156- 1.543    CUT    dim room; laptop screen shows bright window-blinds scene; orange ball
                157.699                  beside; hand pinch gesture
S34 [3782,3841) 157.699- 2.461    CUT    dim room; screen shows man behind window-bars reaching out; room
                160.160                  brightens f3793+; laptop rises/floats; hand reaches in
S35 [3841,3943) 160.160- 4.254    flow   white void; hand pinch-gesture close-up f3823+; small blue chip appears
                164.414                  between fingers f3849 (pinch->chip in-shot morph); chip held, slight
                                         rotation, blue face w/ image
S36 [3943,4043) 164.414- 4.171    flow   chip rotates f3943+, flips to black face w/ white Apple logo f3946+; flips

[PDF page 101]
                168.585                 back to blue face f4014-4018
S37 [4043,4177) 168.585- 5.589   flow   yellow-green laptop edge enters f4043+; hand lowers chip, sets it on desk
                174.174                 f4081; chip multiplies into row of app-icon chips f4092+
                                        (Messages/Phone/Notes/Apple TV/Music/App Store/Safari...); row complete
                                        ~18 icons f4152; row lifts to screen bottom f4160+, icons become Dock
S38 [4177,4345) 174.174- 7.007   flow   hero frontal yellow-green laptop, green-yellow wallpaper + Dock; hand
                181.181                 exits; Launchpad-like app grid opens f4245+, persists, closes f4335; blank
                                        white window opens f4342
S39 [4345,4513) 181.181- 7.007   flow   CRAFTED SOAPS site loads f4349; Messages chat panel slides in f4351;
                188.188                 hands typing; chat scrolls; camera slow push/zoom; camera whips right off
                                        laptop f4507-4512
S40 [4513,4697) 188.188- 7.674   flow   hand holds iPhone w/ same Messages thread (continuity); thumb scrolls;
                195.862                 Image Archive app opens f4591 (flower mantis card); card scrolls; phone
                                        rotates f4669-4672, app zooms out to home screen f4673+; phone rotates
                                        flat f4690+, set down
S41 [4697,4795) 195.862- 4.087   flow   yellow laptop enters f4697+; 'Sticky' site on screen w/ plant card panel;
                199.950                 hands type
S42 [4795,4909) 199.950- 4.755   flow   windows tile/split-screen animation f4795+; hands typing; chat panel + app
                204.704                 grid; blue header panel f4840+
S43 [4909,4963) 204.704- 2.252   flow   hand swipes window f4897-4908, pushes lid closed f4909-4914 (lid close 2);
                206.957                 overhead closed yellow laptop; hands adjust, pinch edges f4944+
S44 [4963,5017) 206.957- 2.252   flow   white paper wings bloom from laptop f4963+ (paper unfold morph); wings
                209.209                 fold back, retract to plain laptop f4986+; white square glyph rises on lid
                                        f4993+, blooms to shapes f4999-5007, fades
S45 [5017,5064) 209.209- 1.960   flow   hands re-enter f5018+, pinch corner f5023+, laptop spins on desk f5031+;
                211.169                 settles, hands frame it
S46 [5064,5105) 211.169- 1.710   flow   finale color swap sequence on held laptop: yellow-green -> pink (f5064) ->
                212.879                 navy (f5074) -> silver (f5082); hands and framing static throughout

S47 [5105,5161) 212.879- 2.336   flow   silver laptop held; slides out right f5105-5110; 'MacBook Neo' title types on
                215.215                 f5105-5109, centered on gradient; bg slowly darkens; hand rises from
                                        bottom f5148+
S48 [5161,5211) 215.215- 2.085   flow   hand swipes across title f5161+, wiping letters away; gray blob appears
                217.300                 f5170+; hand pinches blob f5179+, holds pinched gray circle
S49 [5211,5253) 217.300- 1.752   flow   hand opens f5211-5213 revealing Apple logo (blob->Apple logo morph);
                219.052                 hand points/taps logo f5215+; gestures around it
S50 [5253,5316) 219.052- 2.628   flow   legal fine print fades in f5253+; Apple logo + fine print end card hold w/
                221.680                 gentle brightness pulse; film ends f5315
```
