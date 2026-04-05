Add-Type -AssemblyName System.Windows.Forms

Write-Host "========================================"
Write-Host "Auto Input Script Ready"
Write-Host "========================================"
Write-Host ""
Write-Host "Steps:"
Write-Host "1. Open Douyin creator page"
Write-Host "2. Click to publish image post"
Write-Host "3. Put cursor in the text input box"
Write-Host ""
Write-Host "Press any key to start auto input..."
Write-Host "========================================"

$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")

Write-Host ""
Write-Host "Starting in 3 seconds..."
Start-Sleep -Seconds 3

Set-Clipboard -Value "柴田淳《星の余韻》真的太温柔了✨`n`n`"幾千の愛の言葉くれるのなら、その言葉を言い終えるまでの時間、默ってただ鄰りに座っててくれるほうが今はずっと嬉しいけど`"`n`n比起千言万语，我更想要你安静地坐在我身边...`n`n这首歌收录在专辑《オールトの雲》里，整整20多年了，现在听还是会被治愈🌙`n`n你们听过吗？评论区告诉我！`n`n#柴田淳 #星の余韻 #日语歌 #老歌新听 #治愈 #宝藏歌曲"

[System.Windows.Forms.SendKeys]::SendWait("^{v}")

Write-Host ""
Write-Host "========================================"
Write-Host "Auto input completed!"
Write-Host "========================================"
