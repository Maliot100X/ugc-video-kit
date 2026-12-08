# BRAIN.md — CLAWCADE video work: the master file (READ THIS FIRST, EVERY TIME)
Version 4 · 2026-12-08 01:58 (Europe/Skopje) · Owner: CLAWCADE · Any bot/agent picking up this work must read this whole file before doing anything, then follow it exactly.
Companion files: /workspace/ugc-tools/PIPELINE_STEPS.md (step-by-step tool calls) · /workspace/ugc-tools/INSTALL_LOG.md (what is installed) · /workspace/ugc-kit/LESSONS.md (raw lessons, merged below) · /workspace/ugc-kit/H3_ECOSYSTEM_GUIDE.md.

## 0. How to resume ("start working like before")
1. Read this file top to bottom. 2. Read PIPELINE_STEPS.md and INSTALL_LOG.md (check which tools are [OK] / [BLOCKED]). 3. Read the last sample's qc.md (samples/outfit_change_v1/qc.md). 4. Continue the pending task; follow §6 step list and §7 QC gate; never freehand. 5. After the user approves a fix or rates a video, add it to §5/§9/§10 here (rule §11).

## 1. The user and how to work with them
- CLAWCADE, Skopje time (report times as Skopje). Writes rough, sweary English; wants SHORT, direct answers. For simple checks reply in one line ("I'm ready" or "sorry I deleted") — no long text.
- Never delete anything (files, repos, takes). Keep every take.
- Full 100% setups: when given repos/tools/skills → clone the WHOLE repo, install every dependency, weights, run a smoke test. Never silently skip anything (including over a safety check); report anything skipped/blocked and ask approval.
- When they say "explain first" → explain only, install nothing until they say "continue". When they ask for links first → send links, install nothing until approved.
- Install rule (current): ONE tool at a time, 100% with a working smoke test, then STOP and report (link, installed, test, where it plugs in) before the next. If blocked (auto-review, sign-in, GPU, download) → stop and report exactly what's done/left.
- Does NOT want Submagic ("for what the fuck do you need the soup magic") → never suggest it; captions are made in post with ffmpeg ASS / Whisper.
- ALWAYS answer simple checks in ONE line (e.g. "I'm ready" / "sorry I deleted").
- Installs: the user approves links first; one tool at a time, 100%, then stop and report.
- Hugging Face Spaces use credits: since 2026-12-08 00:15 the user said NO more HF runs/tests; only run LatentSync / IDM-VTON on a real video when the user says so.
- Never stop mid-task, never let errors slip; if a tool fails, fix it or switch approach; use every tool/skill/kit already set up; save every correction here.

## 2. Hard video rules (all videos)
- ALWAYS the full H3 method (/workspace/h3-prompt-journal, library dance-motion-chain-h3.md Rev.1.14): chapter 0 rules (three layers, ten-element motion chains, exit=entry docking, time-window capacity, ten-item self-check), beat grid, chapter I physical camera, chapter E camera discipline (NO DEGREE LAW; camera written START>PATH>TRIGGER>END>FRAMING), segment exit/entry hooks, self-check. NEVER freehand prompts. The user is very angry when this is skipped.
- Characters keep consistent on-screen positions that match the scene; motion is real-time and continuous; no teleporting; no mixed-up/swapped characters; fight choreography follows the layout; no camera jumps to wrong angles (no behind-the-back, no top/overhead).
- UGC-specific: face always from persona/ref.jpg; ABSOLUTELY NO TEXT in generated frames (captions only in post); never use `<d>…</d>` dialogue tags; no morphing outfits (outfit changes only across a cut); free hand vs phone arm defined (selfie: RIGHT arm holds phone, LEFT hand gestures) or a propped phone when both hands are needed; name which hand holds which prop on every beat.

