@echo off
chcp 65001 >nul
setlocal EnableExtensions EnableDelayedExpansion
title 05 - Menu avanzado BAT

:: Log en carpeta del script
set "LOG=%~dp0demo_avanzado.log"
echo [%date% %time%] Inicio > "%LOG%"

:menu
cls
echo ==========================================
echo   05 - MENU AVANZADO (BAT + POWERSHELL)
echo ==========================================
echo Log: %LOG%
echo.
echo 1. Mostrar info del sistema
echo 2. Crear carpeta demo en %%TEMP%%
echo 3. Listar archivos .bat en esta carpeta
echo 4. Verificar conectividad Internet (ping 8.8.8.8)
echo 5. Consultar fecha con PowerShell
echo 6. Verificar si es Administrador
echo 0. Salir
echo.
set /p "OP=Selecciona opcion: "

if "%OP%"=="1" goto info
if "%OP%"=="2" goto demo
if "%OP%"=="3" goto listar
if "%OP%"=="4" goto red
if "%OP%"=="5" goto psfecha
if "%OP%"=="6" goto admin
if "%OP%"=="0" goto fin

echo Opcion invalida.
echo [%date% %time%] Opcion invalida: %OP% >> "%LOG%"
pause
goto menu

:info
echo --- INFO SISTEMA --- >> "%LOG%"
echo Equipo: %COMPUTERNAME%  Usuario: %USERNAME%
systeminfo | findstr /B /C:"Nombre del sistema operativo" /C:"OS Name" /C:"Versi" /C:"OS Version"
echo [%date% %time%] Info mostrada >> "%LOG%"
pause
goto menu

:demo
set "DEMO=%TEMP%\DemoBAT_Menu"
if not exist "%DEMO%" mkdir "%DEMO%"
echo Archivo demo > "%DEMO%\demo.txt"
echo Carpeta creada: %DEMO%
echo [%date% %time%] Demo creada en %DEMO% >> "%LOG%"
pause
goto menu

:listar
echo Archivos .bat en %~dp0:
dir /b "%~dp0*.bat"
echo [%date% %time%] Listado BAT >> "%LOG%"
pause
goto menu

:red
ping -n 2 8.8.8.8 >nul
if errorlevel 1 (
  echo Sin conectividad.
  echo [%date% %time%] Ping 8.8.8.8 FALLO >> "%LOG%"
) else (
  echo Conectividad OK.
  echo [%date% %time%] Ping 8.8.8.8 OK >> "%LOG%"
)
pause
goto menu

:psfecha
powershell -NoProfile -Command "Get-Date -Format 'yyyy-MM-dd HH:mm:ss'"
echo [%date% %time%] Consulta PowerShell Get-Date >> "%LOG%"
pause
goto menu

:admin
net session >nul 2>&1
if %errorlevel%==0 (
  echo Ejecutando como Administrador.
  echo [%date% %time%] Admin=SI >> "%LOG%"
) else (
  echo NO ejecutando como Administrador.
  echo [%date% %time%] Admin=NO >> "%LOG%"
)
pause
goto menu

:fin
echo [%date% %time%] Fin >> "%LOG%"
endlocal
exit /b 0
