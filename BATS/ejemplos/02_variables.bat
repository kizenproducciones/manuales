@echo off
chcp 65001 >nul
setlocal EnableExtensions EnableDelayedExpansion
title 02 - Variables y entrada

echo ==========================================
echo   02 - VARIABLES, ENTRADA Y ENTORNO
echo ==========================================
echo.

:: Variable fija
set "CURSO=Batch/CMD"
echo Curso: %CURSO%

:: Entrada de usuario
set /p "NOMBRE=Ingresa tu nombre (Enter para 'Invitado'): "
if "%NOMBRE%"=="" set "NOMBRE=Invitado"
echo Hola, %NOMBRE%!

:: Argumentos
echo.
echo Argumento 0 (script): %~nx0
echo Argumento 1: %~1
echo Todos los argumentos: %*

:: Aritmetica
set /a A=5
set /a B=3
set /a SUMA=A+B
echo.
echo Aritmetica: %A% + %B% = %SUMA%

:: Expansion retardada en bucle
echo.
echo Contando con expansion retardada:
set CONT=0
for %%X in (alpha beta gamma) do (
  set /a CONT+=1
  echo   !CONT!. %%X
)

echo.
echo ERRORLEVEL del ultimo comando: %ERRORLEVEL%
pause
endlocal
exit /b 0
