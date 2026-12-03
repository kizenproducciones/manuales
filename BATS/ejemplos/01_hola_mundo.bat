@echo off
chcp 65001 >nul
title 01 - Hola Mundo BAT
setlocal

echo ==========================================
echo   01 - HOLA MUNDO BAT
echo ==========================================
echo Hola, mundo desde un script BAT.
echo.
echo Fecha: %date%
echo Hora:  %time%
echo Usuario: %USERNAME%
echo Equipo:  %COMPUTERNAME%
echo Directorio actual: %CD%
echo Carpeta del script: %~dp0
echo.
echo Consejo: ejecuta desde PowerShell con .\01_hola_mundo.bat
echo          o con cmd /c .\01_hola_mundo.bat
echo.
pause
endlocal
exit /b 0
