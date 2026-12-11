param([switch]$SkipInstaller)
$ErrorActionPreference = 'Stop'
$env:PYTHONUTF8 = '1'
$env:PYTHONIOENCODING = 'utf-8'
[Console]::OutputEncoding = [System.Text.UTF8Encoding]::new($false)
Set-Location (Split-Path $PSScriptRoot -Parent)
if ($env:OS -ne 'Windows_NT') { throw 'Build requires Windows x64.' }
$py = if (Test-Path '.venv\Scripts\python.exe') { (Resolve-Path '.venv\Scripts\python.exe').Path } else { (Get-Command python -ErrorAction Stop).Source }
& $py -c "import struct,sys; assert struct.calcsize('P')==8 and sys.version_info[:2]==(3,12), 'Python 3.12 x64 required for build'"
if ($LASTEXITCODE -ne 0) { throw 'Python de build incompativel.' }
& $py -m pip install --disable-pip-version-check --retries 3 --timeout 30 -r requirements-build.txt
if ($LASTEXITCODE -ne 0) { throw 'Falha nas dependencias de build.' }
& $py -m pip check
if ($LASTEXITCODE -ne 0) { throw 'Dependencias de build inconsistentes.' }
& $py -m PyInstaller --noconfirm --clean --windowed --onedir --name LaboratorioEsoterico --icon assets/laboratorio.ico --collect-all webview --add-data 'web;web' --add-data 'DADOS;DADOS' --add-data 'assets;assets' --add-data 'docs;docs' --add-data 'MANUAL_LABORATORIO_ESOTERICO.docx;.' --add-data 'lab/conferir_mcr.py;lab' main.py
if ($LASTEXITCODE -ne 0) { throw 'Falha no empacotamento.' }
$exe = (Resolve-Path 'dist\LaboratorioEsoterico\LaboratorioEsoterico.exe').Path
$report = Join-Path (Get-Location) 'dist\autoteste-portatil.json'
Remove-Item $report -ErrorAction SilentlyContinue
$p = Start-Process -FilePath $exe -ArgumentList @('--self-test', ('"'+$report+'"')) -PassThru
if (-not $p.WaitForExit(180000)) { $p.Kill(); throw 'Timeout no autoteste do EXE.' }
$p.Refresh()
if ($p.ExitCode -ne 0 -or -not (Test-Path $report) -or -not ((Get-Content $report -Raw -Encoding UTF8 | ConvertFrom-Json).ok)) { throw 'Autoteste do executavel falhou.' }
function Get-MicrosoftRuntime([string]$url,[string]$dest,[long]$minSize) {
  function Test-Runtime([string]$file) {
    if (-not (Test-Path $file -PathType Leaf) -or (Get-Item $file).Length -lt $minSize) { return $false }
    $sig = Get-AuthenticodeSignature -FilePath $file
    return ($sig.Status -eq 'Valid' -and $sig.SignerCertificate.Subject -match '(^|, )O=Microsoft Corporation(,|$)')
  }
  if (Test-Runtime $dest) { return }
  Remove-Item $dest -ErrorAction SilentlyContinue
  for ($i=1; $i -le 3; $i++) {
    $tmp = "$dest.part.exe"
    try {
      Invoke-WebRequest -Uri $url -OutFile $tmp -TimeoutSec 300 -ErrorAction Stop
      if (-not (Test-Runtime $tmp)) { throw 'Arquivo incompleto ou assinatura Microsoft invalida.' }
      Move-Item $tmp $dest -Force
      return
    } catch {
      Write-Warning "WebView2 tentativa $i : $($_.Exception.Message)"
      Remove-Item $tmp -ErrorAction SilentlyContinue
      if ($i -eq 3) { throw }
      Start-Sleep -Seconds (2*$i)
    }
  }
}
if (-not $SkipInstaller) {
  $iscc = Join-Path ([Environment]::GetFolderPath('ProgramFilesX86')) 'Inno Setup 6\ISCC.exe'
  if (-not (Test-Path $iscc)) { throw 'Inno Setup 6 ausente no ambiente de build.' }
  New-Item -ItemType Directory -Path 'instalador\deps' -Force | Out-Null
  Get-MicrosoftRuntime 'https://go.microsoft.com/fwlink/?linkid=2124701' 'instalador\deps\MicrosoftEdgeWebView2RuntimeInstallerX64.exe' 10000000
  Get-MicrosoftRuntime 'https://go.microsoft.com/fwlink/p/?LinkId=2124703' 'instalador\deps\MicrosoftEdgeWebview2Setup.exe' 100000
  & $iscc 'instalador\LaboratorioEsoterico.iss'
  if ($LASTEXITCODE -ne 0) { throw 'Falha ao gerar instalador.' }
  New-Item -ItemType Directory -Path 'dist\LaboratorioEsoterico\runtime' -Force | Out-Null
  Copy-Item 'instalador\deps\MicrosoftEdgeWebView2RuntimeInstallerX64.exe','instalador\deps\MicrosoftEdgeWebview2Setup.exe' 'dist\LaboratorioEsoterico\runtime' -Force
}
Compress-Archive -Path 'dist\LaboratorioEsoterico\*' -DestinationPath 'dist\LaboratorioEsoterico-portatil-win-x64.zip' -Force
Get-ChildItem dist -File | Where-Object {$_.Extension -in '.exe','.zip'} | Get-FileHash -Algorithm SHA256 | ForEach-Object { "$($_.Hash.ToLower())  $([IO.Path]::GetFileName($_.Path))" } | Set-Content -Encoding ascii 'dist\SHA256SUMS.txt'
