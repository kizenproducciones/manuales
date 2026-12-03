# Manual de Redes

> **Descripción:** Guía didáctica y práctica de redes, desde lo conceptual hasta el diagnóstico en Windows, Linux y Python.

## Metadatos

| Campo | Valor |
|---|---|
| **Versión** | 1.2 |
| **Fecha** | 2026-12-03 |
| **Estado** | Vigente |
| **Origen de datos** | `\\192.168.0.10\server-pen\ARCHIVOS-LAB\ESTUDIOS` |
| **Fuente específica** | `02_SEMESTRES\SEMESTRE-3-PW-POO-TI.ING2-EMP-BD\Redes_Cisco\`; `02_SEMESTRES\SEMESTRE 1- ANA-ABP-COM-ALG-MAT-DES\Redes_Cisco\`, `Tecnologias_de_la_Informacion_y_Comunicacion\`, `Hardware_y_Arquitectura\REDES\`; `03_LAB_TECNICO\Estudios_Linux_Windows_Redes_y_Scripts\RED-LAB-EST\`; `03_LAB_TECNICO\Estudios_Linux_Windows_Redes_y_Scripts\Redes y Configuración\`. |

## Ficha del documento

| Campo | Detalle |
|---|---|
| **Audiencia** | Estudiantes, técnicos de soporte y personas que diagnostican redes de laboratorio u oficina. |
| **Alcance** | Fundamentos, modelos OSI/TCP-IP, direccionamiento, dispositivos, protocolos, servicios, diagnóstico y seguridad básica. |
| **Prerrequisitos** | Conocimientos básicos de informática; acceso a terminal/shell para ejecutar comandos. |
| **Cómo usar este manual** | Usar el índice para ir al tema requerido; ejecutar scripts de ejemplo en entornos de laboratorio. |

> **Nota de seguridad:** Los ejemplos usan IPs de documentación/laboratorio (`192.168.0.x`, `10.0.0.x`) o placeholders. No reproduzcas credenciales reales en scripts compartidos.

## Índice

- [1. Cómo usar este manual](#1-como-usar-este-manual)
  - [Ejemplos de apoyo](#ejemplos-de-apoyo)
- [2. Conceptos fundamentales](#2-conceptos-fundamentales)
  - [2.1 ¿Qué es una red?](#21-que-es-una-red)
  - [2.2 Comunicación cliente-servidor](#22-comunicacion-cliente-servidor)
  - [2.3 Tipos de red](#23-tipos-de-red)
  - [2.4 Unicast, broadcast y multicast](#24-unicast-broadcast-y-multicast)
- [3. Modelos OSI y TCP/IP](#3-modelos-osi-y-tcpip)
  - [3.1 Modelo OSI (7 capas)](#31-modelo-osi-7-capas)
  - [3.2 Modelo TCP/IP](#32-modelo-tcpip)
  - [3.3 Encapsulación (idea práctica)](#33-encapsulacion-idea-practica)
- [4. Direccionamiento IP, máscara, gateway y DNS](#4-direccionamiento-ip-mascara-gateway-y-dns)
  - [4.1 IPv4](#41-ipv4)
  - [4.2 Redes privadas comunes](#42-redes-privadas-comunes)
  - [4.3 Ejemplo de configuración LAN](#43-ejemplo-de-configuracion-lan)
  - [4.4 DHCP vs IP estática](#44-dhcp-vs-ip-estatica)
  - [4.5 Comprobaciones rápidas](#45-comprobaciones-rapidas)
- [5. Dispositivos y medios de red](#5-dispositivos-y-medios-de-red)
  - [5.1 Dispositivos](#51-dispositivos)
  - [5.2 Medios y cables](#52-medios-y-cables)
  - [5.3 Conceptos prácticos](#53-conceptos-practicos)
- [6. Protocolos y puertos clave](#6-protocolos-y-puertos-clave)
  - [6.1 Transporte: TCP vs UDP](#61-transporte-tcp-vs-udp)
  - [6.2 Puertos y servicios comunes](#62-puertos-y-servicios-comunes)
  - [6.3 ICMP](#63-icmp)
- [7. Servicios de red: DHCP, DNS, SMB, FTP, HTTP/HTTPS](#7-servicios-de-red-dhcp-dns-smb-ftp-httphttps)
  - [7.1 DHCP](#71-dhcp)
  - [7.2 DNS](#72-dns)
  - [7.3 SMB (compartición de archivos Windows)](#73-smb-comparticion-de-archivos-windows)
  - [7.4 FTP](#74-ftp)
  - [7.5 HTTP/HTTPS](#75-httphttps)
- [8. Diagnóstico en Windows](#8-diagnostico-en-windows)
  - [8.1 Comandos base](#81-comandos-base)
  - [8.2 PowerShell útil](#82-powershell-util)
  - [8.3 Flujo rápido en Windows](#83-flujo-rapido-en-windows)
  - [8.4 Reporte básico en BAT](#84-reporte-basico-en-bat)
- [9. Diagnóstico en Linux](#9-diagnostico-en-linux)
  - [9.1 Comandos base](#91-comandos-base)
  - [9.2 Descubrimiento y diagnóstico en LAN](#92-descubrimiento-y-diagnostico-en-lan)
  - [9.3 SMB desde Linux](#93-smb-desde-linux)
  - [9.4 Ejemplo de flujo en Linux](#94-ejemplo-de-flujo-en-linux)
- [10. Diagnóstico con Python](#10-diagnostico-con-python)
  - [10.1 Comprobar DNS y socket TCP](#101-comprobar-dns-y-socket-tcp)
  - [10.2 Ping multiplataforma simple](#102-ping-multiplataforma-simple)
  - [10.3 Escaneo básico de puertos TCP](#103-escaneo-basico-de-puertos-tcp)
- [11. Metodología de troubleshooting](#11-metodologia-de-troubleshooting)
  - [11.1 Orden recomendado](#111-orden-recomendado)
  - [11.2 Matriz rápida](#112-matriz-rapida)
- [12. Red local, remota y VPN/Tailscale](#12-red-local-remota-y-vpntailscale)
  - [12.1 Acceso en LAN](#121-acceso-en-lan)
  - [12.2 Acceso remoto con VPN](#122-acceso-remoto-con-vpn)
  - [12.3 Checklist Tailscale/VPN](#123-checklist-tailscalevpn)
  - [12.4 Buenas prácticas observadas en laboratorio](#124-buenas-practicas-observadas-en-laboratorio)
- [13. Seguridad básica de red](#13-seguridad-basica-de-red)
  - [13.1 Principios](#131-principios)
  - [13.2 SMB seguro (base)](#132-smb-seguro-base)
  - [13.3 Firewall y exposición](#133-firewall-y-exposicion)
  - [13.4 Credenciales y datos sensibles](#134-credenciales-y-datos-sensibles)
  - [13.5 Riesgos comunes](#135-riesgos-comunes)
- [14. Comandos Batch y scripts aplicados a redes](#14-comandos-batch-y-scripts-aplicados-a-redes)
  - [14.1 Plantilla de reporte BAT (Windows)](#141-plantilla-de-reporte-bat-windows)
  - [14.2 Verificación rápida de seguridad SMB](#142-verificacion-rapida-de-seguridad-smb)
  - [14.3 Script Python de diagnóstico mínimo](#143-script-python-de-diagnostico-minimo)
  - [14.4 Buenas prácticas al crear scripts](#144-buenas-practicas-al-crear-scripts)
- [15. Chuleta r?pida](#15-chuleta-r?pida)
  - [Windows](#windows)
  - [PowerShell](#powershell)
  - [Linux](#linux)
  - [Flujo m?nimo ante falla](#flujo-minimo-ante-falla)
- [16. Caso de laboratorio 03_LAB_TECNICO (sanitizado)](#16-caso-de-laboratorio-03_lab_tecnico-sanitizado)
  - [16.1 Topolog?a y segmentaci?n](#161-topolog?a-y-segmentaci?n)
  - [16.2 Patr?n multi-adaptador](#162-patr?n-multi-adaptador)
  - [16.3 Acceso remoto seguro (VPN/Tailscale)](#163-acceso-remoto-seguro-vpntailscale)
  - [16.4 Evidencia y documentaci?n](#164-evidencia-y-documentaci?n)
  - [16.5 Lecciones y buenas pr?cticas](#165-lecciones-y-buenas-pr?cticas)
- [Control de cambios](#control-de-cambios)

---

## 1. Cómo usar este manual

| Necesitas... | Ir a |
|---|---|
| Entender qué es una red y cómo fluye la información | 2, 3 |
| Comprender IP, máscara, gateway, DNS | 4 |
| Saber qué hace un switch, router, AP o firewall | 5 |
| Recordar puertos y protocolos | 6, 7 |
| Diagnosticar conectividad en Windows | 8 |
| Diagnosticar conectividad en Linux/Kali | 9 |
| Automatizar chequeos con scripts | 10, 14 |
| Seguir un orden lógico ante fallas | 11 |
| Conectar recursos en LAN o por VPN/Tailscale | 12 |
| Revisar prácticas básicas de seguridad | 13 |

### Ejemplos de apoyo

En `ejemplos/` (si están disponibles en el directorio del manual):

- `01_diagnostico_red_windows.bat` — reporte de red en Windows.
- `02_diagnostico_red_powershell.ps1` — diagnóstico con PowerShell.
- `03_diagnostico_red_linux.sh` — diagnóstico en Linux.
- `04_diagnostico_red.py` — chequeos multiplataforma con Python.
- `05_check_puertos.py` — escaneo básico de puertos TCP.

---

## 2. Conceptos fundamentales

### 2.1 ¿Qué es una red?

Una **red** es un conjunto de dispositivos conectados para compartir datos y recursos: archivos, impresoras, Internet, servicios y aplicaciones.

| Concepto | Definición | Ejemplo |
|---|---|---|
| Host | Dispositivo con dirección IP en la red | PC, servidor, tablet |
| LAN | Red de área local | Casa, laboratorio |
| WLAN | LAN inalámbrica | Wi-Fi |
| WAN | Red de área amplia | Internet, enlace entre sedes |
| IP | Dirección lógica del host | `192.168.0.10` |
| MAC | Dirección física de la interfaz | `68:1D:EF:44:18:1C` |
| Paquete | Unidad de datos transportada por la red | Trama IP/TCP con payload |
| Latencia | Tiempo de ida y vuelta | `ping: 1 ms` |
| Ancho de banda | Capacidad máxima de transmisión | 100 Mbps, 1 Gbps |
| Gateway | Salida de la red local hacia otras redes | `192.168.0.1` |
| DNS | Resuelve nombres a IP | `google.com` -> `142.x.x.x` |

### 2.2 Comunicación cliente-servidor

```text
Cliente (solicita)  --->  Red  --->  Servidor (responde)
   Navegador                TCP/IP        Servidor web
   Explorador SMB           LAN           File server
   Cliente FTP              TCP           Servidor FTP
