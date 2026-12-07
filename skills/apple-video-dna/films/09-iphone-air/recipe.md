# Build recipe 9: iPhone Air (study p146)

Source: Template 9 part E. Each bullet is a build step and a verify check.

- Hook and end card: deterministic. 3D turntable or image-sequence orbit; end card = type layer, legal line, GSAP brightness pulse (8% over 2s, ease in-out).
- Punch reframes: scale keyframes across exactly 1 frame at the cut (33ms at 29.97), never a zoom blur.
- Captions: slide+fade inside shots, 12-frame in / 12-frame out, never coincident with a boundary.
- Montage timing: cut on hard boundaries; 40% of cuts may sit within +-100ms inclusive of a music onset (source: 16/40), do not force beat-lock.
- Grade: per-shot LUT constant, reset at boundaries. No hue animation anywhere.

## Verbatim source (as extracted, for audit of the reflow)

```
      Hook and end card: deterministic. 3D turntable or image-sequence orbit; end card =
      type layer, legal line, GSAP brightness pulse (8% over 2s, ease in-out).
      Punch reframes: scale keyframes across exactly 1 frame at the cut (33ms at 29.97),
      never a zoom blur.
      Captions: slide+fade inside shots, 12-frame in / 12-frame out, never coincident with a
      boundary.
      Montage timing: cut on hard boundaries; 40% of cuts may sit within +-100ms inclusive
      of a music onset (source: 16/40), do not force beat-lock.
      Grade: per-shot LUT constant, reset at boundaries. No hue animation anywhere.
```
