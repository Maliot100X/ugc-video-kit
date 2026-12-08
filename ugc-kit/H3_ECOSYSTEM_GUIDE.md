# H3 ECOSYSTEM GUIDE: the author's related repos, what runs on this box, and the UGC / drama pipelines

Written 2026-12-07. Paths:
- ecosystem clones: `/workspace/h3-ecosystem/`
- journal: `/workspace/h3-prompt-journal` (c65175a, same as GitHub main)
- installed DSH skills: `~/.dsh/skills/` (17 skillpack skills + bundled audio-lyric-splitter and intro-video-vf; `h3-autovideo-skillpack/SKILLPACK_ROOT` points to `/workspace/h3-ecosystem/H3-AutoVideo-Skillpack`)
- user runtime: `~/.h3-autovideo` exists and reports `INITIALIZED` (`python scripts/h3av.py status`)

**Generation engine on this box:** Grok Imagine (GenerateImage / GenerateVideo). There is no ComfyUI and no Tela here. Everything about **planning, knowledge, prompt writing and validation** still applies. Only the **rendering** step changes: we paste the finished H3 prompt into Imagine instead of submitting it to the runner.

---

## 1. Repo inventory

| Repo (commit) | What it is | Main contents |
|---|---|---|
| **h3-prompt-journal** (c65175a) | The knowledge base: case studies and the Dance Motion Chain library | 39 case-study folders, `docs/segmented-generation-guide.md`, `lapian-research/` (the "Mortal Cultivation" shot-breakdown research, 45 reports), library `case-studies/2026-10-dance-motion-chain-library/dance-motion-chain-h3.md` (Rev.1.14) + `reports/` (12 files) |
| **H3-AutoVideo-Skillpack** (afe9c31, 2026-12-07) | Official H3 skill pack: one entry (`AGENT_START_HERE.md`), intent routing, dance / drama / motion-transfer / galgame / creative-OS routes, runner and validators | 17 skills in `skills/`, `dance-quality-system/` (catalogs + `check_composition.py`), `tools/` (validate_prompts.py, validate_drama_director_plan.py, build_drama_job_context.py, project_workspace.py, …), `runner/run_all.py`, `templates/tela/`, `references/` (incl. `source-library/dance-motion-chain-h3-Rev1.14.md`, a byte-identical copy of the journal library file), `research-archive/drama-lapian-research/` |
| **video-to-h3-prompt** (dc71b30) | Reverse-engineering: turns a reference video into a ready-to-paste H3 prompt (T2VA / I2VA / FL2VA / L2VA / Ref2VA) | forensic workflow: dense frame sampling → audio onset check → causal event chain → film-type / camera state machine → mode choice; references 01–12; scripts `probe_video.py`, `sample_frames.py`, `onset_probe.py`, `audio_probe.py`, `forensic_probe.sh` |
| **audio-lyric-splitter** (3d2a124) | Cuts a song into 10–15 s segments that never cut a lyric line, with cuts on breaths/beats; writes `cuts_manifest.json` (beats + lyric events) | scripts `align_lyrics_local.py`, `analyze_audio.py`, `cut_by_lyrics.py`, `detect_drum_events.py`, `lock_bpm.py`, `separate_voice.py`, `transcribe_lyrics.py`, `finalize.py` |
| **video-forge** (a354dab) | Code-driven video: writes a `render(t)` web page, screenshots it frame by frame with Playwright, assembles with FFmpeg. Animation kernel, FX library, edge-tts narration, subtitles | scripts `render.py`, `tts.py`, `subtitles.py`, `mixdown.py`, `lint_page.py`, `check_env.py`, `regression.py` |
| **infinite-creation** (52b805e) | Next.js app: novel/script → comic drama / short video. ~50 skills incl. **scene-blocking-consistency**, h3-prompt-writing, video-cinematography, short-drama-director, novel-to-video, tts-voice-design, sd-* engines | `app/`, `studio/`, `skills/`, `workflows/` (ComfyUI workflows), docker files |

