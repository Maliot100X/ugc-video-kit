#!/usr/bin/env bash
# ugc-video-kit setup — idempotent, Ubuntu/Debian.
# Rebuilds the CLAWCADE TikTok UGC video setup: apt deps, Python deps, pinned third-party repos,
# SyncNet + varg venvs, model weights, H3 skillpack init, then a verification step.
#
# Usage:  cp .env.example .env  &&  edit .env  &&  bash setup.sh
# Env:    WORKSPACE_ROOT (default /workspace) — where ugc-kit/, ugc-tools/, h3-ecosystem/, ... live.
set -uo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
WS="${WORKSPACE_ROOT:-/workspace}"
LOG="$REPO_DIR/setup_run.log"
FAILS=()
say()  { printf '\n\033[1;34m== %s\033[0m\n' "$*"; }
ok()   { printf '  [ok]   %s\n' "$*"; }
warn() { printf '  [warn] %s\n' "$*"; }
fail() { printf '  [FAIL] %s\n' "$*"; FAILS+=("$*"); }

if [ "$(id -u)" -eq 0 ]; then SUDO=""; else SUDO="sudo"; fi

# Load .env (never committed)
if [ -f "$REPO_DIR/.env" ]; then set -a; . "$REPO_DIR/.env"; set +a; fi

# ---------------------------------------------------------------- 0. link kit folders into $WS
say "0. Place kit folders at $WS (same paths as the original box)"
mkdir -p "$WS"
for d in ugc-kit ugc-tools h3-prompt-journal h3-ecosystem ds-h3 idol-solo-h3; do
  if [ "$REPO_DIR" = "$WS" ]; then ok "$WS/$d is the repo itself"; continue; fi
  if [ -L "$WS/$d" ] && [ "$(readlink -f "$WS/$d")" = "$(readlink -f "$REPO_DIR/$d")" ]; then
    ok "$WS/$d -> $REPO_DIR/$d"
  elif [ -e "$WS/$d" ]; then
    # existing real folder (e.g. the original box): merge kit files in, never delete anything
    cp -an "$REPO_DIR/$d/." "$WS/$d/" 2>/dev/null || true; ok "$WS/$d exists; merged missing kit files (nothing overwritten)"
  else
    ln -s "$REPO_DIR/$d" "$WS/$d"; ok "$WS/$d -> $REPO_DIR/$d"
  fi
done

# ---------------------------------------------------------------- 1. apt
say "1. apt packages"
APT_PKGS="git git-lfs ffmpeg curl wget ca-certificates unzip python3 python3-venv python3-pip python3-dev build-essential pkg-config libsndfile1 fonts-dejavu-core"
if command -v apt-get >/dev/null 2>&1; then
  $SUDO apt-get update -qq || warn "apt-get update failed"
  # shellcheck disable=SC2086
  $SUDO DEBIAN_FRONTEND=noninteractive apt-get install -y -qq $APT_PKGS || fail "apt install"
  # Montserrat (caption font) — package name differs per distro; non-fatal
  $SUDO DEBIAN_FRONTEND=noninteractive apt-get install -y -qq fonts-montserrat 2>/dev/null || warn "fonts-montserrat not available via apt (install Montserrat manually for captions)"
else
  warn "apt-get not found; install manually: $APT_PKGS"
fi
git lfs install --skip-repo >/dev/null 2>&1 && ok "git-lfs ready"

# uv (used for: uvx --from openai-whisper whisper ... --model small.en)
if ! command -v uv >/dev/null 2>&1; then
  curl -LsSf https://astral.sh/uv/install.sh | sh >/dev/null 2>&1 || warn "uv install failed"
  export PATH="$HOME/.local/bin:$PATH"
fi
command -v uv >/dev/null && ok "uv $(uv --version 2>/dev/null)" || warn "uv missing"

