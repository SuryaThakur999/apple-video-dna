# Source extract: film 1 chapter (pp6-11)

Verbatim from the 168-page study with page markers. Line breaks as extracted.

```
[PDF page 6]
Film 1: Mac mini

Creative summary and breakdown

Evidence tags: MEASURED = computed from decoded frames/audio; OBSERVED = visually
read at 960x540; INFERRED = reasoned from the two; UNKNOWN = not established. Nothing
here claims listening, fonts, or production software.

Form

       909 frames, 23.976 fps, 37.913 s (MEASURED, source.json). One confirmed cut in the
       entire film: f857, a hard cut into the legal end card (MEASURED pair diff 20.798;
       OBSERVED content swap).
       The body of the film is a single continuous transformation chain: device -> showcase ->
       clay figure -> car -> hot-rod -> robot -> multitasking tableau -> rocket -> smoke reveal
       -> end card (OBSERVED; shots.json).
       The f857 cut is an anchor match cut on the black Apple logo: the logo holds position and
       scale across the cut (bbox f856 xywh [451,223,57,70] (xyxy inclusive (451,223)-
       (507,292)) on device top face vs f857 [450,223,58,70] ((450,223)-(507,292)) alone;
       centers (479.0,257.5) vs (478.5,257.5): offset dx -0.5px, dy 0; scale w1.018/h1.000;
       mask 2532/2570 px; within 1px at 960 (2px at native) tolerance) while device, flanking
       text and shadow vanish (MEASURED+OBSERVED). Whether a zoom is involved is
       UNKNOWN.

Motion language

       Camera work inside shot 1 is staged product cinematography: push-ins, low orbits
       around the idling hot-rod (f421-442), a high upper-right angle for the donut tableau, and
       a gentle settle onto the centered device for the end card (OBSERVED).
       Motion density is concentrated in transformation and liftoff intervals: pixel-diff
       exceedances cluster at f424-430 and f730-784 (MEASURED, pixeldiff.json).
       Every one of the 53 pixel-diff transition candidates was adjudicated NO CUT; the film's
       internal boundaries are transformations, not cuts (MEASURED+OBSERVED,
       adjudications.json).

Storytelling

       14 beats (story_beats.json). Arc: product assembles itself, proves strength (workout),
       speed (car/hot-rod), versatility (robot multitasking tableau), then aspiration (rocket
       liftoff), resolving to the plain product end card and a legal card (OBSERVED).
       Text events are beat boundaries without cuts: "The Mighty" appears at f803, "Mac mini /
       with M6" at f814 (OBSERVED; OCR-confirmed on f803/f814/f830, ocr.json).

Color and light

       Flat light-gray studio backgrounds, saturated clay colors (green bumper, red-orange
       rocket panels, pink brain, blue energy and ignition accents), white end card, flat gray
       legal card (OBSERVED + MEASURED aggregates, visual_dna.json).

[PDF page 7]
      Soft even studio lighting; glow effects (blue energy at f135, ignition f683-696) act as in-
      shot light sources (OBSERVED).

Audio

      Official Apple English VTT captions recovered from the film's own HLS manifest
      (transcript.json): 19 timed cues - an upbeat electronic music bed, a playful voiced
      narration, and SFX markers ([ZAPPING], [ENGINE REVVING], [RUMBLING AND ROARING]).
      No listening performed; caption text is source-of-truth for words, music content beyond
      caption descriptions UNKNOWN.
      Narration carries the spec claims aloud (OBSERVED via captions): "up to 40 percent
      faster CPU and two times faster graphics" (7.33-10.8s over the workout), "dual Neural
      Engines" (14.7s), "up to four times faster AI performance and two times faster storage"
      (19.76-24s over the tableau), "sending your productivity into the stratosphere" (26.2-
      29.1s at ignition), "Um, but still... you know, mini." (32.2-34.6s over the reveal). Cue-to-
      visual links in av_sync.json.
      Measured: 60+ RMS onsets (audio-onsets.json); numeric onset/peak proximity in
      av_sync.json is not perceptual verification.

Phase 8 - master story/behavior questions (verbatim questions, evidence-tagged
answers)

Q1. Audience, product, single core promise, likely desired feeling? Product: Mac mini
with M6 chip (OBSERVED: "Mac mini / with M6" f814, t=33.908s; chip lettering "M6" f100,
t=4.129s). Core promise (stated): "The Mighty" (f803, t=33.450s) - outsized capability in a
small object, demonstrated not claimed through the transformation chain. Audience:
INFERRED - compact-desktop buyers with creative/technical workloads; the multitasking
tableau props (MIDI keyboard, camera, envelope, lightbulb, joystick, molecule, whiteboard,
f493-506, t=20.562-21.104s) point at music, photo, communication, ideas, play, science and
planning. Desired feeling: INFERRED - delight and effortless power. No humans, prices, specs
or UI are shown (OBSERVED negative evidence).

Q2. First 0-3 seconds? Question/tension? Why watch beyond 3s? f1-72 (0.000-3.003s):
a dark void in which parts of the device assemble around a central chip (OBSERVED visual).
The withholding is VISUAL ONLY: the official caption already names the product - "Say hello to
the new Mac mini..." at 0.502-2.302s and "...and its all-new M6 chip." at 3.460-4.985s
(OBSERVED via captions, transcript.json) - so the audio identifies the product while the
imagery withholds its formed shape. Whether any viewer actually hears it that way is a
perceptual UNKNOWN (no listening). Visual tension: an object is forming but not yet
identifiable. The visual payoff, the chip entering at f92 (3.829s), lands just past the 3s line; the
assembly motion itself is the retention device. INFERRED: the viewer stays to see what the
parts become.

Q3. Beat-by-beat narrative arc? Hook: dark assembly f1-92. Premise: the product itself,
showcased f93-198. Demonstration: strength (workout f199-302) then speed (car, donuts
f319-379, hot-rod f380-442). Escalation: robot transformation f443-465 into the multitasking
tableau f466-656 (many simultaneous capabilities). Payoff: rocket transformation and liftoff
f657-772 - the aspiration peak. Reveal/resolution: smoke parts to the calm product f773-842;
"The Mighty" f803; name f814; static end card f814-856. CTA: NONE observed; the film ends
on a legal card f857-909 (OBSERVED negative evidence). Structure follows hook-premise-
demonstration-escalation-payoff-resolution with the CTA replaced by restraint.

[PDF page 8]
Q4. Where does proof enter? Through product behavior in metaphor: one-armed lift of the
device (f243-302 interval, workout beat), rear I/O close-ups (f425-427, f447-450), full
underside and port layout during the somersault (f663-672). Through macro detail: chip
lettering f100, front ports f142/f150. Through typography: "with M6" f814. Crucially, the spec
claims are SPOKEN, not shown: official captions carry "up to 40 percent faster CPU", "two
times faster graphics", "dual Neural Engines", "up to four times faster AI performance", "two
times faster storage" (transcript.json; each claim lands on its metaphor beat, av_sync.json).
On-screen, the only performance words are the legal line "Performance testing against
previous generation Mac mini" (f857-909) - which substantiates the narrated comparisons.

Q5. What is withheld, simplified, delayed, repeated? Cognitive-load control?
Withheld on screen: all specs, price, UI, software, human context (OBSERVED); the specs exist
only in narration (captions). Delayed: any on-screen text until f803 (33.4s of 37.9s); the
product name until f814. Simplified: one object, one background, one transformation chain at
a time; each beat replaces the last rather than layering. Repeated: the Apple logo - top face
f776-842, end card f814-856, legal card f857-909 - anchoring brand through every scale
change. The single continuous take (one confirmed cut, MEASURED) removes edit-processing
load entirely.

Q6. Which details create premium restraint, clarity, confidence? One cut in 37.9s
(MEASURED). Flat light-gray backgrounds throughout (OBSERVED). A 2.1s static hold on the
final end card (f814-856) and a 2.2s static legal card (f857-909) - the film ends still, not loud.
The faint, small legal line (f857-909) rather than a claim banner. Centered composition and
soft single shadow on the end card (f814-856). Slow camera settle into the reveal (f783-802).
The anchor match cut at f857 holds the logo exactly (dx -0.5px, MEASURED) - a confident,
invisible transition.

Q7. What works only for this format/category? Counterexamples? Format-specific
(INFERRED): the continuous-transformation chain works because the product is a small static
object whose story is capability, not interface; a device whose value is screen content could
not carry 34 textless seconds. Within-film caution: the tableau f466-656 is the densest
cognitive interval and the only place props approach clutter - a longer film could not sustain
that density. Cross-category counterexamples: UNKNOWN until corpus phases compare the
other 11 films (per master rule 8, no Apple-wide generalization from one video).

Q8. How would the same principle work for a completely new brand, product, copy,
soundtrack, assets? INFERRED mechanism, platform-neutral: map each product claim to
one physical metaphor; order them strength -> speed -> versatility -> aspiration; execute as
one continuous transformation with no internal cuts; withhold all copy until the final fifth; hold
a static end card; anchor the single closing cut on the brand mark. Product, props, copy,
palette and soundtrack are all replaceable without touching the mechanism. Implementation
detail in recreation_recipe.md; production software remains UNKNOWN.

Open limits

All carried in uncertainties.md. Computed with stated model limits: perceptual delta (1-SSIM
per pair, 480x270 grayscale, ssim-480.json), Lab summaries (sRGB D65 conversion at
decoded analysis resolution 960x540, lab-960.json; decoder-side bt709->sRGB not color-
managed), global/foreground motion (FFT phase correlation + residual, motion-480.json,
translation-only; low-peak translations are unreliable, especially in fast texture/smoke
intervals, and are not camera-move evidence). Still NOT computed: dense optical flow,
systematic small-text OCR/text-change detection, ASR. No listening, no font identification,

[PDF page 9]
variant identity not independently verified beyond official Apple pages+manifests.

Source and coverage proof

       Source: official Apple stream for https://www.apple.com/mac-mini/ (free HLS manifest,
       no login; same film as published on Apple's YouTube channel; VARIANT label). File hash
       sha256:7ce209b50f43fa52...
       Codec/geometry: hevc 1920x1080; timebase 24000/1001; duration 37.913 s; frames
       decoded: 909; metric rows for every decoded frame (full rate).
       Coverage flag: complete = false (standing bounded-pass convention).
       Audio: main16k.wav decoded from official audio m3u8: pcm_s16le 16000 Hz mono,
       decoded duration 37.973312s (ffprobe) vs video 37.912875s (+0.060s). Video file itself
       carries 0 audio streams. Onsets measured (audio-onsets.json); NO listening performed;
       treated as measured-not-heard. Official English VTT captions recovered from the film's
       HLS manifest (transcript.json

Chronological shot table

# Frames      Time       Dur    Content                                                                     Exit
  [start,end) (s)        (s)                                                                                boundary
1   [1,857)     0.0-     35.70 OBSERVED: device assembly around M6 chip; device showcase; clay-figure       hard_cut
                35.702         workout; figure-to-car transformation; car donuts; hot-rod transformation;
                               robot transformation; multitasking tableau with props; solo walk,
                               somersault, rocket transformation; liftoff through smoke; smoke-parting
                               reveal of device top face; end card 'The Mighty' / 'Mac mini / with M6'
2   [857,910)   35.702- 2.17    OBSERVED: legal end card - black Apple logo centered slightly above         film_end
                37.871          midline on flat light-gray background; faint gray legal line 'Performance
                                testing against previous generation Mac mini' below; unchanged f857-909
                                (pair diffs <=0.015)


Story mechanism (beats)

       dark intro into chip reveal (f1-93, 0.0-3.795s): Device assembles around the M6 chip;
       chip lettering verified at native resolution (f100); chip enters frame at f92 (no cut)
       device showcase (f93-199, 3.837-8.217s): Front face ports verified natively
       (f142/f150): two USB-C slots, status LED, round port; blue energy eruption from top-face
       logo at f135
       clay person workout (f199-303, 8.258-12.554s): Push-ups, airborne bridge float, one-
       armed lift, underside wordmark and power button, device-as-head spin, bicep flex, shoe
       squash
       figure-to-car transformation (f303-319, 12.596-13.222s): Shoes gone f311 (bare
       feet, striped socks); hands blacken to tires f315; wheels with yellow hubcaps; car shape
       complete ~f318
       car drives and donuts (f319-380, 13.263-15.766s): Landing f328; spoiler f333-334;
       wheelie with smoke f335-338; rear-face port glimpse f340-341; concentric skid-circle
       donuts f343-368; approach f369-379
       hot-rod transformation and idle orbit (f380-443, 15.807-18.393s): Green bumper
       and oversized rear tires f380-382; twin engines and exhaust stacks f383-398; flames
       ignite f399-402; low camera orbit of idling car f421-442 with rear I/O close-up f425-427
       wheelie into robot transformation (f443-466, 18.435-19.353s): Rear I/O panel
       centered f447-450 (power, HDMI-like, small ports); flames cut f455; steep wheelie f456-
       462; car-to-robot transformation f463-465: accordion arms, claw hands, black boots,
       pink clay brain with electrode studs
       multitasking tableau (f466-563, 19.394-23.398s): One-leg balance with wobble f473-

[PDF page 10]
      486; tentacle arms sprout with floating props f493-506 (MIDI keyboard, camera,
      envelope, lightbulb balloon, joystick, molecule, whiteboard); claw draws bar chart and
      line graph f515-526; camera-tentacle star sparkle f511-514, f536, f575; lightbulb glows
      with rays f547; paper plane f547-552
      tableau variations and dispersal (f563-657, 23.44-27.319s): Pie reshapes into
      clamped bar chart f567-574; plane trajectory doodles f591-592; plane flies past camera
      f595-604; bars unclamp and rise f633-635; pincer lifts lightbulb out top f637-644;
      tentacles carry all props off f645-656
      solo walk, somersault, rocket transformation (f657-693, 27.361-28.82s): Lone
      brain-capped character walks f657-662; somersault shows underside wordmark, power
      button, full rear I/O and vent ring f663-671; red-orange panels deploy, boosters, wings
      with missiles, cockpit dome f673-682; hover with blue ignition glow f683-692
      liftoff and smoke engulfment (f693-773, 28.862-32.157s): Ignition f693-696 (smoke
      puffs, blue flames); steady ascent f697-742; rocket exits top f743-745; frame engulfed
      in churning white smoke f746-772; smoke parting f767-772
      reveal end card (f773-843, 32.199-35.077s): Smoke parts revealing Mac mini top face
      with black Apple logo f776-782; smoke thins to sparse dots f783-802; 'The Mighty'
      appears left of device f803; 'Mac mini / with M6' appears right f814; static end card
      f814-856
      end card hold (f843-857, 35.118-35.661s): Static end-card composition continues to
      f856 (device centered, flanking text, soft shadow, white background)
      legal end card (f857-910, 35.702-37.871s): Hard cut at f857 (anchor match cut on
      logo; zoom not established); black Apple logo centered on flat light gray with faint legal
      line 'Performance testing against previous generation Mac mini'; static to final frame
      f909

Original recreation recipe

A builder following this gets the observed structure, timing and styling. Tags as in analysis.md.
This is a recipe from observation, not a claim about how Apple made the film (production
software: UNKNOWN).

Timeline skeleton (MEASURED frame math: t=(N-1)*1001/24000 s)

  1. f1-92 (0.000-3.787s) Dark intro: device assembles around an M6 chip; chip enters at f92
     without a cut.
  2. f93-198 (3.829-8.216s) Device showcase; blue energy eruption from the top-face logo at
     f135; front ports legible f142/f150.
  3. f199-302 (8.258-12.554s) Clay-figure workout: push-ups, airborne bridge float, one-
     armed lift of the device, device-as-head spin, bicep flex, shoe squash.
  4. f303-318 (12.596-13.221s) Transformation: shoes vanish f311, hands blacken to tires
     f315, wheels with yellow hubcaps, car complete ~f318.
  5. f319-379 (13.263-15.766s) Car lands f328, spoiler f333-334, wheelie with smoke f335-
     338, rear-port glimpse f340-341, skid-circle donuts f343-368 from a high upper-right
     camera.
  6. f380-442 (15.808-18.393s) Hot-rod transformation: green bumper + oversized rear tires
     f380-382, twin engines + exhaust stacks f383-398, flames f399-402; low orbit of the
     idling car f421-442, rear I/O close-up f425-427.
  7. f443-465 (18.435-19.352s) Wheelie f456-462 into robot transformation f463-465:
     accordion arms, claw hands, black boots, pink clay brain with electrode studs.
  8. f466-562 (19.394-23.398s) Multitasking tableau: one-leg balance, tentacle arms with
     floating props (MIDI keyboard, camera, envelope, lightbulb balloon, joystick, molecule,

[PDF page 11]
     whiteboard) f493-506; claw draws charts f515-526; star sparkle f511-514, f536, f575;
     lightbulb glow f547.
  9. f563-656 (23.440-27.319s) Tableau variations: pie-to-bar-chart f567-574, trajectory
     doodles f591-592, plane flyby f595-604, bars rise f633-635, lightbulb lifted out f637-644,
     props carried off f645-656.
 10. f657-692 (27.360-28.821s) Solo walk; somersault f663-672 (underside wordmark, power
     button, rear I/O, vent ring); rocket transformation f673-682; hover with blue ignition
     glow f683-692.
 11. f693-772 (28.862-32.157s) Ignition f693-696, steady ascent f697-742, rocket exits top
     f743-745, full smoke engulfment f746-772.
 12. f773-842 (32.199-35.076s) Smoke parts revealing the device top face with black Apple
     logo f776-782; "The Mighty" appears f803; "Mac mini / with M6" appears f814; static end
     card f814-856.
 13. f857 (35.701s) Hard cut - anchor match cut holding the logo's position/scale.
 14. f857-909 (35.701-37.871s) Legal end card: black Apple logo centered on flat light gray,
     faint line "Performance testing against previous generation Mac mini" below.

Styling rules (OBSERVED)

       Backgrounds: flat light gray throughout; pure white on the end card; no environments or
       props beyond the tableau objects.
       Materials: clay/stop-motion look for figure, vehicle and rocket; glossy product finish for
       the device itself.
       Palette: saturated single-hue props (green, red-orange, pink, blue) against neutral gray;
       black logo; dark gray text.
       Text: sans-serif (font NOT identified); product name set as two lines ("Mac mini" / "with
       M6") right of device; superlative "The Mighty" left of device.
       Cuts: none until f857; all internal changes are continuous transformations.

Measured anchors to hit

       Single cut at 35.701s; logo anchor bbox xywh ~[450-451,223,57-58,70] at 960x540 on
       both sides of the cut (scale ~1.0, center offset dx -0.5px, dy 0; anchor-matchcut-
       f857.json).
       Audio: place measured onsets per audio-onsets.json; numeric visual-peak proximity in
       av_sync.json (not perceptual guidance).

What this recipe cannot tell you

Font files, exact color values in managed color, motion curves (no optical flow), audio
content/mix, and production tooling - all UNKNOWN per uncertainties.md.
```
