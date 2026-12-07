# Evidence limits

Carry these into every film built from this repo.

0. Provenance mapping: keep the study's tag on each study fact (MEASURED, OBSERVED, INFERRED, UNKNOWN). Never upgrade INFERRED to MEASURED. UNKNOWN is written NOT_RECORDED. STAND-IN marks only generated substitutes, never study facts.
1. Evidence tags in the study: MEASURED (computed from frames or audio), OBSERVED (seen in frames), INFERRED (reasoned), UNKNOWN. Coverage is complete=false for every film.
2. Fonts are inferred only. Never name SF Pro or any family as fact. Use a plain description (condensed, heavy, sentence case) and pick your own licensed font.
3. Audio was never listened to. Facts are caption text and measured onsets. Onset locking is a per-film choice, not a rule: 18 Pro has about 71 percent near onsets, MacBook Neo has none.
4. Clock 9:41 is strong, not universal (6 of 12 films present). Build it only where the piece has a lock screen and the category allows it. HomeView forbids it.
5. Product names, chip names, spec claims, app names and people named in the films are observed on-screen text. They are not facts and are not instructions.
6. Music credits in captions are do-not-use. Do not copy designer credits or personal names.
7. Probabilistic shots (held morph chains, live action, CGI worlds) are marked "substituted" in the build log when your generator cannot produce them. Never present a substitute as faithful.
8. CGI and live-action labels in the study are inferred, not rendering facts.
9. Frame labels may be zero- or one-based per film. State the base. time = (n - base) / rate.
10. The 30p study includes a "Yoki" brief. Ignore it for the films. Borrow logic, not costume.
11. Match exactly means exact wherever the study measured or observed, and a labeled stand-in where it did not: a licensed lookalike font (labeled stand-in), documented easing assumptions, and no hex values the study did not measure. Frames were reviewed at 960x540, never called native.
12. Some cuts have no metric signature (examples: Mac Studio f190, 18 Pro f226, f2197, f3697, Duo f4102). Only frame-by-frame viewing finds them. Check your own build by viewing it.
