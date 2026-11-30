# Buyuk dosyalari (videolar, Whisper modelleri, pip onbellegi) SD karta yonlendirir (Windows)
$ErrorActionPreference = "Continue"
function BosGB($harf) { [math]::Round((Get-PSDrive $harf).Free / 1GB, 1) }

Write-Host "==> SD kart araniyor..."
$sd = Get-CimInstance Win32_LogicalDisk -Filter "DriveType=2" | Where-Object { $_.Size -gt 0 } | Sort-Object FreeSpace -Descending | Select-Object -First 1
if (-not $sd) {
  Write-Host "SD kart bulunamadi. Kartin takili oldugundan ve Dosya Gezgini'nde gorundugunden emin olun." -ForegroundColor Red
  return
}
$harf = $sd.DeviceID.TrimEnd(":")
Write-Host "SD kart bulundu: $($harf): ($([math]::Round($sd.Size/1GB,1)) GB, $([math]::Round($sd.FreeSpace/1GB,1)) GB bos)" -ForegroundColor Green

$kok = "$($harf):\VideoUretim"
$videolar = "$kok\videolar"
$cache = "$kok\cache"
$pipcache = "$kok\cache\pip"
Write-Host "==> Klasorler olusturuluyor: $kok"
New-Item -ItemType Directory -Force -Path $videolar, $cache, $pipcache | Out-Null

Write-Host "==> C diskindeki gereksiz kurulum onbellegi siliniyor..."
$env:PIP_CACHE_DIR = $null
py -3 -m pip cache purge 2>$null | Out-Null
Remove-Item "$env:TEMP\*" -Recurse -Force -ErrorAction SilentlyContinue
if (Test-Path "$HOME\.cache\whisper") { Move-Item "$HOME\.cache\whisper" "$cache\" -Force -ErrorAction SilentlyContinue }

Write-Host "==> Whisper modelleri ve pip onbellegi SD karta yonlendiriliyor..."
[Environment]::SetEnvironmentVariable("XDG_CACHE_HOME", $cache, "User")
[Environment]::SetEnvironmentVariable("PIP_CACHE_DIR", $pipcache, "User")

Write-Host "==> Masaustune 'Videolarim' kisayolu ekleniyor..."
$masaustu = [Environment]::GetFolderPath("Desktop")
$k = (New-Object -ComObject WScript.Shell).CreateShortcut("$masaustu\Videolarim.lnk")
$k.TargetPath = $videolar; $k.Save()

Write-Host "`n================ SONUC ================"
Write-Host "Video klasoru    : $videolar" -ForegroundColor Green
Write-Host "Whisper modelleri: $cache\whisper" -ForegroundColor Green
Write-Host "C diski bos      : $(BosGB 'C') GB"
Write-Host "SD kart bos      : $(BosGB $harf) GB"
Write-Host "NOT: Bu pencereyi kapatip yeni PowerShell acin, ayarlar oyle gecerli olur."
Write-Host "======================================="
explorer $videolar