```

- **Cliente**: inicia la solicitud (navegador, explorador de archivos, cliente FTP).
- **Servidor**: atiende solicitudes y entrega recursos (HTTP, SMB, FTP, DNS).
- **Protocolo**: reglas que ambas partes entienden para comunicarse.

### 2.3 Tipos de red

| Tipo | Alcance | Ejemplo |
|---|---|---|
| PAN | Personal | Bluetooth, hotspot móvil |
| LAN | Local | Red de casa/laboratorio |
| WLAN | Local inalámbrica | Wi-Fi doméstico |
| MAN | Metropolitana | Red de campus/ciudad |
| WAN | Amplia | Internet |
| VPN | Red virtual segura sobre otra red | Tailscale, WireGuard, IPSec |

### 2.4 Unicast, broadcast y multicast

| Tipo | Destino | Ejemplo |
|---|---|---|
| Unicast | Un host específico | `ping 192.168.0.10` |
| Broadcast | Todos los hosts del segmento | ARP/descubrimiento en LAN |
| Multicast | Grupo suscrito | Streaming/servicios específicos |

---

## 3. Modelos OSI y TCP/IP

![Modelos OSI y TCP/IP](./img/osi_tcpip.svg)

*Cómo leer el diagrama: OSI detalla 7 capas conceptuales; TCP/IP las agrupa en 4 capas prácticas.*

- **Para qué sirve:** ubicar protocolos y fallas por capa.
- **Cuándo usarlo:** al estudiar redes o diagnosticar conectividad.
- **Error común:** memorizar capas sin relacionarlas con protocolos reales.

### 3.1 Modelo OSI (7 capas)

| Capa | Nombre | Función | Ejemplos |
|---:|---|---|---|
| 7 | Aplicación | Servicios para aplicaciones | HTTP, DNS, SMB, FTP, SSH |
| 6 | Presentación | Formato, cifrado, compresión | TLS, codificación |
| 5 | Sesión | Establecimiento y control de sesión | Sesiones de aplicación |
| 4 | Transporte | Entrega extremo a extremo | TCP, UDP |
| 3 | Red | Direccionamiento y ruteo | IP, ICMP, routers |
| 2 | Enlace de datos | Tramas en red local | Ethernet, MAC, switch |
| 1 | Física | Señales y medios | Cable, fibra, Wi-Fi, conectores |

### 3.2 Modelo TCP/IP

| Capa TCP/IP | Equivalencia aproximada OSI | Ejemplos |
|---|---|---|
| Aplicación | 5-7 | HTTP, HTTPS, DNS, SMB, FTP, SSH |
| Transporte | 4 | TCP, UDP |
| Internet | 3 | IP, ICMP |
| Acceso a red | 1-2 | Ethernet, Wi-Fi, ARP |

### 3.3 Encapsulación (idea práctica)

```text
Datos de aplicación
  -> Segmento TCP / Datagrama UDP
    -> Paquete IP
      -> Trama Ethernet/Wi-Fi
        -> Bits en el medio físico
