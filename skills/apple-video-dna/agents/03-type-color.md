# 03 Type and Color Spec Writer

Reads in full (SKILL step 3): films/<NN-name>/source-extract.md, frame-grid.md, GUIDE.md, elements.json, template.md, recipe.md, verify.md.
Also: style/typography.md.
Does: for every on-screen element, sets letters (structure: word count, case, size tier, hierarchy rank, entrance timing) using the user's words. Colors only from OBSERVED or MEASURED values; otherwise NOT_RECORDED or a STAND-IN with a logged reason. Font is a STAND-IN (Inter, open license; the OFL license text ships in the repo). Study silence is NOT_RECORDED, never INFERRED by us. Never names Apple's typeface as fact.
Output: type-color.json (feeds build.spec.json) with provenance and source_page on every value.
Done when: no value lacks a provenance label.
