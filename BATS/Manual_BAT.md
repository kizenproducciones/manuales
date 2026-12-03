# Manual Completo de Comandos BAT Ejecutables con PowerShell

> **Descripción:** Guía profesional y paso a paso para aprender Batch (`.bat` / `.cmd`) en Windows, ejecutarlo desde CMD y PowerShell, automatizar manejo de archivos/carpetas, diagnosticar red local e Internet, y aplicar técnicas avanzadas factibles con equivalentes en Python.

> **Metadatos**
> - **Versión:** 1.1
> - **Fecha:** 2026-12-03
> - **Estado:** Vigente
> - **Origen de datos:** `\\192.168.0.10\server-pen\ARCHIVOS-LAB\ESTUDIOS`
> - **Fuentes específicas revisadas:**
>   - `\\192.168.0.10\server-pen\ARCHIVOS-LAB\ESTUDIOS\03_LAB_TECNICO\Estudios_Linux_Windows_Redes_y_Scripts\RED-LAB-EST\AplicacioneBat\*.bat`
>   - `C:\desarrollo\SINTESIS\REDES\ejemplos\01_diagnostico_red_windows.bat`
>   - `C:\desarrollo\SINTESIS\REDES\ejemplos\06_diagnostico_red_menu.bat`
>   - Patrones locales de apoyo en `SINTESIS/HARDWARE/ejemplos` y `SINTESIS/GIT/ejemplos`

## Ficha del documento

| Campo | Detalle |
|---|---|
| **Audiencia** | Estudiantes, soporte técnico, administradores junior y usuarios que automatizan tareas en Windows |
| **Alcance** | CMD/Batch, ejecución desde PowerShell, sintaxis, variables, control de flujo, archivos/carpetas, red local, Internet, automatización avanzada factible, interop con PowerShell y Python |
| **Prerrequisitos** | Windows 10/11, acceso a CMD/PowerShell, permisos básicos de usuario; algunos comandos avanzados requieren Administrador |
| **Cómo usar este manual** | Seguir en orden para aprender desde cero; usar los ejemplos en `./ejemplos/` y adaptarlos en entorno de prueba antes de producción |

## Índice

