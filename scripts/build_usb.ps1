# Build the "USB Presentation" folder from a project folder.
#   powershell -NoProfile -ExecutionPolicy Bypass -File build_usb.ps1 -Project "C:\...\Project Presentation" [-Out "D:\USB Presentation"] [-Deck "Name.pptx"]
# Copies: the deck (.pptx + .pdf), the demo page(s) with lib/ and assets/, backup fonts from the skill, and READ ME FIRST.txt.
# Never copies .env, _build, Videos or Photos. Fails if a secret file would be copied. Prints the final tree.
param(
  [Parameter(Mandatory = $true)][string]$Project,
  [string]$Out = "",
  [string]$Deck = ""
)
$ErrorActionPreference = "Stop"
$Project = (Resolve-Path $Project).Path
if (-not $Out) { $Out = Join-Path $Project "USB Presentation" }
$skill = Split-Path $PSScriptRoot -Parent

# 1. the deck: the named one, else the newest .pptx in Deck\ (not previews or temp files)
$deckDir = Join-Path $Project "Deck"
if ($Deck) { $pptx = Get-Item (Join-Path $deckDir $Deck) }
else {
  $pptx = Get-ChildItem $deckDir -Filter *.pptx | Where-Object { $_.Name -notmatch 'preview|^~\$' } |
          Sort-Object LastWriteTime -Descending | Select-Object -First 1
}
if (-not $pptx) { throw "No .pptx found in $deckDir" }
$pdf = [System.IO.Path]::ChangeExtension($pptx.FullName, ".pdf")

New-Item -ItemType Directory -Force -Path (Join-Path $Out "Deck"), (Join-Path $Out "Demos") | Out-Null
Copy-Item $pptx.FullName (Join-Path $Out "Deck") -Force
if (Test-Path $pdf) { Copy-Item $pdf (Join-Path $Out "Deck") -Force } else { Write-Warning "No PDF next to the deck (run export.ps1)." }

# 2. the demo: html pages + lib + assets (only what the pages load)
$demos = Join-Path $Project "Demos"
if (Test-Path $demos) {
  Get-ChildItem $demos -Filter *.html | Copy-Item -Destination (Join-Path $Out "Demos") -Force
  foreach ($sub in "lib", "assets") {
    $p = Join-Path $demos $sub
    if (Test-Path $p) { Copy-Item $p (Join-Path $Out "Demos") -Recurse -Force }
  }
}

# 3. backup fonts
$fontsOut = Join-Path $Out "Fonts (backup - install only if needed)"
New-Item -ItemType Directory -Force -Path $fontsOut | Out-Null
Copy-Item (Join-Path $skill "assets\fonts\*") $fontsOut -Force

# 4. read-me (the project's own if it has one, else the template with names filled where possible)
$readme = Join-Path $Out "READ ME FIRST.txt"
$own = Join-Path $Project "USB_README.txt"
if (Test-Path $own) { Copy-Item $own $readme -Force }
else {
  $t = Get-Content (Join-Path $skill "templates\delivery\USB_README_template.txt") -Raw -Encoding UTF8
  $t = $t.Replace("<Deck name>", $pptx.BaseName)
  $demo = Get-ChildItem (Join-Path $Out "Demos") -Filter *.html | Select-Object -First 1
  if ($demo) { $t = $t.Replace("<demo>", $demo.BaseName) }
  Set-Content -Path $readme -Value $t -Encoding UTF8
  Write-Warning "READ ME FIRST.txt made from the template: fill in the remaining <...> placeholders."
}

# 5. safety: no secrets
$bad = Get-ChildItem $Out -Recurse -Force | Where-Object { $_.Name -match '^\.env|\.key$|credentials|secret' }
if ($bad) { $bad | ForEach-Object { Remove-Item $_.FullName -Force }; throw "Removed secret-looking files: $($bad.Name -join ', '). Check the project folder." }

# 6. tree
Write-Output "USB folder: $Out"
Get-ChildItem $Out -Recurse -File | ForEach-Object {
  "{0,10:N0} KB  {1}" -f ($_.Length / 1KB), $_.FullName.Substring($Out.Length + 1)
}
