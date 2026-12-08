# UGC tools install log (one item at a time; each must be 100% before the next)

## 1. SyncNet — 100% DONE (2026-12-07 23:5x Skopje)
- Repo: https://github.com/joonson/syncnet_python (full clone) @ 907c0b579c2e2d83f0eae1b2ac9e720cde4e5623 → /workspace/ugc-tools/syncnet_python
- Env: venv /workspace/ugc-tools/venvs/syncnet (system-site-packages: torch 2.15 cpu, numpy, scipy, opencv) + pip scenedetect==0.6.7.1, python_speech_features==0.6, tqdm, opencv-contrib-python. No conda on box, so environment-cpu.yml was replicated with pip. torchvision is not imported by the code (not needed).
- Weights: data/syncnet_v2.model (54.6 MB), data/example.avi, detectors/s3fd/weights/sfd_face.pth (89.8 MB). download_model.sh's http:// URLs returned HTTP 500 for the first two; re-downloaded the same files over https:// OK.
- Smoke test 1 (official demo): data/example.avi → AV offset 3, conf 10.08 (README reference: offset 3, conf 10.02) ✅
- Wrapper: /workspace/ugc-tools/check_lipsync.sh <video> [win=3] [step=1.5] → scripts/syncnet_windows.py (face detect+track, then per-window offset/conf, GOOD/WEAK/BAD). Runtime ≈3.3 min for a 28 s video on CPU.
- Smoke test 2: outfit_change_v1_nocaptions.mp4 (full table in syncnet_outfit_change_v1.txt)
  - 0.0–3.0 s: offset 15, conf 1.06 → BAD (speech starts ~0.97 s, so this is real lag, not silence)
  - 1.5–4.5 s: offset 8, conf 0.56 → BAD; 3.0–6.0 s conf 4.14 WEAK; from 4.5 s on GOOD (conf 7–9.5, offset 0)
  - track 2 (after outfit change) 19.8–22.8 s: conf 0.98 BAD, rest GOOD
  - whole tracks: 0–13.2 s conf 6.08; 13.7–19.4 s conf 7.92; 19.8–27.7 s conf 5.90
- Status: 100%

## 2. Grok Imagine guides — 100% DONE
- guides/grok-imagine-prompt-1.5-guide @ c1c2c19df1abd698c1180a3840bc0f381b44d00e (CC-BY-4.0; README + examples/; 3 files, no LFS/submodules)
- guides/awesome-grok-imagine-1-5-prompts @ a34b8dd89dfd6cf6fa91e81f03a2882a9b906739 (MIT; 41 files incl. docs/PROMPTING-GUIDE.md, prompts/)
- Saved full pages as markdown (via Firecrawl): prompt-architects_grok-imagine-video-1-5.md (25 KB), iosur_ai-video-transition-prompts.md (13 KB), socialtoprompt_xiaohongshu-ootd-outfit-transition.md (9 KB)
- No dependencies (text). Smoke test: all files present and non-empty.
- Status: 100%

## 3. vargHQ skills + awesome-ai-video-agents — 100% DONE (free parts)
- varg/skills @ a68e84b5a11490d1c71556b05ed999688b235212 (MIT, full clone, 1203 files, 83 skills incl. character-passport, varg-tryon-video, ai-ugc-ad-video, varg-consistent-characters, transition-craft, varg-video-prompting, media-judge, how-to/)
- varg/awesome-ai-video-agents @ 7df8fb254473d658fe584ef5589649e29fc40f32 (full clone, 1018 files; reading list)
- character-passport deps: venv /workspace/ugc-tools/venvs/varg (pillow, numpy, opencv-python-headless 5.1, onnxruntime 1.32, insightface 2.1) + `npm install` in code/ (playwright-core). buffalo_l weights auto-downloaded to ~/.insightface/models/buffalo_l (282 MB).
- varg-tryon-video and ai-ugc-ad-video are SKILL.md + references only (no scripts); their rendering uses paid VARG_API_KEY → not used (user agreed); we render with Imagine.
- Not installed (user-agreed skip): varg sdk, code2video-templates, dropshipping guide, varg.ai paid rendering. character-passport code/ 3D routes (three.js/VRM/Hunyuan3D/Trellis Spaces) not needed for photoreal UGC.
- Smoke tests:
  - prompt.py show/build/check on our passport: 885 chars, build 1009 chars, check OK; negative test (edited eye colour) → DRIFT rc=1 ✅
  - face_check.py vs ref.jpg: persona_in_outfit 0.906, seg1_start 0.935, option_B_blonde (different persona) 0.490 → for our persona use a stricter gate ≈0.60, not the default 0.28 ✅
  - voice_check.py on line 1 of outfit_change_v1 ("Okay. Hoodie girl to date night, watch."): 191 wpm overall, FAIL vs 150 target → line 1 is rushed (matches the opening lip-lag finding) ✅
  - crop_sheet.py / judge_agreement.py --help run ✅