```

Cuando diagnosticas: si falla la capa física/enlace, no hay ping local; si falla IP/ruteo, no sales a otras redes; si falla DNS, navegas por IP pero no por nombre.

---

## 4. Direccionamiento IP, máscara, gateway y DNS

### 4.1 IPv4

Una IPv4 tiene 32 bits, normalmente escrita en 4 octetos: `192.168.0.10`.

| Elemento | Función | Ejemplo |
|---|---|---|
| Dirección IP | Identifica el host | `192.168.0.10` |
| Máscara | Separa red y host | `255.255.255.0` (/24) |
| Gateway | Salida hacia otras redes | `192.168.0.1` |
| DNS | Resuelve nombres | `8.8.8.8`, `1.1.1.1` |

### 4.2 Redes privadas comunes

| Rango | Prefijo | Uso típico |
|---|---|---|
| `10.0.0.0` - `10.255.255.255` | /8 | Empresas, VPN, laboratorios |
| `172.16.0.0` - `172.31.255.255` | /12 | Redes internas, virtualización |
| `192.168.0.0` - `192.168.255.255` | /16 | Hogar/LAN pequeña |

### 4.3 Ejemplo de configuración LAN

| Host | IP | Máscara | Gateway | Rol |
|---|---|---|---|---|
| Router/Módem | `192.168.0.1` | `255.255.255.0` | - | Salida a Internet |
| PC Servidor | `192.168.0.10` | `255.255.255.0` | `192.168.0.1` | Archivos/servicios |
| PC Programador | `192.168.0.11` | `255.255.255.0` | `192.168.0.1` | Estación de trabajo |
| Tablet | `192.168.0.41` | `255.255.255.0` | `192.168.0.1` | Cliente/FTP |

### 4.4 DHCP vs IP estática

| Modo | Ventaja | Riesgo/Costo | Uso recomendado |
|---|---|---|---|
| DHCP | Automático, simple | La IP puede cambiar | Dispositivos cliente |
| Estática | IP predecible | Requiere planificación | Servidores, impresoras, NAS |

### 4.5 Comprobaciones rápidas

```bat
:: Windows
ipconfig /all
```

```bash
# Linux
ip addr show
ip route
cat /etc/resolv.conf
```

---

## 5. Dispositivos y medios de red

### 5.1 Dispositivos

| Dispositivo | Capa principal | Función |
|---|---|---|
| NIC/Tarjeta de red | 1-2 | Conecta el host al medio |
| Switch | 2 | Conmuta tramas dentro de la LAN por MAC |
| Router | 3 | Enruta paquetes entre redes |
| Punto de acceso (AP) | 1-2 | Brinda acceso Wi-Fi |
| Firewall | 3-7 | Filtra tráfico según reglas |
| Modem/ONT | 1-2 | Enlace con el ISP |

### 5.2 Medios y cables

| Medio | Característica | Uso típico |
|---|---|---|
| UTP Cat5e/Cat6 | Cobre, RJ45, económico | LAN Ethernet |
| Fibra óptica | Alta velocidad/distancia, inmune a EMI | Backbone, ISP |
| Wi-Fi | Inalámbrico, conveniente | Móviles, laptops |
| Coaxial | Blindado | TV/cable, enlaces específicos |

### 5.3 Conceptos prácticos

- **Half/Full duplex**: transmisión en uno o ambos sentidos simultáneos.
- **Velocidad de enlace**: 100 Mbps, 1 Gbps, etc.; depende de NIC, cable, switch y negociación.
- **Topología típica de laboratorio**: hosts -> switch/AP -> router/módem -> Internet.

---

## 6. Protocolos y puertos clave

### 6.1 Transporte: TCP vs UDP

| Característica | TCP | UDP |
|---|---|---|
| Conexión | Orientado a conexión | Sin conexión |
| Fiabilidad | Retransmisión, orden | No garantiza entrega |
| Uso típico | Web, SMB, SSH, FTP | DNS, streaming, VoIP |

### 6.2 Puertos y servicios comunes

| Puerto | Proto | Servicio | Uso |
|---:|---|---|---|
| 20/21 | TCP | FTP | Transferencia de archivos (clásico) |
| 22 | TCP | SSH | Administración remota segura |
| 53 | TCP/UDP | DNS | Resolución de nombres |
| 67/68 | UDP | DHCP | Asignación automática de IP |
| 80 | TCP | HTTP | Web sin cifrar |
| 443 | TCP | HTTPS | Web cifrada |
| 445 | TCP | SMB | Compartición de archivos Windows |
| 3389 | TCP | RDP | Escritorio remoto Windows |
| 5357 | TCP | WSDAPI | Descubrimiento/servicios web en Windows |

> Los puertos FTP personalizados (por ejemplo `2987`) deben documentarse en la red local; no asumir puerto estándar.

### 6.3 ICMP

ICMP no usa puertos TCP/UDP como HTTP. `ping` y `tracert/traceroute` lo usan para diagnóstico de alcance y ruta.

---

## 7. Servicios de red: DHCP, DNS, SMB, FTP, HTTP/HTTPS

### 7.1 DHCP

Asigna automáticamente IP, máscara, gateway y DNS.

- **Falla típica**: el equipo queda con IP APIPA `169.254.x.x` en Windows.
- **Chequeo Windows**: `ipconfig /all` (buscar "DHCP habilitado" y servidor DHCP).
- **Chequeo Linux**: `ip addr show`, `nmcli device status`.

### 7.2 DNS

Traduce nombres a IPs.

```bat
:: Windows
nslookup google.com
ipconfig /displaydns
ipconfig /flushdns
```

```bash
# Linux
resolvectl status
dig google.com
nslookup google.com
```

### 7.3 SMB (compartición de archivos Windows)

- Puerto típico: `445/TCP`.
- Acceso local por ruta UNC: `\\192.168.0.10\Compartida`.
- Ver recursos compartidos: `net share`.
- Ver sesiones: `net session`.
- Ver configuración: `Get-SmbServerConfiguration`.

Buenas prácticas observadas en scripts de laboratorio:
- Deshabilitar SMBv1.
- Requerir firma de seguridad.
- Evaluar cifrado SMB según compatibilidad.
- Limitar reglas de firewall al perfil/red necesario.

### 7.4 FTP

- Útil para transferencia simple en LAN/lab, especialmente con dispositivos móviles.
- Verificar puerto configurado, usuario, permisos y ruta.
- Preferir SFTP/FTPS cuando haya exposición fuera de la red de confianza.

```text
ftp://192.168.0.41:2987
```

### 7.5 HTTP/HTTPS

- HTTP: puerto 80, sin cifrado.
- HTTPS: puerto 443, cifrado TLS.
- Para diagnóstico: `curl -I https://example.com`, navegador, o `Test-NetConnection` en PowerShell.

