@echo off
setlocal EnableExtensions
chcp 65001 >nul

REM Plantilla de reporte de diagnóstico técnico (Windows)
REM Uso: capturar evidencia antes de hacer cambios.

for /f "tokens=2 delims==" %%I in ('wmic os get localdatetime /value') do set dt=%%I
set REPORTE=Reporte_Diagnostico_%dt:~0,8%_%dt:~8,6%.txt

echo =============================================== > "%REPORTE%"
echo REPORTE DE DIAGNOSTICO TECNICO >> "%REPORTE%"
echo Fecha: %date% %time% >> "%REPORTE%"
echo Equipo: %COMPUTERNAME%  Usuario: %USERNAME% >> "%REPORTE%"
echo =============================================== >> "%REPORTE%"
echo. >> "%REPORTE%"

echo [1] SISTEMA >> "%REPORTE%"
systeminfo | findstr /C:"Nombre de host" /C:"Nombre del sistema operativo" /C:"Versi" /C:"Tipo de sistema" >> "%REPORTE%" 2>&1
echo. >> "%REPORTE%"

echo [2] RED >> "%REPORTE%"
ipconfig /all >> "%REPORTE%" 2>&1
echo. >> "%REPORTE%"
ping -n 2 8.8.8.8 >> "%REPORTE%" 2>&1
echo. >> "%REPORTE%"

echo [3] PROCESOS Y SERVICIOS (resumen) >> "%REPORTE%"
tasklist | findstr /I "python node java sql chrome code" >> "%REPORTE%" 2>&1
echo. >> "%REPORTE%"
sc query state= all | findstr /I "SERVICE_NAME STATE" | findstr /I "RUNNING" >> "%REPORTE%" 2>&1
echo. >> "%REPORTE%"

echo [4] DISCOS >> "%REPORTE%"
wmic logicaldisk get Name,Size,FreeSpace,FileSystem >> "%REPORTE%" 2>&1
echo. >> "%REPORTE%"

echo [5] OBSERVACIONES (completar manualmente) >> "%REPORTE%"
echo Sintoma: >> "%REPORTE%"
echo Evidencia: >> "%REPORTE%"
echo Hipotesis: >> "%REPORTE%"
echo Accion recomendada: >> "%REPORTE%"

echo Reporte generado: %REPORTE%
endlocal