# ---------------------------------------------------------------- 2. pinned third-party repos
say "2. Clone third-party repos at pinned commits (full history, then checkout)"
clone_pinned() { # path url commit
  local path="$1" url="$2" commit="$3"
  mkdir -p "$(dirname "$path")"
  if [ ! -d "$path/.git" ]; then
    GIT_LFS_SKIP_SMUDGE=1 git clone -q "$url" "$path" || { fail "clone $url"; return; }
  fi
  if ! git -C "$path" cat-file -e "$commit^{commit}" 2>/dev/null; then
    git -C "$path" fetch -q --unshallow 2>/dev/null || git -C "$path" fetch -q origin || true
  fi
  local cur; cur="$(git -C "$path" rev-parse HEAD 2>/dev/null)"
  if [ "$cur" != "$commit" ]; then
    git -C "$path" checkout -q "$commit" 2>/dev/null || { fail "checkout $commit in $path"; return; }
  fi
  [ "$(git -C "$path" rev-parse HEAD)" = "$commit" ] && ok "$path @ ${commit:0:7}" || fail "$path not at ${commit:0:7}"
}
clone_pinned "$WS/h3-ecosystem/H3-AutoVideo-Skillpack"              https://github.com/LoveRain1997/H3-AutoVideo-Skillpack.git        afe9c31380bcdf123281dd49eaffb746f36a61c6
clone_pinned "$WS/h3-ecosystem/video-to-h3-prompt"                  https://github.com/LoveRain1997/video-to-h3-prompt.git            dc71b30b6b7e2cadb0912b643e868850d45f9c0f
clone_pinned "$WS/h3-ecosystem/audio-lyric-splitter"                https://github.com/LoveRain1997/audio-lyric-splitter.git          3d2a1246e1e1d34d482f3c10737d86e50ce948a5
clone_pinned "$WS/h3-ecosystem/video-forge"                         https://github.com/LoveRain1997/video-forge.git                   a354dab7f77edaf89c9b173b33fd18d6401a77f9
clone_pinned "$WS/h3-ecosystem/infinite-creation"                   https://github.com/LoveRain1997/infinite-creation.git             52b805ef3e40f655dc592fcd1deb67ed5e9f8271
clone_pinned "$WS/ugc-tools/syncnet_python"                         https://github.com/joonson/syncnet_python.git                     907c0b579c2e2d83f0eae1b2ac9e720cde4e5623
clone_pinned "$WS/ugc-tools/guides/grok-imagine-prompt-1.5-guide"    https://github.com/thoxakihiko/grok-imagine-prompt-1.5-guide.git  c1c2c19df1abd698c1180a3840bc0f381b44d00e
clone_pinned "$WS/ugc-tools/guides/awesome-grok-imagine-1-5-prompts" https://github.com/seaimagine/awesome-grok-imagine-1-5-prompts.git a34b8dd89dfd6cf6fa91e81f03a2882a9b906739
clone_pinned "$WS/ugc-tools/varg/skills"                             https://github.com/vargHQ/skills.git                              a68e84b5a11490d1c71556b05ed999688b235212
clone_pinned "$WS/ugc-tools/varg/awesome-ai-video-agents"            https://github.com/vargHQ/awesome-ai-video-agents.git             7df8fb254473d658fe584ef5589649e29fc40f32
clone_pinned "$WS/ugc-tools/skills/ugc-ad-director"                  https://github.com/uniqaiapp/ugc-ad-director.git                  2d547433768471d061b2c55b6bfd2fe7f7064056
clone_pinned "$WS/ugc-tools/skills/ugc-product-review-skill"         https://github.com/ptrgiang/ugc-product-review-skill.git          e1c31f1903df32ded74302f5ac4ecdd5b8fcf7e4
clone_pinned "$WS/ugc-tools/skills/personify-video-skills"           https://github.com/personify-gg/personify-video-skills.git        dc1df4b9e5e91235bbcff12499b618b1bbf6a738
clone_pinned "$WS/ugc-tools/skills/seedance-prompting-claude-skill"  https://github.com/gbeyrouti/seedance-prompting-claude-skill.git  3a09dbdae5f7167fd48a7abff2c37704608c0ba2