### 1.1 The 17 skillpack skills (+2 bundled: audio-lyric-splitter, intro-video-vf)
| Skill | What it does | Works here? |
|---|---|---|
| intent-router | First step: classify the task as dance / drama / motion_transfer / galgame / image_only / creative_os and write `project.json.mode` | Yes (reading + decision) |
| creative-orchestrator | L0 orchestrator for multi-domain projects (contract, canon, approvals) | Yes (design) |
| dance-director | Directs the dance route PIPELINE-G0…G8 | Yes (design) |
| dance-choreography | Picks and connects motion chains with the ten-element contract → `choreography.json` / `used_chains` | Yes. The chains come from the journal library; our `H3_CHAIN_INDEX.md` covers K325–K518 too |
| h3-camera-director | Physical camera paths for dance, 1:1 with motion on absolute timecodes, NO DEGREE LAW. Dance only; drama uses its own camera language | Yes |
| h3-multimodal-prompt | Compiles an approved plan into the official H3 fields (T2VA/I2VA/FL2VA/L2VA/Ref2VA); drama Job rules (§9, §9.1) | Yes (prompt writing) |
| video-segment-planner | Segment timeline + `handoff_in`/`handoff_out` → `segment-plan.json` | Yes |
| reference-mapper | Gives every reference image an authority role (identity_costume, world_master, environment, pose_structure, camera_composition, style, prop, previous_segment_frame) + asset lock table | Yes |
| video-reverse | Motion-transfer reverse protocol (7 iron rules, 5 evidence channels) | Partly: frame sampling yes; audio onset tools need scipy (see §2) |
| music-analysis | Measures BPM / downbeats / lyric boundaries | Needs audio libs (librosa etc.) not installed |
| novel-to-assets | Novel → characters / scenes / props + drama segments | Yes |
| drama-director | AI-native drama director: thesis → story/audience model → performance/blocking/camera/focus/edit/sound per beat → Jobs with a six-track timeline → `task/drama/drama-plan.json` | Yes |
| galgame-director / galgame-runtime | Visual novel builder / launcher | Not needed for UGC |
| python-script-generator | Writes `build-config.json` for the runner | Not needed (no runner engine) |
| workflow-adapter / cf-workflow-analyzer | ComfyUI workflow mapping | Not usable (no ComfyUI) |

### 1.2 Skillpack tools
| Tool | Purpose | Runs here? |
|---|---|---|
| `tools/validate_prompts.py` | Hard validator for `project.json` prompts: 7 hard bans (IDENTITY-LEFT, IDENTITY-NEVER-SWAP, CAMERA-CONFLICT, RECLASP, NUMERIC-CAMERA-ANGLE, VIDEO1-LEAK, LIGHT-BURST), CJK in the H3 body, `<Picture N>` slot consistency, audio binding; `mode=dance` adds the choreography-ledger + entry-state gates; `mode=drama` adds the approved-drama-plan gate | **Yes** (stdlib only). Run on welcome_v1: see §5 |
| `tools/validate_drama_director_plan.py check <plan>` | Structure gate for `drama-plan.json` (E_SCHEMA/E_ID/E_REF/E_TIME/E_AUTH/E_APPROVAL block; W_CAMERA/W_HANDOFF go to review) | Yes (stdlib), needs a plan file |
| `tools/build_drama_job_context.py <plan> --job S01 --out …` | Compiles one Job's context (on-screen characters, six-track events, hand-offs, acceptance) | Yes (stdlib), needs an approved plan |
| `dance-quality-system/check_composition.py catalogs` | Proves every catalog id against the library | **Yes**: "CATALOGS VERIFIED: 7 catalogs, 680 ids". Its `motion-catalog.k.md` lists **K1–K324 only** |
| `runner/run_all.py` | Submits segments to ComfyUI/Tela and collects results | **No**: no ComfyUI/Tela engine on the box (stdlib runner, but nothing to call). Imagine replaces it |
| `tools/setup_comfyui.py`, `tools/tela_env.py` | Engine install / env | Not used: the user forbade extra installs, and we generate with Imagine |

---

## 2. What runs on this box without ComfyUI/Tela
Box facts: Python 3.13, Node, pnpm, ffmpeg/ffprobe present; **no GPU**; numpy present; **librosa, scipy, torch, faster-whisper, demucs, scikit-learn, soundfile, edge-tts, playwright, cv2, mediakit-cli not installed**.

