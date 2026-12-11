# sobe o servidor do Lab com dados e grafos TEMPORÁRIOS (nunca os reais) na porta 47875; para o que já estiver nela
param([int]$Porta = 47875)
$c = Get-NetTCPConnection -LocalPort $Porta -State Listen -ErrorAction SilentlyContinue
if ($c) { Stop-Process -Id $c.OwningProcess -Force; Start-Sleep 1 }
$base = Join-Path $env:TEMP "lab_teste"
Remove-Item -Recurse -Force "$base\dados","$base\gep","$base\saida" -ErrorAction SilentlyContinue
New-Item -ItemType Directory "$base\dados","$base\gep","$base\saida" | Out-Null
$env:PYTHONUTF8 = "1"; $env:LAB_DADOS = "$base\dados"; $env:LAB_SAIDA = "$base\saida"; $env:NUCLEO_GEP_DIR = "$base\gep"; $env:LAB_TARO_DADOS = "C:\nada"; $env:LAB_PORTA = "$Porta"
$aqui = Split-Path -Parent $PSScriptRoot
Start-Process -FilePath "C:\Users\Douglas\Downloads\ARCH-NEURAL 3D-MNLS v3\.venv\Scripts\python.exe" -ArgumentList "main.py","--sem-janela","--celular" -WorkingDirectory $aqui -WindowStyle Hidden -RedirectStandardOutput "$base\servidor.log" -RedirectStandardError "$base\servidor.err"
Start-Sleep 5
Get-Content "$base\servidor.log"
