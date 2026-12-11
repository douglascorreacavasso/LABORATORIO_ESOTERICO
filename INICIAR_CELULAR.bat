@echo off
setlocal
cd /d "%~dp0"
if exist "LaboratorioEsoterico.exe" (start "" "LaboratorioEsoterico.exe" --celular & exit /b)
if exist "dist\LaboratorioEsoterico\LaboratorioEsoterico.exe" (start "" "dist\LaboratorioEsoterico\LaboratorioEsoterico.exe" --celular & exit /b)
echo Compile o executavel ou use o instalador em Releases. No programa: Instrucao, Usar no celular.
pause