- Output: /workspace/ugc-kit/persona/PASSPORT.md (passport v1 885 chars + voice block + 6 expressions + usage)
- Status: 100%

## 4. InsightFace identity QC — 100% DONE
- insightface 2.1 + onnxruntime 1.32 (CPUExecutionProvider) in venv /workspace/ugc-tools/venvs/varg (installed in item 3 as a character-passport dependency; same venv reused). Weights buffalo_l in ~/.insightface/models/buffalo_l.
- LICENSE: buffalo_l weights are NON-COMMERCIAL research weights → used for QC/measurement only, never in any output. (Commercial-safe swap if ever needed: AuraFace, huggingface.co/fal/AuraFace-v1.)
- Tool: /workspace/ugc-tools/check_identity.py <video> <ref.jpg> [--step 0.5] [--gate 0.60] → per-0.5 s similarity + PASS/DRIFT/FAIL/NOFACE + summary.
- Smoke test outfit_change_v1 vs persona/ref.jpg (tests/identity_outfit_change_v1.txt): seg 1 (0–13 s, hoodie) 0.62–0.85 all PASS; 13.5 s and 19.5 s NOFACE (lens cover / turn, expected); seg 2 (dress, 14–27.7 s) 0.44–0.75, mostly DRIFT (0.47–0.59): same person but face drifts after the outfit change (styled hair/makeup + smaller face). Mean 0.635, min 0.441, no FAIL (<0.28).
- Calibration: a different persona (option_B_blonde) scored 0.49 → gate 0.60 for "PASS"; anything <0.55 sustained = regenerate/fix.
- Status: 100%

## 5. LatentSync via HF Space fffiloni/LatentSync — BLOCKED (needs a Hugging Face sign-in token)
- Done: gradio_client 2.7.2 installed (venv varg); Space API confirmed: predict(input_video_path, input_audio_path, api_name="/generate_lip_sync_video") -> video.
- Tool written: /workspace/ugc-tools/latentsync_fix.py <video> <audio> <out> [--token $HF_TOKEN] (reads HF_TOKEN env automatically).
- Test input prepared: tests/seg1_first4.5s.mp4 + tests/seg1_first4.5s.wav (first 4.5 s of outfit_change_v1).
- Smoke test FAILED twice (23:58 and 23:59 Skopje): "You have exceeded your ZeroGPU quota (180s requested vs. 0s left)... Authenticate with a Hugging Face token for more quota". Anonymous ZeroGPU quota from this box's IP = 0 s. No HF token exists on the box (no HF_TOKEN, no ~/.cache/huggingface/token).
- Needed from user: a free Hugging Face account + read token (huggingface.co/settings/tokens) saved as env HF_TOKEN on the box. Free accounts get a small daily ZeroGPU quota (a 4–5 s clip fits); HF PRO gives more. Then re-run: ./latentsync_fix.py tests/seg1_first4.5s.mp4 tests/seg1_first4.5s.wav tests/seg1_first4.5s_latentsync.mp4 and re-check with ./check_lipsync.sh.
- Status: BLOCKED. Per the one-at-a-time rule, items 6 (IDM-VTON Space — same ZeroGPU quota issue expected) and 7 (skills) were NOT started.

