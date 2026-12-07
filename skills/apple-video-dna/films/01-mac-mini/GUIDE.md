# Film 1: Mac mini (held-take reveal)

**One line.** One continuous transformation chain with a single cut at the very end, onto a legal card that keeps the logo exactly where it was. Rhythm comes from the object changing, not from editing.

**Facts (study, p5 catalog + p6-11).** 909 frames, 24000/1001 (23.976 fps), 37.913 s. 2 shots, 1 confirmed cut (f857). 75 audio onsets. Category CAT-A, "product launch / hardware desire" (p132).

## Use this film type when
- The product is a small, mostly static object whose story is capability, not interface. The study says a device whose value is screen content could not carry 34 textless seconds (Q7, p8).
- You want the "premium reveal" end of the rhythm spectrum: 1 cut in 37.9 s (R-RHY-01, R-RHY-02, CE-01).

## The grammar, step by step (all from pp6-11, Template 1 pp134-135)
1. **Hook (about 0-3 s).** Parts assemble in a dark void around a central chip. The product shape is withheld visually. In the source the caption already names the product, so the withholding is visual only (Q2).
2. **Premise.** The product itself on show (f93-198).
3. **Proof as metaphor, in this order: strength, speed, versatility, aspiration.** Workout (f199-302), car and hot-rod (f319-442), robot into a multitasking tableau (f443-656), rocket liftoff (f657-772). Each beat replaces the last. Nothing layers (Q3, Q5, Q8).
4. **Reveal.** Smoke parts to the calm product (f773-842). Text arrives only here: "The Mighty" at f803, name card at f814. Nothing is on screen before 33.4 s of 37.9 s.
5. **End.** Static end card (f814-856, 2.1 s), then the one cut at f857 into a flat gray legal card (f857-909, 2.2 s). No call to action (Q3, Q6).
6. **The one cut is an anchor match cut on the logo.** The logo keeps its position and scale across the cut: bbox centre moves dx -0.5 px, dy 0, within 1 px at 960 wide (2 px at native). Device, flanking text and shadow vanish. Whether a zoom is involved is UNKNOWN (p6, scorecard p152).

## Why it works (cited)
- Specs are spoken in the source, not shown: "up to 40 percent faster CPU", "dual Neural Engines" and so on come from captions. On screen the only performance words are the small legal line (Q4, p8). If you build without voice-over, the claims have to live in your legal line or be left out. Do not invent narration the study does not give.
- Anchor repeated at every scale: the logo sits on the top face (f776-842), the end card (f814-856) and the legal card (f857-909) (Q5).
- Flat light-gray studio, saturated clay colours (green bumper, red-orange rocket panels, pink brain, blue energy), soft even light. Glow effects work as in-shot light sources (p7).
- Frame-grid findings (30p doc, pp14-15): a hand slides a small silver chassis onto pale gray so physical scale lands before any spec; the product name sits in the middle of a split title, with the chip line small under the right half; stage stays pale gray while accessories change colour. Reusable idea in the 30p doc: give one recognizable object several useful states, and in software keep one panel as it turns into a queue, a sorted result and a summary.
- Sequence timings from the 30p doc (zero-based labels, approximate): scale and chip insertion 0-7 s, strength 7-13 s, racing 13-19 s, many-armed workload 19-28 s, split title 33.5-35.7 s.

## Traps (study warnings)
- Smoke on twos (f786-794) and the text entrance (f814/815) look like cuts in a detector and are not. The study adjudicated every candidate as NO CUT (scorecard says 60; chapter text says 53 pixel-diff candidates, see `style/reconciliation.md`).
- The tableau (f466-656) is the densest stretch and the only place props approach clutter. A longer film cannot sustain that density (Q7).
- Fine text was legible only in single frames at 960x540 (M6 chip, front ports). Build all fine text deterministically.
- Gradual dissolves cannot be excluded inside shot 1. Do not claim there are none.
- The chain, called "morph chain" in the template, is the study's working label, not a term from the source pack (Template 1 header, p134).

