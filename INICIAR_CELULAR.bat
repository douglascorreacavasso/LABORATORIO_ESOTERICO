@echo off
setlocal
cd /d "%~dp0"
if exist "LaboratorioEsoterico.exe" (start "" "LaboratorioEsoterico.exe" --celular & exit /b)
if exist "dist\LaboratorioEsoterico\LaboratorioEsoterico.exe" (start "" "dist\LaboratorioEsoterico\LaboratorioEsoterico.exe" --celular & exit /b)
if exist "%LOCALAPPDATA%\Programs\LaboratorioEsoterico\LaboratorioEsoterico.exe" (start "" "%LOCALAPPDATA%\Programs\LaboratorioEsoterico\LaboratorioEsoterico.exe" --celular & exit /b)
echo Nenhum executavel local encontrado. Consulte README.md.
echo Se o programa ja estiver aberto, use Celular no cabecalho.
pause