## 3. Projects so far
### 3a. Demon Slayer "Before Dawn" (earlier project) — /workspace/ds-h3 and /workspace/ds-h3/v2
- v1: /workspace/ds-h3 (build.py, build_common.py, p1–p6.txt, ds_h3_full_prompts.md, selfcheck_auto.json). Problems seen by the user: characters teleporting / swapping sides, mixed-up characters, camera jumping to behind or overhead angles, fights not following the layout.
- v2 fix: /workspace/ds-h3/v2 — blocking.md = locked blocking map for all 12 shots S01–S12 (one street, 180° line: heroes screen-LEFT facing right, demon screen-RIGHT facing left; fixed slots Zenitsu 12% / Inosuke 24% / Nezuko 34% / Tanjiro 45% / clash zone 55–65% / demon 72% / box 15%; one camera on the near side at 1.2–1.5 m; only static / slow push-in / lateral track; no behind, overhead, line-crossing, orbit, whip-pan, crash zoom; 96 BPM, 5.000 s shots; canon per character). Files: S01–S12.txt, build.py, shots.py, cast_ref.jpg (heroes), demon_ref.jpg (one locked demon design), kf/ (keyframe stills S01–S08), ds_v2_prompts.md/json. Rendered: /workspace/slayer-story/slayer-story-60s.mp4 and -60s-v2.mp4.
- Nezuko clips: /home/box/agent-data/agents/7cc74637-3b1a-41d8-836d-3325ccedcd0d/assets/ (nezuko_cosplay_walk.mp4, nezuko_shot1–3.mp4, shot1_last.png, shot2_last.png).
- Lesson: for any multi-character video, write the blocking map FIRST (H3_ECOSYSTEM_GUIDE §4, six iron rules), repeat the camera law in every prompt, start each shot from the previous shot's last frame.
### 3b. Idol solo H3 pack — /workspace/idol-solo-h3/idol_solo_h3_prompts.md
- 30 s, 3×10 s self-contained segments, 128 BPM, chains A13→A2→A3→A6 / A7→A9→A14 (hero) / A21→A11→A23, one hero (HERO-08 overhead heart), exit hook of N = entry of N+1. Example of a correct full H3 pack.
### 3c. UGC girls' clothing (current) — /workspace/ugc-kit
- Kit (UGC_KIT.md), the user's FREE AI UGC KIT, 4 prompts: (1) IMAGE candid selfie, (2) SCRIPT 20 s, hook ≤2 s, ≤55 words, 3 hooks, (3) VOICE direction "telling a friend", (4) MOTION talks to camera, small head moves, blinks, product to lens, slight handheld, no cuts, face identical.
- Persona: Option A brunette (chosen over B blonde) → persona/ref.jpg (23, very long dark-brown center-part waves, hazel-green eyes, freckles, cream cropped hoodie, white bedroom with plants + window). Passport: persona/PASSPORT.md (v1, 885 chars, paste word for word).
- welcome_v1 (samples/welcome_v1): 20 s, 2 segments of ~10 s. Seg1 take1 PASS (hair tuck crossed the eye ~0.3 s). Seg2 take1 FAIL (burned-in subtitles from <d> tags; peace sign) → take2 PASS (no-text clause). Flaws: drawstring grab instead of fabric, eyes down ~2 s, weak lean-in, 2.1 s silent gap at join. Captioned version delivered. USER RATING: window/room good; lip sync + movement 50–60% ("fifty percent really good"). Main cause: no numbered library chains used.
- outfit_change_v1 (samples/outfit_change_v1): 27.7 s; hoodie → black satin midi slip dress + black satin elbow gloves. Propped phone on a dresser (chest height, locked). SEG01 take1 REJECTED (gloves floated at frame edge ~3 s) → take2 ACCEPTED (named which hand holds each prop). Cover-the-lens change: dress pressed over lens, hard cut on first black frame (13.625 s) into SEG02 from the persona-in-outfit still. SEG02 take1 ACCEPTED (back turn with hair inertia, gloved hair tuck, wink). Whisper: all 10 lines word for word. -13.9 LUFS. USER RATING: near perfect, 65–70%; liked the cover-the-lens change and propped phone. Problem: lip sync lags in the first seconds of segment 1. Measured (SyncNet, 2026-12-07): 0–3 s conf 1.06 offset 15 = BAD, 1.5–4.5 s BAD, 3–6 s WEAK, from 4.5 s GOOD (7–9.5); 19.8–22.8 s (start of SEG02) conf 0.98 BAD. Identity (InsightFace): SEG01 0.62–0.85 PASS; SEG02 drifts 0.44–0.59 (same person, softer match after the change). Remaining flaws: glove full-length unfold weak, strap pinch weak, 2.7 s speechless turn, wider room view after change, two separate voice generations.

