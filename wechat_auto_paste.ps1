Add-Type -AssemblyName System.Windows.Forms

$title = "✨《星の余韻》：柴田淳用20年时光，写给星空的温柔情书"

$body = @"
2002年，柴田淳发行了专辑《オールトの雲》，以荷兰天文学家命名的神秘星云为意象，构建出一个徘徊于生命终极命题的诗意宇宙。其中这首《星の余韻》，就像一颗被时光温柔包裹的星星，至今仍在夜空闪烁。

"もし今見てる星が存在しないなら、あなたが見てる星はあるのかな"

如果我此刻仰望的星星早已消逝，那你所见的那颗还在吗？

柴田淳的歌声里，总有一种透明的忧伤。她用"月""夜""梦""星"这些意象，编织出一个又一个关于思念与等待的故事。出道20多年，她依然用这种独特的温柔，打动着每一个听众的心。

"幾千の愛の言葉くれるのなら、その言葉を言い終えるまでの時間、默ってただ鄰りに座っててくれるほうが今はずっと嬉しいけど"

比起千言万语的爱语，我更想要你安静地坐在我身边。

这种克制的温柔，这种不言而喻的陪伴，或许才是最动人的告白。

在这个快节奏的时代，偶尔停下脚步，听听这首《星の余韻》吧。让那颗20年前的星星，照亮你此刻的心情。

戴上耳机，抬头看看夜空，也许你会发现，那些你以为已经消失的星星，其实一直都在。
"@

Write-Host "========================================"
Write-Host "WeChat Official Account Auto Paste"
Write-Host "========================================"
Write-Host ""

Write-Host "Step 1: Pasting TITLE in 5 seconds..."
Write-Host "Please put cursor in the TITLE field!"
Write-Host ""

for ($i = 5; $i -gt 0; $i--) {
    Write-Host "$i..." -NoNewline
    Start-Sleep -Seconds 1
    Write-Host " "
}

Set-Clipboard -Value $title
[System.Windows.Forms.SendKeys]::SendWait("^{v}")

Write-Host ""
Write-Host "Title pasted!"
Write-Host ""
Write-Host "========================================"
Write-Host "Step 2: Pasting BODY in 8 seconds..."
Write-Host "Please put cursor in the BODY field!"
Write-Host "========================================"
Write-Host ""

for ($i = 8; $i -gt 0; $i--) {
    Write-Host "$i..." -NoNewline
    Start-Sleep -Seconds 1
    Write-Host " "
}

Set-Clipboard -Value $body
[System.Windows.Forms.SendKeys]::SendWait("^{v}")

Write-Host ""
Write-Host "========================================"
Write-Host "All done!"
Write-Host "========================================"