---

## 8. Diagnóstico en Windows

![Diagnóstico de red por capas](./img/diagnostico_red.svg)

*Cómo leer el diagrama: verifica primero la configuración local y avanza hacia DNS, Internet y puerto/aplicación.*

- **Para qué sirve:** diagnosticar fallas de forma metódica.
- **Cuándo usarlo:** cuando no hay red, no resuelve DNS o falla un servicio.
- **Error común:** probar solo el navegador sin aislar la capa afectada.

### 8.1 Comandos base

| Comando | Uso | Qué observar |
|---|---|---|
| `ipconfig /all` | Configuración IP completa | IP, máscara, gateway, DNS, DHCP, MAC |
| `ping <ip>` | Conectividad ICMP | Respuesta, latencia, pérdida |
| `tracert <ip|host>` | Ruta hacia destino | Dónde se corta la ruta |
| `nslookup <host>` | Resolución DNS | Servidor DNS y respuesta |
| `arp -a` | Tabla ARP | IP-MAC vistas en LAN |
| `route print` | Tabla de rutas | Gateway predeterminado y rutas |
| `netstat -ano` | Conexiones y puertos | LISTENING, ESTABLISHED, PID |
| `net share` | Recursos SMB compartidos | Shares activos |
| `net use` | Conexiones SMB | Mapeos y errores de autenticación |

