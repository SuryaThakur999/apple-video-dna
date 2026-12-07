# Copy rules

Applies to every word on screen and every word in the README. Roles 02, 03 and 07 follow it.

## Structure exact, words yours
- Reproduce the structure the study documents for the chosen film: words per card, size tiers, hierarchy rank (main, secondary, ambient), case, entrance timing, what builds and what tears down.
- The words are the user's. Never Apple's literal strings, product names, slogans or logos in the repo or the film.
- Study structure comes from `films/<NN-name>/elements.json`. If the study gives no value, do not make one up and call it the study's.

## Provenance on every value
OBSERVED: read in a cited frame or page. MEASURED: computed by the study. INFERRED: only when the study itself says inferred; we never mark a value INFERRED ourselves. STAND-IN: our substitute, with a logged reason (Inter for the typeface, easing curves, placeholder shots, defaults like 1920x1080). NOT_RECORDED: the study says unknown or is silent. No font name, easing curve or hex value without one of these plus `source_page`.

## Writing
- Plain words. Sentence case. Two to four words per beat unless the film's elements.json says otherwise.
- No hype words, no binary "not X, it's Y" lines, no em dashes. Run the humanizer and no-slop pass (Slopless `references/copy-patterns.md` and `signs.md`, if installed) on all text.
- Claims on screen must be true of the user's product. If a claim cannot be verified, remove it and say so in the report.
