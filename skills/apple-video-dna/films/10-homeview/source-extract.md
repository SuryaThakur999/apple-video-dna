# Source extract: film 10 chapter (pp79-91)

Verbatim from the 168-page study with page markers. Line breaks as extracted.

```
[PDF page 79]
Film 10: Apple HomeView

Creative summary and breakdown

Film: apple-homeview (Apple CDN HLS product film, VARIANT of the YouTube target — see
source.json). 4496 frames, 24000/1001 fps (23.976), 187.481 s. hevc 1920x1080 yuv420p10le
bt709. sha256 aff2b387f3e7726bd178a93234ef9c79c20544f131d195d246c6a172f5943d68.
Decoded analysis resolution: 960x540 (never "native").

Structure

106 shots, 105 boundaries: 104 hard cuts + 1 fade-to-black (f4353, pair 90.85). No
dissolves/morph-transitions between shots; in-shot UI builds/scrolls/swaps are content events,
not boundaries. Partition half-open [start,end), contiguous, asserted no gaps/overlaps. Every
boundary pixel-verified with boundary pair strips (bd-002..bd-106).

Viewing

the first viewing pass: every frame 1-4496 viewed as 188 labeled full-frame grid sheets
(pa000-pa187) at 960x540. Cut verification: exceedance-vs-ledger both-ways check (metric
exceedances reconciled against the first viewing pass cut log in both directions), then strip
verification of all 105 boundaries, then 36 crop-zoom verbatim reads at text targets.

Banking corrections vs the first viewing pass ledger

      f3342 corrected to f3341 (off-by-one; pair metric 71.27 at f3341, 0.94 at f3342).
      f2521 MISSED CUT added (pair 90.35; same-scene angle change to straight-on

[PDF page 80]
       recognition UI — sheet-scale viewing missed it; found only via the both-ways metric
       cross-check).
       f4353 fade-to-black boundary added (pair 90.85).
       3 boundaries are true visual cuts with metrics BELOW threshold (2111, 3187, 3882; pair
       3.588/6.232/4.867 <= 18.411) — strip-confirmed under continuous lighting/reframe.
       Threshold-only detection would miss all three.

Metrics

       pair mean-abs-diff @480p: median 4.071, MAD 2.390, threshold med+6MAD = 18.411 -
       > 148 exceedances.
       SSIM perceptual delta @480p: median 0.09216, MAD 0.07469, threshold 0.5403 -> 108
       exceedances.
       Union: 151 frames; 102 on boundary frames, 49 in-shot in 16 events (all adjudicated to
       in-shot causes: UI build f1132-1133, egg-handling f1634-1638, pan blur f2814-2823,
       person/animal motion f2850-2853/3424/3617/3677-3678/3721, etc.).
       Motion events (foreground residual after global translation compensation): 136 events,
       threshold 11.774 (see motion_events.json).

Story beats (19)

intro_title → morning_routine → siri_ai_recipe → breakfast_table_talk → french_toast_answer →
home_screen_calendar → facetime_brooks → find_my_supers → breakfast_wind_down →
messages → recognition_privacy → smart_home_control → cereal_morning →
facetime_front_door → music_search → leaving_home → day_wind_down → outro_lockup →
end_card. See story_beats.json for spans and per-shot VTT cue overlap. The film is a single
continuous morning-story: device clocks advance 7:03 → 7:30 across the film.

Text

Verbatim bank in ocr.json (28 shot-level entries, all crop-verified at 36 crop targets). Headline
verbatim: title 'Introducing' + ' HomeView'; 'Built for'/'Siri AI'; recipe card 'French Toast' /
'Taste of Home · 15 min. · Serves 4' / 'Ingredients'/'Start Cooking'; answer card 'No, French
toast is not originally from France. Its earliest known origins trace back to ancient Rome, and
in France, a similar dish is called "pain perdu" or "lost bread".' + 'Wikipedia +4'; 'GOOD
MORNING, MARGOT'; 'Recognizes up to 6 people'; 'Hands-free FaceTime'; Find My super
sequence; Messages 'C u at 7:20???'/'OMW'/'Delivered'; 'Recognizing...'; 'Private'/'Private for
everyone'; 'Thermostat' 'Cooling to 70'; 'Control your smart home'; 'Front Door'/'Live'; Music
search 'Worldwide'/'Snööper'; 'Room-filling sound'; 'Cocoa Spheres'; 'Designed for life at
home'; 'Welcome Home'; full end-card fine print incl. 'Siri AI is available in beta in HomeView
software version 27.2.' and support.apple.com/148587. Crop-verification corrections to the
first viewing pass: clock '3:10' was 7:10 (S36); 'note cards' were calendar events; 'Cu' was 'C
u'; 'Cooling 70' was 'Cooling to 70'; 'Yeahhhhh' was 'Yeahhhh'; typed search query 'apple ba'
NOT VERIFIED and dropped; jersey 'STAR PATRIOT 81' NOT VERIFIED, downgraded to partial
'PATRI...'/'PAT...'.

Clock signature

NO 9:41 sighting anywhere in film 10. Device clocks run story time 7:03 → 7:30: 7:03 (recipe
UI), 7:05 (calendar), 7:10 (incoming call + end-call), 7:12 (Messages + recognition setup), 7:21
(thermostat), 7:29 → 7:30 (end device). All crop-verified.

[PDF page 81]
Audio

No listening route. main16k.wav from the manifest's explicit 'English Audio' Main Audio 2ch
playlist (187.584 s). 273 energy onsets (10 ms RMS rises). VTT: 134 raw cues, 105
deduplicated; opens '[BIRDS CHIRPING]' + '♪ Energetic percussive music ♪'; cues are source-
of-truth words. Cue-to-onset median delta 0.112 s; 32/105 boundaries within 100 ms of an
onset. Timestamp proximity only — no beat-sync or audible-character claims.

Provenance

Apple CDN HLS manifest via the film library (sources.json). Product-film VARIANT labeling per
corpus precedent. On-screen product/spec claims (incl. 'Siri AI', 'HomeView software version
27.2', 'Apple Intelligence') are OBSERVED FILM CONTENT, not verified Apple product facts. CGI
labels INFERRED. coverage.json stays complete:false; independent verification decides any
"passed" marking.

Source and coverage proof

      Source: official Apple stream for https://www.apple.com/apple-homeview/ (free HLS
      manifest, no login; same film as published on Apple's YouTube channel; VARIANT label).
      File hash sha256:aff2b387f3e7726b...
      Codec/geometry: hevc 1920x1080 yuv420p10le bt709; timebase 24000/1001; duration
      187.584 s; frames decoded: 4496; metric rows for every decoded frame (full rate).
      Coverage flag: complete = false (standing bounded-pass convention).
      Audio: 273 onsets (window 10ms, rise>=0.02 or 4x median rise, >=250ms separation);
      explicit 'English Audio' Main Audio 2ch playlist from the same HLS manifest

Chronological shot table

#   Frames      Time      Dur    Content                                         Exit boundary
    [start,end) (s)       (s)
1   [1,167)     0.0-      6.924 dark living room at night; small smart-display   film_start
                6.924           device (HomeView) on dark wood cabinet
                                showing family photo (people on bench vs
                                green foliage); staircase behind; room lights
                                rise gradually f50+; title fades in ~f58-60
2   [167,234)   6.924-    2.794 close-up book stack on dark wood table; lamp     cut (CUT f166->f167: hard cut (strip
                9.718           glow top-right; camera tracks right past         bd-002))
                                sleeping curly-haired dog on dog bed,
                                checkered floor, skateboard in corner; books
                                exit frame right
3   [234,276)   9.718-    1.752 bright bathroom/vanity interior, white glass-    cut (CUT f233->f234: hard cut (strip
                11.47           door cabinet, warm lit vanity; kid (dark hoodie, bd-003))
                                shorts) enters ~f241, washes face/drinks at
                                sink, wipes face, adjusts hair/headphones at
                                mirror
4   [276,326)   11.47-    2.085 woman (blonde, light blue shirt) in hallway      cut (CUT f275->f276: hard cut (strip
                13.555          calling out, knocks/gestures, reaches for door   bd-004))
                                handle ~f313-320
5   [326,360)   13.555-   1.418 man (dark curly hair, glasses, plaid shirt) at   cut (CUT f325->f326: hard cut (strip
                14.973          kitchen counter/coffee machine, fridge with      bd-005))
                                photo magnets behind; turns toward camera
6   [360,394)   14.973-   1.418 woman puts on glasses/headband in hallway        cut (CUT f359->f360: hard cut (strip
                16.391                                                           bd-006))
7   [394,423)   16.391-   1.21   kid (green hoodie) in room doorway, white       cut (CUT f393->f394: hard cut (strip
                17.601           door + stained-glass window, hand on chest,     bd-007))

[PDF page 82]
                                   talking/reacting
8    [423,478)    17.601-   2.294 dad at stove, low angle, woman in background cut (CUT f422->f423: hard cut (strip
                  19.895          doorway; cooking + talking                   bd-008))
9    [478,518)    19.895-   1.668 WIDE kitchen: dad at island left, kid entering    cut (CUT f477->f478: hard cut (strip
                  21.563          right; checkered floor, stools, range hood; kid   bd-009))
                                  by window drinks, woman far background
10   [518,594)    21.563-   3.17   CLOSE-UP HomeView device on cabinet; in-        cut (CUT f517->f518: hard cut (strip
                  24.733           shot screen events: family photo wipes to       bd-010))
                                   white ~f521-523, message card UI builds
                                   ~f529-540 (message from Mom with French
                                   Toast recipe link + recipe photo); device holds
                                   card; fine-print disclaimer line below device

11   [594,626)    24.733-   1.335 dad holding white bowl, animated                  cut (CUT f593->f594: hard cut (strip
                  26.068          reaction/talking, leaning forward; woman at       bd-011))
                                  sink in background
12   [626,669)    26.068-   1.793 hand-held device close-up: recipe card 'French cut (CUT f625->f626: hard cut (strip
                  27.861          Toast'; in-shot ~f643-648 screen scrolls to    bd-012))
                                  recipe instructions page and flanking text
                                  changes
13   [669,706)    27.861-   1.543 dining room wide: dad arms foreground w/          cut (CUT f668->f669: hard cut (strip
                  29.404          bowl, exits right; woman in yellow cardigan       bd-013))
                                  background reacts, hands on hips; device on
                                  cabinet left showing recipe text
14   [706,733)    29.404-   1.126 kid drinks from milk jug, dark OTS foreground,    cut (CUT f705->f706: hard cut (strip
                  30.53           window behind                                     bd-014))
15   [733,773)    30.53-    1.668 woman in yellow cardigan holding cloth/bag,       cut (CUT f732->f733: hard cut (strip
                  32.199          talking; device on cabinet left shows recipe      bd-015))
                                  text page
16   [773,809)    32.199-   1.502 dad passes milk jug to kid at window, exits       cut (CUT f772->f773: hard cut (strip
                  33.7            left; kid holds small object, talking             bd-016))
17   [809,858)    33.7-     2.044 woman in yellow cardigan behind cabinet w/        cut (CUT f808->f809: hard cut (strip
                  35.744          device foreground (text page); talking,           bd-017))
                                  reacting, looks up smiling
18   [858,878)    35.744-   0.834 dad at counter w/ bowl, frontal, talking          cut (CUT f857->f858: hard cut (strip
                  36.578                                                            bd-018))

19   [878,900)    36.578-   0.918 woman from behind at window, turns around         cut (CUT f877->f878: hard cut (strip
                  37.496          (yellow cardigan, plaid skirt)                    bd-019))
20   [900,935)    37.496-   1.46   dad at counter again, talking                    cut (CUT f899->f900: hard cut (strip
                  38.956                                                            bd-020))
21   [935,980)    38.956-   1.877 device close-up: answer card about French         cut (CUT f934->f935: hard cut (strip
                  40.832          toast origins + photo                             bd-021))
22   [980,1009)   40.832-   1.21   woman at window (S19 framing), talking           cut (CUT f979->f980: hard cut (strip
                  42.042                                                            bd-022))
23   [1009,1035) 42.042-    1.084 blonde woman at counter puts on black             cut (CUT f1008->f1009: hard cut
                 43.126           glasses, smirks, reaches for device               (strip bd-023))
24   [1035,1096) 43.126-    2.544 blonde profile, leaning, writing w/ pen; lifts    cut (CUT f1034->f1035: hard cut
                 45.671           phone/device, taps; super persists (left, then    (strip bd-024))
                                  right)
25   [1096,1122) 45.671-    1.084 blonde leaning, looking down at device            cut (CUT f1095->f1096: hard cut
                 46.755           (reverse angle)                                   (strip bd-025))
26   [1122,1170) 46.755-    2.002 device home screen UI; finger taps calendar       cut (CUT f1121->f1122: hard cut
                 48.757           widget ~f1125+, card expands white (in-shot       (strip bd-026))
                                  UI animation = exceedance cluster 1132-
                                  1133, NOT cut); calendar UI holds: month, day
                                  1 red
27   [1170,1188) 48.757-    0.751 blonde leaning over device, talking               cut (CUT f1169->f1170: hard cut
                 49.508                                                             (strip bd-027))
28   [1188,1218) 49.508-    1.251 dad+blonde two-shot at counter w/ device,         cut (CUT f1187->f1188: hard cut

[PDF page 83]
                 50.759           talking                                            (strip bd-028))
29   [1218,1243) 50.759-   1.043 dark-haired woman w/ glasses (patterned             cut (CUT f1217->f1218: hard cut
                 51.802          top/yellow cardigan) at table, talking,             (strip bd-029))
                                 gesturing
30   [1243,1281) 51.802-   1.585 blonde at counter w/ device, frontal close,         cut (CUT f1242->f1243: hard cut
                 53.387          talking                                             (strip bd-030))
31   [1281,1303) 53.387-   0.918 dark-haired woman at table (reverse)                cut (CUT f1280->f1281: hard cut
                 54.304                                                              (strip bd-031))
32   [1303,1334) 54.304-   1.293 curly kid at sink holding glass, dark fg            cut (CUT f1302->f1303: hard cut
                 55.597          silhouette                                          (strip bd-032))
33   [1334,1362) 55.597-   1.168 dark-haired woman drinks from orange glass,         cut (CUT f1333->f1334: hard cut
                 56.765          profile by window                                   (strip bd-033))
34   [1362,1382) 56.765-   0.834 blonde at counter w/ device (S30 framing)           cut (CUT f1361->f1362: hard cut
                 57.599                                                              (strip bd-034))
35   [1382,1433) 57.599-   2.127 dad+blonde two-shot (S28 framing), talking          cut (CUT f1381->f1382: hard cut
                 59.726                                                              (strip bd-035))
36   [1433,1454) 59.726-   0.876 device incoming-call UI, caller photo,              cut (CUT f1432->f1433: hard cut
                 60.602          red/green buttons                                   (strip bd-036))
37   [1454,1475) 60.602-   0.876 blonde at counter w/ device, talking                cut (CUT f1453->f1454: hard cut
                 61.478                                                              (strip bd-037))
38   [1475,1526) 61.478-   2.127 dad+blonde two-shot w/ super; super fades           cut (CUT f1474->f1475: hard cut
                 63.605          ~f1518                                              (strip bd-038))

39   [1526,1594) 63.605-   2.836 device active-call UI: caller video (older man,     cut (CUT f1525->f1526: hard cut
                 66.441          cap/glasses, workshop), call control buttons;       (strip bd-039))
                                 caller video content changes in-shot (more
                                 people ~f1573+)
40   [1594,1612) 66.441-   0.751 dad leaning over device, smiling/reacting           cut (CUT f1593->f1594: hard cut
                 67.192                                                              (strip bd-040))
41   [1612,1639) 67.192-   1.126 close-up hands cracking eggs into pan, egg          cut (CUT f1611->f1612: hard cut
                 68.318          cartons; f1634-1638 in-shot egg-handling            (strip bd-041))
                                 motion (adjudicated NOT cut)
42   [1639,1661) 68.318-   0.918 dad leaning in close to device/camera, talking      cut (CUT f1638->f1639: hard cut
                 69.236          (framing tightens)                                  (strip bd-042))
43   [1661,1699) 69.236-   1.585 device close-up: 'Brooks' active call, two  cut (CUT f1660->f1661: hard cut
                 70.821          people (older man + younger man, workshop), (strip bd-043))
                                 slow zoom
44   [1699,1717) 70.821-   0.751 dad fg w/ bowl, blonde bg at table (dark jacket cut (CUT f1698->f1699: hard cut
                 71.572          over gray top), laughing                        (strip bd-044))
45   [1717,1738) 71.572-   0.876 dark-haired woman w/ glasses (pink top) at          cut (CUT f1716->f1717: hard cut
                 72.447          table by window, gestures/adjusts hair              (strip bd-045))
46   [1738,1767) 72.447-   1.21   dad profile->frontal, talking                      cut (CUT f1737->f1738: hard cut
                 73.657                                                              (strip bd-046))
47   [1767,1794) 73.657-   1.126 device close-up 'Brooks' call, three people in      cut (CUT f1766->f1767: hard cut
                 74.783          workshop video                                      (strip bd-047))
48   [1794,1839) 74.783-   1.877 dad + curly kid (green hoodie) at counter w/        cut (CUT f1793->f1794: hard cut
                 76.66           device; kid exits left ~f1807                       (strip bd-048))
49   [1839,1872) 76.66-    1.376 blonde (dark blazer, light shirt) standing bg,      cut (CUT f1838->f1839: hard cut
                 78.036          dad fg w/ bowl, talking                             (strip bd-049))
50   [1872,1906) 78.036-   1.418 dad frontal at counter w/ device (S48               cut (CUT f1871->f1872: hard cut
                 79.454          framing), talking                                   (strip bd-050))
51   [1906,1952) 79.454-   1.919 device close-up (side angle): 'Brooks' call,        cut (CUT f1905->f1906: hard cut
                 81.373          pastry plate bg; finger taps red end-call           (strip bd-051))
                                 ~f1938-1941; call ends, screen blurs f1942,
                                 shows clock + family photo ~f1947+
52   [1952,1983) 81.373-   1.293 blonde (dark blazer) standing bg center,            cut (CUT f1951->f1952: hard cut
                 82.666          talking/gesturing                                   (strip bd-052))
53   [1983,2012) 82.666-   1.21   dad profile at counter w/ device, turns, talking   cut (CUT f1982->f1983: hard cut

[PDF page 84]
                  83.875                                                              (strip bd-053))
54   [2012,2037) 83.875-    1.043 dark-haired woman (pink top) at table by            cut (CUT f2011->f2012: hard cut
                 84.918           window w/ paper, glasses                            (strip bd-054))
55   [2037,2111) 84.918-    3.086 blonde (dark blazer) standing bg, dad hands         cut (CUT f2036->f2037: hard cut
                 88.005           fg; super text cycles in-shot: fades in ~f2048,     (strip bd-055))
                                  swaps ~f2058, ~f2065, ~f2072
56   [2111,2144) 88.005-    1.376 dark-haired woman (pink top) at table, eating,      cut (CUT f2110->f2111: visual cut
                 89.381           looks up                                            STRIP-CONFIRMED, weak metric
                                                                                      (pair 3.59 <= thr): 'Find My stuff'
                                                                                      woman -> dark-haired woman at
                                                                                      table (strip bd-056))
57   [2144,2176) 89.381-    1.335 curly kid drinks from milk jug at fridge; dad       cut (CUT f2143->f2144: hard cut
                 90.716           enters left ~f2159, takes plate                     (strip bd-057))
58   [2176,2257) 90.716-    3.378 dad carries/serves plates to kids at table; eats    cut (CUT f2175->f2176: hard cut
                 94.094           toast; girl looks right; dad exits bg               (strip bd-058))
59   [2257,2304) 94.094-    1.96   wide kitchen: kid fg at table w/ device            cut (CUT f2256->f2257: hard cut
                 96.054            (colorful/cartoon screen), girl bg center w/       (strip bd-059))
                                   device, bowl fg
60   [2304,2340) 96.054-    1.502 closer two-shot: girl taps device, kid fg profile   cut (CUT f2303->f2304: hard cut
                 97.556                                                               (strip bd-060))
61   [2340,2378) 97.556-    1.585 device Messages UI, slow zoom                       cut (CUT f2339->f2340: hard cut
                 99.141                                                               (strip bd-061))
62   [2378,2429) 99.141-    2.127 S60 two-shot framing, girl taps/types, kid          cut (CUT f2377->f2378: hard cut
                 101.268          leans in eating                                     (strip bd-062))
63   [2429,2461) 101.268- 1.335 kid holds device w/ small white sphere                cut (CUT f2428->f2429: hard cut
                 102.603        accessory, window bg                                  (strip bd-063))
64   [2461,2491) 102.603- 1.251 kid profile at table w/ cream can + device on         cut (CUT f2460->f2461: hard cut
                 103.854        stand                                                 (strip bd-064))
65   [2491,2521) 103.854- 1.251 close-up device UI, hand swiping; recognition         cut (CUT f2490->f2491: hard cut
                 105.105        setup screen, kid fg oof                              (strip bd-065))
66   [2521,2546) 105.105- 1.043 straight-on device screen close-up:                   cut (CUT f2520->f2521: MISSED in
                 106.148        recognition UI                                        the first viewing pass sheet viewing;
                                                                                      found via exceedance-vs-ledger
                                                                                      both-ways check (pair 90.35);
                                                                                      same-scene angle change to
                                                                                      straight-on screen close-up (strip
                                                                                      bd-066))
67   [2546,2598) 106.148- 2.169 kid at table w/ device; super swaps in-shot           cut (CUT f2545->f2546: hard cut
                 108.317        ~f2561+                                               (strip bd-067))
68   [2598,2625) 108.317- 1.126 girl at table by window, eating pastry                cut (CUT f2597->f2598: hard cut
                 109.443                                                              (strip bd-068))
69   [2625,2647) 109.443- 0.918 dad at table w/ device on stand (pinkish              cut (CUT f2624->f2625: hard cut
                 110.36         screen), tapping                                      (strip bd-069))
70   [2647,2702) 110.36-    2.294 device home-control tiles (photos,                  cut (CUT f2646->f2647: hard cut
                 112.654          thermostat); swipes to full-screen blue             (strip bd-070))
                                  thermostat UI
71   [2702,2778) 112.654- 3.17     dad at table w/ device, blonde enters bg then      cut (CUT f2701->f2702: hard cut
                 115.824           exits left; super typewriter-builds in-shot        (strip bd-071))
72   [2778,2805) 115.824- 1.126 girl peeking from upstairs dormer window,             cut (CUT f2777->f2778: hard cut
                 116.95         dark fg                                               (strip bd-072))
73   [2805,2884) 116.95-    3.295 blonde mom in kitchen; camera pans right       cut (CUT f2804->f2805: hard cut
                 120.245          revealing dark-haired young woman (plaid       (strip bd-073))
                                  overshirt, jersey) w/ cereal box; blonde walks
                                  fg left. ADJUDICATED: clusters 2814-2823 (pan
                                  blur) and 2850-2853 (person motion) = in-
                                  shot, NOT cuts

74   [2884,2902) 120.245- 0.751 girl at table by window, writing, looks up            cut (CUT f2883->f2884: hard cut
                 120.996                                                              (strip bd-074))

[PDF page 85]
75   [2902,2922) 120.996- 0.834 white dog on cushion, checkered floor               cut (CUT f2901->f2902: hard cut
                 121.83                                                             (strip bd-075))
76   [2922,2947) 121.83-    1.043 family (mom, dad, kid) around device w/           cut (CUT f2921->f2922: hard cut
                 122.873          sphere at table                                   (strip bd-076))
77   [2947,2983) 122.873- 1.502 device FaceTime UI: woman by garden wall,           cut (CUT f2946->f2947: hard cut
                 124.374        red/yellow call buttons                             (strip bd-077))
78   [2983,3005) 124.374- 0.918 girl at window putting on cream cardigan            cut (CUT f2982->f2983: hard cut
                 125.292                                                            (strip bd-078))
79   [3005,3037) 125.292- 1.335 family around device at table, girl joins, cereal   cut (CUT f3004->f3005: hard cut
                 126.626        boxes                                               (strip bd-079))
80   [3037,3074) 126.626- 1.543 girl w/ cardigan standing by window, talking,       cut (CUT f3036->f3037: hard cut
                 128.17         buttoning                                           (strip bd-080))
81   [3074,3148) 128.17-    3.086 wide dining/kitchen group; girl w/ cardigan       cut (CUT f3073->f3074: hard cut
                 131.256          walks fg and exits; family looks toward her       (strip bd-081))
82   [3148,3187) 131.256- 1.627 mom+dad+kid closer, girl fg back-of-head, all       cut (CUT f3147->f3148: hard cut
                 132.883        watching device                                     (strip bd-082))

83   [3187,3237) 132.883- 2.085 device close-up: live cam of 2 people outside, cut (CUT f3186->f3187: visual cut
                 134.968        red X + yellow bell buttons bottom; girl arrives STRIP-CONFIRMED, weak metric
                                in cam frame                                     (pair 6.23 <= thr): punch-in reframe
                                                                                 to Front Door cam (strip bd-083))
84   [3237,3255) 134.968- 0.751 girl enters doorway smiling, parents fg             cut (CUT f3236->f3237: hard cut
                 135.719                                                            (strip bd-084))
85   [3255,3279) 135.719- 1.001 mom+dad+kid at device smiling                       cut (CUT f3254->f3255: hard cut
                 136.72                                                             (strip bd-085))
86   [3279,3302) 136.72-    0.959 girl in doorway w/ bag, smiling; then w/ drink    cut (CUT f3278->f3279: hard cut
                 137.679                                                            (strip bd-086))
87   [3302,3341) 137.679- 1.627 mom + kid at counter, mom shows kid                 cut (CUT f3301->f3302: hard cut
                 139.306        phone/screen                                        (strip bd-087))
88   [3341,3368) 139.306- 1.126 close-up hand on device: Music search UI            cut (CUT f3340->f3341: OFF-BY-
                 140.432        (empty field w/ placeholder), tabs, recently-       ONE CORRECTED at banking (the
                                searched result card w/ image; then music           first viewing pass logged f3342;
                                player UI w/ album art                              true cut f3341, pair 71.27): boy ->
                                                                                    search-UI close-up (strip bd-088))
89   [3368,3400) 140.432- 1.335 wide kitchen: mom+kid at island, girl joins,        cut (CUT f3367->f3368: hard cut
                 141.767        woman passes bg                                     (strip bd-089))
90   [3400,3431) 141.767- 1.293 scruffy terrier on checkered floor looking          cut (CUT f3399->f3400: hard cut
                 143.06         up/barking; f3424 exceedance = in-shot bark         (strip bd-090); cluster 3400-3403 =
                                motion (NOT cut)                                    cut spillover; 3407-3409 = in-shot
                                                                                    dog motion (NOT cut))
91   [3431,3475) 143.06-    1.835 device macro: speaker grille + player UI          cut (CUT f3430->f3431: hard cut
                 144.895                                                            (strip bd-091))
92   [3475,3514) 144.895- 1.627 mom at device talking/gesturing, kids at table      cut (CUT f3474->f3475: hard cut
                 146.521        fg, dad bg                                          (strip bd-092))
93   [3514,3553) 146.521- 1.627 wide kitchen behind kid: mom bg talking,            cut (CUT f3513->f3514: hard cut
                 148.148        family at island                                    (strip bd-093))
94   [3553,3608) 148.148- 2.294 living room wide: woman + man at                    cut (CUT f3552->f3553: hard cut
                 150.442        window/table w/ device, coats on wall; device       (strip bd-094))
                                purple screen on table; people moving
95   [3608,3647) 150.442- 1.627 kitchen island: kid in green hoodie                 cut (CUT f3607->f3608: hard cut
                 152.069        reaches/interacts w/ white spherical device,        (strip bd-095); clusters 3617 and
                                mom bg                                              3626-3634 = in-shot kid motion
                                                                                    (NOT cuts))
96   [3647,3700) 152.069- 2.211 girl w/ backpack + mom + boy in front hall,         cut (CUT f3646->f3647: hard cut
                 154.279        leaving/waving                                      (strip bd-096); cluster 3677-3678 =
                                                                                    in-shot boy crossing fg (NOT cut))
97   [3700,3730) 154.279- 1.251 dad plaid/glasses by window; woman w/ cap           cut (CUT f3699->f3700: hard cut
                 155.53         enters fg late                                      (strip bd-097); cluster f3721 = in-
                                                                                    shot woman entering fg (NOT cut))

[PDF page 86]
98   [3730,3882) 155.53-    6.34   kitchen profile two-shot: dad + woman (dark       cut (CUT f3729->f3730: hard cut
                 161.87            blazer, bun) at counter, she drinks coffee,       (strip bd-098))
                                   talking; she sips again ~f3845+
99   [3882,3922) 161.87-    1.668 close-up woman by glass cabinet; smiles,           cut (CUT f3881->f3882: visual cut
                 163.538          turns to go                                        STRIP-CONFIRMED, weak metric
                                                                                     (pair 4.87 <= thr): two-shot ->
                                                                                     woman close-up by glass cabinet
                                                                                     (strip bd-099))
100 [3922,3972) 163.538- 2.085 dad close-up by window, slight smile                  cut (CUT f3921->f3922: hard cut
                165.624                                                              (strip bd-100))
101 [3972,4016) 165.624- 1.835 wide kitchen: dad w/ bowl beside white                cut (CUT f3971->f3972: hard cut
                167.459        rounded countertop device (product); static           (strip bd-101))
102 [4016,4086) 167.459- 2.92      device close-up: smart display on table           cut (CUT f4015->f4016: hard cut
                170.379            showing clock over family photo (dad, 2 kids,     (strip bd-102))
                                   dog)
103 [4086,4162) 170.379- 3.17      wide kitchen: dad holding glass at table, small   cut (CUT f4085->f4086: hard cut
                173.548            silver spherical speaker foreground; gestures     (strip bd-103))
                                   while talking
104 [4162,4224) 173.548- 2.586 wide low kitchen (checkered floor, island);           cut (CUT f4161->f4162: hard cut
                176.134        person at window bg                                   (strip bd-104))
105 [4224,4353) 176.134- 5.38      device on table w/ person at window bg; super cut (CUT f4223->f4224: hard cut
                181.515            'Welcome Home' fades in ~f4268; device        (strip bd-105))
                                   clock flips 7:29 -> 7:30 ~f4273; super
                                   scramble-transitions to ' HomeView' logo
                                   lockup ~f4305-4315; holds
106 [4353,4497) 181.515- 6.006 black, then legal fine-print block static on          fade (FADE f4352->f4353: fade to
                187.521        black                                                 black (pair 90.85); black frames
                                                                                     f4353-4376; fine-print legal block
                                                                                     fades in ~f4377 and holds to end)


Story mechanism (beats)

      intro_title (1,167)): dark living room, lights rise on HomeView device hero; title
      'Introducing' + ' HomeView' (~f58-60); device photo shows family w/ gold '2028'
      graduation balloons (crop f100)
      morning_routine (167,518)): family waking: 'ALGEBRA 1' book stack, bathroom,
      hallway wake-up calls, coffee, kids, breakfast kitchen; establishes household before
      device use
      siri_ai_recipe (518,669)): device message card 'I found a message from Mom with a
      link to a French Toast recipe from Taste of Home.' + flanking 'Built for'/'Siri AI'; recipe
      card 'French Toast', 'Taste of Home - 15 min. - Serves 4', 'Ingredients'/'Start Cooking',
      clock 7:03; in-shot scroll to 'Step 1' instructions, flanking 'Cooking'->'Simplified'; fine
      print 'Available in English to start. Usage limits may apply.'
      breakfast_table_talk (669,935)): dining/kitchen ensemble dialogue around breakfast
      prep
      french_toast_answer (935,1096)): device answer card: 'No, French toast is not
      originally from France. Its earliest known origins trace back to ancient Rome, and in
      France, a similar dish is called "pain perdu" or "lost bread".' + source 'Wikipedia +4'
      home_screen_calendar (1096,1433)): device home screen 'GOOD MORNING,
      MARGOT', Music/Intercom/Home/FaceTime icons, 'WEDNESDAY 1', calendar events
      'Presentation re... 8-9AM', 'Board budget m... 9:15-10:15AM'; 'Recognizes up to 6 people'
      super (f1055, S24); calendar 'April' w/ 'CANCELED: Harper's ride 7:40-7:45AM'
      strikethrough + 'Presentation rehearsal 8-9AM', clock 7:05
      facetime_brooks (1433,2037)): incoming call 'Brooks'/'Calling Margot' clock 7:10;
      'Hands-free FaceTime' super (S38); active call w/ workshop video (older man + others,
      2-3 people across S39/43/47); eggs cracked mid-call; end call -> clock 7:10 over foliage

[PDF page 87]
      (S51)
      find_my_supers (2037,2144)): super sequence 'Find My phone' -> 'Find My friends' ->
      'Find My keys' -> 'Find My stuff' (S55 in-shot cycling); S56 = weak-metric visual cut
      (strip bd-056)
      breakfast_wind_down (2144,2340)): plates served, family eats; girl taps device
      messages (2340,2429)): Messages UI: 'Yeahhhh sounds good.' / 'C u at 7:20???' / big
      red heart + 'OMW' + 'Replay' / hand-heart emoji / 'Today 7:12 AM' / 'Delivered'
      recognition_privacy (2429,2598)): recognition setup 'Recognition Required to Open
      M...' + 'Use Personal Devi...' clock 7:12 (S65); missed-cut S66 straight-on 'Recognizing...'
      + 'Keep looking at this screen until you're recognized.'; supers 'Private' -> 'Private for
      everyone' (S67; cream can 'REAL CREAM' bg)
      smart_home_control (2598,2778)): device home-control tiles -> thermostat UI
      'Thermostat'/'Cooling to'/'70'/'70°'/'30%' clock 7:21 (S70); super typewriter-build 'Control
      your smart home' (S71)
      cereal_morning (2778,2983)): girl at dormer window; pan reveals young woman
      (jersey partial 'PATRI...') w/ 'Cocoa Spheres' cereal box (S73); writing girl, dog on
      cushion, family around device
      facetime_front_door (2983,3341)): FaceTime UI woman by garden wall (S77); device
      live cam 'Front Door'/'Live' w/ 2 people + red X/yellow bell (S83, weak-metric cut S83 at
      3187); girl arrives home smiling
      music_search (3341,3553)): Music search UI: placeholder 'Artists, Songs, Lyrics, and
      More', tabs 'Apple Music'/'Library', 'RECENTLY SEARCHED', result 'Worldwide'/'Song ·
      Snööper'; player 'Worldwide'/'Snööper'; terrier barking; speaker grille macro + player UI;
      'Room-filling sound' super
      leaving_home (3553,3972)): living room, kid w/ spherical device, front-hall exit w/
      backpack (jersey partial 'PAT...'), kitchen goodbyes; 'Cocoa Spheres' box bg (S99)
      day_wind_down (3972,4162)): dad beside countertop device; device clock '7:29' red
      over sideways family photo (2 kids + woman + dog); spherical speaker fg
      outro_lockup (4162,4353)): super 'Designed for life at home' (S104); 'Welcome Home'
      fade-in + device clock flip 7:29->7:30, scramble transition to ' HomeView' lockup (S105)
      end_card (4353,4497)): fade to black f4353 (pair 90.85); legal fine print fades in
      ~f4377: 'Sequences shortened...' incl. 'Siri AI is available in beta in HomeView software
      version 27.2.' + support.apple.com/148587

Original recreation recipe

106 shots, half-open [start,end), t = (f-1)*1001/24000. 104 hard cuts + 1 fade-to-black
(f4353).

#    Frames      t (s)     Dur    Content
                           (s)
S1   [1,167)     0.000-    6.924 dark living room at night; small smart-display device (HomeView) on dark wood
                 6.924           cabinet showing family photo (people on bench vs green foliage); staircase behind;
                                 room lights rise gradually f50+; title fades in ~f58-60
S2   [167,234)   6.924-    2.794 close-up book stack on dark wood table; lamp glow top-right; camera tracks right
                 9.718           past sleeping curly-haired dog on dog bed, checkered floor, skateboard in corner;
                                 books exit frame right
S3   [234,276)   9.718-    1.752 bright bathroom/vanity interior, white glass-door cabinet, warm lit vanity; kid (dark
                 11.470          hoodie, shorts) enters ~f241, washes face/drinks at sink, wipes face, adjusts
                                 hair/headphones at mirror
S4   [276,326)   11.470-   2.085 woman (blonde, light blue shirt) in hallway calling out, knocks/gestures, reaches for
                 13.555          door handle ~f313-320
S5   [326,360)   13.555-   1.418 man (dark curly hair, glasses, plaid shirt) at kitchen counter/coffee machine, fridge
                 14.973          with photo magnets behind; turns toward camera

[PDF page 88]
S6    [360,394)    14.973-   1.418 woman puts on glasses/headband in hallway
                   16.391
S7    [394,423)    16.391-   1.210 kid (green hoodie) in room doorway, white door + stained-glass window, hand on
                   17.601          chest, talking/reacting
S8    [423,478)    17.601-   2.294 dad at stove, low angle, woman in background doorway; cooking + talking
                   19.895
S9    [478,518)    19.895-   1.668 WIDE kitchen: dad at island left, kid entering right; checkered floor, stools, range
                   21.563          hood; kid by window drinks, woman far background
S10   [518,594)    21.563-   3.170 CLOSE-UP HomeView device on cabinet; in-shot screen events: family photo wipes
                   24.733          to white ~f521-523, message card UI builds ~f529-540 (message from Mom with
                                   French Toast recipe link + recipe photo); device holds card; fine-print disclaimer
                                   line below device
S11   [594,626)    24.733-   1.335 dad holding white bowl, animated reaction/talking, leaning forward; woman at sink
                   26.068          in background
S12   [626,669)    26.068-   1.793 hand-held device close-up: recipe card 'French Toast'; in-shot ~f643-648 screen
                   27.861          scrolls to recipe instructions page and flanking text changes
S13   [669,706)    27.861-   1.543 dining room wide: dad arms foreground w/ bowl, exits right; woman in yellow
                   29.404          cardigan background reacts, hands on hips; device on cabinet left showing recipe
                                   text
S14   [706,733)    29.404-   1.126 kid drinks from milk jug, dark OTS foreground, window behind
                   30.530
S15   [733,773)    30.530-   1.668 woman in yellow cardigan holding cloth/bag, talking; device on cabinet left shows
                   32.199          recipe text page
S16   [773,809)    32.199-   1.502 dad passes milk jug to kid at window, exits left; kid holds small object, talking
                   33.700
S17   [809,858)    33.700-   2.044 woman in yellow cardigan behind cabinet w/ device foreground (text page); talking,
                   35.744          reacting, looks up smiling
S18   [858,878)    35.744-   0.834 dad at counter w/ bowl, frontal, talking
                   36.578
S19   [878,900)    36.578-   0.918 woman from behind at window, turns around (yellow cardigan, plaid skirt)
                   37.496
S20   [900,935)    37.496-   1.460 dad at counter again, talking
                   38.956
S21   [935,980)    38.956-   1.877 device close-up: answer card about French toast origins + photo
                   40.832
S22   [980,1009)   40.832-   1.210 woman at window (S19 framing), talking
                   42.042
S23   [1009,1035) 42.042-    1.084 blonde woman at counter puts on black glasses, smirks, reaches for device
                  43.126
S24   [1035,1096) 43.126-    2.544 blonde profile, leaning, writing w/ pen; lifts phone/device, taps; super persists (left,
                  45.671           then right)
S25   [1096,1122) 45.671-    1.084 blonde leaning, looking down at device (reverse angle)
                  46.755
S26   [1122,1170) 46.755-    2.002 device home screen UI; finger taps calendar widget ~f1125+, card expands white
                  48.757           (in-shot UI animation = exceedance cluster 1132-1133, NOT cut); calendar UI
                                   holds: month, day 1 red
S27   [1170,1188) 48.757-    0.751 blonde leaning over device, talking
                  49.508
S28   [1188,1218) 49.508-    1.251 dad+blonde two-shot at counter w/ device, talking
                  50.759
S29   [1218,1243) 50.759-    1.043 dark-haired woman w/ glasses (patterned top/yellow cardigan) at table, talking,
                  51.802           gesturing
S30   [1243,1281) 51.802-    1.585 blonde at counter w/ device, frontal close, talking
                  53.387
S31   [1281,1303) 53.387-    0.918 dark-haired woman at table (reverse)
                  54.304
S32   [1303,1334) 54.304-    1.293 curly kid at sink holding glass, dark fg silhouette

[PDF page 89]
                  55.597
S33   [1334,1362) 55.597-   1.168 dark-haired woman drinks from orange glass, profile by window
                  56.765
S34   [1362,1382) 56.765-   0.834 blonde at counter w/ device (S30 framing)
                  57.599
S35   [1382,1433) 57.599-   2.127 dad+blonde two-shot (S28 framing), talking
                  59.726
S36   [1433,1454) 59.726-   0.876 device incoming-call UI, caller photo, red/green buttons
                  60.602
S37   [1454,1475) 60.602-   0.876 blonde at counter w/ device, talking
                  61.478
S38   [1475,1526) 61.478-   2.127 dad+blonde two-shot w/ super; super fades ~f1518
                  63.605
S39   [1526,1594) 63.605-   2.836 device active-call UI: caller video (older man, cap/glasses, workshop), call control
                  66.441          buttons; caller video content changes in-shot (more people ~f1573+)
S40   [1594,1612) 66.441-   0.751 dad leaning over device, smiling/reacting
                  67.192
S41   [1612,1639) 67.192-   1.126 close-up hands cracking eggs into pan, egg cartons; f1634-1638 in-shot egg-
                  68.318          handling motion (adjudicated NOT cut)
S42   [1639,1661) 68.318-   0.918 dad leaning in close to device/camera, talking (framing tightens)
                  69.236
S43   [1661,1699) 69.236-   1.585 device close-up: 'Brooks' active call, two people (older man + younger man,
                  70.821          workshop), slow zoom
S44   [1699,1717) 70.821-   0.751 dad fg w/ bowl, blonde bg at table (dark jacket over gray top), laughing
                  71.572
S45   [1717,1738) 71.572-   0.876 dark-haired woman w/ glasses (pink top) at table by window, gestures/adjusts hair
                  72.447
S46   [1738,1767) 72.447-   1.210 dad profile->frontal, talking
                  73.657
S47   [1767,1794) 73.657-   1.126 device close-up 'Brooks' call, three people in workshop video
                  74.783
S48   [1794,1839) 74.783-   1.877 dad + curly kid (green hoodie) at counter w/ device; kid exits left ~f1807
                  76.660
S49   [1839,1872) 76.660-   1.376 blonde (dark blazer, light shirt) standing bg, dad fg w/ bowl, talking
                  78.036
S50   [1872,1906) 78.036-   1.418 dad frontal at counter w/ device (S48 framing), talking
                  79.454
S51   [1906,1952) 79.454-   1.919 device close-up (side angle): 'Brooks' call, pastry plate bg; finger taps red end-call
                  81.373          ~f1938-1941; call ends, screen blurs f1942, shows clock + family photo ~f1947+
S52   [1952,1983) 81.373-   1.293 blonde (dark blazer) standing bg center, talking/gesturing
                  82.666
S53   [1983,2012) 82.666-   1.210 dad profile at counter w/ device, turns, talking
                  83.875
S54   [2012,2037) 83.875-   1.043 dark-haired woman (pink top) at table by window w/ paper, glasses
                  84.918
S55   [2037,2111) 84.918-   3.086 blonde (dark blazer) standing bg, dad hands fg; super text cycles in-shot: fades in
                  88.005          ~f2048, swaps ~f2058, ~f2065, ~f2072
S56   [2111,2144) 88.005-   1.376 dark-haired woman (pink top) at table, eating, looks up
                  89.381
S57   [2144,2176) 89.381-   1.335 curly kid drinks from milk jug at fridge; dad enters left ~f2159, takes plate
                  90.716
S58   [2176,2257) 90.716-   3.378 dad carries/serves plates to kids at table; eats toast; girl looks right; dad exits bg
                  94.094
S59   [2257,2304) 94.094-   1.960 wide kitchen: kid fg at table w/ device (colorful/cartoon screen), girl bg center w/
                  96.054          device, bowl fg
S60   [2304,2340) 96.054-   1.502 closer two-shot: girl taps device, kid fg profile

[PDF page 90]
                   97.556
S61   [2340,2378) 97.556-     1.585 device Messages UI, slow zoom
                  99.141
S62   [2378,2429) 99.141-     2.127 S60 two-shot framing, girl taps/types, kid leans in eating
                  101.268
S63   [2429,2461) 101.268- 1.335 kid holds device w/ small white sphere accessory, window bg
                  102.603
S64   [2461,2491) 102.603- 1.251 kid profile at table w/ cream can + device on stand
                  103.854
S65   [2491,2521) 103.854- 1.251 close-up device UI, hand swiping; recognition setup screen, kid fg oof
                  105.105
S66   [2521,2546) 105.105- 1.043 straight-on device screen close-up: recognition UI
                  106.148
S67   [2546,2598) 106.148- 2.169 kid at table w/ device; super swaps in-shot ~f2561+
                  108.317
S68   [2598,2625) 108.317- 1.126 girl at table by window, eating pastry
                  109.443

S69   [2625,2647) 109.443- 0.918 dad at table w/ device on stand (pinkish screen), tapping
                  110.360
S70   [2647,2702) 110.360- 2.294 device home-control tiles (photos, thermostat); swipes to full-screen blue
                  112.654        thermostat UI
S71   [2702,2778) 112.654- 3.170 dad at table w/ device, blonde enters bg then exits left; super typewriter-builds in-
                  115.824        shot
S72   [2778,2805) 115.824- 1.126 girl peeking from upstairs dormer window, dark fg
                  116.950
S73   [2805,2884) 116.950- 3.295 blonde mom in kitchen; camera pans right revealing dark-haired young woman
                  120.245        (plaid overshirt, jersey) w/ cereal box; blonde walks fg left. ADJUDICATED: clusters
                                 2814-2823 (pan blur) and 2850-2853 (person motion) = in-shot, NOT cuts
S74   [2884,2902) 120.245- 0.751 girl at table by window, writing, looks up
                  120.996
S75   [2902,2922) 120.996- 0.834 white dog on cushion, checkered floor
                  121.830
S76   [2922,2947) 121.830- 1.043 family (mom, dad, kid) around device w/ sphere at table
                  122.873
S77   [2947,2983) 122.873- 1.502 device FaceTime UI: woman by garden wall, red/yellow call buttons
                  124.374
S78   [2983,3005) 124.374- 0.918 girl at window putting on cream cardigan
                  125.292
S79   [3005,3037) 125.292- 1.335 family around device at table, girl joins, cereal boxes
                  126.626
S80   [3037,3074) 126.626- 1.543 girl w/ cardigan standing by window, talking, buttoning
                  128.170

S81   [3074,3148) 128.170- 3.086 wide dining/kitchen group; girl w/ cardigan walks fg and exits; family looks toward
                  131.256        her
S82   [3148,3187) 131.256- 1.627 mom+dad+kid closer, girl fg back-of-head, all watching device
                  132.883
S83   [3187,3237) 132.883- 2.085 device close-up: live cam of 2 people outside, red X + yellow bell buttons bottom;
                  134.968        girl arrives in cam frame
S84   [3237,3255) 134.968- 0.751 girl enters doorway smiling, parents fg
                  135.719
S85   [3255,3279) 135.719- 1.001 mom+dad+kid at device smiling
                  136.720
S86   [3279,3302) 136.720- 0.959 girl in doorway w/ bag, smiling; then w/ drink
                  137.679
S87   [3302,3341) 137.679- 1.627 mom + kid at counter, mom shows kid phone/screen
                  139.306

[PDF page 91]
S88   [3341,3368) 139.306- 1.126 close-up hand on device: Music search UI (empty field w/ placeholder), tabs,
                  140.432        recently-searched result card w/ image; then music player UI w/ album art
S89   [3368,3400) 140.432- 1.335 wide kitchen: mom+kid at island, girl joins, woman passes bg
                  141.767
S90   [3400,3431) 141.767- 1.293 scruffy terrier on checkered floor looking up/barking; f3424 exceedance = in-shot
                  143.060        bark motion (NOT cut)
S91   [3431,3475) 143.060- 1.835 device macro: speaker grille + player UI
                  144.895
S92   [3475,3514) 144.895- 1.627 mom at device talking/gesturing, kids at table fg, dad bg
                  146.521
S93   [3514,3553) 146.521- 1.627 wide kitchen behind kid: mom bg talking, family at island
                  148.148

S94   [3553,3608) 148.148- 2.294 living room wide: woman + man at window/table w/ device, coats on wall; device
                  150.442        purple screen on table; people moving
S95   [3608,3647) 150.442- 1.627 kitchen island: kid in green hoodie reaches/interacts w/ white spherical device,
                  152.069        mom bg
S96   [3647,3700) 152.069- 2.211 girl w/ backpack + mom + boy in front hall, leaving/waving
                  154.279
S97   [3700,3730) 154.279- 1.251 dad plaid/glasses by window; woman w/ cap enters fg late
                  155.530
S98   [3730,3882) 155.530- 6.340 kitchen profile two-shot: dad + woman (dark blazer, bun) at counter, she drinks
                  161.870        coffee, talking; she sips again ~f3845+
S99   [3882,3922) 161.870- 1.668 close-up woman by glass cabinet; smiles, turns to go
                  163.538
S100 [3922,3972) 163.538- 2.085 dad close-up by window, slight smile
                 165.624
S101 [3972,4016) 165.624- 1.835 wide kitchen: dad w/ bowl beside white rounded countertop device (product); static
                 167.459
S102 [4016,4086) 167.459- 2.920 device close-up: smart display on table showing clock over family photo (dad, 2
                 170.379        kids, dog)
S103 [4086,4162) 170.379- 3.170 wide kitchen: dad holding glass at table, small silver spherical speaker foreground;
                 173.548        gestures while talking
S104 [4162,4224) 173.548- 2.586 wide low kitchen (checkered floor, island); person at window bg
                 176.134
S105 [4224,4353) 176.134- 5.380 device on table w/ person at window bg; super 'Welcome Home' fades in ~f4268;
                 181.515        device clock flips 7:29 -> 7:30 ~f4273; super scramble-transitions to ' HomeView'
                                logo lockup ~f4305-4315; holds
S106 [4353,4497) 181.515- 6.006 black, then legal fine-print block static on black
                 187.521


Audio: VTT captions only (no listening route); energetic percussive music per VTT + [SFX]
captions; 273 measured energy onsets. On-screen text: see ocr.json. On-screen claims are
observed film content, not verified Apple product facts.
```