### 8.2 PowerShell útil

```powershell
# Configuración de adaptadores
Get-NetIPConfiguration
Get-NetAdapter

# Prueba de conectividad
Test-Connection 192.168.0.1 -Count 2
Test-NetConnection 192.168.0.10 -Port 445

# SMB
Get-SmbServerConfiguration | Select EnableSMB1Protocol, RequireSecuritySignature, EncryptData
Get-SmbShare

# Firewall SMB
Get-NetFirewallRule | Where-Object { $_.DisplayName -like '*SMB*' -or $_.DisplayName -like '*445*' } |
  Select-Object DisplayName, Enabled, Direction, Action
```

### 8.3 Flujo rápido en Windows

```bat
ipconfig /all
ping 127.0.0.1
ping 192.168.0.10
ping 192.168.0.1
ping 8.8.8.8
nslookup google.com
tracert 8.8.8.8
```

Interpretación:
- Falla `127.0.0.1`: problema en stack TCP/IP local.
- Falla gateway: problema en LAN/Wi-Fi/cable/DHCP.
- Falla `8.8.8.8` pero gateway responde: salida a Internet/ruteo/ISP.
- Falla nombre pero IP responde: DNS.

### 8.4 Reporte básico en BAT

```bat
@echo off
set REPORTE=reporte_red_%COMPUTERNAME%.txt
echo REPORTE DE RED - %DATE% %TIME% > %REPORTE%
echo.>>%REPORTE%
echo [IPCONFIG]>>%REPORTE%
ipconfig /all >> %REPORTE%
echo.>>%REPORTE%
echo [RUTAS]>>%REPORTE%
route print >> %REPORTE%
echo.>>%REPORTE%
echo [ARP]>>%REPORTE%
arp -a >> %REPORTE%
echo.>>%REPORTE%
echo [NETSTAT]>>%REPORTE%
netstat -ano >> %REPORTE%
echo Reporte generado: %REPORTE%
```

---

## 9. Diagnóstico en Linux

### 9.1 Comandos base

| Comando | Uso | Observación |
|---|---|---|
| `ip addr show` | IP e interfaces | Estado UP/DOWN, dirección IPv4/IPv6 |
| `ip route` | Ruta predeterminada | Gateway por defecto |
| `nmcli device status` | Estado de NetworkManager | Conectado/desconectado |
| `ping -c 4 <ip>` | Conectividad | Pérdida y latencia |
| `traceroute <host>` | Ruta | Saltos hasta destino |
| `ss -tulpen` / `netstat -tulpen` | Puertos en escucha | Servicios activos |
| `resolvectl status` | DNS | Servidores DNS por interfaz |
| `arp -n` / `ip neigh` | Vecinos ARP | Resolución IP-MAC |

### 9.2 Descubrimiento y diagnóstico en LAN

```bash
# Dispositivos vivos (requiere nmap)
nmap -sn 192.168.0.0/24

# Escaneo de servicios/puertos (usar solo en redes autorizadas)
sudo nmap -sV 192.168.0.10

# Ping rápido a rango (requiere fping)
fping -a -g 192.168.0.0/24 2>/dev/null
```

### 9.3 SMB desde Linux

```bash
# Listar recursos compartidos
smbclient -L //192.168.0.10 -U <USUARIO>

# Montar recurso (ejemplo)
sudo mkdir -p /mnt/compartida
sudo mount -t cifs //192.168.0.10/Compartida /mnt/compartida -o username=<USUARIO>
```

### 9.4 Ejemplo de flujo en Linux

```bash
ip addr show
ip route
ping -c 2 192.168.0.1
ping -c 2 8.8.8.8
getent hosts google.com
ss -tulpen
```

---

## 10. Diagnóstico con Python

Python sirve para automatizar chequeos repetibles: ping, DNS, sockets TCP, reportes.