## 5. LatentSync via HF Space fffiloni/LatentSync — 100% DONE (smoke test) — 2026-12-08 00:04 Skopje
- HF_TOKEN present (not printed). Tool: /workspace/ugc-tools/latentsync_fix.py <video> <audio> <out> (uses HF_TOKEN). Run took 66 s for a 4.5 s clip.
- Smoke test: tests/seg1_first4.5s.mp4 + seg1_first4.5s.wav → tests/seg1_first4.5s_latentsync.mp4 (1088x1920, 25 fps, 4.48 s, audio 16 kHz).
  SyncNet (2 s windows, 1 s step), tests/sync_before.txt / sync_after.txt:
  | window | BEFORE offset/conf | AFTER offset/conf |
  | 0–2 s | 12 / 0.80 BAD | 0 / 4.17 WEAK |
  | 1–3 s | 15 / 1.64 BAD | 0 / 6.90 GOOD |
  | 2–4 s | -15 / 1.60 BAD | 0 / 9.52 GOOD |
  | 3–4.6 s | -15 / 1.91 BAD | 0 / 6.51 GOOD |
  | 4–4.6 s | 0 / 2.11 BAD | 0 / 3.25 WEAK |
  | whole | 9 / 0.41 BAD | 0 / 7.33 GOOD |
  Identity vs ref (check_identity): before mean 0.761 min 0.640; after mean 0.684 min 0.601 (all PASS ≥0.60). Frame at 2 s (tests/ba_2s.jpg): same face/room/props; LatentSync output is slightly softer/more compressed, mouth mid-word open (original closed smile).
- Output notes: 25 fps (source 24 fps) and 16 kHz audio → when splicing back, take VIDEO from LatentSync, AUDIO from the original (48 kHz) and match fps.
- Fix to wrapper: scripts/syncnet_windows.py resolves relative paths before chdir (fixed).
- Full outfit_change_v1 lipfix NOT made — user said: only the small smoke test, save quota for the next real video.
- Status: 100% (tool set up + proven)

## 6. IDM-VTON via HF Space yisol/IDM-VTON — 100% DONE (one test image) — 2026-12-08 00:10 Skopje
- gradio_client (venv varg). API: /tryon(dict={background: person}, garm_img, garment_des, is_checked, is_checked_crop, denoise_steps, seed) → (output, mask).
- Tool: /workspace/ugc-tools/vton.py <person_image> <garment_image> <out.png> [--desc ...] (uses HF_TOKEN).
- One test: persona/ref.jpg + outfit_change_v1/refs/product_dress.jpg → tests/vton_ref_dress.png (+ _mask.png), 22 s.
  Result 768x1024: face kept (face_check vs ref.jpg = 0.904; our persona-in-outfit still = 0.906), hair/room kept; dress = black satin with cowl neckline and thin straps, matches product. Flaws: output is cropped at mid-torso (ref is a selfie half-body), a pink band artifact along the bottom edge, ref's phone-arm removed. So it's a bust try-on still, not a full-body start frame.
- LICENSE FLAG: IDM-VTON is CC BY-NC-SA 4.0 = NON-COMMERCIAL. The user sells clothing → use only for internal tests/drafts unless the user accepts the license.
- Status: 100% (set up + one test; no further runs, quota saved)

## 7. Skills repos — 100% DONE (2026-12-08 00:2x Skopje) — no GPU / no HF usage
| Repo | Commit | Files | Path |
|---|---|---|---|
| uniqaiapp/ugc-ad-director | 2d54743 | 120 | /workspace/ugc-tools/skills/ugc-ad-director |
| ptrgiang/ugc-product-review-skill | e1c31f1 | 104 | /workspace/ugc-tools/skills/ugc-product-review-skill |
| personify-gg/personify-video-skills | dc1df4b | 12 (10 skills) | /workspace/ugc-tools/skills/personify-video-skills |
| gbeyrouti/seedance-prompting-claude-skill | 3a09dbd | 21 (+ .skill zip, 12 files inside) | /workspace/ugc-tools/skills/seedance-prompting-claude-skill |
- Dependencies: all four are text skills; only stdlib Python scripts. Installed git-lfs (3.6.1) because ugc-product-review-skill marks its 5 showcase preview .mp4 as LFS, but those files were already real videos in the clone (nothing missing; `git status` shows them as modified only because the committed blobs are LFS pointers → left untouched, nothing deleted).
- Smoke tests: ugc-ad-director `ugc_script.py lint examples/scripts/skincare-serum.json` → "ok, 0 errors, 0 warnings"; its unittest suite 31/31 OK; empty clothing scaffold correctly fails lint (12 errors) → checker works. ugc-product-review `validate_skill.py` → passed; `validate_evals.py` lists fashion-mirror, footwear-tryon. Personify and Seedance are markdown only (read and mapped).
- Status: 100%
