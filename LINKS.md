# 🔗 LINKS — every link used in the UGC video kit

All links below were taken from files on disk (SOURCES.md, setup.sh, ugc-tools/INSTALL_LOG.md, the scripts, the saved guides and sample research notes). Nothing is invented.

## Third-party GitHub repos (cloned by `setup.sh` at these pinned commits)

| Repo | Commit | License | Path | What it's for |
|---|---|---|---|---|
| [LoveRain1997/H3-AutoVideo-Skillpack](https://github.com/LoveRain1997/H3-AutoVideo-Skillpack) | `afe9c31` | no LICENSE file | h3-ecosystem/H3-AutoVideo-Skillpack | H3 skills (segment planner, camera director, reference mapper…) + `tools/validate_prompts.py` |
| [LoveRain1997/video-to-h3-prompt](https://github.com/LoveRain1997/video-to-h3-prompt) | `dc71b30` | MIT | h3-ecosystem/video-to-h3-prompt | reverse a viral video into an H3 prompt |
| [LoveRain1997/audio-lyric-splitter](https://github.com/LoveRain1997/audio-lyric-splitter) | `3d2a124` | no LICENSE file | h3-ecosystem/audio-lyric-splitter | audio/lyric timing split |
| [LoveRain1997/video-forge](https://github.com/LoveRain1997/video-forge) | `a354dab` | MIT | h3-ecosystem/video-forge | captions / TTS / FX in code |
| [LoveRain1997/infinite-creation](https://github.com/LoveRain1997/infinite-creation) | `52b805e` | MIT | h3-ecosystem/infinite-creation | scene-blocking-consistency skill |
| [joonson/syncnet_python](https://github.com/joonson/syncnet_python) | `907c0b5` | see LICENSE.md | ugc-tools/syncnet_python | lip-sync QC (`check_lipsync.sh`) |
| [thoxakihiko/grok-imagine-prompt-1.5-guide](https://github.com/thoxakihiko/grok-imagine-prompt-1.5-guide) | `c1c2c19` | CC-BY-4.0 | ugc-tools/guides/grok-imagine-prompt-1.5-guide | Grok Imagine 1.5 prompting guide |
| [seaimagine/awesome-grok-imagine-1-5-prompts](https://github.com/seaimagine/awesome-grok-imagine-1-5-prompts) | `a34b8dd` | MIT | ugc-tools/guides/awesome-grok-imagine-1-5-prompts | Grok Imagine prompt collection |
| [vargHQ/skills](https://github.com/vargHQ/skills) | `a68e84b` | MIT | ugc-tools/varg/skills | character-passport (identity text, face_check, voice_check), try-on/UGC skills |
| [vargHQ/awesome-ai-video-agents](https://github.com/vargHQ/awesome-ai-video-agents) | `7df8fb2` | MIT | ugc-tools/varg/awesome-ai-video-agents | AI video agents reading list |
| [uniqaiapp/ugc-ad-director](https://github.com/uniqaiapp/ugc-ad-director) | `2d54743` | MIT | ugc-tools/skills/ugc-ad-director | UGC script scaffold + lint (5 beats) |
| [ptrgiang/ugc-product-review-skill](https://github.com/ptrgiang/ugc-product-review-skill) | `e1c31f1` | MIT | ugc-tools/skills/ugc-product-review-skill | multi-clip segmentation, fashion QA/repair |
| [personify-gg/personify-video-skills](https://github.com/personify-gg/personify-video-skills) | `dc1df4b` | MIT | ugc-tools/skills/personify-video-skills | hooks/pacing + reel QA audit |
| [gbeyrouti/seedance-prompting-claude-skill](https://github.com/gbeyrouti/seedance-prompting-claude-skill) | `3a09dbd` | MIT | ugc-tools/skills/seedance-prompting-claude-skill | 7-layer realism + debug matrix |

## H3 prompt library (copied into this repo)

| Source | Commit | License | Path |
|---|---|---|---|
| [LoveRain1997/h3-prompt-journal](https://github.com/LoveRain1997/h3-prompt-journal) | `c65175a` | MIT | h3-prompt-journal/ (dance-motion-chain-h3.md + reports/BATCH5) |

## Hugging Face Spaces and tokens

| Link | Used by | Note |
|---|---|---|
| [fffiloni/LatentSync](https://huggingface.co/spaces/fffiloni/LatentSync) | `ugc-tools/latentsync_fix.py` | lip-sync fix, only for BAD windows, only when the user says |
| [yisol/IDM-VTON](https://huggingface.co/spaces/yisol/IDM-VTON) | `ugc-tools/vton.py` | try-on test still — **non-commercial (CC BY-NC-SA 4.0)** |
| [huggingface.co/settings/tokens](https://huggingface.co/settings/tokens) | `.env` → `HF_TOKEN` | read token for ZeroGPU quota |
| [fal/AuraFace-v1](https://huggingface.co/fal/AuraFace-v1) | — | commercial-safe identity alternative to InsightFace (INSTALL_LOG) |

## Model weights

| Link | What |
|---|---|
| [syncnet_v2.model](https://www.robots.ox.ac.uk/~vgg/software/lipsync/data/syncnet_v2.model) | SyncNet model |
| [example.avi](https://www.robots.ox.ac.uk/~vgg/software/lipsync/data/example.avi) | SyncNet demo clip |
| [sfd_face.pth](https://www.robots.ox.ac.uk/~vgg/software/lipsync/data/sfd_face.pth) | S3FD face detector |
| [buffalo_l.zip](https://github.com/deepinsight/insightface/releases/download/v0.7/buffalo_l.zip) | InsightFace identity weights — **non-commercial, QC only** |

## Saved web guides (ugc-tools/guides/)

| Saved file | Original |
|---|---|
| prompt-architects_grok-imagine-video-1-5.md | https://prompt-architects.com/blog/297-prompting-grok-imagine-video-1-5 |
| iosur_ai-video-transition-prompts.md | https://iosur.com/en/posts/ai-video-transition-prompts/ |
| socialtoprompt_xiaohongshu-ootd-outfit-transition.md | https://socialtoprompt.com/blogs/xiaohongshu-ootd-outfit-transition-prompts |

## Rendering

| Tool | Where |
|---|---|
| Grok Imagine (images + image-to-video with native speech) | used through this app's built-in GenerateImage / GenerateVideo (no URL recorded in the project files) |

## Research sources for outfit-change reveals (ugc-kit/samples/outfit_change_v1/research_sources.md)

- https://meetkuro.com/guides/grok-imagine-video-1-5-prompting/ — Kuro Grok Imagine Video 1.5 prompting guide
- https://www3.skool.com/influencer-ai/transiciones-perfectas-con-flow-omni-11 — lens-cover transition in two clips
- https://pixzoo.ai/en/prompts/kaze-6917580a303b329b/ — PixZoo Try-On Drop
- https://blog.avocadio.ai/blog/ai-outfit-change-video-prompts — avocadio outfit-change prompts
- https://montagea.com/effects/ai-seamless-transition — cover-the-lens transition
- https://reveedo.com/blog/ai-video-prompts-fabric-movement — fabric movement prompts
- https://imageat.com/blog/make-ai-fashion-ads-virtual-try-on-videos — AI fashion ads / virtual try-on
- https://clawhub.ai/vargai/skills/varg-tryon-video — varg try-on video skill
- https://help.scenario.com/articles/5410526625-grok-imagine-video-a-guide-to-ai-motion-creation — Scenario Grok Imagine essentials
- https://www.vidream.ai/tutorials/how-to-create-a-mint-dress-switch-video-with-ai — Vidream dress switch

## Policy

- https://x.ai/legal/acceptable-use-policy — referenced in the prompt-architects guide
