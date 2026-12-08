# ugc-video-kit

CLAWCADE's complete setup for **TikTok UGC clothing videos**: one consistent AI persona (brunette, `ugc-kit/persona/`) shows off and tries on clothing items (hoodie → dress, lace set …) in short vertical 9:16 videos, planned with the **H3 prompt library** and rendered with **Grok Imagine** (GenerateImage for stills/start frames, GenerateVideo image-to-video ≤15 s with native speech audio).

> **Start here → [BRAIN.md](BRAIN.md)** (symlink to `ugc-kit/BRAIN.md`). It is the master file: user rules, hard video rules, tool paths, QC gate, lessons and fixed errors.

## Quick start (new machine, Ubuntu/Debian)

```bash
git clone https://github.com/Maliot100X/ugc-video-kit.git
cd ugc-video-kit
cp .env.example .env              # fill in HF_TOKEN (and FIRECRAWL_API_KEY if needed)
bash setup.sh
```

`setup.sh` is idempotent. It:
1. links/merges `ugc-kit`, `ugc-tools`, `h3-prompt-journal`, `h3-ecosystem`, `ds-h3`, `idol-solo-h3` into `/workspace` (override with `WORKSPACE_ROOT=`), so every absolute path in BRAIN.md / PIPELINE_STEPS.md works unchanged;
2. installs apt deps (ffmpeg, git-lfs, python3-venv, libsndfile1, fonts, …) and uv;
3. clones the 14 third-party repos at their pinned commits (see [SOURCES.md](SOURCES.md));
4. pip-installs scipy, librosa, faster-whisper, edge-tts, playwright (+ chromium), demucs, torch/torchaudio CPU;
5. creates `ugc-tools/venvs/syncnet` and `ugc-tools/venvs/varg` (system-site-packages);
6. downloads the SyncNet weights over https and the InsightFace buffalo_l weights;
7. runs `h3av.py init` and `install_dsh_skill.sh` (skills → `~/.dsh/skills`);
8. runs a verification checklist and prints any problems.

Keys: `.env` is git-ignored. `HF_TOKEN` is only needed for the LatentSync lip fix and IDM-VTON try-on (HF Spaces). `FIRECRAWL_API_KEY` is only needed to re-save web guides.

## How a bot resumes

