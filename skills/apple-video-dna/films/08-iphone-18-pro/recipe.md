# Build recipe 8: iPhone 18 Pro (study p144)

Source: Template 8 part E. Each bullet is a build step and a verify check.

- Match cut: align shape, position, motion vector across the boundary (f2045->2046 pattern).
- Morphs: 17-69 frame interpolations; bank the morph's END as the boundary frame (f1254 convention).
- Color-variant swaps: swap inside one motion-blur frame; bank boundaries (f4031/4039/4047/4055 pattern).
- Black beat: 1 frame, hard edges, own shot (S116 pattern) - distinct from flash inserts.
- Bookends: teardown opens, assembly closes; callback reprise uses ~1s shots of every earlier world.
- QA: expect sub-threshold true cuts on dark-on-dark, match-cut, UI-layout, color-swap and near-black content (9 in source, 3 both-metric-missed) - every-frame viewing is the control.

## Verbatim source (as extracted, for audit of the reflow)

```
       Match cut: align shape, position, motion vector across the boundary (f2045->2046
       pattern).
       Morphs: 17-69 frame interpolations; bank the morph's END as the boundary frame
       (f1254 convention).
       Color-variant swaps: swap inside one motion-blur frame; bank boundaries
       (f4031/4039/4047/4055 pattern).
       Black beat: 1 frame, hard edges, own shot (S116 pattern) - distinct from flash inserts.
       Bookends: teardown opens, assembly closes; callback reprise uses ~1s shots of every
       earlier world.
       QA: expect sub-threshold true cuts on dark-on-dark, match-cut, UI-layout, color-swap
       and near-black content (9 in source, 3 both-metric-missed) - every-frame viewing is the
       control.
```