## Feasibility (template p135)
Probabilistic: the held morph-chain take. Deterministic: the anchor match cut (logo position), end-card legal verbatim, any fine text. If you have no generator, substitute a deterministic held take and mark the substitution in the report. Never present a substitute as a real morph chain.

## Open uncertainties carried (full list in verify.md, pp152)
Dense optical flow not computed. Fonts not identified. SDR only (bt709 10-bit). Production software unknown. The f857 zoom question open. Variant identity not independently verified. Audio not listened to: only captions and 75 measured onsets.


---
# Ledgers (generated from the study shot table, pp6-11)

Built mechanically from this film's chronological shot table in the 168-page study (see source-extract.md). Each line is the study's own words for that shot; nothing is added. Study evidence tags (OBSERVED, MEASURED, INFERRED, UNKNOWN) stay as printed; none is upgraded. Where the study says UNKNOWN, this repo records NOT_RECORDED. STAND-IN is only for substitutes you generate, never for a study fact. Shots not listed in a ledger carry no such wording in the study table. Frame labels: see reconciliation row 7. Strings are copied with their case; size, placement and weight words are the study's, not measured here.

## Text ledger (exact strings and the study's type words per shot)

- S1 f1-856 (856 frames, 35.70 s at 23.976 fps): strings "The Mighty"; "Mac mini / with M6". Type and placement words: end card, top. Study wording: OBSERVED: device assembly around M6 chip; device showcase; clay-figure workout; figure-to-car transformation; car donuts; hot-rod transformation; robot transformation; multitasking tableau with props; solo walk, somersault, rocket transformation; liftoff through smoke; smoke-parting reveal of device top face; end card 'The Mighty' / 'Mac mini / with M6'
- S2 f857-909 (53 frames, 2.21 s at 23.976 fps): strings "Performance testing against previous generation Mac mini". Type and placement words: background, centered, end card, faint, legal, logo. Study wording: OBSERVED: legal end card - black Apple logo centered slightly above midline on flat light-gray background; faint gray legal line 'Performance testing against previous generation Mac mini' below; unchanged f857-909 (pair diffs <=0.015)

(2 of 2 shots carry quoted on-screen strings in the table.)

## Color ledger (study colour words, no hex)

The study gives colour in words only. No hex or RGB was measured. Do not invent values.

- S2 f857-909 (53 frames, 2.21 s at 23.976 fps): OBSERVED: legal end card - black Apple logo centered slightly above midline on flat light-gray background | faint gray legal line 'Performance testing against previous generation Mac mini' below

(1 of 2 shots carry colour words.)

## Effects ledger (boundary class and in-shot effects)

Boundary text is printed by the study in its boundary column; it names the frame pair (for example CUT f32->f33 is the change into the shot that starts at f33). Classes: hard_cut, continuous, match cut, morph, fade, seamless, film_start, film_end.

- S1 f1-856 (856 frames, 35.70 s at 23.976 fps): boundary class hard_cut. Boundary text: hard_cut. In-shot effects: OBSERVED: device assembly around M6 chip | figure-to-car transformation | hot-rod transformation | robot transformation | solo walk, somersault, rocket transformation
- S2 f857-909 (53 frames, 2.21 s at 23.976 fps): boundary class film_end. Boundary text: film_end. In-shot effects: none stated

## Hierarchy ledger (main versus secondary, in the study's wording)

For each shot with hierarchy wording: the study's phrases for what is dominant (giant, large, centered, hero, title) and what is secondary (small, dim, faint, lower-third, legal, label). No ranking is invented.

- S1 f1-856 (856 frames, 35.70 s at 23.976 fps): smoke-parting reveal of device top face | end card 'The Mighty' / 'Mac mini / with M6'
- S2 f857-909 (53 frames, 2.21 s at 23.976 fps): OBSERVED: legal end card - black Apple logo centered slightly above midline on flat light-gray background | faint gray legal line 'Performance testing against previous generation Mac mini' below

