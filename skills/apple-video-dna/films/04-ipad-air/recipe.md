# Build recipe 4: iPad Air (study p139)

Source: Template 4 part E. Each bullet is a build step and a verify check.

- Escalation->reveal match cut: pre-cut fullscreen content and post-cut screen content must be the same asset, position-matched (content-bridge rule, +-20px at 960x540).
- Rotated shots: render select shots at 90/180deg inside the 16:9 frame where the use case motivates it; record rotation per shot.
- Conceal one match-on-action behind a lens flare only if the flare fully covers the action seam (f555 pattern).
- Overlay text: short promise lines, one idea per card, sentence case.
- Beware blur-continuation false cuts on swipes (6 false positives in source): QA by viewing.

## Verbatim source (as extracted, for audit of the reflow)

```
        Escalation->reveal match cut: pre-cut fullscreen content and post-cut screen content
        must be the same asset, position-matched (content-bridge rule, +-20px at 960x540).
        Rotated shots: render select shots at 90/180deg inside the 16:9 frame where the use
        case motivates it; record rotation per shot.
        Conceal one match-on-action behind a lens flare only if the flare fully covers the action
        seam (f555 pattern).
        Overlay text: short promise lines, one idea per card, sentence case.
        Beware blur-continuation false cuts on swipes (6 false positives in source): QA by
        viewing.
```