# ---------------------------------------------------------------- 3. Python deps (system interpreter)
say "3. Python packages (system interpreter, CPU torch)"
PIP="python3 -m pip install --quiet"
python3 -m pip install --help 2>/dev/null | grep -q break-system-packages && PIP="$PIP --break-system-packages"
$PIP --index-url https://download.pytorch.org/whl/cpu torch torchaudio || fail "torch cpu"
$PIP scipy librosa faster-whisper edge-tts playwright demucs numpy pillow soundfile av tqdm requests || fail "python deps"
python3 -m playwright install --with-deps chromium >/dev/null 2>&1 && ok "playwright chromium" || warn "playwright chromium install failed (run: python3 -m playwright install --with-deps chromium)"

# ---------------------------------------------------------------- 4. venvs
say "4. venvs: SyncNet + varg (system-site-packages, like the original box)"
VENVS="$WS/ugc-tools/venvs"; mkdir -p "$VENVS"
[ -x "$VENVS/syncnet/bin/python" ] || python3 -m venv --system-site-packages "$VENVS/syncnet"
"$VENVS/syncnet/bin/python" -m pip install --quiet "scenedetect==0.6.7.1" "python_speech_features==0.6" tqdm opencv-contrib-python || fail "syncnet venv deps"
[ -x "$VENVS/varg/bin/python" ] || python3 -m venv --system-site-packages "$VENVS/varg"
"$VENVS/varg/bin/python" -m pip install --quiet pillow numpy opencv-python-headless onnxruntime insightface gradio_client || fail "varg venv deps"
ok "venvs ready"

# character-passport code/ (playwright-core) — only needed for 3D passport routes; install anyway
if command -v npm >/dev/null 2>&1 && [ -f "$WS/ugc-tools/varg/skills/character-passport/code/package.json" ]; then
  (cd "$WS/ugc-tools/varg/skills/character-passport/code" && npm install --silent --no-audit --no-fund >/dev/null 2>&1) && ok "npm playwright-core (character-passport/code)" || warn "npm install in character-passport/code failed"
fi

# ---------------------------------------------------------------- 5. SyncNet weights (https)
say "5. SyncNet weights (https)"
SN="$WS/ugc-tools/syncnet_python"; mkdir -p "$SN/data" "$SN/detectors/s3fd/weights"
dl() { [ -s "$2" ] && { ok "present $(basename "$2")"; return; }; curl -fsSL --retry 3 -o "$2" "$1" && ok "downloaded $(basename "$2")" || fail "download $1"; }
dl https://www.robots.ox.ac.uk/~vgg/software/lipsync/data/syncnet_v2.model "$SN/data/syncnet_v2.model"
dl https://www.robots.ox.ac.uk/~vgg/software/lipsync/data/example.avi      "$SN/data/example.avi"
dl https://www.robots.ox.ac.uk/~vgg/software/lipsync/data/sfd_face.pth     "$SN/detectors/s3fd/weights/sfd_face.pth"
mkdir -p "$WS/ugc-tools/syncnet_work"

# ---------------------------------------------------------------- 6. InsightFace buffalo_l
say "6. InsightFace buffalo_l weights (non-commercial; QC only)"
BL="$HOME/.insightface/models/buffalo_l"
if [ -f "$BL/det_10g.onnx" ] && [ -f "$BL/w600k_r50.onnx" ]; then ok "buffalo_l present"
else
  mkdir -p "$HOME/.insightface/models"
  curl -fsSL --retry 3 -o /tmp/buffalo_l.zip https://github.com/deepinsight/insightface/releases/download/v0.7/buffalo_l.zip \
    && unzip -qo /tmp/buffalo_l.zip -d "$HOME/.insightface/models/" && rm -f /tmp/buffalo_l.zip && ok "buffalo_l downloaded" || fail "buffalo_l download"
fi

