---
name: ugc-video-pipeline
description: Step-by-step pipeline (idea to last frame) for making one TikTok UGC clothing video with the H3 method and Grok Imagine, from PIPELINE_STEPS.md.
---

Source: [ugc-tools/PIPELINE_STEPS.md](../../ugc-tools/PIPELINE_STEPS.md). Master rules: [BRAIN.md](../../BRAIN.md).

# PIPELINE_STEPS — UGC clothing video, idea → last frame (CLAWCADE)
Master rules live in /workspace/ugc-kit/BRAIN.md (read it first). This file is the exact step list with the tool calls.
Status of new tools: all installed (SyncNet, guides, varg/passport, InsightFace, LatentSync, IDM-VTON, 4 skill repos). HF Spaces: no runs unless the user says so.

| # | Step | What / tool call | Doc |
|---|---|---|---|
| 0 | Read | /workspace/ugc-kit/BRAIN.md → UGC_KIT.md → LESSONS.md (merged into BRAIN) → H3_ECOSYSTEM_GUIDE.md §3 | BRAIN.md |
| 1 | Brief + script | UGC_KIT §2 script prompt (3 hooks, hook ≤2 s). Skills: tiktok-script / short-form-video-script / retention-hooks. NEW: ugc-ad-director (skills/ugc-ad-director: `python3 scripts/ugc_script.py new/lint/render/prompts`, hook library, 5 beats hook→problem→demo→proof→CTA, AI-label/claims lint); Personify `skills/ugc-hook-matrix` + `skills/creator-pacing-script` (skills/personify-video-skills; ~3.6 words/s pace, cliché ban). Keep lines SHORT (Grok guide §4.7) and ~150 wpm; first spoken word ≥0.5 s after clip start (opening lip-lag fix) | UGC_KIT.md, guides/grok-imagine-prompt-1.5-guide/README.md |
| 2 | Identity text [OK] | Paste the persona passport word for word: `/workspace/ugc-tools/venvs/varg/bin/python /workspace/ugc-tools/varg/skills/character-passport/scripts/prompt.py show /workspace/ugc-kit/persona/PASSPORT.md` | persona/PASSPORT.md |
| 3 | Refs + reference map | persona/ref.jpg = identity; product refs (flat garment photos); build start frames with GenerateImage (persona in outfit), then check the stills: `/workspace/ugc-tools/venvs/varg/bin/python /workspace/ugc-tools/varg/skills/character-passport/scripts/face_check.py --ref ref=/workspace/ugc-kit/persona/ref.jpg <stills...>` (PASS ≥0.60) | skillpack reference-mapper |
| 4 | Segment plan (ugc-product-review multi-clip segmentation: skills/ugc-product-review-skill/.../prompt-compiler.md §5) | video-segment-planner: ≤15 s segments, cuts at recovery points, handoff_out = handoff_in; outfit change ONLY across a cut (cover-the-lens / hand-over-lens, see guides/iosur_*.md, guides/socialtoprompt_*.md) | H3_ECOSYSTEM_GUIDE §3 |
| 5 | Chains | ≥2 candidates per beat from H3_CHAIN_INDEX.md + H3_UGC_SHORTLIST.md; read full entries; ids only in planning notes | H3_UGC_SHORTLIST.md |
| 6 | Prompt (+ NEW reads: ugc-product-review fashion category `.../references/categories/fashion.md` + `qa-and-repair.md` hands/physics; Seedance skill `.../references/realisme-et-ugc.md` 7-layer realism + `debug-et-limites.md`) | J8 V7 template + chapter 0 (three layers, ten elements, beat grid, exit/entry) + chapter I/E camera (START>PATH>TRIGGER>END>FRAMING, no degrees) + passport + Sound block (Grok guide) + NO-TEXT clause; no <d> tags; name which hand holds what each beat | dance-motion-chain-h3.md, guides/ |
| 7 | Validate | `prompt.py check <prompt files> --cast /workspace/ugc-kit/persona/PASSPORT.md` (must say "ok") + `python3 /workspace/h3-ecosystem/H3-AutoVideo-Skillpack/tools/validate_prompts.py <project.json>` (mode ugc AND dance copy) + chapter 0 self-check | INSTALL_LOG.md item 3 |
| 8 | Generate | GenerateVideo image-to-video 9:16 1080p from start frame; next segment from ffmpeg last frame (or post-cut still) | LESSONS (BRAIN) |
| 9 | QC gate (+ NEW Personify `skills/reel-qa-audit` 6-point pre-publish gate: hook/cliché, face-overlay collision, loudness, dead air, pace) | a) frames every 0.5 s + contact sheet (ffmpeg); b) Whisper small.en transcript vs script; c) lip sync [OK]: `/workspace/ugc-tools/check_lipsync.sh <segment.mp4>` → every window GOOD (conf ≥5, offset ≤1), esp. 0–3 s; d) identity [OK]: `/workspace/ugc-tools/check_identity.py <segment.mp4> /workspace/ugc-kit/persona/ref.jpg` → PASS ≥0.60, no sustained <0.55; e) voice pace: `.../character-passport/scripts/voice_check.py line.wav --text "<line>" --target-wpm 150`; f) scene-detect cuts, silencedetect join gaps, no burned-in text, hands/props | BRAIN.md QC gate |
| 10 | Fix | Failing window → regenerate take with the fixed prompt (first choice). Opening lip-lag only → LatentSync [OK, proven; uses HF credits → only when the user says]: `/workspace/ugc-tools/latentsync_fix.py <first4.5s.mp4> <first4.5s.wav> <out.mp4>` then splice back with ffmpeg and re-run step 9c. Magic Hour lip sync is the fallback | INSTALL_LOG.md item 5 |
| 11 | Stitch | ffmpeg concat / hard cut on black frame; loudness to ≈-14 LUFS (EBU R128) | outfit_change_v1/qc.md |
| 12 | Captions | Whisper word timings → ASS captions (Montserrat bold, outline), waist height, never over the face; min card duration | samples/*/captions.py |
| 13 | Deliver | send nocaptions + captions versions; list honest flaws; log ratings + lessons into BRAIN.md | BRAIN.md |

## New skill repos (item 7, 2026-12-08)
| Repo | Commit | Path | Plug-in step |
|---|---|---|---|
| uniqaiapp/ugc-ad-director | 2d54743 | /workspace/ugc-tools/skills/ugc-ad-director | step 1 script + lint |
| ptrgiang/ugc-product-review-skill | e1c31f1 | /workspace/ugc-tools/skills/ugc-product-review-skill | steps 4, 6, 10 (QA/repair tags) |
| personify-gg/personify-video-skills | dc1df4b | /workspace/ugc-tools/skills/personify-video-skills | step 1 hooks/pacing, step 9/13 QA |
| gbeyrouti/seedance-prompting-claude-skill | 3a09dbd | /workspace/ugc-tools/skills/seedance-prompting-claude-skill | step 6 realism layers + debug matrix |