- lace_set_v1 (samples/lace_set_v1): 28.94 s, PLAN A (product in hand, hoodie, SEG02 chained from SEG01 last frame, no cut, no captions). Worn version refused 4x by GenerateImage. Takes: SEG01 2 (t2 accepted), SEG02 3 (t2 accepted). SyncNet 16 GOOD/3 WEAK/0 BAD, identity mean 0.692 (min 0.587), articulation 152 wpm but overall 104 wpm (two ~2.1 s pauses), -13.9 LUFS, join gap 0.34 s. Awaiting user rating.
- lace_set_v2 (samples/lace_set_v2): WORN version, 28.85 s. SEG01 hoodie demo → palm cover → black cut → SEG02 from the USER-MADE try-on still. SyncNet 0 BAD (SEG02 0–3 s WEAK 4.37), identity SEG01 0.72 / SEG02 0.598, 135 wpm, longest pause 0.94 s, -14.1 LUFS. Takes: SEG01 1, SEG02 3 (t2 used). Awaiting user rating.

## 4. H3 ecosystem and how it's used with Imagine (not ComfyUI)
- /workspace/h3-prompt-journal (LoveRain1997, c65175a): library case-studies/2026-10-dance-motion-chain-library/dance-motion-chain-h3.md (K1–K324) + reports/BATCH5_单文件版_D002-D015.md (K325–K518); 13 templates; case studies (outfit-reveal, identity-only half-body, one-image-one-song duet).
- /workspace/ugc-kit/H3_CHAIN_INDEX.md (all K1–K518 in English with file:line) · H3_UGC_SHORTLIST.md (UGC chains: wave K22/K302, head tilt K195/K335/K132, hair tuck K248/K130, fabric pinch K169/K170, product to lens K166/K185/K242, turn K320/K185, mirror selfie K254/K288, close K74; cover cut K280/K266; camera I.0/I.1/I.18/I.15/I.22, E5/E9/E10). Base template J8 V7 (line 2154), support J9 V8, J10 V9, H13, H04.
- /workspace/h3-ecosystem: H3-AutoVideo-Skillpack (17 skills in ~/.dsh/skills: intent-router, reference-mapper, video-segment-planner, dance-choreography, h3-camera-director, h3-multimodal-prompt, drama-director, video-reverse, music-analysis, novel-to-assets, creative-orchestrator, dance-director, …; tools/validate_prompts.py, validate_drama_director_plan.py, build_drama_job_context.py), video-to-h3-prompt (reverse any viral video into an H3 prompt), audio-lyric-splitter, video-forge (captions/TTS/FX in code), infinite-creation (scene-blocking-consistency skill).
- Rendering: the runner/ComfyUI/Tela step is replaced by GenerateImage (stills, start frames) and GenerateVideo (image-to-video ≤15 s, 1088×1920 24 fps with native speech audio). Everything else (planning, chains, prompt, validation) is used as written.
- Box tools: ffmpeg, Whisper/faster-whisper, librosa, demucs, torch cpu, edge-tts, playwright, auto-editor.

## 5. Skills to load (and when)
- video-prompt-engineer, sd2-pe/sd25-pe (prompt repair), ai-presenter (talking presenter honesty) — Picsart.
- retention-hooks (hook/rehook/payoff plan), spoken-captions (captions from transcript), motion-scene-continuity (segment joins), film-cast-design (identity locks), film-shot-generation, realistic-color-grade — Picsart.
- tiktok-script, short-form-video-script, reels-script, video-craft — scripts and pacing.
- ugc, cinematography, storytelling, character-design, model-routing, fal-prompting (fal pack) — UGC craft references.
- New (installed): varg character-passport (identity text + face_check + voice_check), varg-tryon-video (fit-check moves: slow turn, tug and let fall, walk to camera, mirror selfie, fabric close-up), ai-ugc-ad-video, transition-craft, varg-consistent-characters — /workspace/ugc-tools/varg/skills/.
- Guides: /workspace/ugc-tools/guides/ (Grok Imagine 1.5 reference, awesome Grok prompts, prompt-architects Grok guide, iosur transition guide, socialtoprompt OOTD outfit transitions).

