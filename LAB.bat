@echo off
setlocal
cd /d "%~dp0"
if exist "LaboratorioEsoterico.exe" (start "" "LaboratorioEsoterico.exe" & exit /b)
if exist "dist\LaboratorioEsoterico\LaboratorioEsoterico.exe" (start "" "dist\LaboratorioEsoterico\LaboratorioEsoterico.exe" & exit /b)
if exist "%LOCALAPPDATA%\Programs\LaboratorioEsoterico\LaboratorioEsoterico.exe" (start "" "%LOCALAPPDATA%\Programs\LaboratorioEsoterico\LaboratorioEsoterico.exe" & exit /b)
echo Este repositorio contem fontes. Nenhum instalador homologado foi disponibilizado.
echo Consulte o estado de homologacao no index.html ou README.md.
pause