### 10.1 Comprobar DNS y socket TCP

```python
import socket

host = "example.com"
port = 443

# DNS
ip = socket.gethostbyname(host)
print(f"{host} -> {ip}")

# TCP connect
with socket.create_connection((ip, port), timeout=3):
    print(f"Puerto {port} abierto en {ip}")
```

### 10.2 Ping multiplataforma simple

```python
import platform
import subprocess

host = "192.168.0.1"
param = "-n" if platform.system().lower() == "windows" else "-c"
cmd = ["ping", param, "2", host]
result = subprocess.run(cmd, capture_output=True, text=True)
print(result.returncode == 0)
print(result.stdout)
```

### 10.3 Escaneo básico de puertos TCP

```python
import socket

target = "192.168.0.10"
ports = [22, 80, 443, 445, 3389]

for port in ports:
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(1)
    try:
        result = s.connect_ex((target, port))
        state = "open" if result == 0 else "closed"
        print(f"{port}/tcp {state}")
    finally:
        s.close()
```

> Usa escaneo de puertos solo en equipos/redes propias o con autorización explícita.

---

## 11. Metodología de troubleshooting

### 11.1 Orden recomendado

1. **Definir el problema**: ¿qué falla, desde cuándo, quién afecta, local o remoto?
2. **Alcance**: un host, un segmento, toda la red.
3. **Capa física/enlace**: cable, Wi-Fi, LED, adaptador habilitado.
4. **Configuración IP**: IP, máscara, gateway, DNS, DHCP.
5. **Conectividad local**: ping al gateway y a hosts LAN.
6. **Salida externa**: ping a IP pública conocida.
7. **Resolución de nombres**: DNS.
8. **Servicio/puerto**: SMB 445, HTTP 80/443, FTP, RDP.
9. **Seguridad**: firewall, credenciales, permisos, reglas SMB.
10. **Documentar**: causa, prueba, solución, evidencia.

### 11.2 Matriz rápida

| Síntoma | Prueba | Causa probable |
|---|---|---|
| Sin red | `ipconfig` / `ip addr` | Adaptador deshabilitado, DHCP fallido |
| IP 169.254.x.x | `ipconfig /all` | Sin respuesta DHCP |
| Llega por IP, no por nombre | `nslookup` | DNS mal configurado |
| No accede a recurso SMB | `Test-NetConnection -Port 445` | Firewall, servicio, credenciales |
| Red lenta | `ping`, `tracert`, revisión de enlace | Congestión, Wi-Fi débil, duplex/enlace |
| Acceso remoto falla | Estado VPN/Tailscale, ping IP virtual | Túnel inactivo, equipo apagado |

---

## 12. Red local, remota y VPN/Tailscale

### 12.1 Acceso en LAN

- Usar IP local o nombre del host en la misma red.
- Verificar que ambos equipos estén en el mismo segmento/subred.
- Confirmar perfil de red y firewall (en Windows, perfil "Privado" para escenarios de laboratorio confiables).

Ejemplos:

```text
\\192.168.0.10\Compartida
ftp://192.168.0.41:2987
```

### 12.2 Acceso remoto con VPN

Una VPN crea un túnel cifrado sobre otra red. El dispositivo recibe una IP virtual del túnel.

| Aspecto | LAN | VPN/Tailscale |
|---|---|---|
| Alcance | Red local | A través de Internet |
| Dirección | `192.168.0.x` | IP virtual (ej. `100.x.y.z`) |
| Requisito | Misma red/enrutamiento local | Cliente activo, autenticado |
| Riesgo | Exposición local | Depende de configuración y credenciales |

### 12.3 Checklist Tailscale/VPN

```bat
:: Windows
tailscale status
tailscale ip
ping 100.x.y.z
```

- El nodo destino debe estar encendido y conectado.
- El servicio VPN debe estar "Active/Connected".
- Usar la IP/ruta del túnel, no la IP LAN, cuando estás fuera.
- No exponer servicios innecesarios; limitar a lo requerido.

### 12.4 Buenas prácticas observadas en laboratorio

- Mantener tabla de direccionamiento (LAN y VPN).
- Documentar puertos y protocolos usados por cada servicio.
- Validar conectividad con `ping`, luego puerto/servicio.
- Separar credenciales locales y remotas; usar placeholders en documentación.

---

## 13. Seguridad básica de red

### 13.1 Principios

- **Mínimo privilegio**: compartir solo carpetas necesarias.
- **Defensa en capas**: firewall + configuración segura + credenciales + actualizaciones.
- **Visibilidad**: registrar/reportar estado de red y cambios.
- **Autorización**: no escanear ni auditar redes ajenas.

### 13.2 SMB seguro (base)

```powershell
Get-SmbServerConfiguration | Select EnableSMB1Protocol, RequireSecuritySignature, EncryptData
```

Recomendación general:
- `EnableSMB1Protocol`: False.
- `RequireSecuritySignature`: True cuando sea compatible.
- `EncryptData`: evaluar según rendimiento/compatibilidad.

### 13.3 Firewall y exposición

- Permitir solo puertos necesarios.
- Limitar alcance de reglas (perfil privado, subred específica).
- Revisar puertos en escucha: `netstat -ano` / `ss -tulpen`.

