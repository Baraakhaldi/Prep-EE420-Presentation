# After slides.py: PowerPoint re-saves the deck with fonts embedded (in place) and exports a PDF next to it.
#   powershell -NoProfile -ExecutionPolicy Bypass -File export.ps1 -Deck "C:\path\to\Deck.pptx"
# Needs Microsoft PowerPoint on Windows. Fails if the deck is open in PowerPoint: ask the student to close it.
param([Parameter(Mandatory = $true)][string]$Deck)
$ErrorActionPreference = "Stop"
$deckPath = (Resolve-Path $Deck).Path                      # COM needs a full Windows path (backslashes)
$pdfPath = [System.IO.Path]::ChangeExtension($deckPath, ".pdf")
$tmp = Join-Path $env:TEMP ("embedded_" + [System.IO.Path]::GetFileName($deckPath))
$pp = New-Object -ComObject PowerPoint.Application
$pres = $pp.Presentations.Open($deckPath, $true, $false, $false)   # read-only, no window
$pres.SaveAs($pdfPath, 32)                                           # 32 = PDF (hidden slides are left out)
$pres.SaveAs($tmp, 24, -1)                                           # 24 = pptx, -1 = embed TrueType/OpenType fonts
$pres.Close()
if ($pp.Presentations.Count -eq 0) { $pp.Quit() }
Move-Item $tmp $deckPath -Force
Write-Output "Fonts embedded in $deckPath; PDF: $pdfPath"