# ---------------------------------------------------------------- 7. H3 skillpack init + DSH skills
say "7. H3-AutoVideo-Skillpack: h3av.py init + install_dsh_skill.sh"
SP="$WS/h3-ecosystem/H3-AutoVideo-Skillpack"
[ -f "$SP/scripts/h3av.py" ] && { python3 "$SP/scripts/h3av.py" init >/dev/null 2>&1 && ok "h3av.py init" || fail "h3av.py init"; }
[ -f "$SP/install_dsh_skill.sh" ] && { bash "$SP/install_dsh_skill.sh" >/dev/null 2>&1 && ok "install_dsh_skill.sh (~/.dsh/skills)" || fail "install_dsh_skill.sh"; }

# ---------------------------------------------------------------- 8. verify
say "8. Verification"
chk() { if eval "$2" >/dev/null 2>&1; then ok "$1"; else fail "$1"; fi; }
chk "ffmpeg"                         "ffmpeg -version"
chk "ffprobe"                        "ffprobe -version"
chk "git-lfs"                        "git lfs version"
chk "BRAIN.md"                       "test -s $WS/ugc-kit/BRAIN.md"
chk "H3 library (dance-motion-chain-h3.md)" "test -s '$WS/h3-prompt-journal/case-studies/2026-10-dance-motion-chain-library/dance-motion-chain-h3.md'"
chk "BATCH5 report"                  "ls '$WS/h3-prompt-journal/case-studies/2026-10-dance-motion-chain-library/reports/'BATCH5*"
chk "persona/ref.jpg + PASSPORT.md"  "test -s $WS/ugc-kit/persona/ref.jpg && test -s $WS/ugc-kit/persona/PASSPORT.md"
chk "system python: scipy librosa faster_whisper edge_tts demucs torch playwright" \
    "python3 -c 'import scipy, librosa, faster_whisper, edge_tts, demucs, torch, torchaudio, playwright'"
chk "SyncNet venv imports (torch, scenedetect, python_speech_features, cv2)" \
    "$VENVS/syncnet/bin/python -c 'import torch, scenedetect, python_speech_features, cv2'"
chk "SyncNet weights"                "test -s $SN/data/syncnet_v2.model && test -s $SN/detectors/s3fd/weights/sfd_face.pth"
chk "varg venv imports (insightface, onnxruntime, gradio_client, cv2)" \
    "$VENVS/varg/bin/python -c 'import insightface, onnxruntime, gradio_client, cv2'"
chk "buffalo_l weights"              "test -f $BL/det_10g.onnx && test -f $BL/w600k_r50.onnx"
chk "H3 validator (validate_prompts.py)" "test -f $SP/tools/validate_prompts.py"
chk "passport prompt.py show"        "$VENVS/varg/bin/python $WS/ugc-tools/varg/skills/character-passport/scripts/prompt.py show $WS/ugc-kit/persona/PASSPORT.md"
chk "ugc-ad-director lint (example)" "cd $WS/ugc-tools/skills/ugc-ad-director && python3 scripts/ugc_script.py lint examples/scripts/skincare-serum.json"
chk "DSH skills installed"           "test -d $HOME/.dsh/skills && ls $HOME/.dsh/skills | grep -q ."
[ -n "${HF_TOKEN:-}" ] && ok "HF_TOKEN set (LatentSync / IDM-VTON Spaces usable)" || warn "HF_TOKEN empty — LatentSync lip fix and IDM-VTON try-on will fail on ZeroGPU quota"
[ -n "${FIRECRAWL_API_KEY:-}" ] && ok "FIRECRAWL_API_KEY set" || warn "FIRECRAWL_API_KEY empty — only needed to re-save web guides"

echo
if [ ${#FAILS[@]} -eq 0 ]; then
  echo "SETUP COMPLETE — all checks passed. Next: read $WS/ugc-kit/BRAIN.md"
else
  echo "SETUP FINISHED WITH ${#FAILS[@]} PROBLEM(S):"; printf '  - %s\n' "${FAILS[@]}"; exit 1
fi