(2 of 2 shots carry hierarchy wording.)

## Chapter statements with strings, colour, type or effect wording (study words, outside the shot table)

> Evidence tags: MEASURED = computed from decoded frames/audio; OBSERVED = visually read at 960x540; INFERRED = reasoned from the two; UNKNOWN = not established. Nothing here claims listening, fonts, or production software.

> 909 frames, 23.976 fps, 37.913 s (MEASURED, source.json). One confirmed cut in the entire film: f857, a hard cut into the legal end card (MEASURED pair diff 20.798; OBSERVED content swap). The body of the film is a single continuous transformation chain: device -> showcase -> clay figure -> car -> hot-rod -> robot -> multitasking tableau -> rocket -> smoke reveal -> end card (OBSERVED; shots.json). The f857 cut is an anchor match cut on the black Apple logo: the logo holds position and scale across the cut (bbox f856 xywh [451,223,57,70] (xyxy inclusive (451,223)- (507,292)) on device top face vs f857 [450,223,58,70] ((450,223)-(507,292)) alone; centers (479.0,257.5) vs (478.5,257.5): offset dx -0.5px, dy 0; scale w1.018/h1.000; mask 2532/2570 px; within 1px at 960 (2px at native) tolerance) while device, flanking text and shadow vanish (MEASURED+OBSERVED). Whether a zoom is involved is UNKNOWN.

> 14 beats (story_beats.json). Arc: product assembles itself, proves strength (workout), speed (car/hot-rod), versatility (robot multitasking tableau), then aspiration (rocket liftoff), resolving to the plain product end card and a legal card (OBSERVED). Text events are beat boundaries without cuts: "The Mighty" appears at f803, "Mac mini / with M6" at f814 (OBSERVED; OCR-confirmed on f803/f814/f830, ocr.json).

> Flat light-gray studio backgrounds, saturated clay colors (green bumper, red-orange rocket panels, pink brain, blue energy and ignition accents), white end card, flat gray legal card (OBSERVED + MEASURED aggregates, visual_dna.json).

> Soft even studio lighting; glow effects (blue energy at f135, ignition f683-696) act as in- shot light sources (OBSERVED).

> Official Apple English VTT captions recovered from the film's own HLS manifest (transcript.json): 19 timed cues - an upbeat electronic music bed, a playful voiced narration, and SFX markers ([ZAPPING], [ENGINE REVVING], [RUMBLING AND ROARING]). No listening performed; caption text is source-of-truth for words, music content beyond caption descriptions UNKNOWN. Narration carries the spec claims aloud (OBSERVED via captions): "up to 40 percent faster CPU and two times faster graphics" (7.33-10.8s over the workout), "dual Neural Engines" (14.7s), "up to four times faster AI performance and two times faster storage" (19.76-24s over the tableau), "sending your productivity into the stratosphere" (26.2- 29.1s at ignition), "Um, but still... you know, mini." (32.2-34.6s over the reveal). Cue-to- visual links in av_sync.json. Measured: 60+ RMS onsets (audio-onsets.json); numeric onset/peak proximity in av_sync.json is not perceptual verification.

> Q1. Audience, product, single core promise, likely desired feeling? Product: Mac mini with M6 chip (OBSERVED: "Mac mini / with M6" f814, t=33.908s; chip lettering "M6" f100, t=4.129s). Core promise (stated): "The Mighty" (f803, t=33.450s) - outsized capability in a small object, demonstrated not claimed through the transformation chain. Audience: INFERRED - compact-desktop buyers with creative/technical workloads; the multitasking tableau props (MIDI keyboard, camera, envelope, lightbulb, joystick, molecule, whiteboard, f493-506, t=20.562-21.104s) point at music, photo, communication, ideas, play, science and planning. Desired feeling: INFERRED - delight and effortless power. No humans, prices, specs or UI are shown (OBSERVED negative evidence).

