# One-shot installer for the video-editor skill on a Windows PC (Claude Code).
# Run from the repository folder:  powershell -ExecutionPolicy Bypass -File pc\install.ps1
# Safe to run again. Never needs a password except the WSL/Linux steps it lists at the end.
$ErrorActionPreference = 'Continue'
$Repo = Split-Path -Parent $PSScriptRoot
function Say($m) { Write-Host "[install] $m" }
function Have($c) { [bool](Get-Command $c -ErrorAction SilentlyContinue) }

# 1. The skill
$Skills = Join-Path $HOME '.claude\skills'
New-Item -ItemType Directory -Force $Skills | Out-Null
$Dest = Join-Path $Skills 'video-editor'
if (Test-Path $Dest) {
  $bak = "$Dest.bak-" + (Get-Date -Format 'yyyyMMdd-HHmmss')
  Move-Item $Dest $bak; Say "old skill kept at $bak"
}
Copy-Item -Recurse (Join-Path $Repo '.claude\skills\video-editor') $Dest
Say "skill installed -> $Dest"

# 2. Free tools (winget, user scope where possible)
$pkgs = @(
  @{cmd='ffmpeg'; id='Gyan.FFmpeg'},
  @{cmd='python'; id='Python.Python.3.12'},
  @{cmd='node';   id='OpenJS.NodeJS.LTS'},
  @{cmd='git';    id='Git.Git'}
)
foreach ($p in $pkgs) {
  if (Have $p.cmd) { Say "$($p.cmd) OK" }
  elseif (Have 'winget') {
    Say "installing $($p.cmd)"
    winget install -e --id $p.id --accept-source-agreements --accept-package-agreements --silent | Out-Null
  } else { Say "$($p.cmd) MISSING and winget is not available: install it by hand" }
}
$env:Path = [Environment]::GetEnvironmentVariable('Path','Machine') + ';' + [Environment]::GetEnvironmentVariable('Path','User')

# 3. Python packages (Whisper speech-to-text, OpenCV picture checks)
if (Have 'python') {
  python -c "import whisper, cv2, numpy" 2>$null
  if ($LASTEXITCODE -ne 0) {
    Say 'installing Whisper + OpenCV (a few minutes)'
    python -m pip install -q --upgrade pip
    python -m pip install -q torch --index-url https://download.pytorch.org/whl/cpu
    python -m pip install -q openai-whisper opencv-python numpy
  }
  python -c "import whisper, cv2, numpy" 2>$null
  if ($LASTEXITCODE -eq 0) { Say 'Whisper + OpenCV OK' } else { Say 'Whisper/OpenCV MISSING: open a new terminal and run this script again' }
}

# 4. Motion edits: WSL Ubuntu + the HyperFrames engine (editor-v1)
$distros = (wsl.exe -l -q 2>$null) -replace "`0", '' | Where-Object { $_ -match '\S' }
if ($distros -notcontains 'Ubuntu') {
  Say 'WSL Ubuntu is not installed (needed only for motion-graphics edits).'
  Say 'To add it: open PowerShell as Administrator, run:  wsl --install -d Ubuntu  , restart the PC, then run this script again.'
  Say 'Fast edits (cuts, captions, sound, colour grade, picture slides) already work without it.'
} else {
  $wslRepo = (wsl.exe -d Ubuntu -- wslpath -a ($Repo -replace '\\','/')) -replace "`0", ''
  Say 'setting up the motion engine inside Ubuntu'
  wsl.exe -d Ubuntu -- bash "$wslRepo/pc/wsl-setup.sh" "$wslRepo"
}
Say 'DONE. Fast edit ready. See the lines above for anything still MISSING.'
