# What free tooling does not reproduce

Stated plainly. Each item is either a limit of the tools or a limit the study itself states.

1. **Probabilistic shots.** Held morph chains, live action, hands, macro shots of real materials, product CGI and real lighting need a camera, a 3D pipeline or a generative model. This workflow has none built in. It substitutes gradients and type, or imports clips the user supplies. Optional Blender (not installed in my test environment, untested) could produce simple 3D placeholders. A substituted shot is a placeholder, not the technique.
2. **Apple's typeface.** The study cannot identify the font from frames. Inter is a free lookalike with similar proportions at heavy weights. It will not match letterforms exactly.
3. **Easings.** The study says Apple's exact easing curves are unverified. The cubic-beziers in `render.py` are reasonable assumptions, not measurements.
4. **Sound.** `sound.py` makes a synthetic pad, ticks on cuts and a riser/impact. It follows cut positions but is not designed sound. The study's audio notes come from captions and ASR, not listening, so no onset-accurate reproduction is claimed. Real recorded sound, foley and music need the user's own or CC0 material.
5. **Color and light.** The example uses flat grading plus grain. Film-level lighting, reflections and material response come from footage, which this workflow does not generate.
6. **Pillow typography.** `render.py` has per-letter position and alpha, no kerning pairs beyond the font's default advance, no variable-font axes and no motion blur. Use the HTML path for those, and accept that sub-pixel text animation stays approximate.
7. **Speed.** About 65 s for 15 s at 1080p on 2 cores. Longer films or 4K scale linearly or worse.
8. **Not tested.** Playback on a physical iPhone or in Safari. The file meets the format contract (H.264 High, AAC-LC, avc1, faststart) but I did not play it on Apple devices. Blender. Takt.
9. **No Apple material.** Do not use Apple names, logos, music, silhouettes or exact sequences. The example product ("Kiln") and every number in it are invented.