> Q2. First 0-3 seconds? Question/tension? Why watch beyond 3s? f1-72 (0.000-3.003s): a dark void in which parts of the device assemble around a central chip (OBSERVED visual). The withholding is VISUAL ONLY: the official caption already names the product - "Say hello to the new Mac mini..." at 0.502-2.302s and "...and its all-new M6 chip." at 3.460-4.985s (OBSERVED via captions, transcript.json) - so the audio identifies the product while the imagery withholds its formed shape. Whether any viewer actually hears it that way is a perceptual UNKNOWN (no listening). Visual tension: an object is forming but not yet identifiable. The visual payoff, the chip entering at f92 (3.829s), lands just past the 3s line; the assembly motion itself is the retention device. INFERRED: the viewer stays to see what the parts become.

> Q3. Beat-by-beat narrative arc? Hook: dark assembly f1-92. Premise: the product itself, showcased f93-198. Demonstration: strength (workout f199-302) then speed (car, donuts f319-379, hot-rod f380-442). Escalation: robot transformation f443-465 into the multitasking tableau f466-656 (many simultaneous capabilities). Payoff: rocket transformation and liftoff f657-772 - the aspiration peak. Reveal/resolution: smoke parts to the calm product f773-842; "The Mighty" f803; name f814; static end card f814-856. CTA: NONE observed; the film ends on a legal card f857-909 (OBSERVED negative evidence). Structure follows hook-premise- demonstration-escalation-payoff-resolution with the CTA replaced by restraint.

> Q4. Where does proof enter? Through product behavior in metaphor: one-armed lift of the device (f243-302 interval, workout beat), rear I/O close-ups (f425-427, f447-450), full underside and port layout during the somersault (f663-672). Through macro detail: chip lettering f100, front ports f142/f150. Through typography: "with M6" f814. Crucially, the spec claims are SPOKEN, not shown: official captions carry "up to 40 percent faster CPU", "two times faster graphics", "dual Neural Engines", "up to four times faster AI performance", "two times faster storage" (transcript.json; each claim lands on its metaphor beat, av_sync.json). On-screen, the only performance words are the legal line "Performance testing against previous generation Mac mini" (f857-909) - which substantiates the narrated comparisons.

> Q5. What is withheld, simplified, delayed, repeated? Cognitive-load control? Withheld on screen: all specs, price, UI, software, human context (OBSERVED); the specs exist only in narration (captions). Delayed: any on-screen text until f803 (33.4s of 37.9s); the product name until f814. Simplified: one object, one background, one transformation chain at a time; each beat replaces the last rather than layering. Repeated: the Apple logo - top face f776-842, end card f814-856, legal card f857-909 - anchoring brand through every scale change. The single continuous take (one confirmed cut, MEASURED) removes edit-processing load entirely.

> Q6. Which details create premium restraint, clarity, confidence? One cut in 37.9s (MEASURED). Flat light-gray backgrounds throughout (OBSERVED). A 2.1s static hold on the final end card (f814-856) and a 2.2s static legal card (f857-909) - the film ends still, not loud. The faint, small legal line (f857-909) rather than a claim banner. Centered composition and soft single shadow on the end card (f814-856). Slow camera settle into the reveal (f783-802). The anchor match cut at f857 holds the logo exactly (dx -0.5px, MEASURED) - a confident, invisible transition.

> All carried in uncertainties.md. Computed with stated model limits: perceptual delta (1-SSIM per pair, 480x270 grayscale, ssim-480.json), Lab summaries (sRGB D65 conversion at decoded analysis resolution 960x540, lab-960.json; decoder-side bt709->sRGB not color- managed), global/foreground motion (FFT phase correlation + residual, motion-480.json, translation-only; low-peak translations are unreliable, especially in fast texture/smoke intervals, and are not camera-move evidence). Still NOT computed: dense optical flow, systematic small-text OCR/text-change detection, ASR. No listening, no font identification,

> variant identity not independently verified beyond official Apple pages+manifests.

