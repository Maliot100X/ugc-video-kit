---
name: ugc-video-qc
description: QC gate for UGC videos before sending. Frames and contact sheets, Whisper transcript, SyncNet lip sync (check_lipsync.sh), InsightFace identity (check_identity.py), pace, cuts, loudness, and LatentSync fix rules.
---

# UGC video QC gate (BRAIN.md §7)

Must pass BEFORE sending anything:
- Frames every 0.5 s + 2 fps contact sheet; face/mouth crops vs ref; hands (5 fingers), props never floating; outfit never morphs; camera never jumps; no burned-in text.
- Whisper small.en transcript = script word for word; silencedetect join gaps <0.8 s.
- Lip sync: every 3 s window GOOD (conf ≥5, |offset| ≤1). Opening 0–3 s of every segment is fix-before-send.
- Identity: PASS ≥0.60; sustained <0.55 = regenerate.
- Voice pace: voice_check.py, target 150 wpm ±15%.
- Scene detection: 0 unplanned cuts. Loudness ≈ -14 LUFS.

## Commands
```bash
# sheets / frames / cuts / loudness per segment (run in the sample folder)
bash qc_seg.sh segments/<take>.mp4 <name>          # e.g. ugc-kit/samples/lace_set_v2/qc_seg.sh
bash qc_heavy.sh segments/<take>.mp4 <name>        # whisper + identity + syncnet

# lip sync (SyncNet)
/workspace/ugc-tools/check_lipsync.sh <video.mp4> [win=3] [step=1.5]

# identity (InsightFace buffalo_l — non-commercial, QC only)
/workspace/ugc-tools/check_identity.py <video.mp4> /workspace/ugc-kit/persona/ref.jpg --step 0.5 --gate 0.60

# transcript
uvx --from openai-whisper whisper <file.wav> --model small.en --word_timestamps True --output_format json

# LatentSync fix: ONLY for BAD windows, ONLY when the user says (HF credits; needs HF_TOKEN)
/workspace/ugc-tools/latentsync_fix.py <bad_window.mp4> <bad_window.wav> <out.mp4>
```
Details and per-sample results: `ugc-kit/samples/*/qc.md`, `ugc-tools/INSTALL_LOG.md`.
