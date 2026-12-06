#!/usr/bin/env bash
# Runs inside WSL Ubuntu: installs the HyperFrames motion engine (editor-v1) and the shared assets
# the motion toolkit expects. Safe to run again. Never uses sudo itself; it prints the one sudo line if needed.
REPO="${1:?repo path}"
say(){ echo "[wsl] $*"; }
mkdir -p ~/.claude/skills ~/editor-v1/shared ~/editor-v1/mt ~/editor-v1/videos
rm -rf ~/.claude/skills/editor-v1 && cp -r "$REPO/pc/editor-v1" ~/.claude/skills/editor-v1
for d in c916 sfx_user stock; do rm -rf ~/editor-v1/shared/$d; cp -r "$REPO/pc/shared/$d" ~/editor-v1/shared/; done
cp "$REPO/pc/shared/matte916.py" ~/editor-v1/shared/
rm -rf ~/editor-v1/shared/ng && cp -r "$REPO/.claude/skills/video-editor/assets/ng" ~/editor-v1/shared/ng
cp "$REPO/.claude/skills/video-editor/sfx/"*.mp3 ~/editor-v1/shared/sfx_user/ 2>/dev/null
touch ~/editor-v1/mt/clips_index.txt
# The video-editor skill inside Linux too (the motion toolkit runs from here)
rm -rf ~/.claude/skills/video-editor && cp -r "$REPO/.claude/skills/video-editor" ~/.claude/skills/video-editor
say "engine and assets copied"

NEED=""
command -v ffmpeg >/dev/null || NEED="$NEED ffmpeg"
command -v python3 >/dev/null || NEED="$NEED python3"
python3 -m venv --help >/dev/null 2>&1 || NEED="$NEED python3-venv"
if ! command -v node >/dev/null || [ "$(node -v | sed 's/v//;s/\..*//')" -lt 22 ]; then
  if [ ! -d "$HOME/.nvm" ]; then
    say "installing Node 22 with nvm (no password needed)"
    curl -fsSL https://raw.githubusercontent.com/nvm-sh/nvm/v0.40.1/install.sh | bash >/dev/null 2>&1
  fi
  export NVM_DIR="$HOME/.nvm"; . "$NVM_DIR/nvm.sh" 2>/dev/null && nvm install 22 >/dev/null 2>&1 && say "node $(node -v) OK"
fi
if [ -n "$NEED" ]; then
  say "Needs your Linux password once. Type this in an Ubuntu terminal yourself:"
  say "  sudo apt-get update && sudo apt-get install -y$NEED libnss3 libatk-bridge2.0-0 libgbm1 libasound2t64 fonts-dejavu-core"
  say "then run this installer again."
  exit 0
fi
bash ~/.claude/skills/editor-v1/scripts/doctor.sh || true
say "motion engine step finished (doctor output above; re-run until it says All set)"
