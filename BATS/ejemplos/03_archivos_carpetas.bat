@echo off
chcp 65001 >nul
setlocal EnableExtensions EnableDelayedExpansion
title 03 - Archivos y carpetas

echo ==========================================
echo   03 - MANEJO DE ARCHIVOS Y CARPETAS
echo ==========================================
echo.

:: Trabajar en carpeta temporal segura
set "BASE=%TEMP%\DemoBAT_Archivos"
if exist "%BASE%" rmdir /S /Q "%BASE%"
mkdir "%BASE%"
mkdir "%BASE%\docs"
mkdir "%BASE%\backup"

echo [1] Creando archivos...
echo Linea 1 - Hola BAT> "%BASE%\docs\nota.txt"
echo Linea 2 - Manejo de archivos>> "%BASE%\docs\nota.txt"
echo Linea 3 - ERROR de ejemplo>> "%BASE%\docs\nota.txt"

echo [2] Copiando archivo...
copy "%BASE%\docs\nota.txt" "%BASE%\backup\nota_copia.txt" >nul

echo [3] Renombrando/moviendo...
move "%BASE%\backup\nota_copia.txt" "%BASE%\backup\nota_renombrada.txt" >nul

echo [4] Listando estructura...
tree /F "%BASE%"

echo.
echo [5] Buscando texto 'ERROR' con findstr...
findstr /N /I "ERROR" "%BASE%\docs\nota.txt"

echo.
echo [6] Atributos del archivo...
attrib "%BASE%\docs\nota.txt"

echo.
echo [7] Limpieza (borrando demo temporal)...
rmdir /S /Q "%BASE%"
if not exist "%BASE%" echo Carpeta demo eliminada correctamente.

echo.
echo Demo completada en entorno temporal seguro.
pause
endlocal
exit /b 0
