@echo off
chcp 65001 >nul
setlocal EnableExtensions
title 04 - Red local e Internet

echo ==========================================
echo   04 - RED LOCAL E INTERNET (DIAGNOSTICO)
echo ==========================================
echo Uso: solo en equipos/redes propias o autorizadas.
echo.

set "LOG=%TEMP%\demo_red_bat.txt"
echo Diagnostico de red - %date% %time% > "%LOG%"
echo Equipo: %COMPUTERNAME% Usuario: %USERNAME% >> "%LOG%"
echo. >> "%LOG%"

echo [1] Configuracion IP (resumen)...
echo --- IPCONFIG --- >> "%LOG%"
ipconfig | findstr /R /C:"IPv4" /C:"Puerta de enlace" /C:"Gateway" /C:"DNS" >> "%LOG%" 2>&1

echo [2] Ping a localhost...
ping -n 2 127.0.0.1 >nul && echo   Localhost: OK || echo   Localhost: FALLO

echo [3] Ping a DNS publico (8.8.8.8)...
ping -n 2 8.8.8.8 >nul && (echo   Internet/IP: OK) || (echo   Internet/IP: FALLO)

echo [4] Resolucion DNS (example.com)...
nslookup example.com >nul 2>&1 && (echo   DNS: OK) || (echo   DNS: FALLO)

echo [5] Prueba HTTP con PowerShell (example.com)...
powershell -NoProfile -Command "try { $r=Invoke-WebRequest -Uri 'https://example.com' -UseBasicParsing -TimeoutSec 10; Write-Output ('  HTTP: ' + $r.StatusCode) } catch { Write-Output ('  HTTP: ERROR ' + $_.Exception.Message) }"

echo.
echo [6] Guardando detalles en log...
echo --- NETSTAT (resumen) --- >> "%LOG%"
netstat -ano | findstr /C:"LISTENING" >> "%LOG%" 2>&1
echo --- ROUTE --- >> "%LOG%"
route print >> "%LOG%" 2>&1

echo Log generado: %LOG%
echo.
echo Nota: para un diagnostico completo, revisa tambien ipconfig /all y tracert.
pause
endlocal
exit /b 0