> Source: official Apple stream for https://www.apple.com/mac-mini/ (free HLS manifest, no login; same film as published on Apple's YouTube channel; VARIANT label). File hash sha256:7ce209b50f43fa52... Codec/geometry: hevc 1920x1080; timebase 24000/1001; duration 37.913 s; frames decoded: 909; metric rows for every decoded frame (full rate). Coverage flag: complete = false (standing bounded-pass convention). Audio: main16k.wav decoded from official audio m3u8: pcm_s16le 16000 Hz mono, decoded duration 37.973312s (ffprobe) vs video 37.912875s (+0.060s). Video file itself carries 0 audio streams. Onsets measured (audio-onsets.json); NO listening performed; treated as measured-not-heard. Official English VTT captions recovered from the film's HLS manifest (transcript.json

> dark intro into chip reveal (f1-93, 0.0-3.795s): Device assembles around the M6 chip; chip lettering verified at native resolution (f100); chip enters frame at f92 (no cut) device showcase (f93-199, 3.837-8.217s): Front face ports verified natively (f142/f150): two USB-C slots, status LED, round port; blue energy eruption from top-face logo at f135 clay person workout (f199-303, 8.258-12.554s): Push-ups, airborne bridge float, one- armed lift, underside wordmark and power button, device-as-head spin, bicep flex, shoe squash figure-to-car transformation (f303-319, 12.596-13.222s): Shoes gone f311 (bare feet, striped socks); hands blacken to tires f315; wheels with yellow hubcaps; car shape complete ~f318 car drives and donuts (f319-380, 13.263-15.766s): Landing f328; spoiler f333-334; wheelie with smoke f335-338; rear-face port glimpse f340-341; concentric skid-circle donuts f343-368; approach f369-379 hot-rod transformation and idle orbit (f380-443, 15.807-18.393s): Green bumper and oversized rear tires f380-382; twin engines and exhaust stacks f383-398; flames ignite f399-402; low camera orbit of idling car f421-442 with rear I/O close-up f425-427 wheelie into robot transformation (f443-466, 18.435-19.353s): Rear I/O panel centered f447-450 (power, HDMI-like, small ports); flames cut f455; steep wheelie f456- 462; car-to-robot transformation f463-465: accordion arms, claw hands, black boots, pink clay brain with electrode studs multitasking tableau (f466-563, 19.394-23.398s): One-leg balance with wobble f473-

> 486; tentacle arms sprout with floating props f493-506 (MIDI keyboard, camera, envelope, lightbulb balloon, joystick, molecule, whiteboard); claw draws bar chart and line graph f515-526; camera-tentacle star sparkle f511-514, f536, f575; lightbulb glows with rays f547; paper plane f547-552 tableau variations and dispersal (f563-657, 23.44-27.319s): Pie reshapes into clamped bar chart f567-574; plane trajectory doodles f591-592; plane flies past camera f595-604; bars unclamp and rise f633-635; pincer lifts lightbulb out top f637-644; tentacles carry all props off f645-656 solo walk, somersault, rocket transformation (f657-693, 27.361-28.82s): Lone brain-capped character walks f657-662; somersault shows underside wordmark, power button, full rear I/O and vent ring f663-671; red-orange panels deploy, boosters, wings with missiles, cockpit dome f673-682; hover with blue ignition glow f683-692 liftoff and smoke engulfment (f693-773, 28.862-32.157s): Ignition f693-696 (smoke puffs, blue flames); steady ascent f697-742; rocket exits top f743-745; frame engulfed in churning white smoke f746-772; smoke parting f767-772 reveal end card (f773-843, 32.199-35.077s): Smoke parts revealing Mac mini top face with black Apple logo f776-782; smoke thins to sparse dots f783-802; 'The Mighty' appears left of device f803; 'Mac mini / with M6' appears right f814; static end card f814-856 end card hold (f843-857, 35.118-35.661s): Static end-card composition continues to f856 (device centered, flanking text, soft shadow, white background) legal end card (f857-910, 35.702-37.871s): Hard cut at f857 (anchor match cut on logo; zoom not established); black Apple logo centered on flat light gray with faint legal line 'Performance testing against previous generation Mac mini'; static to final frame f909