1. [Qué es BAT/CMD y cómo se ejecuta](#1-qué-es-batcmd-y-cómo-se-ejecuta)
2. [Ejecutar BAT desde PowerShell y CMD](#2-ejecutar-bat-desde-powershell-y-cmd)
3. [Primer script: paso a paso](#3-primer-script-paso-a-paso)
4. [Sintaxis básica](#4-sintaxis-básica)
5. [Variables, entrada y entorno](#5-variables-entrada-y-entorno)
6. [Condicionales y control de flujo](#6-condicionales-y-control-de-flujo)
7. [Bucles y procesamiento](#7-bucles-y-procesamiento)
8. [Manejo de archivos](#8-manejo-de-archivos)
9. [Manejo de carpetas](#9-manejo-de-carpetas)
10. [Red local: diagnóstico y conectividad](#10-red-local-diagnóstico-y-conectividad)
11. [Conexión a Internet: pruebas y descarga](#11-conexión-a-internet-pruebas-y-descarga)
12. [Avanzado factible](#12-avanzado-factible)
13. [Integración con PowerShell](#13-integración-con-powershell)
14. [Equivalentes y automatización con Python](#14-equivalentes-y-automatización-con-python)
15. [Buenas prácticas, seguridad y troubleshooting](#15-buenas-prácticas-seguridad-y-troubleshooting)
16. [Chuleta rápida](#16-chuleta-rápida)
17. [Control de cambios](#17-control-de-cambios)

---

## 1. Qué es BAT/CMD y cómo se ejecuta

![Infografía: ejecución y flujo BAT/CMD](./img/infografia_bat_flujo.svg)

*Infografía didáctica: ejecución de BAT en CMD/PowerShell y flujo básico de un script.*

### 1.1 Definición

- **CMD (`cmd.exe`)**: intérprete de comandos tradicional de Windows.
- **Batch (`.bat`, `.cmd`)**: archivo de texto con comandos que CMD ejecuta secuencialmente.
- **PowerShell (`powershell.exe` / `pwsh`)**: shell y lenguaje más moderno de Windows. Puede **ejecutar scripts BAT**, pero el BAT se interpreta por **CMD**, no por el motor de PowerShell.

> **Regla clave:** un archivo `.bat` se ejecuta en `cmd.exe`. Desde PowerShell lo invocas, pero su sintaxis sigue siendo Batch.

### 1.2 Cuándo usar BAT

| Usar BAT cuando | Preferir PowerShell/Python cuando |
|---|---|
| Tareas simples y compatibles con CMD | Necesitas objetos, APIs ricas, JSON complejo, manejo avanzado de errores |
| Automatización rápida en equipos Windows legacy | Quieres código más mantenible y multiplataforma |
| Wrappers para comandos existentes (`ipconfig`, `robocopy`) | Requieres lógica compleja, parsing robusto o librerías |

### 1.3 Extensiones y codificación

- `.bat` / `.cmd`: scripts de CMD.
- Guardar preferentemente en **UTF-8** o ANSI según necesidad; para consola Windows moderna, `chcp 65001 >nul` ayuda con UTF-8.
- Evitar caracteres especiales en nombres de archivos al comenzar.

### 1.4 Caso guía del manual

A lo largo del manual, piensa en un caso práctico: **script de respaldo y diagnóstico**. Este script típico debe:

- Definir rutas con `%~dp0` o variables claras.
- Validar existencia de carpetas/archivos antes de copiar o borrar.
- Capturar evidencia de red con `ipconfig`, `ping`, `nslookup`.
- Guardar un log con timestamp.
- Delegar a PowerShell/Python cuando necesite JSON, HTTP avanzado o lógica compleja.

---

## 2. Ejecutar BAT desde PowerShell y CMD

### 2.1 Desde CMD

```bat
REM Ubicarse en la carpeta
cd /d C:\desarrollo\SINTESIS\BATS\ejemplos

REM Ejecutar
01_hola_mundo.bat

REM O explícitamente
call 01_hola_mundo.bat
```

### 2.2 Desde PowerShell

```powershell
# Ubicarse en la carpeta
Set-Location C:\desarrollo\SINTESIS\BATS\ejemplos

# Ejecutar en el directorio actual (PowerShell requiere .\)
.\01_hola_mundo.bat

# Ejecutar mediante CMD explícitamente
cmd /c .\01_hola_mundo.bat

# Ejecutar y mantener la ventana de CMD abierta (útil para depurar)
cmd /k .\01_hola_mundo.bat
```

### 2.3 Diferencias prácticas

| Acción | CMD | PowerShell |
|---|---|---|
| Ejecutar script en carpeta actual | `script.bat` | `.\script.bat` |
| Llamar otro batch y volver | `call otro.bat` | `cmd /c call otro.bat` o `.\otro.bat` |
| Variables | `%VAR%` | `$env:VAR` / `$var` (distinto lenguaje) |
| Encadenar comandos | `&&`, `||`, `&` | `;`, y operadores propios en PowerShell; `&&/||` funcionan en versiones modernas, pero no confundir sintaxis |

> **Consejo:** si un BAT falla al hacer doble clic, ejecútalo desde `cmd /k script.bat` o desde PowerShell con `cmd /k` para ver el error.

---

## 3. Primer script: paso a paso

### Paso 1: Crear archivo

Crea `01_hola_mundo.bat` con este contenido:

```bat
@echo off
chcp 65001 >nul
title Mi primer script BAT

echo Hola, mundo BAT
echo Fecha: %date%
echo Hora: %time%
echo Usuario: %USERNAME%
echo Equipo: %COMPUTERNAME%
pause
```

### Paso 2: Ejecutar

- **CMD:** `01_hola_mundo.bat`
- **PowerShell:** `.\01_hola_mundo.bat`

### Paso 3: Entender línea por línea

| Línea | Función |
|---|---|
| `@echo off` | Oculta el eco de comandos; `@` oculta esa propia línea |
| `chcp 65001 >nul` | Cambia página de código a UTF-8 y oculta salida |
| `title ...` | Cambia título de ventana |
| `echo ...` | Imprime texto |
| `%date%`, `%time%` | Variables de entorno dinámicas |
| `pause` | Espera una tecla |

Ejemplo: [`ejemplos/01_hola_mundo.bat`](./ejemplos/01_hola_mundo.bat) y [`ejemplos/01_hola_mundo.py`](./ejemplos/01_hola_mundo.py).

---

## 4. Sintaxis básica

### 4.1 Comentarios

```bat
REM Esto es un comentario
:: Esto también es un comentario (etiqueta especial, evitar dentro de bloques complejos)
```

### 4.2 Eco y salida

```bat
@echo off
echo Texto normal
echo.                  REM línea en blanco
echo Ruta actual: %CD%
```

### 4.3 Redirección y tuberías

```bat
echo Hola > archivo.txt      REM sobrescribe
echo Mundo >> archivo.txt    REM agrega
dir > listado.txt 2>&1        REM stdout+stderr a archivo
type archivo.txt | find "Hola"
```

| Operador | Significado |
|---|---|
| `>` | Redirige salida (sobrescribe) |
| `>>` | Redirige salida (anexa) |
| `2>&1` | Envía errores al mismo destino que salida estándar |
| `|` | Pasa salida de un comando a otro |
| `<` | Entrada desde archivo (menos común en BAT básico) |

### 4.4 Códigos de salida

```bat
dir archivo_que_no_existe.txt >nul 2>&1
echo Codigo: %ERRORLEVEL%

ping -n 1 127.0.0.1 >nul
if %ERRORLEVEL%==0 echo OK
```

- `0`: normalmente éxito.
- distinto de `0`: error o condición no cumplida.

### 4.5 Ayuda de comandos

```bat
dir /?
copy /?
robocopy /?
for /?
if /?
set /?
```

---

## 5. Variables, entrada y entorno

![Variables y expansión en BAT](./img/variables_expansion.svg)

*Cómo leer el diagrama: compara la asignación normal, el problema de expansión en bloques y la solución con `EnableDelayedExpansion`/`!VAR!`.*

- **Para qué sirve:** entender cómo BAT almacena y expande valores.
- **Cuándo usarlo:** al escribir scripts con entrada, bucles, contadores o argumentos.
- **Error común:** usar `%VAR%` dentro de un `for` o bloque y esperar que cambie; se debe usar `!VAR!`.

### 5.1 Variables normales

```bat
@echo off
set NOMBRE=Jorge
set RUTA=C:\Temp
echo Hola %NOMBRE%
echo Ruta: %RUTA%
```

### 5.2 Entrada del usuario

```bat
@echo off
set /p NOMBRE=Ingresa tu nombre: 
echo Hola %NOMBRE%
```

### 5.3 Variables de entorno comunes

| Variable | Descripción |
|---|---|
| `%USERNAME%` | Usuario actual |
| `%COMPUTERNAME%` | Nombre del equipo |
| `%USERPROFILE%` | Perfil del usuario |
| `%TEMP%` / `%TMP%` | Carpeta temporal |
| `%CD%` | Directorio actual |
| `%DATE%` / `%TIME%` | Fecha/hora |
| `%ERRORLEVEL%` | Código de salida del último comando |
| `%~dp0` | Carpeta del script (con backslash final) |

### 5.4 Expansión retardada

Cuando modificas una variable dentro de un bloque `(...)` o `for`, usa `enabledelayedexpansion` y `!VAR!`.

```bat
@echo off
setlocal EnableDelayedExpansion
set CONTADOR=0
for %%i in (A B C) do (
  set /a CONTADOR+=1
  echo !CONTADOR! - %%i
)
endlocal
```

### 5.5 Argumentos del script

```bat
@echo off
echo Arg0 script: %0
echo Arg1: %1
echo Arg2: %2
echo Todos: %*
```

Ejecutar: `script.bat valor1 valor2`

Ejemplo: [`ejemplos/02_variables.bat`](./ejemplos/02_variables.bat).

---

## 6. Condicionales y control de flujo

![Control de flujo en BAT](./img/control_flujo.svg)

*Cómo leer el diagrama: elige IF/ELSE para condiciones, ERRORLEVEL para resultado de comandos, CALL para reutilizar lógica y GOTO solo para menús simples controlados.*

- **Para qué sirve:** tomar decisiones y controlar el recorrido del script.
- **Cuándo usarlo:** en validaciones, menús, manejo de errores y flujos de automatización.
- **Error común:** confundir `if errorlevel 1` (>=1) con igualdad exacta, o crear menús con GOTO sin validación.

### 6.1 IF básico

```bat
@echo off
set /p EDAD=Edad: 
if %EDAD% GEQ 18 (
  echo Mayor de edad
) else (
  echo Menor de edad
)
```

Comparadores numéricos: `EQU`, `NEQ`, `LSS`, `LEQ`, `GTR`, `GEQ`.  
Para texto: `==`, `not ==`, con `/I` para ignorar mayúsculas.

```bat
if /I "%RESP%"=="S" echo Aceptado
```

### 6.2 Existencia de archivos/carpetas

```bat
if exist "C:\Temp\archivo.txt" echo Existe archivo
if not exist "C:\Temp" mkdir "C:\Temp"
if exist "C:\Temp\" echo Existe carpeta (termina en backslash)
```

### 6.3 ERRORLEVEL

```bat
ping -n 1 8.8.8.8 >nul
if errorlevel 1 (
  echo Sin conectividad
) else (
  echo Conectividad OK
)
```

> `if errorlevel 1` significa "si ERRORLEVEL es >= 1". Para igualdad exacta: `if %ERRORLEVEL%==0`.

### 6.4 Etiquetas y GOTO (menús)

```bat
:menu
echo 1. Opcion
echo 0. Salir
set /p OP=Opcion: 
if "%OP%"=="1" goto opcion1
if "%OP%"=="0" goto fin
goto menu

:opcion1
echo Hiciste algo
pause
goto menu

:fin
exit /b 0
```

### 6.5 CALL y subrutinas

```bat
call :saludar Jorge
exit /b 0

:saludar
echo Hola %~1
exit /b 0
```

---

## 7. Bucles y procesamiento

### 7.1 FOR sobre archivos

```bat
for %%f in (*.txt) do echo %%f
```

### 7.2 FOR /R recursivo

```bat
for /R "C:\Temp" %%f in (*.log) do echo %%f
```

### 7.3 FOR /D directorios

```bat
for /D %%d in (*) do echo Carpeta: %%d
```

### 7.4 FOR /L numérico

```bat
for /L %%i in (1,1,5) do echo Iteracion %%i
```

### 7.5 FOR /F procesar salida o archivos

```bat
for /f "tokens=1,2 delims=," %%a in (datos.csv) do echo Col1=%%a Col2=%%b

for /f %%i in ('hostname') do set HOST=%%i
echo Host: %HOST%
```

> En CMD interactivo usa `%i`; dentro de BAT usa `%%i`.

---

## 8. Manejo de archivos

![Operaciones seguras de archivos y carpetas en BAT](./img/archivos_carpetas_seguridad.svg)

*Cómo leer el diagrama: verde/azul = operaciones comunes; naranja = precaución; rojo = destructivo. Valida rutas y prueba en `%TEMP%` antes de ejecutar borrados.*

- **Para qué sirve:** elegir el comando correcto para crear, copiar, mover o eliminar.
- **Cuándo usarlo:** en scripts de respaldo, organización de carpetas y limpieza.
- **Error común:** ejecutar `del`/`rmdir /S /Q` sin validar variables/rutas; puede borrar datos irrecuperables.

### 8.1 Operaciones básicas

| Tarea | Comando | Nota |
|---|---|---|
| Crear/mostrar texto | `echo texto > a.txt`, `type a.txt` | `>` sobrescribe |
| Copiar | `copy origen destino` | Archivos |
| Copiar robusto | `robocopy origen destino /E` | Carpetas, reintentos, logs |
| Mover/renombrar | `move origen destino`, `ren viejo nuevo` | También renombra |
| Eliminar | `del archivo.txt` | Cuidado, no va a Papelera |
| Ver atributos | `attrib archivo.txt` | R, A, S, H |

### 8.2 Ejemplo paso a paso seguro

```bat
@echo off
setlocal
set "BASE=%TEMP%\DemoBAT"
if not exist "%BASE%" mkdir "%BASE%"
echo Hola > "%BASE%\nota.txt"
copy "%BASE%\nota.txt" "%BASE%\nota_copia.txt" >nul
type "%BASE%\nota.txt"
dir "%BASE%"
endlocal
```

### 8.3 Búsqueda de contenido

```bat
findstr /I /C:"ERROR" log.txt
findstr /S /I /N "palabra" C:\Temp\*.txt
```

### 8.4 Robocopy (recomendado para carpetas)

```bat
robocopy "C:\Origen" "D:\Respaldo" /E /R:2 /W:2 /LOG:"%TEMP%\backup.log"
if %ERRORLEVEL% LEQ 7 echo Robocopy finalizo correctamente
```

> En Robocopy, códigos 0-7 suelen ser estados exitosos/parciales esperados; >=8 indica fallo.

Ejemplo: [`ejemplos/03_archivos_carpetas.bat`](./ejemplos/03_archivos_carpetas.bat).

---

## 9. Manejo de carpetas

### 9.1 Crear, listar, navegar

```bat
cd /d C:\Temp
mkdir Proyecto
mkdir "Proyecto\docs" "Proyecto\src"
dir /b
tree /F Proyecto
```

### 9.2 Eliminar carpetas

```bat
rmdir /S /Q "C:\Temp\Proyecto"
```

> **Advertencia:** `rmdir /S /Q` borra sin confirmación. Verificar ruta antes de ejecutar.

### 9.3 Rutas relativas y del script

```bat
cd /d "%~dp0"
mkdir "salida"
echo test > "salida\prueba.txt"
```

`%~dp0` es muy útil para que el script funcione aunque se ejecute desde otra carpeta.

### 9.4 Permisos y atributos (básico)

```bat
attrib +R archivo.txt   REM solo lectura
attrib -R archivo.txt
icacls carpeta          REM ver ACL (avanzado)
```

---

## 10. Red local: diagnóstico y conectividad

![Flujo de diagnóstico de red en BAT](./img/diagnostico_red_flujo.svg)

*Cómo leer el diagrama: diagnostica de lo cercano a lo lejano. Si falla un paso, revisa esa capa antes de avanzar a Internet o HTTP.*

- **Para qué sirve:** aislar fallas de red local, DNS, Internet o servicio.
- **Cuándo usarlo:** ante “no hay internet”, “no abre la web” o fallas de conectividad.
- **Error común:** probar solo `ping google.com`; hay que separar IP, DNS, gateway y HTTP.

### 10.1 Comandos esenciales

| Comando | Uso |
|---|---|
| `ipconfig /all` | Configuración IP, DNS, gateway, MAC |
| `ping <host>` | Conectividad ICMP |
| `arp -a` | Tabla ARP (vecinos en red local) |
| `route print` | Tabla de rutas |
| `netstat -ano` | Conexiones y puertos con PID |
| `nslookup <dominio>` | Resolución DNS |
| `tracert <host>` | Ruta hasta destino |
| `net share` | Recursos compartidos |
| `getmac /v` | MACs |

### 10.2 Diagnóstico paso a paso

```bat
@echo off
setlocal
set "LOG=%TEMP%\diag_red.txt"
echo Diagnostico de red > "%LOG%"
echo Fecha: %date% %time% >> "%LOG%"
echo. >> "%LOG%"

echo [IPCONFIG] >> "%LOG%"
ipconfig /all >> "%LOG%" 2>&1

echo [PING GATEWAY - ajustar IP] >> "%LOG%"
ping -n 2 192.168.0.1 >> "%LOG%" 2>&1

echo [DNS] >> "%LOG%"
nslookup example.com >> "%LOG%" 2>&1

echo Log generado: %LOG%
endlocal
```

### 10.3 Detectar gateway automáticamente (patrón útil)

```bat
for /f "tokens=3" %%G in ('route print ^| findstr /R /C:"0.0.0.0.*0.0.0.0"') do (
  set "GATEWAY=%%G"
  goto :gw_done
)
:gw_done
echo Gateway: %GATEWAY%
```

### 10.4 Escaneo básico de red local (factible y cuidadoso)

Solo en redes propias/autorizadas. Escanear subredes grandes puede tardar.

```bat
for /L %%i in (1,1,254) do (
  ping -n 1 -w 150 192.168.0.%%i | find "TTL=" >nul && echo Activo: 192.168.0.%%i
)
```

Ejemplo: [`ejemplos/04_red_local_internet.bat`](./ejemplos/04_red_local_internet.bat).

---

## 11. Conexión a Internet: pruebas y descarga

### 11.1 Pruebas de conectividad

```bat
ping -n 2 8.8.8.8
ping -n 2 google.com
nslookup google.com
tracert google.com
```

Interpretación rápida:

| Resultado | Posible causa |
|---|---|
| Falla IP pero no nombre | Problema de DNS |
| Falla IP pública y gateway | Problema local/red/gateway |
| Ping OK pero web falla | Puerto/HTTP/proxy/firewall/app |

### 11.2 Probar HTTP desde BAT con PowerShell

```bat
powershell -NoProfile -Command "try { (Invoke-WebRequest -Uri 'https://example.com' -UseBasicParsing -TimeoutSec 10).StatusCode } catch { $_.Exception.Message }"
```

### 11.3 Descargar archivo (método factible)

```bat
powershell -NoProfile -Command "Invoke-WebRequest -Uri 'https://example.com/archivo.txt' -OutFile '%TEMP%\archivo.txt'"
```

> Para descargas complejas/autenticadas, preferir PowerShell nativo o Python.

### 11.4 Verificar puerto TCP (vía PowerShell)

```bat
powershell -NoProfile -Command "Test-NetConnection -ComputerName 'example.com' -Port 443 | Format-List ComputerName,RemotePort,TcpTestSucceeded"
```

---

## 12. Avanzado factible

### 12.1 Plantilla robusta de script

```bat
@echo off
setlocal EnableExtensions EnableDelayedExpansion
chcp 65001 >nul
cd /d "%~dp0"

set "LOG=%~dp0salida.log"
echo [%date% %time%] Inicio > "%LOG%"

REM ... lógica ...

if errorlevel 1 (
  echo [ERROR] Algo fallo >> "%LOG%"
  exit /b 1
)

echo [OK] Fin >> "%LOG%"
endlocal
exit /b 0
```

### 12.2 Logging con timestamp

Patrón observado en la fuente (sanitizado): usar `wmic os get localdatetime` o `%date%/%time%` para nombrar reportes.

```bat
for /f "tokens=2 delims==" %%I in ('wmic os get localdatetime /value') do set datetime=%%I
set "REPORTE=Reporte_%datetime:~0,8%_%datetime:~8,6%.txt"
```

> **Nota:** `wmic` está deprecado en versiones modernas de Windows; sigue funcionando en muchos equipos, pero para futuro preferir PowerShell (`Get-Date -Format ...`).

### 12.3 Menú interactivo

Ver [`ejemplos/05_menu_avanzado.bat`](./ejemplos/05_menu_avanzado.bat). Patrón: etiqueta `:menu`, `set /p`, `if`, `goto`, `pause`.

### 12.4 Ejecución con privilegios de administrador

```bat
net session >nul 2>&1
if %errorlevel% neq 0 (
  echo Este script requiere Administrador.
  pause
  exit /b 1
)
```

### 12.5 Programación de tareas (Task Scheduler)

```bat
schtasks /create /sc daily /st 08:00 /tn "MiTareaBAT" /tr "C:\Scripts\mi_script.bat"
schtasks /query /tn "MiTareaBAT"
schtasks /delete /tn "MiTareaBAT" /f
```

### 12.6 Manejo de rutas UNC

```bat
pushd "\\servidor\compartido\carpeta"
REM ... trabajo ...
popd
```

`pushd` asigna letra temporal a rutas UNC; `popd` restaura.

### 12.7 Parseo simple de JSON/objetos: delegar

BAT es limitado para JSON. Usa PowerShell o Python:

```bat
powershell -NoProfile -Command "(Get-Content data.json | ConvertFrom-Json).nombre"
python -c "import json; print(json.load(open('data.json',encoding='utf-8'))['nombre'])"
```

### 12.8 Buen patrón para reportes

- Definir nombre de log con timestamp.
- Escribir encabezado (equipo, usuario, fecha).
- Redirigir cada sección con `>> "%LOG%" 2>&1`.
- Informar ruta final al usuario.

Este patrón está presente en los ejemplos de REDES y en scripts de laboratorio (sanitizados).

---

## 13. Integración con PowerShell

![Interoperabilidad BAT, PowerShell y Python](./img/bat_ps_python_interop.svg)

*Cómo leer el diagrama: compara fortalezas de cada herramienta y cómo llamarse entre sí. BAT orquesta, PowerShell administra Windows, Python resuelve lógica compleja.*

- **Para qué sirve:** decidir cuándo quedarse en BAT y cuándo delegar.
- **Cuándo usarlo:** al necesitar JSON, APIs, objetos Windows, parsing o lógica avanzada.
- **Error común:** forzar BAT para tareas complejas en lugar de delegar a PowerShell/Python.

### 13.1 Llamar PowerShell desde BAT

```bat
powershell -NoProfile -ExecutionPolicy Bypass -Command "Get-Date"
powershell -NoProfile -Command "Get-Process | Sort-Object WorkingSet -Descending | Select-Object -First 5 Name,Id,WorkingSet"
```

### 13.2 Llamar BAT desde PowerShell

```powershell
.\script.bat
cmd /c "script.bat arg1 arg2"
Start-Process -FilePath "cmd.exe" -ArgumentList "/c","C:\ruta\script.bat" -Wait
```

### 13.3 Cuándo delegar a PowerShell

- Consultas WMI/CIM modernas (`Get-CimInstance`).
- Servicios, eventos, registro, SMB, firewall con objetos.
- JSON, API REST, certificados.
- Manejo estructurado de errores (`try/catch`).

> En la fuente de laboratorio se observaron combinaciones BAT+PowerShell para tareas como papelera, recolección GC y consultas SMB; son patrones válidos si se usan con cuidado y privilegios adecuados.

---

## 14. Equivalentes y automatización con Python

Python es ideal cuando BAT se vuelve frágil: parsing, multiplataforma, librerías, lógica compleja.

### 14.1 Mapa rápido BAT → Python

| Tarea | BAT/CMD | Python |
|---|---|---|
| Imprimir | `echo Hola` | `print("Hola")` |
| Variables | `set X=1` | `x = 1` |
| Entrada | `set /p N=Nombre:` | `n = input("Nombre: ")` |
| Condición | `if ... ( ) else ( )` | `if ...: ... else: ...` |
| Bucle archivos | `for %%f in (*.txt) do ...` | `for p in Path('.').glob('*.txt'):` |
| Copiar | `copy` / `robocopy` | `shutil.copy`, `shutil.copytree` |
| Borrar | `del`, `rmdir /s /q` | `os.remove`, `shutil.rmtree` |
| Ejecutar comando | comando directo | `subprocess.run([...])` |
| Ping/Red | `ping`, `ipconfig` | `subprocess.run`, `psutil`, `socket` |
| HTTP | vía PowerShell/curl | `urllib.request`, `requests` |

### 14.2 Ejemplo: archivos y carpetas

```python
from pathlib import Path
import shutil

base = Path.home() / "DemoPython"
base.mkdir(exist_ok=True)
(base / "nota.txt").write_text("Hola\n", encoding="utf-8")
shutil.copy(base / "nota.txt", base / "nota_copia.txt")
print(list(base.iterdir()))
```

### 14.3 Ejemplo: red e Internet

```python
import platform, subprocess, urllib.request

param = "-n" if platform.system().lower() == "windows" else "-c"
subprocess.run(["ping", param, "1", "8.8.8.8"], check=False)
with urllib.request.urlopen("https://example.com", timeout=10) as r:
    print(r.status)
```

### 14.4 Ejecutar Python desde BAT

```bat
python --version
python "C:\scripts\mi_script.py"
py -3 "C:\scripts\mi_script.py"
```

### 14.5 Ejecutar BAT desde Python

```python
import subprocess
subprocess.run(["cmd", "/c", r"C:\scripts\mi_script.bat"], check=True)
```

Ejemplos paralelos en `./ejemplos/`: `01_hola_mundo.py`, `02_variables.py`, `03_archivos_carpetas.py`, `04_red_local_internet.py`, `05_menu_avanzado.py`.

---

## 15. Buenas prácticas, seguridad y troubleshooting

### 15.1 Buenas prácticas

- Comenzar con `@echo off`, `setlocal EnableExtensions`, y `cd /d "%~dp0"` cuando aplique.
- Citar rutas: `"C:\Mi carpeta\archivo.txt"`.
- Usar `if exist` antes de borrar/mover.
- Registrar salida en logs para auditoría.
- Probar en carpeta temporal antes de tocar datos reales.
- Documentar propósito, parámetros y efectos destructivos.

### 15.2 Seguridad

- **No ejecutar BAT desconocidos**: pueden borrar datos, crear usuarios, abrir puertos o exfiltrar información.
- Revisar comandos críticos: `del`, `format`, `rmdir /s /q`, `reg`, `schtasks`, `powershell -ExecutionPolicy Bypass`.
- Sanitizar datos sensibles en logs/reportes (IPs internas, usuarios, credenciales, tokens).
- Ejecutar con el mínimo privilegio necesario.
- En scripts de red/seguridad, usar solo en equipos y redes propias o autorizadas.

### 15.3 Troubleshooting

| Problema | Causa común | Solución |
|---|---|---|
| El script se cierra al instante | Error o fin sin `pause` | Ejecutar con `cmd /k script.bat` |
| No reconoce comando | PATH o herramienta no instalada | Verificar con `where comando` |
| "No se esperaba..." | Paréntesis/comillas/variables mal manejadas | Revisar sintaxis y `delayedexpansion` |
| Variables vacías en bucle | Falta `!VAR!` | Usar `EnableDelayedExpansion` |
| Acceso denegado | Falta de permisos | Ejecutar como Administrador si corresponde |
| Caracteres raros | Codificación | `chcp 65001`, guardar en UTF-8 |
| BAT desde PowerShell no corre | Falta `.\` | Usar `.\script.bat` o `cmd /c` |

### 15.4 Depuración

```bat
@echo on
REM o ejecutar por partes
echo DEBUG var=%VAR%
pause
```

Para ver código de salida en PowerShell después de un BAT: `echo $LASTEXITCODE`.

---

## 16. Chuleta rápida

```bat
:: Ejecutar
.\script.bat                 :: PowerShell
cmd /c script.bat            :: PowerShell/CMD
script.bat                   :: CMD

:: Básicos
@echo off
set VAR=valor
set /p IN=Entrada:
if exist archivo.txt echo ok
for %%f in (*.txt) do echo %%f
for /L %%i in (1,1,10) do echo %%i

:: Archivos/carpetas
mkdir carpeta
copy a.txt b.txt
robocopy src dst /E
del archivo.txt
rmdir /S /Q carpeta

:: Red
ipconfig /all
ping -n 2 8.8.8.8
tracert google.com
nslookup google.com
netstat -ano
arp -a

:: PowerShell desde BAT
powershell -NoProfile -Command "Get-Date"
```

---

## 17. Control de cambios

| Versión | Fecha | Descripción |
|---|---|---|
| 1.0 | 2026-12-03 | Creación del manual completo de BAT/CMD ejecutable desde PowerShell, con paso a paso, archivos/carpetas, red local/Internet, avanzado factible, integración PowerShell y equivalentes Python. Basado en fuente institucional y patrones locales, con sanitización de datos sensibles. |
| 1.1 | 2026-12-03 | Mejora didáctica: se agregaron 5 diagramas SVG de apoyo (variables/expansión, control de flujo, archivos/carpetas seguras, diagnóstico de red, interoperabilidad BAT/PowerShell/Python), bloques “Para qué sirve/Cuándo usar/Error común”, y se normalizó la infografía final a imagen Markdown. |


## Infografía de síntesis analítica

![Infografía de síntesis analítica: BAT / CMD / PowerShell](./img/infografia_sintesis_analitica_bat.svg)

*Infografía didáctica de síntesis analítica: contexto, constantes, variables, relaciones, funciones, procesos, resultados y tests/pruebas.*


## Nota de mantenimiento y origen

- **Origen de datos:** `\\192.168.0.10\server-pen\ARCHIVOS-LAB\ESTUDIOS`.
- Mantener este manual actualizado ante cambios en CMD, PowerShell, políticas de seguridad y herramientas Windows.
- No incorporar credenciales, tokens, IPs sensibles o información personal en scripts o documentación.
- Validar scripts en entorno de prueba; revisar impacto antes de ejecutar acciones destructivas o administrativas.