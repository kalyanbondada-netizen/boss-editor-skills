# Windows version of setup.sh. Scaffold a motion-director working project from the kit.
# Usage: powershell -File setup.ps1 "<project-dir>"
param([Parameter(Mandatory = $true)][string]$Dir)
$ErrorActionPreference = 'Stop'
$SkillDir = Split-Path -Parent $PSScriptRoot

foreach ($sub in 'src', 'public\fonts', 'out', 'props') { New-Item -ItemType Directory -Force (Join-Path $Dir $sub) | Out-Null }
Copy-Item -Recurse -Force (Join-Path $SkillDir 'kit\*') $Dir

# SF Pro is a Mac font. If the user has the .otf files anywhere on this PC, copy them in;
# otherwise the theme falls back to Segoe UI.
$fonts = 'SF-Pro-Display-Regular', 'SF-Pro-Display-Medium', 'SF-Pro-Display-Semibold', 'SF-Pro-Display-Bold',
         'SF-Pro-Text-Regular', 'SF-Pro-Text-Medium', 'SF-Pro-Text-Semibold', 'SF-Pro-Text-Bold'
$found = 0
foreach ($f in $fonts) {
  foreach ($src in "$env:WINDIR\Fonts\$f.otf", "$env:LOCALAPPDATA\Microsoft\Windows\Fonts\$f.otf") {
    if (Test-Path $src) { Copy-Item $src (Join-Path $Dir 'public\fonts'); $found++; break }
  }
}
if ($found -eq 0) { Write-Output 'note: SF Pro not installed - using Segoe UI' }

Push-Location $Dir
try {
  if (-not (Test-Path node_modules)) { npm install --silent | Out-Null }
  python -c "import cv2" 2>$null
  if ($LASTEXITCODE -ne 0) {
    python -m pip install --quiet --user opencv-python-headless 2>$null | Out-Null
    if ($LASTEXITCODE -ne 0) { Write-Output 'note: opencv not installed - face-side.py unavailable' }
  }
} finally { Pop-Location }
Write-Output "SETUP DONE: $Dir"
