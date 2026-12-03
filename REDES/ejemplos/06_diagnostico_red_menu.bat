@echo off
setlocal EnableExtensions
chcp 65001 >nul
REM Menú simple de diagnóstico de red - Windows CMD
REM Uso autorizado solamente.

set "HOST=192.168.0.1"

:menu
cls
echo ==========================================
echo   MENU DIAGNOSTICO DE RED (Batch)
echo ==========================================
echo Host actual: %HOST%
echo.
echo 1. Cambiar host/IP
echo 2. ipconfig /all
echo 3. ping
echo 4. tracert
echo 5. nslookup
echo 6. arp -a
echo 7. route print
echo 8. netstat -ano
echo 9. Test puerto 445 con PowerShell
echo 0. Salir
echo.
set /p op=Selecciona opcion: 

if "%op%"=="1" goto cambiar
if "%op%"=="2" ipconfig /all & pause & goto menu
if "%op%"=="3" ping -n 4 %HOST% & pause & goto menu
if "%op%"=="4" tracert %HOST% & pause & goto menu
if "%op%"=="5" nslookup %HOST% & pause & goto menu
if "%op%"=="6" arp -a & pause & goto menu
if "%op%"=="7" route print & pause & goto menu
if "%op%"=="8" netstat -ano & pause & goto menu
if "%op%"=="9" powershell -Command "Test-NetConnection -ComputerName '%HOST%' -Port 445 | Format-List" & pause & goto menu
if "%op%"=="0" goto fin
echo Opcion invalida.
pause
goto menu

:cambiar
set /p HOST=Nuevo host o IP: 
goto menu

:fin
endlocal
echo Fin.
