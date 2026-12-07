# Source extract: film 9 chapter (pp72-79)

Verbatim from the 168-page study with page markers. Line breaks as extracted.

```
[PDF page 72]
Film 9: iPhone Air

Creative summary and breakdown

Film: iphone-air (Apple CDN HLS product film, VARIANT of the YouTube target — see
source.json). 4337 frames, 30000/1001 fps (29.97), 144.711 s. hevc 1920x1080 yuv420p10le
bt709. sha256 68d29e73b7eaae33cadf5ac344e98ceee38ed660c2258e16d0a8727b160fc9de.
Decoded analysis resolution: 960x540 (never "native").

Structure

41 shots, 40 hard-cut boundaries, no dissolves/morph-transitions between shots. Every
boundary pixel-verified at banking with boundary pair strips. Partition half-open [start,end),
contiguous, no gaps. correction: banking candidate boundary f4237 (end-card snap) proven
spurious (identical logo position/count/bounds, pairdiff 0.001 = JPEG noise) and removed; end
card is one shot [4233,4338).

[PDF page 73]
Viewing

the first viewing pass: every frame 1-4337 viewed as labeled full-frame grids at 960x540.
Frames 1-984 by earlier work (verified), 985-4337 this run. Banking: 41 boundary pair strips,
in-shot exceedance cluster adjudication, crop-zoom verbatim reads at text targets.

Metrics

       pair mean-abs-diff @480p: median 0.707, MAD 0.487, threshold med+6MAD = 3.629.
       SSIM perceptual delta @480p: second global candidate metric (see adjudications.json).
       Union exceedances: 924 frames; 40 on boundary frames, 884 in-shot in 69 events.
       No boundary evaded the thresholds after removed the spurious f4237 candidate. Same-
       layout snaps remain a threshold-blindness risk pattern; every-frame viewing is the
       authority.

Editorial findings

       Punch reframe cuts: f279 (macro→wide), f839, f862 (progressive punch-ins to button
       close-up). Banked as editorial cuts per corpus taxonomy.
       Instant content swap: f4233 solid phone+fingers → line-art outline ghosts (metric 6.65,
       flagged).
       In-shot events NOT cuts: S28 viewfinder capture flashes (2637-2639 blank-out, ~2729-
       2730 capture dim — both align with VTT [CAMERA SHUTTER] cues); S17 crystal-rise
       focus spikes f1664/1665; S40 ghost outline fade-in ~4154-4162.
       End card: line-art ghosts resolve to black Apple logo on pale beige by ~f4236; static
       hold f4233-4337 (one shot; removed the spurious 4237 snap candidate).

Story beats (14)

hook_future → titanium_teardown → lab_hero → color_palette → ceramic_shield → durability →
architecture_plateau → camera_engineering → center_stage_camera → fusion_photos →
a19pro_battery → thin_display → paradox_hero → end_card. See story_beats.json for spans and
VTT evidence. The film's photo sequence S29-S34 maps 1:1 onto the VTT Fusion-camera list
(48MP photo, portraits, landscape, low-light).

Text

Verbatim bank in ocr.json: lower-third credit "Abidur Chowdhury / Industrial Designer, iPhone"
(f180); lock-screen "9:41" at f1000/1667/1690/1955 (recurring Apple signature); "Tue Apr 1"
above "9:41" on the CGI hero (f3753/f3780); viewfinder UI
"ZOOM"/"ROTATE"/"VIDEO"/"PHOTO"; caption "Battery life varies by use." (f3352/f3595).

Audio

No listening route. main16k.wav from the manifest's explicit "English Audio" Main Audio 2ch
playlist (144.725 s). 234 energy onsets (10 ms RMS rises). VTT: 74 raw cues, 54 deduplicated;
named track "Lambent Rag" by Clark + spoken design narrative + [SFX] captions. Cue-to-
onset median delta 0.158 s; 16/40 boundaries within 100 ms of an onset. Timestamp proximity
only — no beat-sync or audible-character claims.

Provenance

[PDF page 74]
Apple CDN HLS manifest via the film library (sources.json). Product-film VARIANT labeling per
corpus precedent. On-screen product/spec claims are OBSERVED FILM CONTENT, not verified
Apple product facts. CGI labels INFERRED. coverage.json stays complete:false; independent
verification decides any "passed" marking.

Source and coverage proof

      Source: official Apple stream for https://www.apple.com/iphone-air/ (free HLS manifest,
      no login; same film as published on Apple's YouTube channel; VARIANT label). File hash
      sha256:68d29e73b7eaae33...
      Codec/geometry: hevc 1920x1080 yuv420p10le bt709; timebase 30000/1001; duration
      144.711 s; frames decoded: 4337; metric rows for every decoded frame (full rate).
      Coverage flag: complete = false (standing bounded-pass convention).
      Audio: 234 onsets (window 10ms, rise>=0.02 or 4x median rise, >=250ms separation);
      explicit 'English Audio' Main Audio 2ch playlist from the same HLS manifest

Chronological shot table

#   Frames      Time      Dur     Content                                                          Exit boundary
    [start,end) (s)       (s)
1   [1,279)     0.0-      9.276   extreme close-up side-profile macro of iPhone Air edge, shallow film_start
                9.276             depth of field; lower-third credit fades in ~115-121 and out
                                  ~241-245
2   [279,455)   9.276-    5.873   wide shot: full iPhone Air balanced edge-down on a fingertip,    cut (CUT f278-
                15.148            thinness hero                                                    >f279: punch-out
                                                                                                   from edge macro
                                                                                                   to wide (editorial
                                                                                                   reframe, corpus
                                                                                                   taxonomy))
3   [455,512)   15.148-   1.902   overhead teardown desk: disassembled iPhone Air components       cut (CUT f454-
                17.05             laid out on work surface                                         >f455: hard cut
                                                                                                   (strip-verified))
4   [512,611)   17.05-    3.303   floor-level low angle: scattered components across floor plane   cut (CUT f511-
                20.354                                                                             >f512: hard cut
                                                                                                   (strip-verified))
5   [611,691)   20.354-   2.669   components floating in air around a person seated at a desk      cut (CUT f610-
                23.023            (design-studio interior)                                         >f611: hard cut
                                                                                                   (strip-verified))
6   [691,740)   23.023-   1.635   device edge macro held between fingers, bright                   cut (CUT f690-
                24.658                                                                             >f691: hard cut
                                                                                                   (strip-verified))
7   [740,811)   24.658-   2.369   dark scene: gloved hands working on bare chassis                 cut (CUT f739-
                27.027                                                                             >f740: hard cut
                                                                                                   (strip-verified))
8   [811,839)   27.027-   0.934   bright side-profile flat-lay of the device                       cut (CUT f810-
                27.961                                                                             >f811: hard cut
                                                                                                   (strip-verified))

9   [839,862)   27.961-   0.767   brighter close side-profile of edge                              cut (CUT f838-
                28.729                                                                             >f839: punch-in to
                                                                                                   brighter edge view
                                                                                                   (editorial reframe,
                                                                                                   corpus taxonomy))
10 [862,887)    28.729-   0.834   extreme close-up of side button                                  cut (CUT f861-
                29.563                                                                             >f862: punch-in to
                                                                                                   button close-up
                                                                                                   (editorial reframe,
                                                                                                   corpus taxonomy))

[PDF page 75]
11 [887,1133)   29.563-   8.208   bright lab: hand-held iPhone Air floats/rotates; lock screen        cut (CUT f886-
                37.771            visible; in-shot motion cluster f944-951 (continuous, no cut)       >f887: hard cut
                                                                                                      (strip-verified))
12 [1133,1208) 37.771-    2.502   warm interior: device floats above open palm                        cut (CUT f1132-
               40.274                                                                                 >f1133: hard cut
                                                                                                      (strip-verified))
13 [1208,1269) 40.274-    2.035   dark stage: silhouette of presenter against large glowing panel;    cut (CUT f1207-
               42.309             panel-top glyph = tiny device-outline silhouettes (graphic, no      >f1208: hard cut
                                  text)                                                               (strip-verified))
14 [1269,1381) 42.309-    3.737   lightbox display: 4 iPhone Air units in 4 colors (light blue,       cut (CUT f1268-
               46.046             cream/gold, white/light, black)                                     >f1269: hard cut
                                                                                                      (strip-verified))
15 [1381,1539) 46.046-    5.272   two devices behind droplet-covered glass, blurred person            cut (CUT f1380-
               51.318             behind glass                                                        >f1381: hard cut
                                                                                                      (strip-verified))
16 [1539,1612) 51.318-    2.436   near-black field of floating particles / crystalline specks         cut (CUT f1538-
               53.754                                                                                 >f1539: hard cut
                                                                                                      (strip-verified))
17 [1612,1667) 53.754-    1.835   dip-to-black f1612-1619, then crystal form rises from black         cut (CUT f1611-
               55.589             f1620+, blurry faceted surface to f1666; f1664/1665 pair            >f1612: hard cut
                                  spikes = in-shot focus/motion, NO cut                               to near-black dip
                                                                                                      span (strip-
                                                                                                      verified))
18 [1667,1816) 55.589-    4.972   bright interior: tilted floating device with glass panel, hand      cut (CUT f1666-
               60.56              reaching in; lock screen visible                                    >f1667: hard cut
                                                                                                      (strip-verified))
19 [1816,1858) 60.56-     1.401   dark room: glowing cream panel with small falling specks            cut (CUT f1815-
               61.962                                                                                 >f1816: hard cut
                                                                                                      (strip-verified))
20 [1858,1976) 61.962-    3.937   device edge-drop fall close-up, then hand lifts device off table;   cut (CUT f1857-
               65.899             lock screen visible at lift                                         >f1858: hard cut
                                                                                                      (strip-verified))
21 [1976,2057) 65.899-    2.703   silhouette of person behind horizontal louvers, backlit             cut (CUT f1975-
               68.602                                                                                 >f1976: hard cut
                                                                                                      (strip-verified))
22 [2057,2113) 68.602-    1.869   wide interior: person walking through bright modern space           cut (CUT f2056-
               70.47                                                                                  >f2057: hard cut
                                                                                                      (strip-verified))
23 [2113,2176) 70.47-     2.102   over-shoulder view down teal-lit corridor with floating glass       cut (CUT f2112-
               72.573             shards                                                              >f2113: hard cut
                                                                                                      (strip-verified))
24 [2176,2276) 72.573-    3.337   extreme close-up: device back corner macro (white unit,             cut (CUT f2175-
               75.909             camera plateau cutout)                                              >f2176: hard cut
                                                                                                      (strip-verified))
25 [2276,2404) 75.909-    4.271   dark lens reveal: light streak sweeping across black, lens          cut (CUT f2275-
               80.18              element emerges; rainbow flare near end                             >f2276: hard cut
                                                                                                      (strip-verified))
26 [2404,2516) 80.18-     3.737   dark overhead workbench: camera-module parts floating and           cut (CUT f2403-
               83.917             assembling                                                          >f2404: hard cut
                                                                                                      (strip-verified))
27 [2516,2615) 83.917-    3.303   extreme close-up: camera plateau with blue lens element             cut (CUT f2515-
               87.22              visible                                                             >f2516: hard cut
                                                                                                      (strip-verified))
28 [2615,2735) 87.22-     4.004   Camera app viewfinder on device: initially two women on             cut (CUT f2614-
               91.224             beach, later five women; capture events f2637-2639                  >f2615: hard cut
                                  (viewfinder blank-out + dimmed return) and ~f2729-2730              (strip-verified))
                                  (capture dim) adjudicated IN-SHOT, no cuts
29 [2735,2776) 91.224-    1.368   full-frame captured photo: five women on beach                      cut (CUT f2734-
               92.593                                                                                 >f2735: hard cut
                                                                                                      from viewfinder to

[PDF page 76]
                                                                                                     full-frame captured
                                                                                                     photo (strip-
                                                                                                     verified))
30 [2776,2916) 92.593-    4.671   white camera plateau macro resolving into X-ray view of            cut (CUT f2775-
               97.264             internals (camera mechanism + logic board)                         >f2776: hard cut
                                                                                                     (strip-verified))
31 [2916,2996) 97.264-    2.669   full-frame photo: man in rust/orange outfit against dried palm cut (CUT f2915-
               99.933             thatch (CORRECTED at banking: subject is a man, earlier ledger >f2916: hard cut
                                  note 'jungle woman' wrong)                                     (strip-verified))
32 [2996,3058) 99.933-    2.069   full-frame photo: man at window at dusk                            cut (CUT f2995-
               102.002                                                                               >f2996: hard cut
                                                                                                     (strip-verified))
33 [3058,3108) 102.002- 1.668     full-frame photo: mountain spires landscape                        cut (CUT f3057-
               103.67                                                                                >f3058: hard cut
                                                                                                     (strip-verified))
34 [3108,3176) 103.67-    2.269   full-frame photo: woman in yellow dress seated in dark             cut (CUT f3107-
               105.939            concrete room                                                      >f3108: hard cut
                                                                                                     (strip-verified))
35 [3176,3352) 105.939- 5.873     dark scene: small device/chip silhouettes inside oval spotlight    cut (CUT f3175-
               111.812                                                                               >f3176: hard cut
                                                                                                     (strip-verified))
36 [3352,3596) 111.812- 8.141     lab table: components morph/assemble on surface, hand              cut (CUT f3351-
               119.953            places battery plate; persistent bottom caption                    >f3352: hard cut
                                                                                                     (strip-verified))
37 [3596,3689) 119.953- 3.103     lab silhouette panels: blurred person behind glass panels,         cut (CUT f3595-
               123.056            floating parts                                                     >f3596: hard cut
                                                                                                     (strip-verified))
38 [3689,3753) 123.056- 2.135     extreme close-up: device thinness held between fingers,            cut (CUT f3688-
               125.192            blurred face behind                                                >f3689: hard cut
                                                                                                     (strip-verified))
39 [3753,3900) 125.192- 4.905     CGI hero: iPhone Air lock screen, glare sweep; bottom              cut (CUT f3752-
               130.097            flashlight/camera icons visible f3899                              >f3753: hard cut
                                                                                                     to CGI hero lock
                                                                                                     screen (strip-
                                                                                                     verified))
40 [3900,4233) 130.097- 11.111 CGI edge-on hero: device edge-on with lock screen, hand               cut (CUT f3899-
               141.208         interaction; ghost line-art outlines fade in ~f4154-4162              >f3900: hard cut
                               (continuous in-shot, NO cut)                                          (strip-verified))
41 [4233,4338) 141.208- 3.503     line-art outline ghosts resolve into solid Apple logo by ~f4236;   cut (CUT f4232-
               144.711            END CARD: black Apple logo centered on pale beige, static hold     >f4233: instant
                                  to film end f4337 correction: banking candidate boundary at        swap solid
                                  f4237 REMOVED - computational comparison showed identical          phone+fingers ->
                                  logo position/count/bounds, pairdiff 0.001 = JPEG noise, no        line-art outline
                                  discontinuity; single shot 4233-4337)                              ghosts (pair metric
                                                                                                     6.65, flagged))


Story mechanism (beats)

      hook_future (1,455)): edge macro + fingertip thinness hero; VTT: 'Our intention was to
      make an iPhone that feels like a piece of the future.' 'Powerful, yet so thin and light, it
      seems to disappear in your hands.'; lower-third credit 'Abidur Chowdhury / Industrial
      Designer, iPhone' (f180)
      titanium_teardown (455,887)): overhead teardown desk, floor-level scattered parts,
      floating parts + person, edge macros, gloved-hands chassis work, flat-lay, punch-in
      reframes 839/862; VTT: 'The core structure is a radically thin frame, made from Grade 5
      spacecraft titanium' 'we polished the frame to a pristine mirrored finish'
      lab_hero (887,1208)): bright lab hand-held float with lock screen '9:41' (f1000); warm
      interior palm float

[PDF page 77]
      color_palette (1208,1381)): dark stage silhouette + glowing panel, then lightbox 4
      iPhones in 4 colors (light blue, cream/gold, white/light, black); VTT: 'crafted in a palette
      of colors that evoke lightness.'
      ceramic_shield (1381,1667)): droplet-glass two devices; dark particle field; dip-to-black
      + crystal rise; VTT: 'For the first time, Ceramic Shield encloses the titanium frame on
      both sides.' 'Our high-temperature process creates nanocrystals, which has significantly
      improved toughness'
      durability (1667,1976)): tilted floating device + hand (9:41 f1667/1690); cream panel
      + falling specks; edge-drop fall + hand lift (9:41 f1955, partial date f1975); VTT: 'three
      times more scratch resistant' [CLATTER] 'It's more durable than any previous iPhone.' -
      CLATTER aligns with edge-drop
      architecture_plateau (1976,2404)): louver silhouette, wide interior walk, teal corridor
      with floating shards, ECU back-corner plateau macro, dark lens reveal; VTT: 'we had to
      rethink the architecture of the iPhone, starting by redesigning our iconic plateau.'
      camera_engineering (2404,2615)): overhead workbench camera-module assembly;
      ECU camera plateau with blue lens element; VTT: 'It's precisely sculpted to fit our
      custom-made chips, components, and innovative camera systems.'
      center_stage_camera (2615,2776)): Camera app viewfinder (2 then 5 women; 'ZOOM'
      pill f2615, 'ROTATE' pill f2734, VIDEO/PHOTO selectors; in-shot capture events 2637-
      2639 and ~2729-2730) then full-frame captured photo of 5 women on beach; VTT: 'The
      new Center Stage camera perfectly frames selfies [CAMERA SHUTTER] in portrait and
      landscape [CAMERA SHUTTER] without turning the phone.' - shutter cues align with the
      two in-shot capture events; ROTATE pill embodies 'without turning the phone'
      fusion_photos (2776,3176)): plateau macro -> X-ray internals, then 4 full-frame
      photos: man in rust outfit vs dried palm (portrait), man at window dusk (portrait),
      mountain spires (landscape), woman in yellow dress dark room (low-light); VTT: 'Our
      Fusion camera is a technical marvel. It captures gorgeous 48-megapixel photos, next-
      gen portraits, majestic landscapes, and incredible low-light images.' - photos map 1:1
      onto the listed categories
      a19pro_battery (3176,3596)): device/chip silhouettes in oval spotlight; lab table
      battery assembly with persistent caption 'Battery life varies by use.' (verbatim f3352,
      f3595); VTT: 'The plateau also houses our latest A19 Pro chip, which is built for Apple
      Intelligence.' 'We then dedicated every last bit of space to our high-density battery,
      resulting in remarkable all-day battery life.'
      thin_display (3596,3900)): lab silhouette panels; ECU thinness between fingers; CGI
      hero lock screen 'Tue Apr 1'/'9:41' (verbatim f3753/f3780); VTT: 'The impossibly thin
      profile allowed us to stretch the display without adding any extra bulk.'
      paradox_hero (3900,4233)): CGI edge-on hero + hand + ghost line-art outlines (fade-in
      ~4154-4162 in-shot); VTT: 'It's our thinnest iPhone ever, with the power of Pro inside. A
      paradox you have to hold to believe. This is iPhone Air.'
      end_card (4233,4338)): line-art ghost outlines resolve into solid Apple logo by ~f4236;
      static end card (black Apple logo on pale beige) holds to f4337; : banking candidate
      boundary at 4237 removed (no discontinuity); closing VTT: music only

Original recreation recipe

41 shots, half-open [start,end), t = (f-1)*1001/30000. All boundaries hard cuts.

#    Frames      t (s)          Dur     Content
                                (s)
S1   [1,279)     0.000-9.276    9.309   side-profile edge macro; lower-third credit f180
S2   [279,455)   9.276-15.148   5.872   wide: device on fingertip (punch-out at 279)

[PDF page 78]
S3   [455,512)   15.148-   1.902   overhead teardown desk
                 17.050
S4   [512,611)   17.050-   3.303   floor-level scattered parts
                 20.354
S5   [611,691)   20.354-   2.669   floating parts + person at desk
                 23.023
S6   [691,740)   23.023-   1.635   device edge macro in fingers
                 24.658
S7   [740,811)   24.658-   2.369   dark gloved-hands chassis
                 27.027
S8   [811,839)   27.027-   0.934   bright side-profile flat-lay
                 27.961
S9   [839,862)   27.961-   0.767   punch-in brighter edge
                 28.729
S10 [862,887)    28.729-   0.834   button close-up
                 29.563
S11 [887,1133)   29.563-   8.208   bright lab hand-held float; 9:41 f1000
                 37.771
S12 [1133,1208) 37.771-    2.503   warm interior palm float
                40.274
S13 [1208,1269) 40.274-    2.035   dark stage silhouette + glowing panel
                42.309
S14 [1269,1381) 42.309-    3.737   lightbox 4 iPhones, 4 colors
                46.046
S15 [1381,1539) 46.046-    5.272   droplet-glass two devices + blurred person
                51.318
S16 [1539,1612) 51.318-    2.436   dark particle/crystal field
                53.754
S17 [1612,1667) 53.754-    1.835   dip-to-black + crystal rise
                55.589
S18 [1667,1816) 55.589-    4.972   bright interior tilted device + hand; 9:41 f1667/1690
                60.561
S19 [1816,1858) 60.561-    1.401   cream panel + falling specks
                61.962
S20 [1858,1976) 61.962-    3.937   edge-drop fall + hand lift; 9:41 f1955; CLATTER
                65.899
S21 [1976,2057) 65.899-    2.703   silhouette behind louvers
                68.602
S22 [2057,2113) 68.602-    1.868   wide interior walk
                70.470
S23 [2113,2176) 70.470-    2.102   teal corridor over-shoulder, floating shards
                72.573
S24 [2176,2276) 72.573-    3.336   ECU back corner macro (plateau)
                75.909
S25 [2276,2404) 75.909-    4.271   dark lens reveal, flare
                80.180
S26 [2404,2516) 80.180-    3.737   overhead workbench camera-module assembly
                83.917
S27 [2516,2615) 83.917-    3.303   ECU camera plateau, blue lens element
                87.220
S28 [2615,2735) 87.220-    4.004   Camera app viewfinder; ZOOM/ROTATE pills; 2 capture events
                91.224
S29 [2735,2776) 91.224-    1.368   captured photo: 5 women beach
                92.592
S30 [2776,2916) 92.592-    4.671   white plateau macro → X-ray internals
                97.264

[PDF page 79]
S31 [2916,2996) 97.264-     2.669   photo: man rust outfit, dried palm
                99.933
S32 [2996,3058) 99.933-     2.069   photo: man at window, dusk
                102.002
S33 [3058,3108) 102.002-    1.668   photo: mountain spires
                103.670
S34 [3108,3176) 103.670-    2.269   photo: woman yellow dress, dark room
                105.939
S35 [3176,3352) 105.939-    5.872   device/chips in oval spotlight
                111.812
S36 [3352,3596) 111.812-    8.141   lab table assembly; caption "Battery life varies by use."
                119.953
S37 [3596,3689) 119.953-    3.103   lab silhouette panels
                123.056
S38 [3689,3753) 123.056-    2.136   ECU thinness between fingers
                125.192
S39 [3753,3900) 125.192-    4.905   CGI hero lock screen "Tue Apr 1"/"9:41"
                130.097
S40 [3900,4233) 130.097-    11.111 CGI edge-on hero + hand + ghost outlines
                141.208
S41 [4233,4338) 141.208-    3.503   line-art ghosts resolve to logo by ~f4236; END CARD: Apple logo on pale
                144.711             beige holds to f4337


Audio: "Lambent Rag" by Clark (VTT credit) + spoken design narrative; no listening route. On-
screen text: see ocr.json. On-screen claims are observed film content, not verified Apple
product facts.
```
