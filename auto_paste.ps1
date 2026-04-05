Add-Type -AssemblyName System.Windows.Forms

$content = @"
柴田淳《星の余韻》真的太温柔了✨

"幾千の愛の言葉くれるのなら、その言葉を言い終えるまでの時間、默ってただ鄰りに座っててくれるほうが今はずっと嬉しいけど"

比起千言万语，我更想要你安静地坐在我身边...

这首歌收录在专辑《オールトの雲》里，整整20多年了，现在听还是会被治愈🌙

你们听过吗？评论区告诉我！

#柴田淳 #星の余韻 #日语歌 #老歌新听 #治愈 #宝藏歌曲
"@

Set-Clipboard -Value $content

Write-Host "Content copied to clipboard!"
Write-Host ""
Write-Host "Please:"
Write-Host "1. Open your browser"
Write-Host "2. Go to the publish page"
Write-Host "3. Put cursor in the text box"
Write-Host ""
Write-Host "Auto-paste will happen in 10 seconds..."
Write-Host ""

for ($i = 10; $i -gt 0; $i--) {
    Write-Host "$i..." -NoNewline
    Start-Sleep -Seconds 1
    Write-Host " "
}

Write-Host ""
Write-Host "Pasting now..."

[System.Windows.Forms.SendKeys]::SendWait("^{v}")

Write-Host "Done!"