### 13.4 Credenciales y datos sensibles

- No hardcodear contraseñas en scripts compartidos.
- No publicar IPs públicas, tokens, claves Wi-Fi o credenciales reales.
- Usar gestores de secretos o entrada segura cuando automatices.

### 13.5 Riesgos comunes

| Riesgo | Señal | Mitigación |
|---|---|---|
| SMBv1 habilitado | Configuración legacy | Deshabilitar SMBv1 |
| Compartición excesiva | Muchos shares/sesiones | Reducir shares y permisos |
| Puertos abiertos innecesarios | `netstat`/nmap lo muestran | Cerrar servicio o filtrar firewall |
| Wi-Fi débil | Clave antigua/WPS | WPA2/WPA3, contraseña fuerte, deshabilitar WPS |

---

## 14. Comandos Batch y scripts aplicados a redes

### 14.1 Plantilla de reporte BAT (Windows)

```bat
@echo off
chcp 65001 >nul
set REPORTE=Reporte_Red_%COMPUTERNAME%.txt

echo ========================================= > %REPORTE%
echo REPORTE DE RED - %COMPUTERNAME% >> %REPORTE%
echo Fecha: %DATE% %TIME% >> %REPORTE%
echo ========================================= >> %REPORTE%

echo.>>%REPORTE%
echo [1] IPCONFIG>>%REPORTE%
ipconfig /all >> %REPORTE%

echo.>>%REPORTE%
echo [2] ARP>>%REPORTE%
arp -a >> %REPORTE%

echo.>>%REPORTE%
echo [3] RUTAS>>%REPORTE%
route print >> %REPORTE%

echo.>>%REPORTE%
echo [4] CONEXIONES>>%REPORTE%
netstat -ano >> %REPORTE%

echo.>>%REPORTE%
echo [5] SMB>>%REPORTE%
net share >> %REPORTE%
powershell -Command "Get-SmbServerConfiguration | Select EnableSMB1Protocol,RequireSecuritySignature,EncryptData | Format-List" >> %REPORTE%

echo.>>%REPORTE%
echo [6] PING GATEWAY>>%REPORTE%
ping -n 2 192.168.0.1 >> %REPORTE%

echo Reporte generado: %REPORTE%
```

### 14.2 Verificación rápida de seguridad SMB

```bat
@echo off
echo Verificando SMB...
powershell -NoProfile -Command "Get-SmbServerConfiguration | Select EnableSMB1Protocol,RequireSecuritySignature,EncryptData | Format-List"
netstat -ano | findstr :445
```

### 14.3 Script Python de diagnóstico mínimo

```python
import platform
import socket
import subprocess
from datetime import datetime

def ping(host):
    param = "-n" if platform.system().lower() == "windows" else "-c"
    r = subprocess.run(["ping", param, "1", host], capture_output=True, text=True)
    return r.returncode == 0

targets = ["192.168.0.1", "192.168.0.10", "8.8.8.8"]
print("Diagnóstico", datetime.now().isoformat(timespec="seconds"))
print("Host:", socket.gethostname())
for t in targets:
    print(f"{t}: {'OK' if ping(t) else 'FALLA'}")
```

### 14.4 Buenas prácticas al crear scripts

- No incluir credenciales reales.
- Guardar reportes con fecha/hora y nombre de equipo.
- Usar codificación UTF-8 cuando sea posible.
- Probar primero en modo lectura/diagnóstico antes de hacer cambios.
- Para cambios de firewall/SMB, pedir confirmación y documentar rollback.

---

## 15. Chuleta rápida

### Windows

```bat
ipconfig /all
ping 192.168.0.1
ping 8.8.8.8
nslookup google.com
tracert 8.8.8.8
arp -a
route print
netstat -ano
net share
```

### PowerShell

```powershell
Get-NetIPConfiguration
Test-NetConnection 192.168.0.10 -Port 445
Get-SmbServerConfiguration | Select EnableSMB1Protocol,RequireSecuritySignature,EncryptData
Get-NetFirewallRule | Where-Object DisplayName -Like '*SMB*'
```

### Linux

```bash
ip addr show
ip route
nmcli device status
ping -c 4 192.168.0.1
ping -c 4 8.8.8.8
ss -tulpen
nmap -sn 192.168.0.0/24
```

### Flujo mínimo ante falla

```text
1. ipconfig/ip addr     -> ¿tengo IP válida?
2. ping gateway         -> ¿llego a mi red?
3. ping 8.8.8.8         -> ¿salgo a Internet?
4. nslookup/dig         -> ¿resuelve DNS?
5. test puerto/servicio -> ¿app/servicio responde?
6. firewall/logs        -> ¿hay bloqueo o error?
```

---

