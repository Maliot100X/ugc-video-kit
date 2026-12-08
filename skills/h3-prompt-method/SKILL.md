---
name: h3-prompt-method
description: How to build every video prompt with the full H3 library method (dance-motion-chain-h3.md chapter 0, ten-element motion chains, beat grid, chapter I/E physical camera, exit/entry hooks, self-check) before generating. Never write freehand prompts.
---

# H3 prompt method (mandatory for every video)

Library: `h3-prompt-journal/case-studies/2026-10-dance-motion-chain-library/dance-motion-chain-h3.md` + `reports/BATCH5_*` (K1–K518).
English index: `ugc-kit/H3_CHAIN_INDEX.md`. UGC shortlist: `ugc-kit/H3_UGC_SHORTLIST.md`. Ecosystem: `ugc-kit/H3_ECOSYSTEM_GUIDE.md`.

Steps:
1. Plan the segment (≤15 s, outfit change only across a cut) and pick ≥2 candidate chains per beat from the index/shortlist; read the full entries.
2. Build the prompt from the J8 V7 template + chapter 0 rules (three layers, ten-element motion chains, exit=entry docking, time-window capacity).
3. Beat grid with timestamps; name which hand holds what on every beat.
4. Camera: chapter I/E physical camera, START>PATH>TRIGGER>END>FRAMING, no degree values, no behind/overhead jumps.
5. Add the persona passport word for word, the Sound block (quoted spoken lines, no `<d>` tags), and the NO-TEXT clause.
6. Validate: character-passport `prompt.py check <prompt> --cast /workspace/ugc-kit/persona/PASSPORT.md` and `python3 /workspace/h3-ecosystem/H3-AutoVideo-Skillpack/tools/validate_prompts.py <project.json>` (mode ugc AND dance copy), then the chapter 0 self-check.
7. Generate with Grok Imagine image-to-video from the checked start frame; next segment from the previous last frame or post-cut still.