1. **Read [BRAIN.md](BRAIN.md) first, every time** ("0. How to resume").
2. Then `ugc-kit/UGC_KIT.md` (the user's free AI UGC kit: image / script / voice / motion prompts), `ugc-kit/LESSONS.md`, `ugc-kit/H3_ECOSYSTEM_GUIDE.md` §3 and `ugc-tools/PIPELINE_STEPS.md`.
3. Before writing any prompt, use the full H3 method: `h3-prompt-journal/case-studies/2026-10-dance-motion-chain-library/dance-motion-chain-h3.md` (chapter 0 rules, motion chains with ten elements, beat grid, chapter I/E physical camera, segment exit/entry hooks, self-check) + `reports/BATCH5_*`, indexed in English in `ugc-kit/H3_CHAIN_INDEX.md` and `ugc-kit/H3_UGC_SHORTLIST.md`.
4. Paste the persona passport (`ugc-kit/persona/PASSPORT.md`) word for word.

## Pipeline (idea → last frame)

| # | Step | Tool |
|---|---|---|
| 0 | Read BRAIN.md | — |
| 1 | Brief + script (3 hooks, hook ≤2 s, ~150 wpm, first word ≥0.5 s in) | ugc-ad-director, Personify ugc-hook-matrix |
| 2 | Identity text: passport word for word | varg character-passport `prompt.py show` |
| 3 | Refs + start stills (GenerateImage), face check ≥0.60 | `face_check.py` (InsightFace) |
| 4 | Segment plan ≤15 s, outfit change only across a cut (cover-the-lens) | video-segment-planner |
| 5 | Chains: ≥2 candidates per beat | H3_CHAIN_INDEX.md, H3_UGC_SHORTLIST.md |
| 6 | H3 prompt: J8 V7 + chapter 0 + I/E camera + passport + Sound block + NO-TEXT clause | dance-motion-chain-h3.md, guides/ |
| 7 | Validate | `prompt.py check`, skillpack `tools/validate_prompts.py` (ugc + dance) |
| 8 | **Generate with Grok Imagine** (image-to-video 9:16 1080p from the start frame; next segment from ffmpeg last frame) | GenerateImage / GenerateVideo |
| 9 | QC gate: 2 fps sheets, Whisper transcript, SyncNet lip sync, InsightFace identity, voice pace, scene cuts | `ugc-kit/samples/*/qc_seg.sh`, `qc_heavy.sh`, `ugc-tools/check_lipsync.sh`, `check_identity.py` |
| 10 | Fix: regenerate take, or LatentSync on the opening window (HF credits — only when the user says) | `ugc-tools/latentsync_fix.py` |
| 11 | Stitch + loudness ≈ -14 LUFS | ffmpeg |
| 12 | Captions (post only, waist height, never over the face) | Whisper word timings → ASS (`samples/*/captions.py`) |
| 13 | Deliver + log lessons into BRAIN.md | — |

Exact commands: [ugc-tools/PIPELINE_STEPS.md](ugc-tools/PIPELINE_STEPS.md). Install history/status: [ugc-tools/INSTALL_LOG.md](ugc-tools/INSTALL_LOG.md), [h3-ecosystem/install_log.txt](h3-ecosystem/install_log.txt).

## Layout

```
BRAIN.md                 -> ugc-kit/BRAIN.md (master)
setup.sh  .env.example  SOURCES.md
ugc-kit/                 BRAIN, UGC_KIT, H3 index/shortlist/ecosystem guide, LESSONS, persona/, samples/, tools/ (index builders + Argos zh→en), validation/
ugc-kit/samples/         welcome_v1, outfit_change_v1, lace_set_v1, lace_set_v2 (finals, sheets, prompts, task JSONs, qc.md, refs, QC scripts)
ugc-tools/               INSTALL_LOG, PIPELINE_STEPS, check_lipsync.sh, check_identity.py, latentsync_fix.py, vton.py, scripts/, guides/ (saved web guides), tests/
h3-prompt-journal/       full H3 library (copied, MIT)
h3-ecosystem/            install_log.txt (+ 5 repos cloned by setup.sh)
ds-h3/, idol-solo-h3/    earlier projects referenced in BRAIN.md §3a/§3b
```

## What is not in this repo (and why)

- **`ugc-kit/samples/lace_set_v1/lace_set_v1.mp4`** (original 120 MB final): GitHub LFS budget is exhausted on this account, so only a compressed copy `lace_set_v1_compressed.mp4` (x264 CRF 26) is included. The original stays on the source box.
- **Raw takes** in `ugc-kit/samples/*/segments/` (incl. `joined_raw.mkv`/`.mp4`) and the welcome_v1 segment takes — intermediates; the final mp4s are included.
- **Per-frame QC folders** (`qc/final/`, `qc/seg*_take*/`, `qc/dense/`) and all **`.wav`** files — regenerable with `qc_seg.sh`.
- **Venvs, model weights, caches** — recreated by `setup.sh`.
- **Third-party repos** — cloned by `setup.sh` at pinned commits (SOURCES.md).
- Nezuko clips mentioned in BRAIN.md §3a (they live in the old box's agent-data folder, unrelated to UGC).

## License notes

- **IDM-VTON** is CC BY-NC-SA 4.0 and **InsightFace buffalo_l weights** are non-commercial research weights → **test/QC only**, never in commercial output. (Commercial-safe identity alternative: AuraFace, huggingface.co/fal/AuraFace-v1.)
- h3-prompt-journal is MIT (LoveRain1997). Third-party licenses are listed in [SOURCES.md](SOURCES.md).
- The persona and sample videos are AI-generated. When posting, turn on TikTok's AI-generated content label.
