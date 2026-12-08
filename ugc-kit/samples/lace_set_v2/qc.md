# QC: lace_set_v2 (WORN version, 2026-12-08, Europe/Skopje)
Final: lace_set_v2.mp4 — 28.85 s, 1088x1920, 24 fps, AAC 48 kHz, no captions/text. Sheet: lace_set_v2_sheet.jpg (2 fps); frames every 0.5 s in qc/final/.
Structure: SEG01 take 1 (0–14.0 s, hoodie hanger demo, palm over lens, last 3 frames faded to full black) → hard cut → SEG02 take 2 (from 0.21 s; worn, from the user's own try-on still refs/persona_in_set_user.jpg cropped to refs/seg2_start_crop.jpg, identity 0.734).

## Takes
| Seg | Take | Verdict | Why |
|---|---|---|---|
| SEG01 | 1 | ACCEPTED | all SyncNet GOOD (0–3 s 7.97), identity 0.721, onset 0.86 s, palm cover dark at 14.0 s |
| SEG02 | 1 | REJECTED | quarter turn became a back view with rear focus + knee lift (compliance fail); identity 0.638 |
| SEG02 | 2 | ACCEPTED | side turn stays profile (no back), hands per beat, all lines; SyncNet 0–3 s WEAK 4.50 (offset 0), rest GOOD; identity 0.615 |
| SEG02 | 3 | REJECTED | tighter crop + Seedance light/coherence/arc layers; identity 0.643 but SyncNet 4 BAD windows (0–3 s 2.56) |
4 generations total: SEG01 1 take (regenerated because v1 SEG01 t2 could not end in a lens cover), SEG02 3 takes. Imagine refused none of the worn takes.

## Numbers (final file)
- SyncNet: SEG01 track 9/9 GOOD (0–3 s 7.95, whole 9.44). SEG02 track 9 GOOD + 1 WEAK (14.04–17.04 s conf 4.37, offset 0 = in sync, low confidence), whole 8.03. 0 BAD → LatentSync not used (rule: BAD only; HF credits saved).
- Identity (InsightFace, 0.5 s): whole mean 0.657, min 0.524. SEG01 mean 0.722 PASS. SEG02 mean 0.598 = just under the 0.60 gate; 4 single frames < 0.55 (16.5, 18.0, 20.0, 27.5 s), none sustained. Cause: smaller face in the wider worn framing; the user still itself scores 0.734.
- Whisper small.en: all 13 lines word for word, 65 words.
- Pace: 135 wpm overall, ~160 wpm articulation; 8 pauses, longest 0.94 s (the cover/cut join 13.28–14.21 s) → no pause > 1 s.
- Loudness: -14.1 LUFS integrated, TP ≤ -1.5.
- Cuts: scene detection finds no unplanned cut; the only cut is the planned black-frame cut at 14.0 s.
- Voice: same generator voice style both segments (separate generations, not a clone).

## Tools used
| Tool | Step | Result |
|---|---|---|
| BRAIN.md / PIPELINE_STEPS.md | 0 | followed (read, step order, never-repeat rows applied: hanger below chin, 0.8 s silent start, no back view) |
| H3 library (chapter 0, chains, I/E camera, self-check) | 5–6 | K139, K166, K169, K137, K248, K280, K266 (SEG01); K349, K130, K476, K202, J9 V8 (SEG02); camera START>PATH>TRIGGER>END>FRAMING, TRIGGER none |
| H3-AutoVideo-Skillpack validate_prompts.py | 7 | ugc OK + dance gate OK (validator_output.txt) |
| varg passport prompt.py check / face_check.py | 2–3, 7 | passport word for word in all prompts; still 0.734, crop 0.721 |
| ugc-ad-director | 1 | script scaffold (task/ugc_script_scaffold.json in v1), 5-beat hook→demo→proof→CTA; its "AI-generated ad" caption not burned in (user: no captions) → use TikTok AI label |
| ugc-product-review (fashion.md, qa-and-repair.md, commerce-and-claims.md) | 4, 9 | fashion high-interaction rule = hard cut held→worn (applied); QA tags: SEG02 t1 BODY_MECHANICS_ERROR + compliance (back view) → rejected; t2: no PRODUCT_MORPH/WARDROBE_DRIFT, IDENTITY_DRIFT minor (0.598). Claims kept observable/subjective ("doesn't dig in", "comfy" = opinion), no specs invented |
| Seedance realism 7 layers (realisme-et-ugc.md) | 6 | audited: skin texture (passport), anti-polish, no-music/no-text exclusions in all takes; light + coherence anchor + performance arc added in SEG02 t3 (did not beat t2 on sync); handheld micro-shake skipped by design (BRAIN propped phone, TRIGGER none) |
| Grok Imagine guides (/workspace/ugc-tools/guides) | 6 | timeline in order of appearance (sequencing rule), image carries composition, explicit sound block, ≤15 s per clip, lens-cover transition (iosur guide) |
| Personify reel-qa-audit (6-point gate) | 9 | 1 Hook PASS (motion frame 1, 4-word hook, no clichés); 2 Pacing PARTIAL (65 words < 95–115 target, pauses up to 0.94 s > 0.35 s gate); 3 Overlay PASS (no overlays); 4 Audio PASS (-14.1 LUFS, TP ≤ -1.5, no music); 5 Claims PASS (single CTA); 6 Artifacts PASS on sheet (no extra fingers/text seen) |
| Whisper / SyncNet / InsightFace / ffmpeg loudnorm, silencedetect, scene detect | 9, 11 | numbers above |
| LatentSync | 10 | not needed (0 BAD windows) |
| IDM-VTON | — | not used (non-commercial license) |
| GenerateImage | 3 | not needed for v2 (user supplied the worn still) |

## Honest flaws
1. SEG02 identity 0.598 mean (just under 0.60): face is small in the wider worn framing; it reads as Lina but softer.
2. Framing jump at the cut: SEG01 is a closer hoodie shot, SEG02 a wider head-to-mid-thigh shot (from the user still).
3. SEG02 opening lip sync WEAK (conf 4.37, in sync) rather than GOOD.
4. The join pause is 0.94 s (palm cover + cut) — under 1 s, but noticeable.
5. Side turn is a profile, not a full 3/4 (kept to avoid any back view).
6. Gloves are styling from the user still, not part of the product.
