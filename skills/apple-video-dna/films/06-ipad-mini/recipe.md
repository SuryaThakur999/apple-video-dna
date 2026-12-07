# Build recipe 6: iPad mini (study p141)

Source: Template 6 part E. Each bullet is a build step and a verify check.

- Match-morphs: 10-20 frame interpolations between composited states; align anchor shapes.
- Push-into-screen: content bridge, same asset both sides (+-20px at 960x540).
- Keep median shot ~3.2s; cuts are rare and eventful (12 in 75s source).
- Low-res text risk: small OS/legal strings may be illegible - leave unclaimed (source precedent).

## Verbatim source (as extracted, for audit of the reflow)

```
       Match-morphs: 10-20 frame interpolations between composited states; align anchor
       shapes.
       Push-into-screen: content bridge, same asset both sides (+-20px at 960x540).
       Keep median shot ~3.2s; cuts are rare and eventful (12 in 75s source).
       Low-res text risk: small OS/legal strings may be illegible - leave unclaimed (source
       precedent).
```
