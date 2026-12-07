# Verify 6: iPad mini

Source: study Section 5, pp157-158.

## Build checks (from recipe, part E)

- [ ] Match-morphs: 10-20 frame interpolations between composited states; align anchor shapes.
- [ ] Push-into-screen: content bridge, same asset both sides (+-20px at 960x540).
- [ ] Keep median shot ~3.2s; cuts are rare and eventful (12 in 75s source).
- [ ] Low-res text risk: small OS/legal strings may be illegible - leave unclaimed (source precedent).
- [ ] Every probabilistic shot is marked substituted in the build log, not presented as study-faithful.
- [ ] On-screen text is original; product names are not used as instructions.
- [ ] Frame labels: state zero- or one-based; time = (n - base) / rate.

## Scorecard and open items (verbatim, as extracted; open items are carry-forward checks)

```
[PDF page 157]
Film 6 (iPad mini) - quality scorecard and open items
      Source access/rights: product-page film studied as labeled VARIANT; free, no login.
      Frames: 1805 decoded, 100% the first viewing pass viewed (20-frame grids + 960x540
      strip confirmation at every boundary/text claim; 21 boundary crops); 24000/1001;
      duration 75.284s.
      Shot partition: 22 shots, half-open; 12 hard cuts + 9 seamless transitions (4 match-
      morphs completing ~f516/~f811/~f1086/~f1333-1340, 3 push-into-screen
      f442/733/1000, 1 push-through-window f1374, 1 fade). Median shot 3.17s, mean 3.42s.
      Clock: status bar '9:41 AM Wed Apr 1' f1155+ (verification-added corpus fact).
      Reads carried as limited: game title UNIDENTIFIED; drawing app Procreate-like
      INFERRED; 'iPadOS 27' low-res read.
      AV offsets: 194 onsets; 14/21 boundaries within 100ms; music 'Are You Gonna Find It'
      Thandii (captions); no listening route.
      Coverage: complete=false (standing). Bounded re-review: closed.

Open uncertainties:

Evidence classes: MEASURED (tool-derived), OBSERVED (viewed), INFERRED, UNKNOWN.
Standing corpus limitations apply: no listening route; no dense optical flow; text from observed
rows + spot OCR (tesseract, spot only); CGI labels INFERRED; all pixel metrics at 960x540 /
480p decoded analysis resolution, never called native.

Boundary uncertainties

      f543 and f651 (instant reframes / punch-ins): classified CUT (editorial shot boundary).
      Identical poses across both boundaries are verified (zoomed-crop match f542 vs f543),
      so these are instant reframes of the same moment — a digital punch-in within one take
      and a stitched match cut are indistinguishable at 960x540. Either way they are editorial
      boundaries; the alternative label is recorded, not hidden.
      f543 note: my earlier band-based adjudication called f542->f543 continuous
      ("disproved"); full-res re-adjudication reversed it to CONFIRMED punch-in. Recorded as a
      correction; the stale claim exists only in the superseded interim ledger, not in any
      current deliverable.
      Morph span boundaries (442, 516, 733, 811, 1000, 1086, 1340, 1374): placement is
      definitional within +-1-2 frames. Recorded boundary = first frame the new scene
      fills/dominates the frame: 442 (bezel exits), 516 (beach full frame), 733 (fingers gone),
      811 (living room full frame), 1000 (bezel exits), 1086 (canyon sharp), 1340 (city
      dominant), 1374 (DMV interior full frame). Spans documented per shot in shots.json.
      f1673 (fade to black): boundary placed at the first fully black frame; definitional within
      +-1 f.
      Logo fade-out (~f1720-1726): approximate from grid viewing; no metric threshold
      applied to pin it.

Content uncertainties

      Music: licensed track "Are You Gonna Find It" by Thandii is named in the official VTT

[PDF page 158]
    (MEASURED caption text). Everything else about the music (tempo, arrangement, mix) is
    UNKNOWN — no listening route. PA lines and SFX beyond caption descriptions:
    UNKNOWN.
    Game shown on the iPad screen (shot 9) and as the game-world cinematic (shot 10):
    UNIDENTIFIED anime-style open-world fantasy game (winged character, snowy
    nighttime city). No title claimed. Gameplay capture vs bespoke render: INFERRED
    bespoke/pre-rendered for the cinematic, unresolved for the on-screen portion.
    Drawing app (shot 12): "Gallery" label top-left and left toolbar OBSERVED; app
    identification as Procreate is INFERRED from the label and UI layout, not confirmed.
    "SIRI AI INSIDE" mosaic tile (~f1244-1285): unusual wording, recorded exactly as read at
    960x540. It appears to be a stylized in-world gag/branding tile inside the AI photo-
    search demo.
    Legal end card (f1734-1805) and in-scene legal line (f844-914): transcribed at 960x540
    (ocr.json + strips). The end card's "iPadOS 27" figure is a low-resolution read — flagged
    lower confidence; the rest of the text is consistent across OCR and strip reads.
    Ticket text: the earlier banked claim "YOUR TURN IS 493" was DROPPED — the ticket is
    illegible at 960x540 in every appearance (f109-112 motion-blurred; f131+ shows the
    back). The number 493 comes only from the VTT PA cue "Ticket number 493".
    CGI vs live-action: game world, artwork world, canyon/city aerials and the morph
    transitions are INFERRED CGI/heavy-VFX from style; no metadata proof. DMV, diner,
    beach-blanket, and living-room material is INFERRED live-action with VFX compositing
    for the transitions.
    iPhone inside an iPad ad (shot 16): the phone's exact model is not identified
    (OBSERVED: iPhone-style UI; model UNKNOWN).

Coverage caveats

    the first viewing pass viewing: all 1805 frames viewed on labeled 20-frame grids
    (480x270 tiles) with full-res 960x540 strip confirmation at every boundary (12 cuts + 9
    transitions, crops/ has one before|after pair each, 21 files) and at every text/event claim.
    Small text below decoded-analysis resolution is not excluded from existing but is not
    claimed.
    Audio onset detection parameters (10 ms window, rise>=0.02, level>0.03, >=250 ms
    separation) mirror the closed ipad-air pack; 194 onsets. Quiet-texture onsets below the
    rise rule are not enumerated.
    av_sync figures are timestamp proximity only and are not evidence of perceptual sync.
    Prior ledger (nine/ipad-mini/event-evidence-ipad-mini.md, 67 band-adjudicated
    candidates) reconciled: 10 cuts confirmed same frame, 0 refuted, 2 missed cuts added
    (1392, 1734), 2 seamless-transition frame corrections (720->733, 1068->1086), 1
    unflagged transition found (push into screen ~1000), 3 description corrections (543, 841
    mug text, 915 drawing-not-gaming).
```
