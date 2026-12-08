<div align="center">

# 🛍️ UGC Video Kit
### One consistent AI persona · TikTok Shop clothing videos · planned with the H3 prompt library · rendered with Grok Imagine

![License](https://img.shields.io/badge/license-mixed-blue) ![Grok Imagine](https://img.shields.io/badge/rendered%20with-Grok%20Imagine-black) ![Python](https://img.shields.io/badge/python-3.13-3776AB?logo=python&logoColor=white) ![TikTok Shop](https://img.shields.io/badge/TikTok-Shop-ff0050)

</div>

---

## 🎬 Demo videos

### 🖤 lace_set_v2 — worn version (28.85 s)
https://github.com/user-attachments/assets/6e6f7e3b-6d06-4252-a3d4-d75fa27f0883

[![lace_set_v2 contact sheet](ugc-kit/samples/lace_set_v2/lace_set_v2_sheet.jpg)](ugc-kit/samples/lace_set_v2/lace_set_v2.mp4)

Hoodie hanger demo of the black lace set → palm over lens → black cut → back **wearing** the set (from the user's own try-on still), strap touch, side turn, "Grab it from my shop."
**QC:** SyncNet 0 BAD (SEG02 0–3 s WEAK 4.37, offset 0) · identity SEG01 0.722 / SEG02 0.598 (just under the 0.60 gate) · 135 wpm · longest pause 0.94 s · -14.1 LUFS. [QC log](ugc-kit/samples/lace_set_v2/qc.md) · [Full-quality mp4](ugc-kit/samples/lace_set_v2/lace_set_v2.mp4)

### 👋 welcome_v1 — welcome video (20.1 s)
https://github.com/user-attachments/assets/908e46e5-9d65-49fb-b66f-a5773fc176a7

[![welcome_v1 contact sheet](ugc-kit/samples/welcome_v1/welcome_v1_sheet.jpg)](ugc-kit/samples/welcome_v1/welcome_v1.mp4)

Persona introduces her page and girls' clothing, 2 segments of ~10 s, captions version.
**Rating (user):** 50–60% — lip sync + movement; window and room good. [QC log](ugc-kit/samples/welcome_v1/qc.md) · [Full-quality mp4](ugc-kit/samples/welcome_v1/welcome_v1.mp4) · [No captions](ugc-kit/samples/welcome_v1/welcome_v1_nocaptions.mp4)

### 👗 outfit_change_v1 — hoodie → satin dress (27.7 s)
https://github.com/user-attachments/assets/a484e925-9a1f-4224-8dd9-b42a01869842

[![outfit_change_v1 contact sheet](ugc-kit/samples/outfit_change_v1/outfit_change_v1_sheet.jpg)](ugc-kit/samples/outfit_change_v1/outfit_change_v1.mp4)

Propped phone on a dresser, hoodie → black satin midi slip dress + elbow gloves, cover-the-lens outfit change.
**Rating (user):** 65–70%, called a "perfect thing"; liked the cover-the-lens change and propped phone; lip-sync lag in the first seconds of segment 1. [QC log](ugc-kit/samples/outfit_change_v1/qc.md) · [Full-quality mp4](ugc-kit/samples/outfit_change_v1/outfit_change_v1.mp4) · [No captions](ugc-kit/samples/outfit_change_v1/outfit_change_v1_nocaptions.mp4)

### 🖤 lace_set_v1 — product in hand (28.94 s)
[![lace_set_v1 contact sheet](ugc-kit/samples/lace_set_v1/lace_set_v1_sheet.jpg)](ugc-kit/samples/lace_set_v1/lace_set_v1_compressed.mp4)

Plan A: she shows the lace set on a hanger while in the hoodie; one continuous take, no cut, no captions.
**QC:** SyncNet 16 GOOD / 3 WEAK / 0 BAD · identity mean 0.692 · -13.9 LUFS · join gap 0.34 s. [QC log](ugc-kit/samples/lace_set_v1/qc.md) · [Compressed mp4](ugc-kit/samples/lace_set_v1/lace_set_v1_compressed.mp4) (the 120 MB original isn't in the repo: GitHub LFS budget)

### 🧍‍♀️ The persona
<table><tr>
<td align="center"><img src="ugc-kit/persona/ref.jpg" width="220"><br><sub>persona/ref.jpg — identity reference</sub></td>
<td align="center"><img src="ugc-kit/samples/outfit_change_v1/refs/persona_in_outfit.jpg" width="220"><br><sub>persona_in_outfit.jpg — dress look</sub></td>
<td align="center"><img src="ugc-kit/samples/lace_set_v2/refs/persona_in_set_user.jpg" width="220"><br><sub>persona_in_set_user.jpg — user-made try-on still (lace set)</sub></td>
</tr></table>

---

## 🚀 Start here
- **[AGENT_PROMPT.md](AGENT_PROMPT.md)** — one prompt any agent can paste to become this setup.
- **[skills/ugc-video-kit/SKILL.md](skills/ugc-video-kit/SKILL.md)** — master skill (setup, BRAIN, rules). Also: [pipeline](skills/ugc-video-pipeline/SKILL.md) · [QC](skills/ugc-video-qc/SKILL.md) · [H3 method](skills/h3-prompt-method/SKILL.md).
- **[BRAIN.md](BRAIN.md)** — the master rules file. **Read it first, every time.**
- **[LINKS.md](LINKS.md)** — every repo, Space, weights and guide link. **[SOURCES.md](SOURCES.md)** — pinned commits and licenses.

## ⚡ Quick setup
```bash
git clone https://github.com/Maliot100X/ugc-video-kit.git
cd ugc-video-kit
cp .env.example .env      # fill HF_TOKEN and FIRECRAWL_API_KEY
bash setup.sh             # idempotent; ends with a verification checklist
```
`setup.sh` links the kit folders under `/workspace` (same paths as the original box), installs apt + pip deps (ffmpeg, git-lfs, scipy, librosa, faster-whisper, edge-tts, playwright, demucs, torch CPU), clones the 14 third-party repos at pinned commits, creates the SyncNet and varg venvs, downloads SyncNet + InsightFace buffalo_l weights, runs `h3av.py init` and `install_dsh_skill.sh`, then verifies.

## 🔁 How a bot resumes
When the user says **"start working like before"**: read **BRAIN.md** top to bottom → PIPELINE_STEPS.md + INSTALL_LOG.md → the last sample's qc.md → continue, following BRAIN §6 and the §7 QC gate; never freehand. Log approved fixes and ratings back into BRAIN.md.

## 🧩 How it works
```mermaid
flowchart TD
    A[0 · Read BRAIN.md] --> B[1 · Brief + script<br/>ugc-ad-director, Personify hooks]
    B --> C[2 · Persona passport word for word]
    C --> D[3 · Refs + start stills<br/>GenerateImage · face_check ≥0.60]
    D --> E[4 · Segment plan ≤15 s<br/>outfit change only across a cut]
    E --> F[5 · H3 chains ≥2 per beat]
    F --> G[6 · H3 prompt<br/>J8 V7 + chapter 0 + I/E camera + passport + Sound + NO TEXT]
    G --> H[7 · Validate<br/>prompt.py check + validate_prompts.py]
    H --> I[8 · Generate<br/>Grok Imagine image-to-video 9:16]
    I --> J{9 · QC gate<br/>sheets · Whisper · SyncNet · InsightFace · pace · cuts}
    J -- fail --> K[10 · Fix: regenerate take<br/>or LatentSync for BAD opening window]
    K --> I
    J -- pass --> L[11 · Stitch + loudness ≈ -14 LUFS]
    L --> M[12 · Captions in post, ASS, waist height]
    M --> N[13 · Deliver + log lessons in BRAIN.md]
```

### Make a new video, end to end (commands)
| # | Step | Command / file |
|---|---|---|
| 0 | Read the rules | `BRAIN.md` → `ugc-kit/UGC_KIT.md` → `ugc-kit/LESSONS.md` |
| 1 | Script (3 hooks, hook ≤2 s, short lines ~150 wpm, first word ≥0.5 s) | `python3 ugc-tools/skills/ugc-ad-director/scripts/ugc_script.py new/lint/render/prompts` |
| 2 | Passport | `/workspace/ugc-tools/venvs/varg/bin/python /workspace/ugc-tools/varg/skills/character-passport/scripts/prompt.py show /workspace/ugc-kit/persona/PASSPORT.md` |
| 3 | Start stills + face check | `.../character-passport/scripts/face_check.py --ref ref=/workspace/ugc-kit/persona/ref.jpg <stills>` |
| 4–5 | Segment plan + chains | `ugc-kit/H3_CHAIN_INDEX.md`, `ugc-kit/H3_UGC_SHORTLIST.md` |
| 6 | H3 prompt (full H3 method) | `h3-prompt-journal/.../dance-motion-chain-h3.md`, `ugc-tools/guides/` |
| 7 | Validate | `prompt.py check …` + `python3 /workspace/h3-ecosystem/H3-AutoVideo-Skillpack/tools/validate_prompts.py <project.json>` |
| 8 | Generate | Grok Imagine GenerateVideo (image-to-video, 9:16 1080p) |
| 9 | QC | `bash qc_seg.sh <take> <name>` · `bash qc_heavy.sh <take> <name>` · `/workspace/ugc-tools/check_lipsync.sh <video>` · `/workspace/ugc-tools/check_identity.py <video> /workspace/ugc-kit/persona/ref.jpg` |
| 10 | Fix | regenerate take; LatentSync only for BAD windows and only when the user says: `/workspace/ugc-tools/latentsync_fix.py <video> <audio> <out>` |
| 11–12 | Stitch, loudness, captions | ffmpeg concat / loudnorm; `ugc-kit/samples/*/captions.py` |
| 13 | Deliver | both versions + honest flaws + log in BRAIN.md |

Full detail: [ugc-tools/PIPELINE_STEPS.md](ugc-tools/PIPELINE_STEPS.md).

## 🧰 Tools
| Tool | Link | Use |
|---|---|---|
| H3 prompt library | [LoveRain1997/h3-prompt-journal](https://github.com/LoveRain1997/h3-prompt-journal) | motion-chain library + templates |
| H3-AutoVideo-Skillpack | [GitHub](https://github.com/LoveRain1997/H3-AutoVideo-Skillpack) | planning skills + prompt validator |
| SyncNet | [joonson/syncnet_python](https://github.com/joonson/syncnet_python) | lip-sync QC |
| InsightFace buffalo_l | [release](https://github.com/deepinsight/insightface/releases/download/v0.7/buffalo_l.zip) | face identity QC |
| varg character-passport | [vargHQ/skills](https://github.com/vargHQ/skills) | identity text, face_check, voice_check |
| ugc-ad-director | [GitHub](https://github.com/uniqaiapp/ugc-ad-director) | script + lint |
| ugc-product-review-skill | [GitHub](https://github.com/ptrgiang/ugc-product-review-skill) | segmentation, fashion QA |
| Personify video skills | [GitHub](https://github.com/personify-gg/personify-video-skills) | hooks, pacing, reel QA |
| Seedance prompting skill | [GitHub](https://github.com/gbeyrouti/seedance-prompting-claude-skill) | realism layers |
| LatentSync Space | [fffiloni/LatentSync](https://huggingface.co/spaces/fffiloni/LatentSync) | lip-sync fix (BAD windows only) |
| IDM-VTON Space | [yisol/IDM-VTON](https://huggingface.co/spaces/yisol/IDM-VTON) | try-on test (non-commercial) |
| Grok Imagine | built-in GenerateImage / GenerateVideo | rendering |

All links: [LINKS.md](LINKS.md).

## 📁 Folder map
```
BRAIN.md                 -> ugc-kit/BRAIN.md (master rules)
AGENT_PROMPT.md          paste-in prompt for any agent
LINKS.md / SOURCES.md    links · pinned commits + licenses
setup.sh · .env.example · mcp.json
skills/                  ugc-video-kit · ugc-video-pipeline · ugc-video-qc · h3-prompt-method
ugc-kit/                 BRAIN, UGC_KIT, H3 index/shortlist/ecosystem guide, LESSONS, persona/, samples/, tools/, validation/
ugc-kit/samples/         welcome_v1 · outfit_change_v1 · lace_set_v1 · lace_set_v2
ugc-tools/               INSTALL_LOG, PIPELINE_STEPS, check_lipsync.sh, check_identity.py, latentsync_fix.py, vton.py, scripts/, guides/, tests/
h3-prompt-journal/       full H3 library (MIT)
h3-ecosystem/            install_log.txt (+ repos cloned by setup.sh)
ds-h3/ · idol-solo-h3/   earlier projects referenced by BRAIN.md
```

## ⚖️ License notes
- **IDM-VTON** (CC BY-NC-SA 4.0) and **InsightFace buffalo_l weights** are **non-commercial** → test/QC only, never in commercial output.
- h3-prompt-journal is MIT (LoveRain1997). Third-party licenses: [SOURCES.md](SOURCES.md).
- Persona and sample videos are AI-generated — turn on TikTok's AI-generated content label when posting.