| Part | Status | Why |
|---|---|---|
| All skill `.md` knowledge, library, reports, catalogs | Works | plain text |
| `validate_prompts.py`, `validate_drama_director_plan.py`, `build_drama_job_context.py`, `check_composition.py catalogs` | Works | stdlib Python |
| video-to-h3-prompt `probe_video.py`, `sample_frames.py`, `forensic_probe.sh` | Works | ffmpeg/ffprobe based |
| video-to-h3-prompt `onset_probe.py`, audio-lyric-splitter `analyze_audio.py` / `lock_bpm.py` | Not runnable now | needs scipy |
| audio-lyric-splitter `align_lyrics_local.py` / `detect_drum_events.py` | Not runnable now | needs torch, faster-whisper, transformers, demucs, librosa, sklearn |
| video-forge render | Not runnable now | needs Playwright + browser; narration needs edge-tts |
| infinite-creation app | Not started; would still need ComfyUI for generation | its generation goes through ComfyUI REST; its **skills** (scene-blocking-consistency etc.) are readable and usable |
| runner / ComfyUI / Tela | Not available | no engine installed; Imagine is the renderer |

(Nothing was installed for this audit, per the user's instruction not to reinstall.)

---

## 3. Pipeline A: UGC clothing video (selfie, talking to camera), skills + chain index

0. **Entry**: read `H3-AutoVideo-Skillpack/AGENT_START_HERE.md`, then `skills/intent-router/SKILL.md`. A UGC selfie is not a dance MV, not a novel drama and not motion transfer. Treat it as a **design/prompt task on the dance-knowledge path**: the library's chapter 0, J-chapter selfie templates and K chains are the action source. No engine step.
1. **Lock structural parameters** (AGENT_START_HERE): viewpoint (front-camera selfie), reference roles, people on screen (only the persona), per-segment max length (Imagine ≤15 s), will it render (yes, with Imagine).
2. **Reference map** (`reference-mapper`): `persona/ref.jpg` (Option A brunette) = `world_master` / identity+outfit+room for segment 1. Segment 2's first frame = the last frame of segment 1 = `previous_segment_frame`. Write `task/reference-map.json`.
3. **Script** (`/workspace/ugc-kit/UGC_KIT.md` §2): hook in 2 s → problem → what I tried → result → soft CTA, ≤55 words, 3 hooks. Put speech timing in seconds.
4. **Segment plan** (`video-segment-planner`): 15–20 s → 2 segments of ≤10–15 s. Boundaries fall at action recovery points (hands settled). Each segment gets `handoff_out` = next `handoff_in`, written as visible body state.
5. **Knowledge retrieval (≥2 real candidates per beat)** from `/workspace/ugc-kit/H3_CHAIN_INDEX.md` and `/workspace/ugc-kit/H3_UGC_SHORTLIST.md`:
   - hook wave: K22 / K302 / J8 hello
   - head tilt: K195 / K335 / K132
   - hair tuck: K248 / K130
   - fabric pinch: K169 / K170
   - product to lens: K166 / K185 / K242
   - turn to show fit: K320 / K185
   - mirror selfie: K254 / K288
   - close: K74
   Read each chosen chain's full original entry and write the real ids into the planning notes / `used_chains` ledger (never in the prompt text). Zero-repeat rule: don't reuse a chain across segments unless intended.
6. **Base template**: **J8 V7** (fixed arm-length selfie gesture chain, 15.5 s). Its structure: opening anchor → integrated_multimodal_description → PHYSICAL CAMERA BASELINE → CAMERA LAW → POSE-AND-GESTURE LAW → GESTURE TIMELINE → sound fields.
7. **Build each segment with chapter 0 of the library**:
   - H0 opening three-part anchor: `For the target video, at 0.00 seconds into the target video, <Picture 1> (from [Shot 1]) is fully referenced.` + identity-delegation sentence
   - three layers: sustained (breathing, hair sway) / chain (chosen K chains beat by beat, ten elements) / micro-expression (blinks, eyes leave the lens and return)
   - exit state = next entry state
   - time-window capacity: 0.3–0.6 s = one accent; 0.6–1.2 s = short chain; 1.2–2.5 s = compound phrase
   - stillness written explicitly
8. **Camera** (`h3-camera-director` rules + chapter I/E): I.0 hiding lock + I.1 eye-level + I.18 handheld human view, written as a physical object ("a smartphone held in her right hand at arm's length, lens at her eye height"). Camera block START > PATH > TRIGGER > END > FRAMING, "TRIGGER: none permitted". I.22 perspective module only for lean-in / product-to-lens. No numeric degrees, no rear/overhead angles.
9. **Sound**: spoken lines as exact text + timestamps. For Imagine, **don't use `<d>[English] …</d>` tags**. They triggered burned-in subtitles in welcome_v1 segment 2 take 1. Add "ABSOLUTELY NO TEXT OF ANY KIND IN THE IMAGE…". `overall_soundscape` = quiet room tone; `non_diegetic_music` = N/A or a light track added in post.
10. **Self-check**: chapter 0 rule 8 ten items + rule 9 time-window check + `tools/validate_prompts.py project.json` (wrap the prompts as `scenes[]` with `ref_files`).
11. **Generate with Imagine**: image-to-video from `persona/ref.jpg` (segment 1), then from the ffmpeg-extracted last frame of segment 1 (segment 2).
12. **QC**: 2 fps contact sheets, dense strips around gestures, face/mouth crops vs ref, scene detection for cuts, Whisper transcript for the lines, silencedetect for gaps at joins. Log in `samples/<job>/qc.md` and `/workspace/ugc-kit/LESSONS.md`.
13. **Assemble**: stitch, add captions with ffmpeg `ass=` (never over the face).
14. **Route-end obligation** (AGENT_START_HERE): end the delivery with "what's still missing for the next stage", phrased as questions.

## 4. Pipeline B: multi-character drama (blocking / spatial rules)

0. **Entry**: `AGENT_START_HERE.md` → `intent-router` → `mode=drama`.
1. **novel-to-assets**: extract characters, scenes, props and drama segments (dramatic content units). Facts go into `task/common/canon.json`. Reference authority per dimension goes into `task/common/reference-registry.json`.
2. **Asset images**: character sheets / scene plates. Here they are made with Imagine (GenerateImage), using one locked reference per character.
3. **drama-director** writes `task/drama/drama-plan.json` (drama-director-plan/v1):
   - A brief and facts → B `story_model` (goals, knowledge state, causal chain `EV-*`) → C `audience_state` + `reveal_plan` → D one verifiable `directorial_thesis` per scene → E per-shot performance / **blocking** / camera / focus / edit / sound → F compile Scene → Shot → **Job**.
   - **Blocking block** (schema `blocking`):
     - `space_id`
     - `axis_definition` (the line between the two main interacting characters)
     - `initial_positions[]`: `character_id`, `zone`, `orientation`, `gaze_target`
     - `movements[]`: `movement_id` (`BLK-*`), `character_id`, `from`, `to`, `path`, `trigger_beat`, `purpose`
     - `prop_states[]`: `asset_id`, `holder`, `location`, `state`
   - **Hand-offs**: each Job has `handoff_in` / `handoff_out` (`characters[]`: position, orientation, pose, gaze, motion; `props[]`). Adjacent Jobs must connect: the previous `handoff_out` = the next `handoff_in` (positions, held props, camera state).
   - **Camera** (drama-director §3): `locked` needs `locked_rationale`. `moving` needs start_position / trigger / path / speed_profile / end_position / final_composition / motivation. A trigger references a real beat. One Job = one real shot. Job length follows the content (15 s is a ceiling, not a target).
4. **Blocking map** (`infinite-creation/skills/scene-blocking-consistency`), one per scene, stored in the bible:
   - spatial anchors (door = screen-left, window = screen-right, …)
   - character positions + facing
   - prop anchors
   - axis + allowed camera side

   **Six iron rules:**
   1. 180° axis: the camera stays on one side of the character line. Crossing the axis needs a two-shot wide first, or a character's movement that changes sides on screen.
   2. Consistent screen direction: a character stays on the same screen side across consecutive shots unless a written move relocates them.
   3. Matched eyelines: in face-to-face dialogue one looks screen-left, the other screen-right. No mirror jump.
   4. Consistent prop anchors: props keep their position relative to characters and anchors, and never teleport.
   5. Repositioning is explicit: start → path → end, and the blocking map is updated afterwards.
   6. Shot-to-shot continuity: first decide whether there is a scene transition. Same scene and continuous time → shot N's opening = shot N-1's ending. A scene change → rebuild the blocking map.
5. **Multi-person asynchrony** (`video-reverse` §4C, also usable for original multi-character scenes):
   - write each person separately, never merged into one sentence
   - who moves first, who watches, who joins
   - stillness written as "a state of stillness"
   - identity + space double lock
   - asymmetric endings not synchronised
6. **Structure gate**: `python tools/validate_drama_director_plan.py check task/drama/drama-plan.json` must be all green.
7. **Independent review** → `review-report/v1` (self-review doesn't count) → fix → `status=approved`.
8. **Job contexts**: `python tools/build_drama_job_context.py task/drama/drama-plan.json --job S01 --out task/generation/contexts/S01.json`.
9. **H3 prompt per Job** (`h3-multimodal-prompt` §9 drama):
   - one Job, one shot, no `[Shot 2]`
   - open with `handoff_in`, close with `handoff_out`
   - blocking as visible positions and distances: "A stands on screen-left facing right; B stands on screen-right facing left"
   - one primary camera behaviour with a physical start/path/trigger/end, or "the camera is absolutely locked off"
   - an intentional axis cross happens **between** Jobs and is stated as intentional
   - no DR-ids, no numeric angles, no "cinematic"
   - drama pre-final audit §9.1 (10 checks: speaker ownership, visible speaker, listener doesn't steal lip-sync, reaction trio, sound layering, no unassigned voice, continuity lock, no planning residue, visual art consistency, lines do the work of speech)
   - action vocabulary: take gestures and reactions from the library, e.g. K181 wipe-tears, K195 lean-in, K185 turn-present, and the D-chapter multi-person chains. Keep characters' screen positions fixed per the blocking map.
10. **Validate**: `tools/validate_prompts.py project.json` with `mode=drama` + the approved plan (the drama gate requires the approved plan and one real shot per Job).
11. **Generate with Imagine**, one Job at a time. Use the previous Job's last frame, or the scene plate, as the reference so positions carry over. QC each Job against the blocking map (screen-left/right, facing, eyelines, props).
12. **Assemble** in order. Cuts live in the assembly layer.

---

## 5. validate_prompts.py on the welcome_v1 prompts
- Input: `/workspace/ugc-kit/validation/welcome_v1_project.json` with 5 scenes:
  - UGC-welcome-seg1 / seg2 (full H3 prompts from `prompts.md`)
  - GEN-seg1_gen / GEN-seg2_gen_take1 / GEN-seg2_gen (the condensed generation prompts)
  - each with `ref_files: ["persona_ref.jpg"]`
- Command: `python /workspace/h3-ecosystem/H3-AutoVideo-Skillpack/tools/validate_prompts.py /workspace/ugc-kit/validation/welcome_v1_project.json`
- Result: **`PROMPT VALIDATION OK (1 file(s))`, exit 0**. It flagged nothing.
- Manual cross-check: 0 CJK characters, no numeric camera degrees, none of the 7 banned phrases.
- Limits of this pass:
  1. The prompts contain no `<Picture 1>` tag, so the picture-slot check had nothing to verify. The H0 opening anchor ("…<Picture 1> (from [Shot 1]) is fully referenced") is not used; identity is locked with plain text ("IDENTITY LOCK: the first frame is the constant persona…").
  2. `mode` is `ugc`, so neither the dance choreography-ledger gate nor the drama plan gate ran. There is no `used_chains` ledger for welcome_v1.
  3. The validator only checks hard bans and structure. It cannot tell that welcome_v1 used no numbered library chains. That is the quality gap (≈50–60 % judged).
  4. It cannot detect burned-in subtitle risk. The segment-2 take-1 failure came from the `<d>` dialogue tags, which the validator ignores.

## 6. Things that can't run here (summary)
- ComfyUI / Tela rendering and `runner/run_all.py`: no engine installed. Imagine is used instead.
- audio-lyric-splitter alignment / drum detection and onset probes: need scipy / torch / demucs / librosa / faster-whisper (not installed; nothing installed per instruction).
- video-forge: needs Playwright and edge-tts.
- infinite-creation app: needs ComfyUI for generation. Only its skills are used (scene-blocking-consistency).