## 6. End-to-end step list (idea → last frame) — exact calls in PIPELINE_STEPS.md
1 read BRAIN → 2 brief + script (3 hooks, short lines, ~150 wpm, first word ≥0.5 s in) → 3 passport + refs + start stills (GenerateImage; face_check ≥0.60) → 4 reference map → 5 segment plan (≤15 s, outfit change only across a cut) → 6 chains (≥2 candidates/beat, read full entries) → 7 H3 prompt (J8 V7 + chapter 0 + I/E camera + passport + Sound block + NO TEXT) → 8 validate (prompt.py check + validate_prompts.py ugc + dance) → 9 generate (GenerateVideo) → 10 QC gate (§7) → 11 regenerate failing takes / LatentSync fix → 12 stitch (hard cut on black / last-frame chaining) → 13 loudness ≈-14 LUFS → 14 captions (post only, never on the face) → 15 deliver both versions + honest flaws → 16 log lessons/ratings here.

## 7. QC gate (must pass BEFORE sending anything)
- Frames every 0.5 s + 2 fps contact sheet; face/mouth crops vs ref; hands (5 fingers), props never floating; outfit never morphs; camera never jumps; no burned-in text.
- Whisper small.en transcript = script word for word; silencedetect join gaps <0.8 s.
- Lip sync: `/workspace/ugc-tools/check_lipsync.sh <video>` → every 3 s window GOOD (conf ≥5, |offset| ≤1). FIX-BEFORE-SEND for the opening 0–3 s of every segment (known Imagine warm-up lag).
- Identity: `/workspace/ugc-tools/check_identity.py <video> /workspace/ugc-kit/persona/ref.jpg` → PASS ≥0.60; sustained <0.55 = regenerate. (InsightFace weights non-commercial → QC only.)
- Voice pace: character-passport `scripts/voice_check.py` (target 150 wpm ±15%).
- Scene detection: 0 unplanned cuts.

