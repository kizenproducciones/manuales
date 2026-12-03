@echo off
chcp 65001 >nul
setlocal EnableDelayedExpansion

echo ==========================================
echo   DIAGNOSTICO BASICO DE HARDWARE - WINDOWS
echo ==========================================
echo Fecha: %date% %time%
echo Equipo: %COMPUTERNAME%
echo Usuario: %USERNAME%
echo.

echo [1] Sistema operativo y equipo
systeminfo | findstr /B /C:"Nombre del sistema operativo" /C:"OS Name" /C:"Versi" /C:"Tipo de sistema" /C:"System Type" /C:"Fabricante del sistema" /C:"System Manufacturer" /C:"Modelo del sistema" /C:"System Model" /C:"Memoria f" /C:"Total Physical Memory"
echo.

echo [2] CPU
wmic cpu get Name,NumberOfCores,NumberOfLogicalProcessors,MaxClockSpeed /format:list
echo.

echo [3] Memoria RAM (módulos)
wmic memorychip get BankLabel,Capacity,Speed,Manufacturer,PartNumber /format:list
echo.

echo [4] Discos
wmic diskdrive get Model,Size,MediaType,InterfaceType,SerialNumber /format:list
echo.

echo [5] Unidades lógicas
wmic logicaldisk get Name,FileSystem,Size,FreeSpace,VolumeName /format:list
echo.

echo [6] Tarjetas de video
wmic path win32_videocontroller get Name,AdapterRAM,DriverVersion /format:list
echo.

echo [7] Red
ipconfig /all
echo.

echo [8] Salud de disco (requiere admin para reparación; aquí solo consulta)
echo Ejecutando: chkdsk (modo lectura, puede tardar en algunos discos)
chkdsk C:
echo.

echo [9] Integridad de archivos del sistema (requiere admin)
echo Ejecutar manualmente si es necesario: sfc /scannow
echo Ejecutar manualmente si es necesario: DISM /Online /Cleanup-Image /RestoreHealth
echo.

echo [10] Eventos recientes del sistema (últimos 20)
wevtutil qe System /c:20 /f:text /rd:true
echo.

echo Diagnostico finalizado.
pause
endlocal