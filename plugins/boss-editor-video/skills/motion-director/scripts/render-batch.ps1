# Windows version of render-batch.sh.
# Render every approved shot: powershell -File render-batch.ps1 "<project>" shots.txt   (lines: "<TemplateId> <slug>")
# Writes out/<slug>.mov (ProRes 4444 + alpha) and out/preview-<slug>.mp4 (H.264 on paper, AAC) per line.
param([Parameter(Mandatory = $true)][string]$Project, [Parameter(Mandatory = $true)][string]$List)
Set-Location $Project
foreach ($line in Get-Content $List) {
  $parts = $line.Trim() -split '\s+'
  if ($parts.Count -lt 2 -or -not $parts[0]) { continue }
  $tpl = $parts[0]; $slug = $parts[1]
  Write-Output "=== $slug ($tpl)"
  npx remotion render $tpl "out/$slug.mov" "--props=props/$slug.json" --codec=prores --prores-profile=4444 --pixel-format=yuva444p10le --image-format=png 2>&1 |
    Select-String -Pattern 'Error|rror:' | ForEach-Object { $_.Line }
  if ($LASTEXITCODE -ne 0) { Write-Output "FAILED: $slug"; continue }
  Write-Output "RENDERED: $Project\out\$slug.mov"
  ffmpeg -nostdin -v error -y -i "out/$slug.mov" -f lavfi -i "color=c=0xFBFBFD:s=1920x1080:r=30" -filter_complex "[1][0]overlay=shortest=1,format=yuv420p" -c:v libx264 -crf 21 -c:a aac -b:a 192k -ar 48000 "out/preview-$slug.mp4"
}
Write-Output 'BATCH DONE'
