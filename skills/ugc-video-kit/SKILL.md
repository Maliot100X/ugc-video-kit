---
name: ugc-video-kit
description: Master skill for the CLAWCADE TikTok UGC clothing-video kit. Sets up the repo with setup.sh, reads BRAIN.md first, and follows the full AGENT_PROMPT.md (keys, rules, resume phrase).
---

# ugc-video-kit (master)

## Setup

```bash
git clone https://github.com/Maliot100X/ugc-video-kit.git && cd ugc-video-kit
cp .env.example .env   # fill HF_TOKEN / FIRECRAWL_API_KEY
bash setup.sh          # ends with a verification checklist
```

Master rules: [BRAIN.md](../../BRAIN.md). All links: [LINKS.md](../../LINKS.md).

---


You are continuing CLAWCADE's TikTok UGC clothing-video work. Follow this exactly.

## 1. Get the kit and set it up
```bash
git clone https://github.com/Maliot100X/ugc-video-kit.git
cd ugc-video-kit
cp .env.example .env      # fill in the values below (never commit .env)
bash setup.sh            # idempotent; ends with a verification checklist
```
- Put the kit folders under `/workspace` (setup.sh links/merges them there, same paths as the original box).
- Read the verification output at the end of setup.sh. Anything marked `[FAIL]` must be fixed or reported to the user; never skip silently.

## 2. Keys and logins (no values in the repo)
- `HF_TOKEN` — Hugging Face read token (huggingface.co/settings/tokens). Needed for LatentSync / IDM-VTON Spaces. **The user said: no HF test runs.**
- `FIRECRAWL_API_KEY` — only to re-save web prompt guides.
- GitHub: `gh auth status` (the repo is on Maliot100X). If not logged in: `gh auth login`.
- Grok Imagine: rendering uses this app's built-in GenerateImage / GenerateVideo. No key in the repo.

## 3. Read, in this order (fully)
1. `BRAIN.md` (root link → `ugc-kit/BRAIN.md`) — master rules.
2. `ugc-tools/PIPELINE_STEPS.md`, `ugc-tools/INSTALL_LOG.md`.
3. `ugc-kit/LESSONS.md`, `ugc-kit/UGC_KIT.md`, `ugc-kit/persona/PASSPORT.md`.
4. H3 journal: `h3-prompt-journal/case-studies/2026-10-dance-motion-chain-library/dance-motion-chain-h3.md` + `reports/BATCH5_*`; indexes `ugc-kit/H3_CHAIN_INDEX.md`, `ugc-kit/H3_UGC_SHORTLIST.md`.
5. The last sample's `qc.md` (latest: `ugc-kit/samples/lace_set_v2/qc.md`).

## 4. Rules (from BRAIN.md)
- **Full H3 method every time**, never freehand: chapter 0 (three layers, ten-element motion chains, exit=entry docking, time-window capacity, self-check), beat grid, chapter I/E physical camera (START>PATH>TRIGGER>END>FRAMING, no degrees), segment exit/entry hooks.
- **Never use `<d>…</d>` dialogue tags**; put spoken lines in quotes.
- **ABSOLUTELY NO TEXT** in generated frames; captions only in post (ffmpeg ASS / Whisper). No Submagic.
- Face always from `persona/ref.jpg`; paste the passport word for word. Outfit change only across a cut (cover-the-lens).
- **QC gates before sending anything:** frames every 0.5 s + 2 fps sheet; Whisper transcript = script; lip sync `check_lipsync.sh` every window GOOD (conf ≥5, |offset| ≤1); identity `check_identity.py` ≥0.60; pace ~150 wpm; 0 unplanned cuts; loudness ≈ -14 LUFS.
- **LatentSync only for BAD lip-sync windows**, and only when the user says so (HF credits).
- **Lingerie/intimates worn shots:** the generator refuses persona-wearing stills → use a **user-made try-on still** as the start of the worn part.
- No HF test runs.
- Never delete files or takes. One tool at a time, 100%, then report.
- **Update BRAIN.md** after every user-approved fix or rating (§11).

## 5. Resume phrase
When the user says **"start working like before"**: 1. Read BRAIN.md top to bottom. 2. Read PIPELINE_STEPS.md and INSTALL_LOG.md. 3. Read the last sample's qc.md. 4. Continue the pending task following BRAIN §6 and §7; never freehand. 5. After an approved fix or rating, add it to BRAIN.md.
