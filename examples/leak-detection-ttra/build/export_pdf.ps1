# After build_deck.py: PowerPoint re-saves the deck with fonts embedded (replacing it in place) and exports the PDF.
#   Pipeline_Leak_Detection.pptx  (fonts embedded: present this one)
#   Pipeline_Leak_Detection.pdf   (submit to Blackboard)
param([string]$Deck = "$PSScriptRoot\..\Pipeline_Leak_Detection.pptx")
$deckPath = (Resolve-Path $Deck).Path
$dir = Split-Path $deckPath
$tmp = Join-Path $env:TEMP "pld_embedded.pptx"
$pp = New-Object -ComObject PowerPoint.Application
$pres = $pp.Presentations.Open($deckPath, $true, $false, $false)   # read-only, no window
$pres.SaveAs((Join-Path $dir "Pipeline_Leak_Detection.pdf"), 32)   # 32 = PDF
$pres.SaveAs($tmp, 24, -1)                                          # 24 = pptx, -1 = embed fonts
$pres.Close()
if ($pp.Presentations.Count -eq 0) { $pp.Quit() }
Move-Item $tmp $deckPath -Force
$old = Join-Path $dir "Pipeline_Leak_Detection - PRESENT.pptx"
if (Test-Path $old) { Remove-Item $old -Force }
Write-Output "Deck saved with fonts embedded; PDF exported."
