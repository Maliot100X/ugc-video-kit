# SOURCES — third-party repos and where they come from

Commits and remote URLs were read from the original box (`git -C <dir> remote get-url origin`, `git rev-parse HEAD`) on 2026-12-08.
Third-party repos are **not vendored** in this repo. `setup.sh` clones each one at the pinned commit into the same path it had on the original box.

## Copied into this repo (plain files, no nested .git)

| Source | URL | Commit | License | Path here |
|---|---|---|---|---|
| h3-prompt-journal (full H3 library incl. dance-motion-chain-h3.md and reports/BATCH5) | https://github.com/LoveRain1997/h3-prompt-journal.git | c65175ac4cf4d55947e002839ac4cfa088bb705a | MIT (Copyright (c) 2026 LoveRain1997), see h3-prompt-journal/LICENSE | h3-prompt-journal/ |

Excluded from the journal copy: the nested `.git` and the 33 MB file `case-studies/2026-08-cinematic-character-reveal-two-part/reference-bgm-tokyo-drifter.wav` (wav files excluded by rule).

## Cloned by setup.sh (pinned)

| Repo | URL | Commit | License | Path |
|---|---|---|---|---|
| H3-AutoVideo-Skillpack | https://github.com/LoveRain1997/H3-AutoVideo-Skillpack | afe9c31380bcdf123281dd49eaffb746f36a61c6 | no LICENSE file in repo | h3-ecosystem/H3-AutoVideo-Skillpack |
| video-to-h3-prompt | https://github.com/LoveRain1997/video-to-h3-prompt | dc71b30b6b7e2cadb0912b643e868850d45f9c0f | MIT | h3-ecosystem/video-to-h3-prompt |
| audio-lyric-splitter | https://github.com/LoveRain1997/audio-lyric-splitter | 3d2a1246e1e1d34d482f3c10737d86e50ce948a5 | no LICENSE file in repo | h3-ecosystem/audio-lyric-splitter |
| video-forge | https://github.com/LoveRain1997/video-forge | a354dab7f77edaf89c9b173b33fd18d6401a77f9 | MIT | h3-ecosystem/video-forge |
| infinite-creation | https://github.com/LoveRain1997/infinite-creation | 52b805ef3e40f655dc592fcd1deb67ed5e9f8271 | MIT (Copyright (c) 2026 SwotAtmk) | h3-ecosystem/infinite-creation |
| syncnet_python | https://github.com/joonson/syncnet_python | 907c0b579c2e2d83f0eae1b2ac9e720cde4e5623 | see repo LICENSE.md (Copyright (c) 2016-present Joon Son Chung) | ugc-tools/syncnet_python |
| grok-imagine-prompt-1.5-guide | https://github.com/thoxakihiko/grok-imagine-prompt-1.5-guide | c1c2c19df1abd698c1180a3840bc0f381b44d00e | CC-BY-4.0 | ugc-tools/guides/grok-imagine-prompt-1.5-guide |
| awesome-grok-imagine-1-5-prompts | https://github.com/seaimagine/awesome-grok-imagine-1-5-prompts | a34b8dd89dfd6cf6fa91e81f03a2882a9b906739 | MIT | ugc-tools/guides/awesome-grok-imagine-1-5-prompts |
| vargHQ skills | https://github.com/vargHQ/skills | a68e84b5a11490d1c71556b05ed999688b235212 | MIT | ugc-tools/varg/skills |
| awesome-ai-video-agents | https://github.com/vargHQ/awesome-ai-video-agents | 7df8fb254473d658fe584ef5589649e29fc40f32 | MIT | ugc-tools/varg/awesome-ai-video-agents |
| ugc-ad-director | https://github.com/uniqaiapp/ugc-ad-director | 2d547433768471d061b2c55b6bfd2fe7f7064056 | MIT | ugc-tools/skills/ugc-ad-director |
| ugc-product-review-skill | https://github.com/ptrgiang/ugc-product-review-skill | e1c31f1903df32ded74302f5ac4ecdd5b8fcf7e4 | MIT | ugc-tools/skills/ugc-product-review-skill |
| personify-video-skills | https://github.com/personify-gg/personify-video-skills | dc1df4b9e5e91235bbcff12499b618b1bbf6a738 | MIT | ugc-tools/skills/personify-video-skills |
| seedance-prompting-claude-skill | https://github.com/gbeyrouti/seedance-prompting-claude-skill | 3a09dbdae5f7167fd48a7abff2c37704608c0ba2 | MIT | ugc-tools/skills/seedance-prompting-claude-skill |

Notes:
- On the original box, `ugc-tools/skills/ugc-product-review-skill` shows 5 modified showcase preview .mp4 files (committed as LFS pointers, working tree holds the real videos) and an untracked `character-passport/code/package-lock.json` in varg/skills. A fresh clone at the pinned commit is the upstream state.
- The saved web-guide markdown files in `ugc-tools/guides/*.md` (prompt-architects, iosur, socialtoprompt) are page snapshots saved for prompt reference.

## Model weights / services (downloaded by setup.sh or used remotely)

| Item | Source | License note |
|---|---|---|
| SyncNet weights (syncnet_v2.model, sfd_face.pth, example.avi) | https://www.robots.ox.ac.uk/~vgg/software/lipsync/data/ (https) | see SyncNet LICENSE.md |
| InsightFace buffalo_l | https://github.com/deepinsight/insightface/releases/download/v0.7/buffalo_l.zip | **NON-COMMERCIAL** research weights — QC/measurement only, never in output |
| IDM-VTON (HF Space yisol/IDM-VTON) | remote Space via gradio_client (`ugc-tools/vton.py`) | **CC BY-NC-SA 4.0 — NON-COMMERCIAL** — internal tests/drafts only |
| LatentSync (HF Space fffiloni/LatentSync) | remote Space via gradio_client (`ugc-tools/latentsync_fix.py`) | Apache-2.0 model |
| Argos zh→en translate package | ugc-kit/tools/.argos/translate-zh_en-1_9 (included, used to translate the H3 chain index) | see Argos Translate license (MIT) |
