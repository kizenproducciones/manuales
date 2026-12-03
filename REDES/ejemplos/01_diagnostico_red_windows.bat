@echo off
setlocal enabledelayedexpansion
chcp 65001 >nul

REM Diagnóstico de red Windows - uso en equipos propios/autorizados.
REM Basado en patrón de reporte observado en materiales de laboratorio.

for /f "tokens=2 delims==" %%I in ('wmic os get localdatetime /value') do set datetime=%%I
set REPORTE=Reporte_Red_%datetime:~0,8%_%datetime:~8,6%.txt

echo ========================================= > "%REPORTE%"
echo REPORTE DE DIAGNOSTICO DE RED >> "%REPORTE%"
echo Fecha: %date% %time% >> "%REPORTE%"
echo Equipo: %COMPUTERNAME% >> "%REPORTE%"
echo Usuario: %USERNAME% >> "%REPORTE%"
echo ========================================= >> "%REPORTE%"
echo. >> "%REPORTE%"

echo [1] CONFIGURACION IP >> "%REPORTE%"
ipconfig /all >> "%REPORTE%" 2>&1
echo. >> "%REPORTE%"

echo [2] TABLA ARP >> "%REPORTE%"
arp -a >> "%REPORTE%" 2>&1
echo. >> "%REPORTE%"

echo [3] TABLA DE RUTAS >> "%REPORTE%"
route print >> "%REPORTE%" 2>&1
echo. >> "%REPORTE%"

echo [4] CONEXIONES Y PUERTOS >> "%REPORTE%"
netstat -ano >> "%REPORTE%" 2>&1
echo. >> "%REPORTE%"

echo [5] DNS CACHE >> "%REPORTE%"
ipconfig /displaydns >> "%REPORTE%" 2>&1
echo. >> "%REPORTE%"

echo [6] PRUEBAS DE CONECTIVIDAD >> "%REPORTE%"
echo --- Gateway (ajustar si aplica) --- >> "%REPORTE%"
ping -n 2 192.168.0.1 >> "%REPORTE%" 2>&1
echo --- DNS publico --- >> "%REPORTE%"
ping -n 2 8.8.8.8 >> "%REPORTE%" 2>&1
echo --- Resolucion DNS --- >> "%REPORTE%"
nslookup google.com >> "%REPORTE%" 2>&1
echo. >> "%REPORTE%"

echo [7] SERVICIOS/COMPARTICION >> "%REPORTE%"
net share >> "%REPORTE%" 2>&1
sc query LanmanServer >> "%REPORTE%" 2>&1
sc query Dnscache >> "%REPORTE%" 2>&1
echo. >> "%REPORTE%"

echo [8] FIREWALL SMB (PowerShell) >> "%REPORTE%"
powershell -Command "Get-NetFirewallRule | Where-Object {$_.DisplayName -like '*SMB*'} | Select-Object DisplayName,Enabled,Direction,Action | Format-Table -AutoSize" >> "%REPORTE%" 2>&1
echo. >> "%REPORTE%"

echo Reporte generado: %REPORTE%
echo Ubicacion: %CD%\%REPORTE%
endlocal