## 8. Tool paths (how to call) — see INSTALL_LOG.md for status
| Tool | Status | Call |
|---|---|---|
| SyncNet | OK | `/workspace/ugc-tools/check_lipsync.sh <video> [win=3] [step=1.5]` (~3 min / 28 s video, CPU) |
| Grok/transition guides | OK | read /workspace/ugc-tools/guides/* before writing prompts |
| varg skills + passport | OK | `/workspace/ugc-tools/venvs/varg/bin/python /workspace/ugc-tools/varg/skills/character-passport/scripts/prompt.py build|check|show … --cast /workspace/ugc-kit/persona/PASSPORT.md` ; face_check.py ; voice_check.py |
| InsightFace | OK | `/workspace/ugc-tools/check_identity.py <video> <ref.jpg> [--step 0.5] [--gate 0.60]` |
| LatentSync (HF Space fffiloni/LatentSync) | OK — proven 00:04 (needs HF_TOKEN, set) | `/workspace/ugc-tools/latentsync_fix.py <video> <audio> <out>` — fix only the bad opening window, splice video from LatentSync + original 48 kHz audio, re-check with check_lipsync.sh. Uses HF credits → only when the user says |
| IDM-VTON Space (yisol/IDM-VTON) | OK — one test 00:10 | `/workspace/ugc-tools/vton.py <person> <garment> <out.png> [--desc ...]`. NON-COMMERCIAL license (CC BY-NC-SA 4.0). Output 768x1024 bust crop → use as try-on still reference, not full-body start frame. Uses HF credits |
| ugc-ad-director | OK | `python3 /workspace/ugc-tools/skills/ugc-ad-director/scripts/ugc_script.py lint|render|prompts|new` |
| ugc-product-review-skill | OK | read /workspace/ugc-tools/skills/ugc-product-review-skill/skills/ugc-product-review/ (references/categories/fashion.md, qa-and-repair.md, prompt-compiler.md) |
| personify-video-skills (10) | OK | /workspace/ugc-tools/skills/personify-video-skills/skills/ (ugc-hook-matrix, creator-pacing-script, reel-qa-audit, cinematography-shot-playbook, ad-creative-teardown, …) |
| seedance-prompting skill | OK | /workspace/ugc-tools/skills/seedance-prompting-claude-skill/seedance-25-prompting/ (French text; realisme-et-ugc.md 7 layers, debug-et-limites.md) |
| H3 validator | OK | `python3 /workspace/h3-ecosystem/H3-AutoVideo-Skillpack/tools/validate_prompts.py <project.json>` |
| Whisper | OK | `uvx --from openai-whisper whisper <file> --model small.en` |

## 9. Lessons (merged, de-duplicated from LESSONS.md + new findings)
1. Build the full H3 plan before generating; ids (K…, J…) only in planning notes, never in the prompt.
2. Image-to-video from persona/ref.jpg (or a checked persona-in-outfit still) keeps the face; check stills side by side before animating.
3. Chain segments from the ffmpeg last frame of the previous one, OR end on a full black cover frame and hard-cut into a new still.
4. Imagine speaks quoted lines with timestamps word for word; never use `<d>` tags; always add "ABSOLUTELY NO TEXT OF ANY KIND IN THE IMAGE: no subtitles, no captions… The spoken words exist only as audio."
5. Selfie: "RIGHT arm holds the phone and never gestures; all gestures use her LEFT hand". Two-hand actions → propped phone (dresser, chest height, TRIGGER none); detail via her stepping toward the lens (I.22).
6. Name the holding hand for every prop on every beat ("the gloves are always held in her right hand, never floating").
7. Write gesture paths explicitly ("hand goes around the outside of the hair on screen-right, never in front of the face"); "pinches the hoodie fabric at the chest, keeps eyes on the lens"; ban unwanted gestures ("never a peace sign, never a raised index finger").
8. Small specific beats lose to big familiar ones: give each its own window with no other action.
9. Turns need their own long window with nothing after; add a short line during/after a turn to avoid quiet gaps.
10. Keep speech near segment ends/starts (gap <0.8 s at joins).
11. One outfit per generation; outfit change only across the cut (cover-the-lens / hand-over-lens).
12. Validator: run mode=ugc AND a mode=dance copy (project file in the parent of task/) so ledger gates run; it can't see missing chains or text risk — check those by hand.
13. Opening lip lag: Imagine's mouth lags the voice for the first ~1–4 s. Prevent: short first line, start speaking after a ~0.5 s beat, ≤150 wpm (voice_check showed line 1 at 191 wpm). Detect: check_lipsync.sh. Fix: regenerate, or LatentSync on the first 4.5 s, or Magic Hour.
14. Face drifts after an outfit change (0.44–0.59 in SEG02): paste the passport word for word and start SEG02 from a face_check-passed still; keep the face size similar to SEG01.
15. Whisper can return zero-length words: caption cards need a minimum duration. Captions at waist height, never over the face.
16. Multi-character: blocking map first, fixed screen slots, camera law in every prompt (§3a).

## 9b. Setup history the user confirmed
- welcome_v1 rated 50–60% (lip sync + movement), window and room good. outfit_change_v1 rated 65–70% and called a "perfect thing"; liked the cover-the-lens change and the propped phone; lip-sync lag in the first seconds of segment 1.
- welcome_v1 seg2 take1 burned in subtitles because of the `<d>` dialogue tags → banned.
- The H3 repo clone was stale/shallow and missed 41 files → fixed with `git fetch --unshallow`. LESSON: always pull the FULL history (unshallow) and verify file counts against GitHub.
- The LoveRain1997 ecosystem repos (skillpack, video-to-h3-prompt, audio-lyric-splitter, video-forge, infinite-creation) were missed at first. LESSON: always check the author's other GitHub repos and the repos a repo links to.
- LatentSync smoke test (4.5 s opening of outfit_change_v1): whole-clip SyncNet conf 0.41 BAD (offset 9) → 7.33 GOOD (offset 0); face identity mean 0.761 → 0.684 (still ≥0.60). LatentSync output: 25 fps, 16 kHz audio, slightly softer image.
- IDM-VTON test: ref.jpg + product_dress.jpg → tests/vton_ref_dress.png, face 0.904 vs ref (persona-in-outfit still 0.906); dress matches (black satin, cowl, thin straps); cropped at mid-torso, pink band at bottom edge.

## 10. Fixed errors — never repeat
| Error | Where | Fix that worked |
|---|---|---|
| Burned-in subtitles | welcome_v1 seg2 take1 | no `<d>` tags + NO TEXT clause |
| Peace sign instead of wave | welcome_v1 seg2 take1 | explicit ban of the gesture |
| Hand crossing the eye on hair tuck | welcome_v1 seg1 | write the path around the outside of the hair |
| Drawstring grab / eyes down | welcome_v1 seg2 | "pinch the fabric at the chest, eyes on the lens" |
| 2.1 s silent join | welcome_v1 | speech near segment edges; trim tail |
| Gloves floating at frame edge | outfit_change_v1 seg1 take1 | name the holding hand every beat |
| Outfit morphing | (risk) | one outfit per generation + cover-the-lens cut |
| Characters teleport/swap, camera behind/overhead | Demon Slayer v1 | blocking map + fixed slots + camera law (v2) |
| Freehand prompts | early videos | full H3 method always |
| Opening lip-sync lag | outfit_change_v1 seg1 0–4.5 s | detect with check_lipsync.sh; fix before send (open) |
| SyncNet download_model.sh http 500 | install | use https URLs |
| Stale shallow H3 clone missing 41 files | setup | `git fetch --unshallow`, check file count |
| Missed the author's other repos | setup | list the author's GitHub repos + linked repos before saying "complete" |
| Submagic suggested | tools | user doesn't want it — don't suggest |
| HF quota 0 for anonymous | LatentSync | needs HF_TOKEN (now set); don't burn credits on tests |
| Persona-in-lingerie still refused by GenerateImage content policy (4 tries: cardigan, open shirt mid-thigh, waist-up 3/4) | lace_set_v1 still | Lingerie/intimates can't be worn by the persona with this generator: use plan A (product in hand, hoodie, one chained take); never reword to slip past the filter |
| Product attachments unreadable by subagents (private files) | lace_set_v1 refs | parent copies attachments into the job refs/ folder before delegating |
| TikTok Shop page = Security Check (curl), Firecrawl refuses | lace_set_v1 | og image from the share redirect is public (tplv-...-origin-jpeg.jpeg); specs must come from the user |
| Hanger passed in front of the face (identity dip, lip-sync BAD) | lace_set_v1 seg1 t1 | "hanger at shoulder height or lower, out at her side, never in front of her face; below her chin when brought to the lens" |
| Speech started at 0.0 s → opening lip sync BAD | lace_set_v1 seg1 t1 | "0.0-0.8 Silence: lips stay closed… no word before 0.8" worked (onset 0.62 s, 0–3 s GOOD 8.11) |
| Garment pressed to body, clipped piece vanished/reappeared; turned away with hair over face | lace_set_v1 seg2 t1 | "facing the lens, shoulders square, one short step straight back, never turning; shorts stay clipped and in view; face visible every frame" |
| Denser lines broke the opening lip sync (0–6 s BAD) | lace_set_v1 seg2 t3 | keep the first SEG02 line short; fill pauses with a line inside the long motion window instead of lengthening every line |
| ~2 s talk pauses inside a 15 s segment (overall 104 wpm) | lace_set_v1 seg2 t2 | windows of ≤2.5 s per short line, or one extra line during step-backs |
| Joins: trim the outgoing segment's held tail so gap <0.4 s | lace_set_v1 join | trim SEG01 at last word +0.2 s (13.875 s) → 0.34 s gap |
| Lingerie worn shot: generator refuses persona-wearing stills | lace_set_v1/v2 | RULE: a user-made (user-owned) try-on still is the path for lingerie/intimates; Imagine animates it fine |
| Quarter turn became a back view with rear focus + knee lift | lace_set_v2 seg2 t1 | "pivots only partway on planted feet, front visible the whole time, never shows her back or rear, no knee lift, no hip pop" |
| Worn segment face too small → identity ~0.60 | lace_set_v2 seg2 | ask the user for a closer still (head to hips) or crop tighter; keep face size close to SEG01 |

## 11. Rule for updating this file
Every fix the user approves, every rating, every new lesson → add it here the same day (§3 ratings, §9 lessons, §10 table), bump the version line, never delete old entries.
