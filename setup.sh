#!/usr/bin/env bash
# Phone studio setup: installs the free tools the video-editor skill needs.
# Safe to run again; it skips anything already installed. Runs at the start of every cloud session.
set -u
log() { echo "[setup] $*"; }
SUDO=""; [ "$(id -u)" != "0" ] && command -v sudo >/dev/null && SUDO="sudo -n"

if ! command -v ffmpeg >/dev/null; then
  log "installing ffmpeg (video tool)"
  $SUDO apt-get update -qq >/dev/null 2>&1 || true
  $SUDO apt-get install -y -qq ffmpeg fonts-dejavu-core >/dev/null 2>&1 || log "ffmpeg install failed: check network access"
fi

PY=python3
if ! $PY -c "import whisper" 2>/dev/null; then
  log "installing Whisper (speech-to-text, CPU version)"
  $PY -m pip install -q --break-system-packages torch --index-url https://download.pytorch.org/whl/cpu 2>/dev/null \
    || $PY -m pip install -q torch --index-url https://download.pytorch.org/whl/cpu || log "torch install failed"
  $PY -m pip install -q --break-system-packages openai-whisper 2>/dev/null \
    || $PY -m pip install -q openai-whisper || log "whisper install failed"
fi
if ! $PY -c "import cv2, numpy" 2>/dev/null; then
  log "installing OpenCV + numpy (picture checks)"
  $PY -m pip install -q --break-system-packages opencv-python-headless numpy 2>/dev/null \
    || $PY -m pip install -q opencv-python-headless numpy || log "opencv install failed"
fi

mkdir -p "$HOME/VideoWork" outputs
command -v ffmpeg >/dev/null && log "ffmpeg OK" || log "ffmpeg MISSING"
$PY -c "import whisper" 2>/dev/null && log "whisper OK" || log "whisper MISSING"
command -v node >/dev/null && log "node OK ($(node -v))" || log "node missing (only needed for motion edits)"
exit 0
