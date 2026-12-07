# Patterns (study 3.4)

Source: pp128-130. Includes P-09 (p129).

```
[PDF page 128]
3.4 Patterns

Corpus PATTERNS (Phase 10, v1)

Recurring mechanisms across the 12-film Apple corpus, with positive examples, failure modes,
and when-not-to-use. All 12 per-film studies verified as of 2026-11-18. Rule IDs reference
RULES.jsonl.

P-01 Held take + in-shot transformation (the premium reveal)

Positive: mac-mini (1 cut/38s, morph chain); macbook-neo (4 cuts/221.7s; blur-masked swaps
x6 f57/66/77/2531/2560/2621, discrete finale swaps f5064/5074/5082); iphone-duo (posture
swaps f322-336/f2275-2293/f5194+). Failure: banking a transformation as a cut (inflates the
cut ledger); or missing a real discrete swap below pair thresholds (neo f5064). When not to
use: comedy/energy beats where the cut IS the rhythm (iphone-17e card montage). Rules: R-
RHY-02, R-TR-01, R-TR-02, R-TR-09.

P-02 Word-card typography as scene

Positive: iphone-17e opening (A/WHOLE/LOT/FOR/A/LOT/LESS at ~0.6s median, 0.584
measured); mac-studio word volleys + spec-stack builds (f1579-1603, 'MORE' f1534, pack-
verified); airpods build-and-teardown. Failure: treating card advances as scene cuts; they are
typographic beats inside a typography scene. When not to use: narrative live-action (apple-
homeview uses in-scene captions instead). Rules: R-TYP-01, R-TYP-02, R-TYP-03.

P-03 Screen-as-scene with content bridges

Positive: macbook-air 5 content-handoff cuts (boundaries f110/277/360/398/902, pack-
verified); ipad-air balloons match-cut display reveal (f730, pack-verified); iphone-duo rear-cam
sequence bounded by cuts f3459/f3804 (pack-verified). Failure: content mismatch across the
bridge breaks the illusion instantly; in-shot UI animation mis-banked as cuts. When not to use:
pure hardware-desire beats where UI would dilute materiality. Rules: R-UI-01..05.

P-04 Match and morph scene-joining

Positive: iphone-18-pro match cut f2045->2046 + morph boundary f1254 + 69-frame chip-
label morph S19 [781,850) (pack-verified); mac-mini logo anchor f857 (pack-verified); ipad-
mini 9 seamless world-joining transitions (pack-verified counts); ipad-air rotated-shot

[PDF page 129]
presentation 90deg f103/f573, 180deg f912/f940/f1195/f1273 (pack-verified); ipad-air
concealed match-on-action f555. Failure: anchor misalignment (shape/position/motion vector)
reads as a jump cut. When not to use: when the film's register is deliberately hard-cut
montage. Rules: R-TR-03, R-TR-04, R-TR-05.

P-05 Black beats, two species

Positive: iphone-17e single-frame black beats banked as own shots (pack-verified); iphone-18-
pro black beat f3697 (pack-verified); iphone-duo call-poster dissolve SWAP f5278-5279 and
black-frame-adjacent cut f3740 (pack-verified). An earlier '5 duo black beats with fade
resumes' claim was withdrawn 2026-11-18 - not in the pack. Failure: classifying by the black
frame alone; the resume edge decides the species. When not to use: never mix species in one
film without intent. Rules: R-TR-06.

P-06 Accent color systems + slow ramps, never hue cycling

Positive: mac-studio purple/copper/teal; macbook-neo colorways + closed_profile_dim slow-
dim beat (pack-verified existence; exact ramp span/values candidate-only); iphone-duo day-
night stand-clock cycle (yellow -> dim -> red night -> restore, f5066-5144). Failure: frame-by-
frame hue animation (0/12 films do this); ramps fast enough to trip cut detectors (false
boundaries). When not to use: when a hard accent swap is the joke or the spec beat (then use
blur-masked swap, P-01). Rules: R-COL-01..04.

P-07 Onset locking as a choice

Positive: iphone-18-pro 90/127 cuts near onsets (music-led, pack-verified); macbook-neo 0/4
hard cuts near onsets (held-take register); iphone-17e onset bed at 0.27s median spacing
under card montage (pack-computed). Failure: claiming "Apple cuts on the beat" as universal
(CE-05); describing audio subjectively (no listening route). When not to use: never infer music
feel from onset density alone; VTT + onsets only. Rules: R-AUD-01, R-AUD-02.

P-08 Signature clocks, verified per film

Positive: iphone-duo 20 verified 9:41 sightings (16 crop-verified + 4 added/upgraded 2026-11-
18 native pass; lock-screen sightings all 'Wed Apr 1'); macbook-neo 6 verified; iphone-18-pro
two sightings (S16 [693,756), S123); ipad-mini status bar '9:41 AM Wed Apr 1' f1155+; iphone-
air 4 lock screens f1000/1667/1690/1955 + 2 CGI hero f3753/f3780 ('Tue Apr 1'); macbook-air
menu-bar clock 'Wed Apr 1 9:41 AM' in screen content (f162/f173-176/f514/f602-621). Failure:
assuming universality (apple-homeview: 0 occurrences, story clocks 7:03->7:30); reporting
crop-unverified sightings as fact. Story-time alternative (sweep 2026-11-18, 12/12 checked;
mac-mini/airpods/mac-studio records-level, not native sweeps): narrative lifestyle films use
scene-time clocks instead of the signature - iphone-17e (7:00 wake alarm f1415 -> iMessage
2:30 PM f1315 -> 2:57 status f1334 -> 3:28 lock f1378/f1382 -> 6:31 status f1392, native-
verified from recovered official media; plus wall-clock time-lapse ~12:05->~12:40 f476+),
ipad-air ('1:20 PM, Mon Mar 2' status bar f730+, pack-observed), apple-homeview (7:03-
>7:30). mac-mini/airpods/mac-studio show no clocks in pack records. Production note: clock
mode follows film mode in this corpus - 9:41 signature (usually 'Wed Apr 1') in product/CGI
hero pieces, scene-tracking story time in narrative lifestyle pieces. When not to use: narrative
films diegetic time serves the story, not the signature. Rules: R-SIG-01, CE-06.

P-09 Restrained endings

[PDF page 130]
Positive: static wordmark + legal held to last frame (18-pro end card S128; duo
f5321+/f5383+); macbook-neo type-on + hand-erasure gag (f5105-5109/f5161+); legal
verbatim-precise (mac-studio no trailing period). Measured audio, 4/12 films only (those with
local audio, 2026-11-18): all four end below their body loudness - iphone-air end-5s -28.4 dBFS
vs body median -14.7 (+0.6s terminal silence); macbook-neo -27.0 vs -14.9 (+1.5s); iphone-
duo -55.9 vs -15.1 (+3.6s; also a 0.6s mid-film silence at 103.23s); apple-homeview fade to
floor (+6.1s). Within-film deltas and LRA (4.6-8.1 LU stereo / 4.5-8.8 mono) are measurement-
basis stable. Integrated loudness depends on basis: -15.0 to -16.2 LUFS on original 48kHz
stereo, -18.7 to -19.4 LUFS on a 16kHz mono downmix (verified on both actual inputs: stereo
BS.1770 sums channels, ~+3.2-3.7 LU on this corpus; the mono basis reproduces the prior
audited chapter values exactly). True peaks -0.0 to -1.7 dBTP stereo. Silence figures at -45
dB/0.3s; the prior pass used -40 dBFS/0.35s with consistent results. MEASURED signal stats
only (ffmpeg ebur128 peak=true + silencedetect + 100ms PCM RMS; final-v2/learning/audio-
dynamics/*.json) - no listening, no music identification (RQ-06). Corpus-limited observation,
not a universal requirement: 8/12 films not measured this way (iphone-17e recovered media
carries no audio stream; films 1-4/6-8 have onsets+VTT only); verify per film before reusing
the move. Failure: loud CTA end cards (absent corpus-wide); punctuation drift between
repeated legal cards. Rules: R-END-01..03.

P-10 Detection-method pattern (metric-miss lessons, must survive synthesis)

Real cuts invisible to BOTH pair and SSIM metrics exist (iphone-duo f4102, f4570, f5383 -
white-card/scene-similar pairs); a 4th was pair-missed but SSIM-caught (f3740). Control = full-
sheet observation + documented sub-threshold events + exceedance-vs-ledger both-ways
check. A strip-read "snap" can be JPEG noise : bank only measured discontinuity, label
marginal ones candidates. Rules: R-MET-01.
```
