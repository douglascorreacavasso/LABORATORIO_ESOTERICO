@echo off
setlocal
cd /d "%~dp0"
if exist "LaboratorioEsoterico.exe" (start "" "LaboratorioEsoterico.exe" & exit /b)
if exist "dist\LaboratorioEsoterico\LaboratorioEsoterico.exe" (start "" "dist\LaboratorioEsoterico\LaboratorioEsoterico.exe" & exit /b)
echo O executavel ainda nao foi compilado. Consulte README.md ou baixe o instalador na aba Releases do GitHub.
pause
