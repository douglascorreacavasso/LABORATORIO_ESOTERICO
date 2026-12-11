param([switch]$SkipInstaller)
$ErrorActionPreference = 'Stop'
Set-Location (Split-Path $PSScriptRoot -Parent)
if (-not $IsWindows -and $env:OS -ne 'Windows_NT') { throw 'Compile este pacote em Windows x64.' }
$py = if (Test-Path '.venv\Scripts\python.exe') { '.venv\Scripts\python.exe' } else { 'python' }
& $py -m pip install -r requirements-build.txt
if ($LASTEXITCODE) { throw 'Falha nas dependências' }
& $py -m PyInstaller --noconfirm --clean --windowed --onedir --name LaboratorioEsoterico --icon assets/laboratorio.ico --collect-all webview --add-data 'web;web' --add-data 'DADOS;DADOS' --add-data 'assets;assets' --add-data 'MANUAL_LABORATORIO_ESOTERICO.docx;.' --add-data 'lab/conferir_mcr.py;lab' main.py
if ($LASTEXITCODE) { throw 'Falha no empacotamento' }
$exe = (Resolve-Path 'dist\LaboratorioEsoterico\LaboratorioEsoterico.exe').Path
$report = Join-Path (Get-Location) 'dist\autoteste-portatil.json'
$proc = Start-Process -FilePath $exe -ArgumentList @('--self-test', ('"'+$report+'"')) -Wait -PassThru
if ($proc.ExitCode -ne 0 -or -not (Test-Path $report) -or -not ((Get-Content $report -Raw | ConvertFrom-Json).ok)) { throw 'Autoteste do executável falhou' }
Compress-Archive -Path 'dist\LaboratorioEsoterico\*' -DestinationPath 'dist\LaboratorioEsoterico-portatil-win-x64.zip' -Force
if (-not $SkipInstaller) {
  $iscc = "${env:ProgramFiles(x86)}\Inno Setup 6\ISCC.exe"
  if (-not (Test-Path $iscc)) { throw 'Instale Inno Setup 6 antes de compilar o instalador.' }
  New-Item -ItemType Directory -Path 'instalador\deps' -Force | Out-Null
  if (-not (Test-Path 'instalador\deps\MicrosoftEdgeWebview2Setup.exe')) {
    Invoke-WebRequest -Uri 'https://go.microsoft.com/fwlink/p/?LinkId=2124703' -OutFile 'instalador\deps\MicrosoftEdgeWebview2Setup.exe'
  }
  $sig = Get-AuthenticodeSignature 'instalador\deps\MicrosoftEdgeWebview2Setup.exe'
  if ($sig.Status -ne 'Valid' -or $sig.SignerCertificate.Subject -notmatch 'Microsoft') { throw 'Bootstrapper WebView2 sem assinatura Microsoft válida.' }
  & $iscc 'instalador\LaboratorioEsoterico.iss'
  if ($LASTEXITCODE) { throw 'Falha no instalador' }
}
Get-ChildItem dist -File | Where-Object {$_.Extension -in '.exe','.zip'} | Get-FileHash -Algorithm SHA256 | ForEach-Object { "$($_.Hash.ToLower())  $([IO.Path]::GetFileName($_.Path))" } | Set-Content -Encoding ascii 'dist\SHA256SUMS.txt'