*Manual regenerado a partir de fuentes originales disponibles en `\\192.168.0.10\server-pen\ARCHIVOS-LAB\ESTUDIOS\` (Redes_Cisco, RED-LAB-EST, Redes y Configuraci?n, Documentacion_Red_KZ, 03_LAB_TECNICO y materiales curriculares relacionados). El manual anterior se us? solo como referencia de cobertura. Se incorporaron patrones de laboratorio sanitizados (sin credenciales ni datos sensibles).*

---



## 16. Caso de laboratorio 03_LAB_TECNICO (sanitizado)

> **Fuente:** `\\192.168.0.10\server-pen\ARCHIVOS-LAB\ESTUDIOS\03_LAB_TECNICO\` (Documentacion_Red_KZ, RED-LAB-EST/TEST-RED, cfg y diagramas).  
> **Nota de sanitizaci?n:** se eliminaron credenciales, tokens, MAC reales, SSID/claves Wi-Fi y se anonimizaron datos sensibles.

### 16.1 Topolog?a y segmentaci?n

```mermaid
flowchart LR
    R[Router/Gateway\n192.168.10.1] --> SW[Switch/LAN]
    SW --> S[Servidor\n192.168.10.10]
    SW --> P[PC Programaci?n\n192.168.10.11]
    R -. Wi-Fi .-> M[Tablet/Celular\nDHCP]
    S --- T[Tailscale/VPN\n100.x.y.z]
    P --- T
    M --- T
```

- **Para qu? sirve:** visualizar roles, segmentos y rutas de acceso.
- **Cu?ndo usarlo:** al documentar una red de laboratorio u oficina peque?a.
- **Error com?n:** documentar solo IPs sin rol, segmento o dependencia.

### 16.2 Patr?n multi-adaptador

| Adaptador | Ejemplo (sanitizado) | Uso | Riesgo a controlar |
|---|---|---|---|
| Ethernet LAN | `192.168.10.11/24`, GW `192.168.10.1` | Red local principal | IP duplicada, gateway incorrecto |
| Wi-Fi | `192.168.20.50/24` | Conectividad alternativa | Rutas inesperadas, doble gateway |
| Tailscale/VPN | `100.x.y.z/32` | Acceso remoto seguro | Exposici?n de servicios, ACL |
| vEthernet/Virtual | `172.x.x.1/20` | VMs/contenedores | Confundir con LAN f?sica |

```bat
ipconfig /all > evidencias\ipconfig_%COMPUTERNAME%.txt
route print > evidencias\routes_%COMPUTERNAME%.txt
arp -a > evidencias\arp_%COMPUTERNAME%.txt
```

### 16.3 Acceso remoto seguro (VPN/Tailscale)

| Escenario | Ruta local | Ruta remota (overlay) | Recomendaci?n |
|---|---|---|---|
| Compartido SMB | `\\192.168.10.10\recurso` | `\\100.x.y.z\recurso` | Restringir por ACL/identidad |
| FTP dispositivo m?vil | `ftp://192.168.10.41:PUERTO` | `100.x.y.z:PUERTO` | Usuario no admin, puerto no est?ndar |
| Administraci?n | RDP/SSH local | RDP/SSH por VPN | MFA/clave, no exponer a Internet |

### 16.4 Evidencia y documentaci?n

| Artefacto | Formato | Valor did?ctico |
|---|---|---|
| Exportaci?n de config | `.txt` / ipconfig, route print | Evidencia del estado real |
| Diagrama topol?gico | `.mermaid`, `.svg`, `.png` | Comunicaci?n visual |
| Tabla maestra | `.csv/.xlsx/.md` | Inventario de IPs, roles y servicios |
| Reporte de diagn?stico | `.txt` con timestamp | Trazabilidad ante incidentes |
| Script de auditor?a | `.bat/.ps1/.sh` | Repetibilidad |

### 16.5 Lecciones y buenas pr?cticas

- **Sanitizar antes de compartir:** nunca publicar credenciales, SSID/claves Wi-Fi, tokens, MACs o IPs sensibles.
- **Separar planos:** LAN local, VPN overlay, virtualizaci?n y Wi-Fi pueden coexistir; documentarlos por separado.
- **Evidencia antes de cambiar:** capturar `ipconfig`, rutas, ping, DNS y estado de servicios.
- **Nombres y roles:** toda IP debe tener host, rol, segmento y responsable.
- **Scripts repetibles:** un `.bat/.ps1` de diagn?stico ahorra tiempo y estandariza evidencia.


## Infografía de síntesis analítica

![Infografía de síntesis analítica: Redes](./img/infografia_sintesis_analitica_redes.svg)

*Infografía didáctica de síntesis analítica: contexto, constantes, variables, relaciones, funciones, procesos, resultados y tests/pruebas.*


## Control de cambios

| Versión | Fecha | Descripción |
|---|---|---|
| 1.2 | 2026-12-03 | Integraci?n de caso de laboratorio 03_LAB_TECNICO (sanitizado): topolog?a, multi-adaptador, VPN/Tailscale, evidencia y buenas pr?cticas. |
| 1.1 | 2026-12-03 | Mejora did?ctica: diagramas SVG de OSI/TCP-IP y diagn?stico por capas, bloques de lectura/uso/error com?n y normalizaci?n de imagen final a Markdown. |
| 1.0 | 2026-12-03 | Normalización profesional y trazabilidad de origen. |

> **Nota de mantenimiento y origen:** Este manual forma parte de la síntesis documental de SINTESIS. El contenido técnico se preserva y se actualiza con trazabilidad respecto a su origen en `\\192.168.0.10\server-pen\ARCHIVOS-LAB\ESTUDIOS`. Ante cambios sustantivos, registrar una nueva versión en esta tabla.