> 1. f1-92 (0.000-3.787s) Dark intro: device assembles around an M6 chip; chip enters at f92 without a cut. 2. f93-198 (3.829-8.216s) Device showcase; blue energy eruption from the top-face logo at f135; front ports legible f142/f150. 3. f199-302 (8.258-12.554s) Clay-figure workout: push-ups, airborne bridge float, one- armed lift of the device, device-as-head spin, bicep flex, shoe squash. 4. f303-318 (12.596-13.221s) Transformation: shoes vanish f311, hands blacken to tires f315, wheels with yellow hubcaps, car complete ~f318. 5. f319-379 (13.263-15.766s) Car lands f328, spoiler f333-334, wheelie with smoke f335- 338, rear-port glimpse f340-341, skid-circle donuts f343-368 from a high upper-right camera. 6. f380-442 (15.808-18.393s) Hot-rod transformation: green bumper + oversized rear tires f380-382, twin engines + exhaust stacks f383-398, flames f399-402; low orbit of the idling car f421-442, rear I/O close-up f425-427. 7. f443-465 (18.435-19.352s) Wheelie f456-462 into robot transformation f463-465: accordion arms, claw hands, black boots, pink clay brain with electrode studs. 8. f466-562 (19.394-23.398s) Multitasking tableau: one-leg balance, tentacle arms with floating props (MIDI keyboard, camera, envelope, lightbulb balloon, joystick, molecule,

> whiteboard) f493-506; claw draws charts f515-526; star sparkle f511-514, f536, f575; lightbulb glow f547. 9. f563-656 (23.440-27.319s) Tableau variations: pie-to-bar-chart f567-574, trajectory doodles f591-592, plane flyby f595-604, bars rise f633-635, lightbulb lifted out f637-644, props carried off f645-656. 10. f657-692 (27.360-28.821s) Solo walk; somersault f663-672 (underside wordmark, power button, rear I/O, vent ring); rocket transformation f673-682; hover with blue ignition glow f683-692. 11. f693-772 (28.862-32.157s) Ignition f693-696, steady ascent f697-742, rocket exits top f743-745, full smoke engulfment f746-772. 12. f773-842 (32.199-35.076s) Smoke parts revealing the device top face with black Apple logo f776-782; "The Mighty" appears f803; "Mac mini / with M6" appears f814; static end card f814-856. 13. f857 (35.701s) Hard cut - anchor match cut holding the logo's position/scale. 14. f857-909 (35.701-37.871s) Legal end card: black Apple logo centered on flat light gray, faint line "Performance testing against previous generation Mac mini" below.

> Backgrounds: flat light gray throughout; pure white on the end card; no environments or props beyond the tableau objects. Materials: clay/stop-motion look for figure, vehicle and rocket; glossy product finish for the device itself. Palette: saturated single-hue props (green, red-orange, pink, blue) against neutral gray; black logo; dark gray text. Text: sans-serif (font NOT identified); product name set as two lines ("Mac mini" / "with M6") right of device; superlative "The Mighty" left of device. Cuts: none until f857; all internal changes are continuous transformations.

> Font files, exact color values in managed color, motion curves (no optical flow), audio content/mix, and production tooling - all UNKNOWN per uncertainties.md.

## Exact strings quoted in the chapter text outside the shot table (deduplicated, study case)

- "The Mighty"
- "Mac mini / with M6"
- "up to 40 percent faster CPU and two times faster graphics"
- "dual Neural Engines"
- "up to four times faster AI performance and two times faster storage"
- "sending your productivity into the stratosphere"
- "Um, but still... you know, mini."
- "M6"
- "Say hello to the new Mac mini..."
- "...and its all-new M6 chip."
- "with M6"
- "up to 40 percent faster CPU"
- "two times faster graphics"
- "up to four times faster AI performance"
- "two times faster storage"
- "Performance testing against previous generation Mac mini"
- "Mac mini"
