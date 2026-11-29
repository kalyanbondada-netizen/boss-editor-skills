# Copies every skill in this repo into your Claude skills folder (~/.claude/skills).
# Run from the repo folder:  powershell -ExecutionPolicy Bypass -File .\install.ps1
$src  = Join-Path $PSScriptRoot "plugins\boss-editor-video\skills"
$dest = Join-Path $env:USERPROFILE ".claude\skills"
New-Item -ItemType Directory -Force $dest | Out-Null
Get-ChildItem $src -Directory | ForEach-Object {
    $target = Join-Path $dest $_.Name
    if (Test-Path $target) { Write-Host "Updating  $($_.Name)" } else { Write-Host "Installing $($_.Name)" }
    robocopy $_.FullName $target /E /NFL /NDL /NJH /NJS /NP | Out-Null
}
Write-Host "`nDone. Restart Claude so it picks up the skills."
