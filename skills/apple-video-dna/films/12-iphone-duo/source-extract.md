# Source extract: film 12 chapter (pp101-113)

Verbatim from the 168-page study with page markers. Line breaks as extracted.

```
[PDF page 101]
Film 12: iPhone Duo

Creative summary and breakdown

Film: iphone-duo (Apple CDN HLS product film, VARIANT of the YouTube target - see
source.json). 5442 frames, 30000/1001 fps (29.97), 181.615 s. hevc 1920x1080 yuv420p10le
bt709. sha256 4fea0be4345357c16cfe1ea2d36f69630a495284b2cae1… (full value in
source.json / sha256.txt). Decoded analysis resolution: 960x540 (never "native"); verbatim
crops at 1429x804.

Structure

55 shots, 54 boundaries - 18 hard cuts (f1735, f2642, f2757, f3054, f3110, f3191, f3335,
f3459, f3740, f3804, f3876, f4102, f4134, f4246, f4570, f4707, f5066, f5383), all sheet-
observed at 960x540 and exceedance-anchored. The other 36 boundaries are 'continuous'
scene-flow transitions (in-shot unfolds/folds, UI builds, SWAPs, camera moves). Partition half-
open [start,end), contiguous, asserted no gaps/overlaps. Unlike film 11's near-continuous CGI

[PDF page 102]
flow, film 12 is a mixed live-action + white-void CGI film with a genuinely cut-driven back half.

Viewing

the first viewing pass: every frame 1-5442 viewed as 227 labeled full-frame grid sheets
(pa000-pa226, 24 f/sheet) at 960x540. Banking: exceedance-vs-ledger both-ways check (525
union exceedance frames in 115 clusters, all anchored; 3 sub-threshold viewed events
documented), 42 crop-zoom verbatim reads at 1429x804 (crops v001-v042, map in
crops/map.txt, verdicts in work-log.md batches 1-8).

Banking corrections vs the first viewing pass ledger

      'now-playing pill f2098-2104' (pa087): crop v008 f2098 shows a plain home grid
      (Weather SF 54°, Find My Channel St, Calendar 'Wed 1') - the pill expands later in the
      span. RESOLVED at 1920x1080 native (2026-11-18 pass): freshly expanded pill is blank
      black (f2098); mid-hold f2110/f2130 show the full player - track 'Threads', artist 'ear'
      (lowercase), 3:05 duration.
      Camera mode strip third label: RESOLVED at 1920x1080 native (2026-11-18 pass) -
      'SIRI' confirmed in both f3535 and f3880; v019's 'SLO-MO' was a 1429x804 misread.
      Implausible as a real camera mode; banked as observed pixels.
      '9:41 lock f11-105' (pa000 sighting candidate #1): RESOLVED at 1920x1080 native
      (2026-11-18 pass) - '9:41' + 'Wed Apr 1' verified at f40 and f70; v001 f11 is a blank
      fade-in frame and v002 f105 is post-clock. Two confirmed sightings added; a third new
      sighting found at f2161 (shot-20 home status bar, also visible f2200).
      'rear-cam vlog mode f4570+' (pa189) refined: crop v027 f4575 shows the Duo
      FaceTime outer-display posture (group call on cover display, rear cameras out,
      green camera indicator).
      Sub-threshold events documented: capture flash f4109-4111 (pair 2.85), call-poster
      dissolve SWAP f5278-5279 (pair 6.18), logo cut f5383 (pair 2.16, near-identical white
      cards).

Metrics

      pair mean-abs-diff @480p: median 1.497, MAD 1.196, threshold med+6MAD = 8.673 ->
      304 exceedances.
      SSIM perceptual delta @480p: median 0.01763, MAD 0.01782, threshold 0.12455 -> 486
      exceedances.
      Union: 525 frames; 15 on hard-cut frames, 13 on continuous segment starts, 497 in-shot
      in 84 events (all adjudicated: transforms, VFX builds, UI builds, screen-content playback,
      slideshow swaps, lighting sequence, orbits/pans).
      Cut detectability: 3 of 18 cuts below BOTH metric thresholds (f4102 pair 0.57, f4570 pair
      2.00, f5383 pair 2.16); f3740 below pair threshold (7.02) but caught by SSIM (0.403).
      Single-metric threshold-only detection misses these.
      Motion events (foreground residual after global translation compensation): 127 events,
      threshold 8.171 (see motion_events.json).

Story beats (30)

intro_lock_browse → first_unfold → photos_browsing → article_reading →
split_view_multitasking → streaming_playback → notification_and_rotation →
messages_with_pip → home_closeup_cut → ai_summary_overlay → now_playing_pill →
unfold_landscape_notifications → profile_float_usbc → display_stack_vfx → zigzag_array_push →

[PDF page 103]
chevron_941 → a20_pro_reveal → landscape_gaming → rear_cam_selfie → bikers_group_photo
→ photo_slideshow → facetime_dad_group → duo_facetime_outer_display →
disc_brake_document → hip_hinge_notes_swap → half_fold_photo_swap →
standby_clock_daynight → refold_locks_941 → abbey_hendrix_call → end_cards. See
story_beats.json for spans and per-shot VTT cue overlap.

Signature posture chain (the film's DNA): closed phone → unfolded tablet → split-view
multitasker → rotated portrait reader → floating thin profile → exploded display stack →
foldable array → x-ray internals → gaming handheld → rear-cam selfie rig → tent-mode tripod →
FaceTime lounge → outer-display call → half-fold document → stand-mode clock → refolded
phone → incoming call → title card. The film is a posture show-and-tell: every beat
demonstrates a physical configuration of the foldable.

Text

Verbatim bank in ocr.json (30 shot-level entries: 26 crop-verified at 42 crop targets + 4 native-
verified in the 2026-11-18 pass). Headline verbatim: 'Juale Chavez' / 'FAM' / 'We still hanging
out later?'; full FAM Messages thread (biscuits subplot); 'Adam sent you a message mentioning
the artist "ear".'; home screen 'San Francisco 54° Partly Cloudy' + 'Channel St San Francisco,
CA' + Calendar 'Wed 1'; 'A20 PRO' + Apple logo; game HUD '45 HITS' / '2651 PTS' /
'BLASTING'; 'Duo Preview is turned on.'; FaceTime 'Dad' + 'slide to answer' + 'Connecting...' +
'Flip'; effects menu incl. 'Duo FaceTime - Use outer display for a group c[all]', 'Live Captions',
'Live Translation BETA', 'Screen Sharing', 'SharePlay'; 'DISC BRAKE STUDY v03' +
'IND_419_Tread-Spoke-Study'; Messages 'IND419' / 'Alex Chapman' /
'IND_Project_Final_v3.usdz' / '3D Asset - 4.6 MB'; 'Weightlifting Biome...' / 'Part: 02 Hip Hinge'
+ predictive 'Hinges/Tinge/Hinged'; 'Wed Apr 1' calendar widget; night clock 'WED 1' + alarm
'6:30 AM'; 'Abbey Hendrix' call poster; now-playing player 'Threads' / 'ear' / 3:05; title 'iPhone
Duo'; end-card legal x3 identical ('Pre-order 10.16. Available 10.23. Subject to availability. Siri
AI is rolling out in English and may have usage limits. Expanded access to features will be
available for a fee in the future. Subject to Apple Intelligence Terms and Conditions.').

Clock signature

9:41 PRESENT throughout - 20 verified sightings (see ocr.json clock_sightings; 16 crop-verified
+ 4 added/upgraded in the 2026-11-18 native pass): opening lock f40, f70; Messages status
bar f1608; home status bar f2161; landscape home f2311; chevron lock f3115; flat-lay lock
f3125; A20 PRO display layer f3225; zigzag array f3048 (complete '9:41', DOF softness);
FaceTime incoming f4247, in-call f4296, group f4322, effects menu f4437; DISC BRAKE doc
f4715; split resize f4816; notes f4917; landscape lock f5200; cover lock f5250; call poster
f5282 + f5290. All lock-screen sightings carry date 'Wed Apr 1' - the same date signature as
film 11's six sightings. Calendar icons read 'Wed 1'; the night-stand clock shows 'WED 1' with a
6:30 AM alarm. Contrast with film 10 (apple-homeview): no 9:41 sighting.

Audio

No listening route. main16k.wav analysis render from the same HLS manifest (181.615 s video
duration). 335 energy onsets (see audio-onsets.json - raw onset list included with this pack per
standing instruction). Measured waveform features (2026-11-18 pass, MEASURED not heard):
-19.4 LUFS integrated, LRA 4.5 LU, true peak -1.0 dBFS; onset-autocorrelation periodicity weak
(no reliable tempo). VTT: 113 raw cues, 84 deduplicated; opens 'This is an iPhone.' and closes
on the 'iPhone Duo.' turn. Cue-to-onset median delta 0.117 s; 6/18 hard cuts within 100 ms of
an onset. Timestamp proximity only - no beat-sync or audible-character claims.

[PDF page 104]
Provenance

Apple CDN HLS manifest via the film library (sources.json). Product-film VARIANT labeling per
corpus precedent. On-screen product/spec claims (incl. 'iPhone Duo', 'A20 PRO', 'Duo
FaceTime', 'Duo Preview', pre-order/availability dates) are OBSERVED FILM CONTENT, not
verified Apple product facts. CGI labels INFERRED. coverage.json stays complete:false;
independent verification decides any "passed" marking.

Source and coverage proof

      Source: official Apple stream for https://www.apple.com/iphone-duo/ (free HLS manifest,
      no login; same film as published on Apple's YouTube channel; VARIANT label). File hash
      sha256:4fea0be4345357c1...
      Codec/geometry: hevc 1920x1080 (decoded analysis resolution 960x540; crops at
      1429x804); timebase 30000/1001; duration 181.615 s; frames decoded: 5442; metric
      rows for every decoded frame (full rate).
      Coverage flag: complete = false (standing bounded-pass convention).
      Audio: 335 onsets (10ms-quantized onsets (see audio-onsets.json)); audio from the
      same HLS manifest (main16k.wav analysis render)

Chronological shot table

#   Frames      Time       Dur    Content                                            Exit boundary
    [start,end) (s)        (s)
1   [1,106)      0.0-      3.503 white void; hand w/ closed iPhone Duo enters film_start
                 3.503           f11-12; cover lock screen w/ dune wallpaper
                                 held, slow drift, minor angle shifts
2   [106,322)    3.503-    7.207 home screen browsing: thumb scrolls app             continuous (in-shot unlock ~f106-108
                 10.711          pages f193-240, returns to page 1; two-hand         (wallpaper zoom, home icons build))
                                 grip f293+
3   [322,437)    10.711-   3.837 device unfolds to wide tablet w/ expanded           continuous (KEY TRANSFORM: physical
                 14.548          layout (red Music widget, Weather, list             unfold f322-336 (rotate f322-324,
                                 panels); two-hand hold, widgets settle              opens book-like f325-330, fully
                                                                                     unfolded f331+))
4   [437,625)    14.548-   6.273 Library grid scroll; golden-field portrait opens continuous (Photos app opens f437-
                 20.821          fullscreen f474-480; swipe to red-jacket         438)
                                 photo f529-552; swipe to woman-vs-red-wall
                                 photo f578-582
5   [625,694)    20.821-   2.302 home screen; app/article opens f694-696             continuous (pinch-out to home f637-
                 23.123                                                              642 (blur close anim))
6   [694,841)    23.123-   4.905 article reading: headline, food photography         continuous
                 28.028          (toast/eggs), interior/retail imagery, 'Visit Us'
                                 panel; slow scrolls


7   [841,931)    28.028-   3.003 multitasking: article window -> floating card       continuous (window shrinks to floating
                 31.031          -> docked right pane, blurred home icons            card f841-846; drag left f853+; card
                                 fade in left                                        docks right, SPLIT VIEW builds f877-
                                                                                     888)
8   [931,1105)   31.031-   5.806 split view: Maps left (grid streets, pin, map       continuous (Maps opens left pane
                 36.837          pan f967+, blue route draws f1015+) +               f931-936)
                                 article right; bottom dock bar
9   [1105,1213) 36.837-    3.604 two-hand gestures/pinch f1153-1176; panes           continuous (panes swap sides in-shot
                40.44            shrink to cards f1213-1218 revealing home           f1105-1116 (article left, Maps right))
10 [1213,1272) 40.44-      1.969 unfolded landscape home (widgets left, icon         continuous
               42.409            grid right); finger scrolls f1255-1271; video
                                 app opens f1272
11 [1272,1319) 42.409-     1.568 streaming detail page (teal underwater key          continuous

[PDF page 105]
                43.977           art, play button)
12 [1319,1471) 43.977-    5.072 full-width landscape playback: underwater        continuous (playback starts f1319-
               49.049           scene, teal club scene, faces, dance floor,      1320)
                                man closeup blue/red light; pause overlay
                                early
13 [1471,1561) 49.049-    3.003 playback continues portrait; finger swipe up     continuous (notification pill overlays
               52.052           f1556+                                           top-left f1471-1476; device rotates to
                                                                                 portrait, video follows f1489-1500)
14 [1561,1632) 52.052-    2.369 Messages group thread w/ video PiP (paused       continuous (Messages slides in left
               54.421           underwater scene)                                split f1561-1572 -> full thread; video
                                                                                 PiP top-right f1597+; drag PiP f1615-
                                                                                 1620)
15 [1632,1735) 54.421-    3.437 stable top-video/bottom-Messages split; club- continuous (video re-expands to top
               57.858           scene playback continues                      split over Messages f1620-1633)
16 [1735,1933) 57.858-    6.607 home-screen close-up: weather widget 50F,     cut (CUT f1734->f1735: first hard cut,
               64.464           app grid; static hold; camera zooms in f1929- playback split -> home-screen close-
                                1932                                          up (sheet-observed))
17 [1933,2049) 64.464-    3.871 summary overlay holds over home screen           continuous (AI notification-summary
               68.335                                                            overlay slides down f1933-1944)
18 [2049,2098) 68.335-    1.635 home screen revealed, wider hand-held view       continuous (overlay dismisses up
               69.97                                                             f2049-2052; camera zooms out f2080-
                                                                                 2082)
19 [2098,2161) 69.97-     2.102 pill holds over home screen                      continuous (now-playing pill expands
               72.072                                                            at top f2098-2104 (sheet scale),
                                                                                 collapses f2158-2160)
20 [2161,2275) 72.072-    3.804 plain home screen hold; second hand enters       continuous
               75.876           f2241+, two-hand grip
21 [2275,2311) 75.876-    1.201 unfold to landscape home w/ widgets              continuous (device unfolds + rotates
               77.077                                                            to landscape home f2275-2293)
22 [2311,2359) 77.077-    1.602 landscape home w/ notification list              continuous (notification list slides in
               78.679                                                            left f2311-2316; finger taps f2326+)
23 [2359,2497) 78.679-    4.605 edge-on thin profile float; rotates showing      continuous (camera tilts to edge-on
               83.283           USB-C port + speaker holes f2433+; slow          profile f2359+; hand releases, device
                                rise                                             floats f2407+)
24 [2497,2568) 83.283-    2.369 layered ghost stack builds                       continuous (display-stack VFX begins
               85.652                                                            f2497+: translucent display-layer
                                                                                 ghost panels stack above device;
                                                                                 rush/zoom into layers f2542-2544)
25 [2568,2642) 85.652-    2.469 abstract translucent layered glass sheets fill   continuous
               88.121           frame, slow drift
26 [2642,2757) 88.121-    3.837 device + hovering layer stack slowly             cut (CUT f2641->f2642: abstract
               91.959           condenses/descends, merging into single          layers -> edge-on device w/ hovering
                                panel f2719+                                     layer stack (sheet-observed))
27 [2757,3054) 91.959-    9.91   zigzag foldable array; screen content fades     cut (CUT f2756->f2757: zigzag array
               101.868           in f2785+; long slow push-in across panels      of many folding devices, hinges visible
                                 w/ lock screens and hinge x-ray internals       (sheet-observed))
28 [3054,3110) 101.868- 1.869 tent/book panels slowly open flat, hinge           cut (CUT f3053->f3054: two panels
               103.737        detail                                             leaning tent/book-like edge-on (sheet-
                                                                                 observed))
29 [3110,3191) 103.737- 2.703 chevron top-down; screen dims, x-ray          cut (CUT f3109->f3110: chevron top-
               106.44         internals fade in f3125+; chevron x-ray array down view of open foldable (sheet-
                              holds                                         observed))
30 [3191,3335) 106.44-    4.805 interior close-up holds; chip fades in f3219+;   cut (CUT f3190->f3191: interior close-
               111.244          chip prominent                                   up x-ray, battery+speaker grill, 9:41
                                                                                 glass reflection top-left (sheet-
                                                                                 observed))
31 [3335,3459) 111.244- 4.137 landscape gameplay: colorful stylized fighter      cut (CUT f3334->f3335: two hands
               115.382        action; ends ~f3447, hands rotate device to        hold device landscape, vivid game on
                              white back w/ dual-camera plateau f3450+           white bg (sheet-observed))

[PDF page 106]
32 [3459,3740) 115.382- 9.376 outdoor rear-cam selfie: device unfolds           cut (CUT f3458->f3459: outdoor brick
               124.758        f3517+, half-open left=back w/ cameras            path + greenery, dark device back
                              right=Camera UI selfie preview (woman             (sheet-observed))
                              yellow); bg pans to trees/sky; finger taps
                              shutter f3705-3712, screen flashes dark
                              f3713-3716 (capture)
33 [3740,3804) 124.758- 2.135 captured selfie portrait (woman yellow, pool      cut (CUT f3739->f3740 (after f3738
               126.893        floats above) drifts Ken-Burns-style on black;    black frame): captured portrait photo
                              dark flash f3777 then photo returns               on black (sheet-observed))
34 [3804,3876) 126.893- 2.402 device lowers toward stump                        cut (CUT f3803->f3804: man by
               129.296                                                          mountain bike holds folded device,
                                                                                stump foreground, VERTICAL-orient
                                                                                footage (sheet-observed))
35 [3876,4004) 129.296- 4.271 tent-mode as tripod: Camera UI preview of         cut (CUT f3875->f3876: device in tent
               133.567        cyclist group; group arranges/crouches into       mode on outdoor log/table, cyclists
                              frame behind device; pose holds                   preview, finger taps (sheet-observed))
36 [4004,4102) 133.567- 3.27      dual-panel capture review                     continuous (screen dims + content
               136.837                                                          rotates f4004-4008
                                                                                (capture/transition); device unfolds to
                                                                                dual-screen: captured photo left + live
                                                                                preview right; left dims off f4045+,
                                                                                relights w/ photo f4087+)

37 [4102,4134) 136.837- 1.068 back close-up; FLASH fires f4109-4111             cut (CUT f4101->f4102: close-up
               137.904        (bright blink; pair 2.85 - sub-threshold          device back, camera plateau + screen
                              viewed event, documented)                         sliver w/ group photo (sheet-
                                                                                observed))
38 [4134,4246) 137.904- 3.737 blink-fade slideshow: group-bikes still;          cut (CUT f4133->f4134: group photo
               141.642        second still (group kneeling) f4169+; third       (bikes) on left half vs black right
                              still (man carrying bike overhead) f4201+;        (sheet-observed))
                              slow drift
39 [4246,4296) 141.642- 1.668 FaceTime Video incoming call; slow camera         cut (CUT f4245->f4246: hands hold
               143.31         pull-back reveals lounge                          unfolded device landscape, FaceTime
                                                                                incoming call (sheet-observed))
40 [4296,4435) 143.31-     4.638 GROUP FaceTime: woman left + two men           continuous (FaceTime control column
               147.948           right; camera pull-back/orbit over lounge w/   appears right edge f4296; second
                                 white curtains; self-view thumbnail bottom-    participant panel slides in f4319+
                                 left                                           (group call))
41 [4435,4460) 147.948- 0.834 effects menu open/scroll/dismiss                  continuous (finger taps f4434+,
               148.782                                                          FaceTime effects/menu panel opens
                                                                                f4435+; scrolls list f4441-4452,
                                                                                dismisses f4453)
42 [4460,4570) 148.782- 3.67      camera orbits to oblique side angle; call     continuous
               152.452            visible at angle (viewing-angle showcase);
                                  window glare f4471+; device tilts
43 [4570,4707) 152.452- 4.571 Duo FaceTime outer-display posture: rear     cut (CUT f4569->f4570: woman holds
               157.024        dual-camera plateau + Apple logo facing out, device BACK-to-camera (sheet-
                              live group call on cover display (two        observed))
                              participants + self-PiP top-left); woman
                              smiles at screen; green camera indicator
44 [4707,4797) 157.024- 3.003 white void; dual-panel: left page blurred      cut (CUT f4706->f4707: WHITE VOID,
               160.027        Messages list w/ red avatars, right page dark hands unfold closed device, screen
                              document; finger scrolls left-page list f4759+ lights mid-unfold (sheet-observed))
45 [4797,4849) 160.027- 1.735 resize gesture                                    continuous (SPLIT-VIEW RESIZE:
               161.762                                                          divider dragged right f4797+, article
                                                                                page expands f4813+, list collapses to
                                                                                thin strip f4843+)
46 [4849,4916) 161.762- 2.236 fullscreen dark doc w/ brake photo + spec         continuous (article now fullscreen
               163.997        column; finger scrolls, lifts f4885+, re-grip     f4849+)
47 [4916,5006) 163.997- 3.003 portrait notes page w/ inline video window;       continuous (SWAP f4916: device
               167.0          hands withdraw f4981+                             PORTRAIT, fitness notes page w/
                                                                                purple panel + bottom keyboard (in-

[PDF page 107]
                                                                               shot orientation/content swap);
                                                                               keyboard dismisses f4923+)
48 [5006,5066) 167.0-     2.002 half-fold dual-panel: left panel dark w/       continuous (SWAP f5006: hand holds
               169.002          calendar+photo widgets, right panel portrait   device HALF-FOLDED, dual-panel
                                photo; tent posture                            photo view (in-shot swap))
49 [5066,5144) 169.002- 2.603 stand-mode clock; room lights DIM to black       cut (CUT f5065->f5066: device in
               171.605        f5092+; face dims f5102+; RED night-mode         STAND/tent mode landscape, yellow
                              clock on black f5105+                            analog clock face (sheet-observed))
50 [5144,5194) 171.605- 1.668 stand clock restore, grab/lift                   continuous (lights RISE f5144+; yellow
               173.273                                                         clock bright f5147+; hand enters
                                                                               f5166+, grabs f5173+)
51 [5194,5233) 173.273- 1.301 landscape lock screen over dune wallpaper;       continuous (hands fold from stand,
               174.574        rotate begins f5227+                             UNFOLD to full landscape f5194+)
52 [5233,5279) 174.574- 1.535 cover-screen lock holds                          continuous (FOLD closed f5233-5244;
               176.109                                                         cover screen lock f5245+)
53 [5279,5321) 176.109- 1.401 incoming-call screen holds; tilt f5319+          continuous (SWAP f5278-5279:
               177.511                                                         incoming-call contact poster (dissolve;
                                                                               pair 6.18 - sub-threshold viewed
                                                                               event, documented))
54 [5321,5383) 177.511- 2.069 title card + legal hold                          continuous (END CARD wipes in
               179.579                                                         f5321+: 'iPhone Duo' wordmark; legal
                                                                               fine print f5323+)
55 [5383,5443) 179.579- 2.002 Apple logo card + same legal fine print;         cut (CUT f5382->f5383: Apple logo
               181.581        holds to END f5442                               card + legal (sheet-observed; pair
                                                                               2.16 - metric-missed cut, near-
                                                                               identical white cards))


Story mechanism (beats)

      intro_lock_browse (1,322)): white void; closed device enters f11-12; cover lock hold
      (9:41 verified f40/f70, 2026-11-18 native pass); unlock f106-108; home browsing
      first_unfold (322,437)): KEY TRANSFORM: physical unfold f322-336 to wide tablet,
      expanded widget layout
      photos_browsing (437,694)): Photos Library f437+; fullscreen photo swipes (field, red-
      jacket, red-wall); pinch-out f637-642
      article_reading (694,841)): 'ASSEMBLY' article (partial, not crop-verified); food/interior
      photography scroll
      split_view_multitasking (841,1213)): window->card f841-846; split-view build f877-
      888; Maps+article f931+; route draw f1015+; pane swap f1105-1116; exit f1213-1218
      streaming_playback (1213,1471)): video app f1272; underwater key-art detail page;
      landscape playback f1319+ (underwater/club scenes)
      notification_and_rotation (1471,1561)): pill 'Juale Chavez / FAM / We still hanging out
      later?' f1471 (crop v003); device rotates to portrait f1489-1500
      messages_with_pip (1561,1735)): Messages 'FAM' thread f1561+ (crop v005
      verbatim); video PiP f1597+; top/bottom split playback
      home_closeup_cut (1735,1933)): FIRST HARD CUT f1735: home-screen close-up; dock
      incl. standalone Siri icon (crop v006); zoom f1929-1932
      ai_summary_overlay (1933,2098)): AI summary 'Adam sent you a message
      mentioning the artist "ear".' f1933-2049 (crop v007 verbatim); dismiss f2049-2052
      now_playing_pill (2098,2275)): now-playing pill f2098-2161 (text resolved native 2026-
      11-18: 'Threads'/'ear'/3:05; status bar 9:41 f2161); home hold
      unfold_landscape_notifications (2275,2359)): unfold+rotate f2275-2293; landscape
      home status 9:41 (crop v009); notification list f2311-2316
      profile_float_usbc (2359,2497)): edge-on thin profile float f2359+; USB-C + speaker
      holes f2433+

[PDF page 108]
      display_stack_vfx (2497,2757)): translucent display-layer stack builds f2497+;
      abstract sheets f2568+; CUT f2642; stack condenses onto device f2719+
      zigzag_array_push (2757,3054)): CUT f2757: zigzag foldable array; long push-in; lock
      screens '9:4x' PARTIAL at 1429x804 (crops v010-v014 cropped digits); f3048 upgraded
      2026-11-18 native pass: complete '9:41' (moderate DOF softness), date 'Wed Apr' (day
      digit off-frame)
      chevron_941 (3054,3191)): CUT f3054 tent panels; CUT f3110 chevron top-down
      '9:41'+'Wed Apr 1' CONFIRMED (crops v015/v016); x-ray fade f3125+
      a20_pro_reveal (3191,3335)): CUT f3191 interior x-ray; chip fades in f3219+: 'A20
      PRO' + Apple logo (crop v017), 9:41 reflection persists
      landscape_gaming (3335,3459)): CUT f3335: landscape fighter gameplay, HUD '45
      HITS'/'2651 PTS'/'BLASTING' (crop v018); rotate to back f3450+
      rear_cam_selfie (3459,3804)): CUT f3459 outdoor; unfold f3517; Camera UI selfie
      preview '1x' (crop v019); capture flash f3713-3716; CUT f3740 portrait on black (pair-
      missed, SSIM-caught)
      bikers_group_photo (3804,4134)): CUT f3804 vertical bike footage; CUT f3876 tent-
      mode tripod 'Duo Preview is turned on.' (crop v020); face boxes + self-timer (crop
      v021); dual-panel review f4004+; CUT f4102 back close-up, flash fires f4109-4111 (crop
      v022; sub-threshold)
      photo_slideshow (4134,4246)): CUT f4134: blink-fade slideshow, 3 group stills
      facetime_dad_group (4246,4570)): CUT f4246 FaceTime 'Dad' (crop v023); controls
      f4296 (crop v024); group call f4319+ (crop v025); effects menu incl. 'Duo FaceTime'
      f4435+ (crop v026); viewing-angle orbit f4460+
      duo_facetime_outer_display (4570,4707)): CUT f4570 (metric-missed): group call on
      cover display, rear cameras out (crop v027)
      disc_brake_document (4707,4916)): CUT f4707 white-void unfold; 'DISC BRAKE STUDY
      v03' (crops v028/v029); split-view resize f4797+ w/ 'IND_Project_Final_v3.usdz' chat
      (crop v030); fullscreen doc f4849+ (crop v031)
      hip_hinge_notes_swap (4916,5006)): SWAP f4916 portrait notes 'Part: 02 Hip Hinge',
      status 9:41, predictive 'Hinges/Tinge/Hinged' (crop v032)
      half_fold_photo_swap (5006,5066)): SWAP f5006 half-fold dual-panel: 'Wed Apr 1'
      calendar widget + dog photo (crop v033)
      standby_clock_daynight (5066,5194)): CUT f5066 stand-mode yellow analog clock
      (crop v034); dim-to-red night clock f5092-5105, 'WED 1' + alarm '6:30 AM' (crop v035);
      lights restore f5144+
      refold_locks_941 (5194,5279)): unfold to landscape lock '9:41'+'Wed Apr 1' f5196+
      (crop v036); FOLD f5233-5244 to cover lock '9:41'+'Wed Apr 1' (crop v037)
      abbey_hendrix_call (5279,5321)): SWAP f5278-79 (dissolve, sub-threshold): incoming
      call 'Abbey Hendrix' poster, status 9:41 (crops v038/v039)
      end_cards (5321,5443)): 'iPhone Duo' title + legal f5321+ (crops v040/v041); CUT
      f5383 Apple logo card + same legal (crop v042; metric-missed, pair 2.16); END f5442

Original recreation recipe

55 shots, half-open [start,end), t = (f-1)*1001/30000. 18 hard cuts; 36 boundaries are
continuous in-shot scene-flow transitions (unfolds/folds, UI builds, SWAPs, camera moves);
SWAPs f4916/f5006/f5279 and capture flash f4109-4111 are in-shot content events, not cuts.

#    Frames    t (s)    Dur   Type Content
                        (s)
S1   [1,106)   0.000-   3.503 start   white void; hand w/ closed iPhone Duo enters f11-12; cover lock screen w/
               3.503                  dune wallpaper held, slow drift, minor angle shifts

[PDF page 109]
S2   [106,322)    3.503-    7.207 flow   home screen browsing: thumb scrolls app pages f193-240, returns to page 1;
                  10.711                 two-hand grip f293+
S3   [322,437)    10.711-   3.837 flow   device unfolds to wide tablet w/ expanded layout (red Music widget, Weather,
                  14.548                 list panels); two-hand hold, widgets settle
S4   [437,625)    14.548-   6.273 flow   Library grid scroll; golden-field portrait opens fullscreen f474-480; swipe to
                  20.821                 red-jacket photo f529-552; swipe to woman-vs-red-wall photo f578-582
S5   [625,694)    20.821-   2.302 flow   home screen; app/article opens f694-696
                  23.123
S6   [694,841)    23.123-   4.905 flow   article reading: headline, food photography (toast/eggs), interior/retail
                  28.028                 imagery, 'Visit Us' panel; slow scrolls
S7   [841,931)    28.028-   3.003 flow   multitasking: article window -> floating card -> docked right pane, blurred
                  31.031                 home icons fade in left
S8   [931,1105)   31.031-   5.806 flow   split view: Maps left (grid streets, pin, map pan f967+, blue route draws
                  36.837                 f1015+) + article right; bottom dock bar
S9   [1105,1213) 36.837-    3.604 flow   two-hand gestures/pinch f1153-1176; panes shrink to cards f1213-1218
                 40.440                  revealing home
S10 [1213,1272) 40.440-     1.969 flow   unfolded landscape home (widgets left, icon grid right); finger scrolls f1255-
                42.409                   1271; video app opens f1272
S11 [1272,1319) 42.409-     1.568 flow   streaming detail page (teal underwater key art, play button)
                43.977
S12 [1319,1471) 43.977-     5.072 flow   full-width landscape playback: underwater scene, teal club scene, faces,
                49.049                   dance floor, man closeup blue/red light; pause overlay early


S13 [1471,1561) 49.049-     3.003 flow   playback continues portrait; finger swipe up f1556+
                52.052
S14 [1561,1632) 52.052-     2.369 flow   Messages group thread w/ video PiP (paused underwater scene)
                54.421
S15 [1632,1735) 54.421-     3.437 flow   stable top-video/bottom-Messages split; club-scene playback continues
                57.858
S16 [1735,1933) 57.858-     6.607 CUT    home-screen close-up: weather widget 50F, app grid; static hold; camera
                64.464                   zooms in f1929-1932
S17 [1933,2049) 64.464-     3.871 flow   summary overlay holds over home screen
                68.335
S18 [2049,2098) 68.335-     1.635 flow   home screen revealed, wider hand-held view
                69.970
S19 [2098,2161) 69.970-     2.102 flow   pill holds over home screen
                72.072
S20 [2161,2275) 72.072-     3.804 flow   plain home screen hold; second hand enters f2241+, two-hand grip
                75.876
S21 [2275,2311) 75.876-     1.201 flow   unfold to landscape home w/ widgets
                77.077
S22 [2311,2359) 77.077-     1.602 flow   landscape home w/ notification list
                78.679
S23 [2359,2497) 78.679-     4.605 flow   edge-on thin profile float; rotates showing USB-C port + speaker holes
                83.283                   f2433+; slow rise
S24 [2497,2568) 83.283-     2.369 flow   layered ghost stack builds
                85.652
S25 [2568,2642) 85.652-     2.469 flow   abstract translucent layered glass sheets fill frame, slow drift
                88.121
S26 [2642,2757) 88.121-     3.837 CUT    device + hovering layer stack slowly condenses/descends, merging into
                91.959                   single panel f2719+
S27 [2757,3054) 91.959-     9.910 CUT    zigzag foldable array; screen content fades in f2785+; long slow push-in
                101.868                  across panels w/ lock screens and hinge x-ray internals
S28 [3054,3110) 101.868- 1.869 CUT       tent/book panels slowly open flat, hinge detail
                103.737
S29 [3110,3191) 103.737- 2.703 CUT       chevron top-down; screen dims, x-ray internals fade in f3125+; chevron x-ray
                106.440                  array holds

[PDF page 110]
S30 [3191,3335) 106.440- 4.805 CUT    interior close-up holds; chip fades in f3219+; chip prominent
                111.244
S31 [3335,3459) 111.244- 4.137 CUT    landscape gameplay: colorful stylized fighter action; ends ~f3447, hands
                115.382               rotate device to white back w/ dual-camera plateau f3450+
S32 [3459,3740) 115.382- 9.376 CUT    outdoor rear-cam selfie: device unfolds f3517+, half-open left=back w/
                124.758               cameras right=Camera UI selfie preview (woman yellow); bg pans to
                                      trees/sky; finger taps shutter f3705-3712, screen flashes dark f3713-3716
                                      (capture)
S33 [3740,3804) 124.758- 2.135 CUT    captured selfie portrait (woman yellow, pool floats above) drifts Ken-Burns-
                126.893               style on black; dark flash f3777 then photo returns
S34 [3804,3876) 126.893- 2.402 CUT    device lowers toward stump
                129.296
S35 [3876,4004) 129.296- 4.271 CUT    tent-mode as tripod: Camera UI preview of cyclist group; group
                133.567               arranges/crouches into frame behind device; pose holds
S36 [4004,4102) 133.567- 3.270 flow   dual-panel capture review
                136.837
S37 [4102,4134) 136.837- 1.068 CUT    back close-up; FLASH fires f4109-4111 (bright blink; pair 2.85 - sub-threshold
                137.904               viewed event, documented)
S38 [4134,4246) 137.904- 3.737 CUT    blink-fade slideshow: group-bikes still; second still (group kneeling) f4169+;
                141.642               third still (man carrying bike overhead) f4201+; slow drift
S39 [4246,4296) 141.642- 1.668 CUT    FaceTime Video incoming call; slow camera pull-back reveals lounge
                143.310
S40 [4296,4435) 143.310- 4.638 flow   GROUP FaceTime: woman left + two men right; camera pull-back/orbit over
                147.948               lounge w/ white curtains; self-view thumbnail bottom-left
S41 [4435,4460) 147.948- 0.834 flow   effects menu open/scroll/dismiss
                148.782
S42 [4460,4570) 148.782- 3.670 flow   camera orbits to oblique side angle; call visible at angle (viewing-angle
                152.452               showcase); window glare f4471+; device tilts
S43 [4570,4707) 152.452- 4.571 CUT    Duo FaceTime outer-display posture: rear dual-camera plateau + Apple logo
                157.024               facing out, live group call on cover display (two participants + self-PiP top-
                                      left); woman smiles at screen; green camera indicator
S44 [4707,4797) 157.024- 3.003 CUT    white void; dual-panel: left page blurred Messages list w/ red avatars, right
                160.027               page dark document; finger scrolls left-page list f4759+
S45 [4797,4849) 160.027- 1.735 flow   resize gesture
                161.762
S46 [4849,4916) 161.762- 2.236 flow   fullscreen dark doc w/ brake photo + spec column; finger scrolls, lifts f4885+,
                163.997               re-grip
S47 [4916,5006) 163.997- 3.003 flow   portrait notes page w/ inline video window; hands withdraw f4981+
                167.000
S48 [5006,5066) 167.000- 2.002 flow   half-fold dual-panel: left panel dark w/ calendar+photo widgets, right panel
                169.002               portrait photo; tent posture
S49 [5066,5144) 169.002- 2.603 CUT    stand-mode clock; room lights DIM to black f5092+; face dims f5102+; RED
                171.605               night-mode clock on black f5105+


S50 [5144,5194) 171.605- 1.668 flow   stand clock restore, grab/lift
                173.273
S51 [5194,5233) 173.273- 1.301 flow   landscape lock screen over dune wallpaper; rotate begins f5227+
                174.574
S52 [5233,5279) 174.574- 1.535 flow   cover-screen lock holds
                176.109
S53 [5279,5321) 176.109- 1.401 flow   incoming-call screen holds; tilt f5319+
                177.511
S54 [5321,5383) 177.511- 2.069 flow   title card + legal hold
                179.579
S55 [5383,5443) 179.579- 2.002 CUT    Apple logo card + same legal fine print; holds to END f5442
                181.581

[PDF page 111]
Boundary notes: - S2 f106: in-shot unlock ~f106-108 (wallpaper zoom, home icons build) - S3
f322: KEY TRANSFORM: physical unfold f322-336 (rotate f322-324, opens book-like f325-330,
fully unfolded f331+) - S4 f437: Photos app opens f437-438 - S5 f625: pinch-out to home f637-
642 (blur close anim) - S7 f841: window shrinks to floating card f841-846; drag left f853+;
card docks right, SPLIT VIEW builds f877-888 - S8 f931: Maps opens left pane f931-936 - S9
f1105: panes swap sides in-shot f1105-1116 (article left, Maps right) - S12 f1319: playback
starts f1319-1320 - S13 f1471: notification pill overlays top-left f1471-1476; device rotates to
portrait, video follows f1489-1500 - S14 f1561: Messages slides in left split f1561-1572 -> full
thread; video PiP top-right f1597+; drag PiP f1615-1620 - S15 f1632: video re-expands to top
split over Messages f1620-1633 - S16 f1735: CUT f1734->f1735: first hard cut, playback split -
> home-screen close-up (sheet-observed) - S17 f1933: AI notification-summary overlay slides
down f1933-1944 - S18 f2049: overlay dismisses up f2049-2052; camera zooms out f2080-
2082 - S19 f2098: now-playing pill expands at top f2098-2104 (sheet scale), collapses f2158-
2160 - S21 f2275: device unfolds + rotates to landscape home f2275-2293 - S22 f2311:
notification list slides in left f2311-2316; finger taps f2326+ - S23 f2359: camera tilts to edge-
on profile f2359+; hand releases, device floats f2407+ - S24 f2497: display-stack VFX begins
f2497+: translucent display-layer ghost panels stack above device; rush/zoom into layers
f2542-2544 - S26 f2642: CUT f2641->f2642: abstract layers -> edge-on device w/ hovering
layer stack (sheet-observed) - S27 f2757: CUT f2756->f2757: zigzag array of many folding
devices, hinges visible (sheet-observed) - S28 f3054: CUT f3053->f3054: two panels leaning
tent/book-like edge-on (sheet-observed) - S29 f3110: CUT f3109->f3110: chevron top-down
view of open foldable (sheet-observed) - S30 f3191: CUT f3190->f3191: interior close-up x-ray,
battery+speaker grill, 9:41 glass reflection top-left (sheet-observed) - S31 f3335: CUT f3334-
>f3335: two hands hold device landscape, vivid game on white bg (sheet-observed) - S32
f3459: CUT f3458->f3459: outdoor brick path + greenery, dark device back (sheet-observed) -
S33 f3740: CUT f3739->f3740 (after f3738 black frame): captured portrait photo on black
(sheet-observed) - S34 f3804: CUT f3803->f3804: man by mountain bike holds folded device,
stump foreground, VERTICAL-orient footage (sheet-observed) - S35 f3876: CUT f3875->f3876:
device in tent mode on outdoor log/table, cyclists preview, finger taps (sheet-observed) - S36
f4004: screen dims + content rotates f4004-4008 (capture/transition); device unfolds to dual-
screen: captured photo left + live preview right; left dims off f4045+, relights w/ photo f4087+
- S37 f4102: CUT f4101->f4102: close-up device back, camera plateau + screen sliver w/
group photo (sheet-observed) - S38 f4134: CUT f4133->f4134: group photo (bikes) on left half
vs black right (sheet-observed) - S39 f4246: CUT f4245->f4246: hands hold unfolded device
landscape, FaceTime incoming call (sheet-observed) - S40 f4296: FaceTime control column
appears right edge f4296; second participant panel slides in f4319+ (group call) - S41 f4435:
finger taps f4434+, FaceTime effects/menu panel opens f4435+; scrolls list f4441-4452,
dismisses f4453 - S43 f4570: CUT f4569->f4570: woman holds device BACK-to-camera (sheet-
observed) - S44 f4707: CUT f4706->f4707: WHITE VOID, hands unfold closed device, screen
lights mid-unfold (sheet-observed) - S45 f4797: SPLIT-VIEW RESIZE: divider dragged right
f4797+, article page expands f4813+, list collapses to thin strip f4843+ - S46 f4849: article
now fullscreen f4849+ - S47 f4916: SWAP f4916: device PORTRAIT, fitness notes page w/
purple panel + bottom keyboard (in-shot orientation/content swap); keyboard dismisses
f4923+ - S48 f5006: SWAP f5006: hand holds device HALF-FOLDED, dual-panel photo view (in-
shot swap) - S49 f5066: CUT f5065->f5066: device in STAND/tent mode landscape, yellow
analog clock face (sheet-observed) - S50 f5144: lights RISE f5144+; yellow clock bright
f5147+; hand enters f5166+, grabs f5173+ - S51 f5194: hands fold from stand, UNFOLD to full
landscape f5194+ - S52 f5233: FOLD closed f5233-5244; cover screen lock f5245+ - S53
f5279: SWAP f5278-5279: incoming-call contact poster (dissolve; pair 6.18 - sub-threshold
viewed event, documented) - S54 f5321: END CARD wipes in f5321+: 'iPhone Duo' wordmark;
legal fine print f5323+ - S55 f5383: CUT f5382->f5383: Apple logo card + legal (sheet-

[PDF page 112]
observed; pair 2.16 - metric-missed cut, near-identical white cards)

Text targets (crop-verified verbatim) are in ocr.json; unverified targets in uncertainties.md.

[PDF page 113]
3. Style library (corpus learning)
```
