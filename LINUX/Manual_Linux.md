# Manual Completo de Linux

> **Descripción:** Guía profesional, didáctica y práctica de Linux para estudio, laboratorio y administración básica. Integra contenido extraído y depurado de la fuente institucional, más aportes técnicos complementarios para un uso moderno.

> **Metadatos**
> - **Versión:** 1.0
> - **Fecha:** 2026-12-03
> - **Estado:** Vigente
> - **Origen de datos:** `\\192.168.0.10\server-pen\ARCHIVOS-LAB\ESTUDIOS`
> - **Fuentes específicas revisadas:**
>   - `\\192.168.0.10\server-pen\ARCHIVOS-LAB\ESTUDIOS\03_LAB_TECNICO\Estudios_Linux_Windows_Redes_y_Scripts\comandos-linux.txt`
>   - `\\192.168.0.10\server-pen\ARCHIVOS-LAB\ESTUDIOS\03_LAB_TECNICO\Estudios_Linux_Windows_Redes_y_Scripts\configurando-kali.txt`
>   - `\\192.168.0.10\server-pen\ARCHIVOS-LAB\ESTUDIOS\03_LAB_TECNICO\Estudios_Linux_Windows_Redes_y_Scripts\ssh.txt`
>   - `\\192.168.0.10\server-pen\ARCHIVOS-LAB\ESTUDIOS\03_LAB_TECNICO\Estudios_Linux_Windows_Redes_y_Scripts\rdpwindows.txt`
>   - `\\192.168.0.10\server-pen\ARCHIVOS-LAB\ESTUDIOS\03_LAB_TECNICO\Estudios_Linux_Windows_Redes_y_Scripts\instalando-vscode.txt`
>   - `\\192.168.0.10\server-pen\ARCHIVOS-LAB\ESTUDIOS\03_LAB_TECNICO\Estudios_Linux_Windows_Redes_y_Scripts\hacking-etico-linux.txt`
>   - `\\192.168.0.10\server-pen\ARCHIVOS-LAB\ESTUDIOS\03_LAB_TECNICO\Estudios_Linux_Windows_Redes_y_Scripts\scripts\instalar_chrome.sh`
>   - Materiales de red/laboratorio en `RED-LAB-EST` y `Redes y Configuración` (referencia contextual, datos sensibles omitidos).

## Ficha del documento

| Campo | Detalle |
|---|---|
| **Audiencia** | Estudiantes, técnicos de soporte, administradores junior y desarrolladores que trabajan en Linux |
| **Alcance** | Fundamentos, CLI, sistema de archivos, usuarios/permisos, procesos, paquetes, redes, servicios, seguridad, scripting, troubleshooting y prácticas modernas |
| **Prerrequisitos** | Conocimientos básicos de informática; recomendable familiaridad con terminal y redes básicas |
| **Cómo usar este manual** | Leer en orden para formación base; usar como referencia rápida por secciones para tareas de laboratorio o administración |

## Índice

1. [Introducción a Linux](#1-introducción-a-linux)
2. [Arquitectura y componentes del sistema](#2-arquitectura-y-componentes-del-sistema)
3. [Distribuciones y entornos](#3-distribuciones-y-entornos)
4. [Instalación y primer arranque](#4-instalación-y-primer-arranque)
5. [Terminal, shell y ayuda](#5-terminal-shell-y-ayuda)
6. [Sistema de archivos y navegación](#6-sistema-de-archivos-y-navegación)
7. [Gestión de archivos y directorios](#7-gestión-de-archivos-y-directorios)
8. [Visualización, búsqueda y procesamiento de texto](#8-visualización-búsqueda-y-procesamiento-de-texto)
9. [Usuarios, grupos y sudo](#9-usuarios-grupos-y-sudo)
10. [Permisos y propiedad](#10-permisos-y-propiedad)
11. [Procesos, servicios y arranque](#11-procesos-servicios-y-arranque)
12. [Gestión de paquetes](#12-gestión-de-paquetes)
13. [Redes y diagnóstico](#13-redes-y-diagnóstico)
14. [Acceso remoto y transferencia de archivos](#14-acceso-remoto-y-transferencia-de-archivos)
15. [Almacenamiento, discos y respaldos](#15-almacenamiento-discos-y-respaldos)
16. [Logs, monitoreo y troubleshooting](#16-logs-monitoreo-y-troubleshooting)
17. [Seguridad básica y hardening](#17-seguridad-básica-y-hardening)
18. [Bash scripting y automatización](#18-bash-scripting-y-automatización)
19. [Herramientas modernas y valor agregado](#19-herramientas-modernas-y-valor-agregado)
20. [Laboratorio y buenas prácticas operativas](#20-laboratorio-y-buenas-prácticas-operativas)
21. [Chuleta rápida](#21-chuleta-rápida)
22. [Control de cambios](#22-control-de-cambios)

---

## 1. Introducción a Linux

### 1.1 Qué es Linux

Linux es un sistema operativo tipo Unix, **multiusuario** y **multitarea**, ampliamente usado en servidores, nube, redes, ciberseguridad, desarrollo y dispositivos embebidos. El kernel Linux gestiona hardware, memoria, procesos, permisos y dispositivos; sobre él se construyen las distribuciones (Ubuntu, Debian, Kali, Fedora, etc.).

### 1.2 Características clave

| Característica | Descripción | Impacto práctico |
|---|---|---|
| Multiusuario | Varios usuarios con cuentas y permisos separados | Seguridad y trazabilidad |
| Multitarea | Múltiples procesos concurrentes | Eficiencia operativa |
| Permisos granulares | Lectura/escritura/ejecución por usuario/grupo/otros | Control de acceso |
| CLI potente | Shell y utilidades estándar | Automatización y diagnóstico |
| Código abierto | Kernel y muchas herramientas abiertas | Transparencia y adaptabilidad |
| Estabilidad | Alta disponibilidad en servidores | Uso productivo continuo |

### 1.3 Casos de uso

- **Servidor:** web, bases de datos, archivos, contenedores.
- **Laboratorio/redes:** diagnóstico, virtualización, firewalls, monitoreo.
- **Desarrollo:** entornos reproducibles, Git, CI/CD.
- **Seguridad:** análisis, hardening, auditoría (con autorización).

> **Nota de ética:** las herramientas de seguridad deben usarse solo en entornos propios o con autorización explícita.

---

## 2. Arquitectura y componentes del sistema

![Arquitectura de Linux](./img/arquitectura_linux.svg)

*Cómo leer el diagrama: las aplicaciones no tocan el hardware directamente; pasan por syscalls al kernel.*

- **Para qué sirve:** comprender cómo se organiza el sistema operativo.
- **Cuándo usarlo:** al estudiar procesos, permisos, drivers o servicios.
- **Error común:** confundir shell, kernel y distribución.

### 2.1 Capas

```text
+---------------------------------------------+
| Aplicaciones / Herramientas / Shell         |
+---------------------------------------------+
| Librerías / Utilidades del sistema          |
+---------------------------------------------+
| Kernel Linux (procesos, memoria, drivers)   |
+---------------------------------------------+
| Hardware (CPU, RAM, disco, red, periféricos)|
+---------------------------------------------+
```

### 2.2 Componentes principales

| Componente | Función | Ejemplos |
|---|---|---|
| Kernel | Núcleo del SO | `Linux`, módulos, drivers |
| Shell | Interfaz de comandos | `bash`, `zsh`, `sh` |
| Init/systemd | Arranque y servicios | `systemd`, `systemctl` |
| Sistema de archivos | Organización de datos | ext4, xfs, btrfs |
| Gestor de paquetes | Instalar/actualizar software | `apt`, `dnf`, `pacman` |
| Utilidades GNU | Comandos básicos | `ls`, `cp`, `grep`, `awk` |

### 2.3 Proceso de arranque (simplificado)

1. **Firmware (UEFI/BIOS)** inicializa hardware.
2. **Bootloader (GRUB)** carga kernel e initramfs.
3. **Kernel** monta sistema raíz y detecta dispositivos.
4. **systemd/init** levanta servicios y objetivos (targets).
5. **Login** (TTY o gráfico) habilita la sesión de usuario.

![Proceso init](img/procesoInit.png)

---

## 3. Distribuciones y entornos

### 3.1 Familias comunes

| Familia | Gestor | Distribuciones | Uso típico |
|---|---|---|---|
| Debian | `apt` / `dpkg` | Debian, Ubuntu, Kali | Escritorio, servidor, laboratorio |
| Red Hat | `dnf` / `rpm` | Fedora, RHEL, Rocky, Alma | Empresa, servidor |
| Arch | `pacman` | Arch, Manjaro | Usuarios avanzados |
| SUSE | `zypper` | openSUSE, SLE | Empresa |

### 3.2 GUI y CLI

- **GUI:** GNOME, KDE Plasma, XFCE. Útil para escritorio y administración visual.
- **CLI:** terminal/shell. Esencial para servidores, automatización y diagnóstico remoto.

### 3.3 Elección de distro (criterio práctico)

- **Aprendizaje general:** Ubuntu/Debian.
- **Servidor estable:** Debian/Ubuntu LTS/RHEL-like.
- **Laboratorio de seguridad:** Kali (en VM/lab aislado).
- **Equipo limitado:** XFCE/LXQt o distro ligera.

---

## 4. Instalación y primer arranque

### 4.1 Preparación

- Verificar requisitos de CPU/RAM/disco.
- Respaldar datos antes de instalar.
- Descargar ISO desde sitio oficial y verificar checksum.
- Definir modo: instalación nativa, VM (VirtualBox/VMware) o live USB.

### 4.2 Instalación en VM (recomendado para laboratorio)

1. Crear VM con red en modo NAT o Bridge según necesidad.
2. Asignar RAM/disco adecuados (ej. 2-4 GB RAM para laboratorio básico).
3. Instalar sistema y herramientas invitadas.
4. Configurar snapshots para revertir cambios.

### 4.3 Primeros pasos post-instalación

```bash
# Actualizar sistema (Debian/Ubuntu)
sudo apt update
sudo apt upgrade -y

# Ver información básica
whoami
hostnamectl
uname -a
ip a
```

### 4.4 Configuración de teclado/idioma (ejemplo Debian/Ubuntu/Kali)

```bash
sudo apt install locales -y
sudo dpkg-reconfigure locales
sudo dpkg-reconfigure keyboard-configuration
sudo reboot
```

> **Aporte:** en laboratorios, documentar distribución, versión, usuario, IP y propósito de la VM evita confusiones.

---

## 5. Terminal, shell y ayuda

### 5.1 Prompt y sintaxis

```text
usuario@equipo:~$ comando -opciones argumentos
```

- `$`: usuario normal.
- `#`: superusuario/root.
- `~`: directorio home del usuario.

### 5.2 Tipos de comandos

| Tipo | Descripción | Ejemplo |
|---|---|---|
| Alias | Atajo definido por usuario/shell | `alias ll='ls -l'` |
| Builtin | Integrado en el shell | `cd`, `pwd`, `help` |
| Ejecutable | Binario/script en PATH | `/usr/bin/ls` |
| Función | Bloque definido en shell | `mi_funcion() { ...; }` |

```bash
type ls
type cd
which ls
compgen -b | head
```

### 5.3 Ayuda y manuales

```bash
man ls          # manual
man 5 passwd    # sección específica
ls --help       # ayuda rápida
help cd         # ayuda de builtin
apropos who     # buscar en manuales
whatis ls       # descripción corta
```

![Secciones de manuales](img/secciones-manuales.png)

### 5.4 Historial y productividad en terminal

```bash
history
!25        # ejecuta comando 25 del historial
!!         # repite último comando
!grep      # último comando que empieza con grep
Ctrl+r     # búsqueda interactiva en historial
```

Atajos útiles: `Ctrl+a` inicio, `Ctrl+e` fin, `Ctrl+u` corta hacia atrás, `Ctrl+k` corta hacia adelante, `Ctrl+y` pega, `Ctrl+l` limpia pantalla.

### 5.5 Redirecciones y pipes

```bash
ls > listado.txt      # sobrescribe salida
ls >> listado.txt     # agrega salida
wc -l < archivo.txt   # entrada desde archivo
ls -l /etc | less     # pipe
cat /etc/passwd | cut -d: -f1 | sort
```

---

## 6. Sistema de archivos y navegación

### 6.1 Estructura típica (FHS)

| Ruta | Contenido |
|---|---|
| `/` | Raíz del sistema |
| `/home` | Directorios de usuarios |
| `/root` | Home del superusuario |
| `/etc` | Configuración del sistema |
| `/var` | Datos variables (logs, spool, cache) |
| `/tmp` | Temporales |
| `/usr` | Programas y librerías de usuario |
| `/bin`, `/sbin` | Binarios esenciales |
| `/opt` | Software opcional/terceros |
| `/dev` | Dispositivos |
| `/proc`, `/sys` | Interfaces virtuales del kernel |

![Directorios](img/directorios.png)
![Detalle de directorios](img/directorios-detalles.png)

### 6.2 Rutas absolutas y relativas

- **Absoluta:** inicia en `/`, ej. `/home/janvera/Descargas`.
- **Relativa:** depende del directorio actual, ej. `Descargas/`.
- `.` directorio actual, `..` directorio padre.

### 6.3 Navegación

```bash
pwd
ls
ls -la
ls -lh
cd /etc
cd ..
cd ~
cd -
```

---

## 7. Gestión de archivos y directorios

### 7.1 Crear

```bash
touch archivo.txt
mkdir carpeta
mkdir -p dir1/dir2/dir3
mkdir -p proyecto/{src,docs,tests}
```

### 7.2 Copiar, mover, renombrar

```bash
cp archivo1.txt archivo2.txt
cp -r carpeta/ carpeta_backup/
mv archivo.txt nuevo_nombre.txt
mv archivo.txt /ruta/destino/
```

### 7.3 Eliminar (con precaución)

```bash
rm archivo.txt
rm -i archivo.txt      # pide confirmación
rm -r carpeta/
rmdir carpeta_vacia
```

> **Advertencia:** `rm -rf` es destructivo. Verificar ruta y usar `--dry-run` en herramientas que lo soporten o listar antes con `ls`.

### 7.4 Enlaces

```bash
ln archivo.txt enlace_duro
ln -s /ruta/origen enlace_simbolico
ls -l
```

---

## 8. Visualización, búsqueda y procesamiento de texto

### 8.1 Ver contenido

```bash
cat archivo.txt
less archivo.txt
head -n 20 archivo.txt
tail -n 20 archivo.txt
tail -f /var/log/syslog
```

### 8.2 Búsqueda

```bash
grep "texto" archivo.txt
grep -Rin "patron" /etc
find /home -name "*.log"
find /var -type f -size +100M
```

### 8.3 Procesamiento útil

```bash
wc -l archivo.txt
sort archivo.txt | uniq -c
cut -d: -f1 /etc/passwd
awk -F: '{print $1}' /etc/passwd
sed 's/viejo/nuevo/g' archivo.txt
```

### 8.4 Editores: nano y vi

**nano** (simple): `Ctrl+O` guardar, `Ctrl+X` salir, `Ctrl+W` buscar.  
**vi/vim** (potente): modos comando/inserción; `i` insertar, `Esc` comando, `:wq` guardar/salir, `:q!` salir sin guardar.

![Nano comandos](img/nano-comandos.png)
![Nano comandos 2](img/nano-comandos-2.png)
![Vi comandos](img/vi-comandos.png)

> **Aporte:** para administración remota, saber lo básico de `vi` es crítico porque está presente en casi todas las distros.

---

## 9. Usuarios, grupos y sudo

### 9.1 Archivos clave

| Archivo | Propósito |
|---|---|
| `/etc/passwd` | Cuentas de usuario (sin hashes modernos) |
| `/etc/shadow` | Hashes de contraseñas (solo root) |
| `/etc/group` | Grupos |
| `/etc/sudoers` | Reglas sudo (editar con `visudo`) |

### 9.2 Gestión de usuarios

```bash
sudo adduser usuario
sudo passwd usuario
sudo usermod -aG sudo usuario
sudo userdel -r usuario
id usuario
groups usuario
getent passwd
```

### 9.3 Cambio de identidad

```bash
su - usuario
sudo -i
sudo comando
sudo -l
```

### 9.4 Buenas prácticas

- No usar root para trabajo diario.
- Dar privilegios mínimos (principio de menor privilegio).
- Usar `visudo` para editar sudoers; nunca editarlo a mano sin validación.
- Auditar quién pertenece a `sudo`/`wheel`.

> **Incidente común (fuente):** "usuario no está en el archivo sudoers". Solución: agregar al grupo `sudo` desde una cuenta con privilegios y volver a iniciar sesión.

---

## 10. Permisos y propiedad

![Permisos en Linux](./img/permisos_linux.svg)

*Cómo leer el diagrama: interpreta rwx por usuario/grupo/otros y usa chmod/chown con mínimo privilegio.*

- **Para qué sirve:** controlar acceso a archivos y scripts.
- **Cuándo usarlo:** al administrar usuarios, despliegues o scripts ejecutables.
- **Error común:** usar `chmod 777` como solución rápida.

### 10.1 Modelo de permisos

```text
-rwxr-xr--  1 usuario grupo  1234 fecha archivo
tipo u     g     o
```

| Símbolo | Significado |
|---|---|
| `r` | Lectura (4) |
| `w` | Escritura (2) |
| `x` | Ejecución (1) |
| `-` | Sin permiso |

![Representación octal](img/octal.png)
![Representación simbólica](img/representacion-simbolica.png)

### 10.2 Cambiar permisos

```bash
chmod 755 script.sh
chmod 644 archivo.txt
chmod u+x script.sh
chmod g-w archivo.txt
chmod o-rwx archivo.txt
```

### 10.3 Cambiar propietario/grupo

```bash
sudo chown usuario:grupo archivo
sudo chown usuario archivo
sudo chown :grupo archivo
sudo chown -R usuario:grupo carpeta/
```

### 10.4 Permisos especiales

| Permiso | Octal | Efecto |
|---|---:|---|
| SUID | 4000 | Ejecuta con UID del propietario |
| SGID | 2000 | Ejecuta con GID del grupo / herencia en directorios |
| Sticky bit | 1000 | Solo dueño puede borrar en directorio compartido (ej. `/tmp`) |

```bash
ls -ld /tmp
chmod 1777 /carpeta_compartida
```

### 10.5 umask

`umask` define permisos por defecto al crear archivos/directorios.

```bash
umask
umask 0022
```

> **Aporte:** para directorios colaborativos, combinar SGID + grupo adecuado + umask coherente evita problemas de acceso.

---

## 11. Procesos, servicios y arranque

### 11.1 Procesos

```bash
ps
ps aux
ps -ef
pstree
top
htop   # si está instalado
```

![Procesos](img/procesos.png)

Estados comunes: `R` ejecución, `S` sleeping, `D` espera I/O, `Z` zombie, `T` detenido.

### 11.2 Control de trabajos

```bash
comando &      # segundo plano
jobs
fg %1
bg %1
Ctrl+z         # detener
Ctrl+c         # interrumpir
```

### 11.3 Señales

```bash
kill -l
kill PID
kill -TERM PID
kill -KILL PID   # último recurso
killall nombre_proceso
```

| Señal | Nº | Uso |
|---|---:|---|
| SIGHUP | 1 | Recarga/colgar |
| SIGINT | 2 | Interrupción (Ctrl+C) |
| SIGTERM | 15 | Terminación ordenada (por defecto) |
| SIGKILL | 9 | Forzar cierre (no capturable) |
| SIGSTOP/SIGTSTP | 19/20 | Detener |

### 11.4 systemd y servicios

```bash
systemctl status ssh
sudo systemctl start ssh
sudo systemctl enable ssh
sudo systemctl restart ssh
sudo systemctl stop ssh
systemctl list-units --type=service
```

### 11.5 Apagado y reinicio

```bash
sudo shutdown now
sudo shutdown -r +10 "Reinicio programado"
sudo shutdown -c
sudo reboot
sudo poweroff
```

> **Aporte:** preferir `SIGTERM` antes de `SIGKILL`; `SIGKILL` no permite liberar recursos limpiamente.

---

## 12. Gestión de paquetes

### 12.1 Debian/Ubuntu/Kali (APT)

```bash
sudo apt update
sudo apt upgrade -y
sudo apt install paquete -y
sudo apt remove paquete
sudo apt purge paquete
sudo apt autoremove -y
apt search nombre
apt show paquete
```

### 12.2 RHEL/Fedora (DNF)

```bash
sudo dnf check-update
sudo dnf install paquete -y
sudo dnf remove paquete
sudo dnf info paquete
```

### 12.3 Buenas prácticas

- Actualizar índices antes de instalar (`apt update`).
- Instalar desde repositorios oficiales cuando sea posible.
- Revisar scripts de terceros antes de ejecutarlos.
- Fijar versiones en servidores críticos cuando corresponda.

### 12.4 Ejemplo de script de instalación (fuente depurada)

Ver `ejemplos/instalar_chrome.sh`. Recomendación: validar firma/repositorio oficial y revisar dependencias antes de ejecutar.

---

## 13. Redes y diagnóstico

### 13.1 Información de red

```bash
ip a                 # interfaces y direcciones
ip r                 # rutas
ip neigh             # tabla ARP/vecinos
ss -tulpen           # puertos y sockets
hostname -I
resolvectl status    # DNS (systemd-resolved)
```

### 13.2 Conectividad y diagnóstico

```bash
ping -c 4 8.8.8.8
ping -c 4 google.com
traceroute 8.8.8.8      # o tracepath
curl -I https://example.com
wget https://example.com/archivo
dig example.com         # o nslookup
```

### 13.3 Firewall (visión práctica)

```bash
# UFW (Ubuntu)
sudo ufw status
sudo ufw allow OpenSSH
sudo ufw enable

# firewalld (RHEL/Fedora)
sudo firewall-cmd --list-all
sudo firewall-cmd --add-service=ssh --permanent
sudo firewall-cmd --reload
```

### 13.4 Modelo mental de troubleshooting de red

1. **Interfaz/IP:** `ip a`
2. **Gateway local:** `ip r`, `ping gateway`
3. **DNS:** `resolvectl`, `dig`
4. **Ruta externa:** `ping 8.8.8.8`, `traceroute`
5. **Servicio/puerto:** `ss -tulpen`, `curl`, `telnet/nc`
6. **Firewall/reglas:** `ufw`/`firewall-cmd`/`iptables -nL`

> **Aporte:** separar "no hay red" de "no hay DNS" de "el puerto está cerrado" ahorra la mayor parte del tiempo de diagnóstico.

---

## 14. Acceso remoto y transferencia de archivos

### 14.1 SSH

```bash
# Instalar servidor
sudo apt install openssh-server -y
sudo systemctl enable --now ssh
sudo systemctl status ssh

# Conectar desde cliente
ssh usuario@ip_servidor
ssh -p 22 usuario@ip_servidor
```

### 14.2 Copia y sincronización

```bash
scp archivo.txt usuario@ip:/ruta/destino/
scp usuario@ip:/ruta/archivo.txt ./local/
rsync -avh --progress origen/ usuario@ip:/destino/
sftp usuario@ip
```

### 14.3 Buenas prácticas SSH

- Usar claves SSH en vez de contraseña cuando sea posible.
- Deshabilitar login root remoto (`PermitRootLogin no`).
- Cambiar puerto solo como medida complementaria, no como seguridad principal.
- Limitar intentos (Fail2ban) y usar firewall.
- Auditar `sshd_config` con cuidado y probar en segunda sesión antes de cerrar la actual.

```bash
# Ejemplo: generar clave en cliente
ssh-keygen -t ed25519 -C "usuario@equipo"
ssh-copy-id usuario@ip_servidor
```

### 14.4 RDP/VNC/AnyDesk (contexto de laboratorio)

En la fuente se documentan escenarios mixtos Windows-Linux para acceso remoto. Recomendación: preferir protocolos cifrados, cuentas con menor privilegio y deshabilitar acceso desatendido cuando no se use.

---

## 15. Almacenamiento, discos y respaldos

### 15.1 Inspección

```bash
lsblk
blkid
df -h
du -sh /ruta/*
mount | column -t
```

### 15.2 Montaje (ejemplo)

```bash
sudo mkdir -p /mnt/datos
sudo mount /dev/sdb1 /mnt/datos
sudo umount /mnt/datos
```

### 15.3 /etc/fstab

Usar UUID para montajes persistentes. Antes de reiniciar, validar con `sudo mount -a`.

### 15.4 Respaldos (estrategia 3-2-1)

- **3** copias de los datos.
- **2** medios diferentes.
- **1** copia fuera del sitio/offsite.

```bash
# Ejemplo simple con rsync
rsync -avh --delete /datos/ /backup/datos/
```

> **Aporte:** un respaldo no probado es una esperanza, no una estrategia. Probar restauración periódicamente.

---

## 16. Logs, monitoreo y troubleshooting

### 16.1 Logs

```bash
# systemd journals
journalctl -xe
journalctl -u ssh -b
journalctl --since "1 hour ago"

# logs clásicos (según distro)
tail -f /var/log/syslog
tail -f /var/log/auth.log
```

### 16.2 Monitoreo rápido

```bash
uptime
free -h
vmstat 1 5
iostat -xz 1 3   # sysstat
sar -n DEV 1 3   # sysstat
top / htop
```

### 16.3 Troubleshooting metodológico

1. **Definir síntoma:** qué falla, desde cuándo, alcance.
2. **Recolectar evidencia:** logs, comandos, cambios recientes.
3. **Aislar capa:** hardware, red, SO, servicio, app, permisos.
4. **Probar hipótesis:** un cambio a la vez.
5. **Aplicar fix y validar:** confirmar resolución.
6. **Documentar:** causa raíz, solución, prevención.

### 16.4 Problemas comunes

| Síntoma | Verificación | Acción típica |
|---|---|---|
| "Permission denied" | `ls -l`, `id`, grupos | Ajustar permisos/propiedad/grupo |
| Servicio no inicia | `systemctl status`, `journalctl -u` | Corregir config, puerto, dependencia |
| Sin internet | `ip a`, `ip r`, `ping`, DNS | Gateway/DNS/firewall |
| Disco lleno | `df -h`, `du -sh` | Limpiar logs/cache, ampliar disco |
| Comando no encontrado | `which`, `echo $PATH`, paquete | Instalar paquete o corregir PATH |

---

## 17. Seguridad básica y hardening

### 17.1 Principios

- **Menor privilegio:** solo permisos necesarios.
- **Defensa en profundidad:** múltiples capas.
- **Superficie mínima:** desinstalar/deshabilitar lo innecesario.
- **Actualización:** parches de seguridad al día.
- **Auditoría y trazabilidad:** logs y monitoreo.

### 17.2 Checklist básico

```bash
# Actualizaciones
sudo apt update && sudo apt upgrade -y

# Usuarios y accesos
getent passwd
getent group sudo
sudo ss -tulpen

# SSH
sudo sshd -t
sudo systemctl reload ssh

# Firewall
sudo ufw status verbose
```

### 17.3 Recomendaciones prácticas

- Contraseñas robustas o, mejor, claves SSH + MFA donde aplique.
- Deshabilitar servicios no usados.
- Configurar `fail2ban` para SSH expuesto.
- Respaldar configuraciones antes de cambiarlas.
- Separar cuentas administrativas y de uso diario.
- En Kali/labs de seguridad, aislar la VM de la red productiva.

### 17.4 Auditoría rápida (aporte)

- Revisar SUID/SGID inesperados: `find / -perm -4000 -type f 2>/dev/null`.
- Revisar puertos expuestos: `ss -tulpen`.
- Revisar tareas programadas: `crontab -l`, `/etc/cron.*`.
- Revisar últimos accesos: `last`, `lastb` (según permisos).

---

## 18. Bash scripting y automatización

### 18.1 Estructura mínima

```bash
#!/usr/bin/env bash
set -euo pipefail

echo "Hola, Linux"
```

### 18.2 Variables, condiciones y bucles

```bash
#!/usr/bin/env bash
set -euo pipefail

nombre="${1:-mundo}"
if [[ "$nombre" == "root" ]]; then
  echo "Cuidado con root"
else
  echo "Hola, $nombre"
fi

for i in {1..5}; do
  echo "Iteración $i"
done
```

### 18.3 Buenas prácticas de scripting

- Usar `set -euo pipefail` para fallos tempranos.
- Citar variables: `"${var}"`.
- Validar entradas y existencia de archivos/comandos.
- Registrar logs y códigos de salida.
- Usar `shellcheck` para análisis estático.

### 18.4 Cron (automatización programada)

```bash
crontab -e
# m h dom mon dow comando
0 2 * * * /usr/local/bin/backup.sh >> /var/log/backup.log 2>&1
```

> **Aporte:** para tareas críticas, preferir `systemd timers` por mejor logging e integración con el sistema.

---

## 19. Herramientas modernas y valor agregado

### 19.1 Utilidades que mejoran la operación

| Necesidad | Herramienta clásica | Alternativa moderna |
|---|---|---|
| Buscar archivos | `find` | `fd` |
| Buscar texto | `grep` | `rg` (ripgrep) |
| Ver archivos | `cat` | `bat` |
| Listado | `ls` | `eza`/`lsd` |
| Uso de disco | `du` | `ncdu`/`dust` |
| Procesos | `top` | `htop`/`btop` |

### 19.2 Contenedores y entornos reproducibles

- **Docker/Podman:** empaquetar aplicaciones y dependencias.
- **VMs:** aislamiento fuerte para laboratorios.
- **WSL2:** útil en Windows para herramientas Linux (con diferencias respecto a Linux nativo).

```bash
# Ejemplo Docker
docker --version
docker run --rm hello-world
```

### 19.3 Git y control de versiones

```bash
git --version
git config --global user.name "Nombre"
git config --global user.email "correo@ejemplo.com"
git clone <repo>
```

### 19.4 Observabilidad básica

- Métricas: Prometheus/node_exporter.
- Logs: journald + stack ELK/Loki según escala.
- Alertas: reglas simples sobre CPU, disco, servicio caído.

### 19.5 Aporte de criterio profesional

- **Documentar todo cambio** (qué, cuándo, por qué, rollback).
- **Automatizar lo repetible**, pero entender lo que se automatiza.
- **Usar entornos de prueba** antes de producción.
- **Sanitizar datos sensibles** en manuales, capturas y tickets.

---

## 20. Laboratorio y buenas prácticas operativas

### 20.1 Uso de la fuente institucional

La fuente `\\192.168.0.10\server-pen\ARCHIVOS-LAB\ESTUDIOS\03_LAB_TECNICO\Estudios_Linux_Windows_Redes_y_Scripts` contiene material valioso (comandos, SSH, Kali, scripts, imágenes de apoyo). En este manual se integró el contenido técnico y se **omitieron credenciales, IPs internas sensibles y datos personales** presentes en documentos de laboratorio.

### 20.2 Checklist de laboratorio seguro

- [ ] VM aislada/snapshot creado.
- [ ] Red definida (NAT/Bridge/Host-only) según objetivo.
- [ ] Usuario no root para operación diaria.
- [ ] SSH y firewall configurados.
- [ ] Respaldos y puntos de restauración.
- [ ] Registro de cambios y evidencias.

### 20.3 Convención de documentación operativa

```text
Fecha / Responsable / Sistema / Cambio / Motivo / Validación / Rollback
```

---

## 21. Chuleta rápida

```bash
# Identidad y sistema
whoami && hostnamectl && uname -a

# Archivos
pwd; ls -lah; cp -r src dst; mv a b; rm -i file

# Texto
grep -Rin "patron" .; find . -name '*.log'; tail -f /var/log/syslog

# Permisos
chmod 644 file; chmod 755 dir; chown user:group file

# Usuarios
sudo adduser u; sudo usermod -aG sudo u; id u

# Procesos/servicios
ps aux | head; top; systemctl status ssh; journalctl -xe

# Paquetes (Debian/Ubuntu)
sudo apt update && sudo apt install pkg -y

# Red
ip a; ip r; ss -tulpen; ping -c4 8.8.8.8; curl -I https://example.com

# SSH
ssh user@host; scp file user@host:/path; rsync -avh src/ user@host:/dst/
```

---

## 22. Control de cambios

| Versión | Fecha | Descripción |
|---|---|---|
| 1.0 | 2026-12-03 | Creación del manual completo de Linux basado en fuente institucional `ARCHIVOS-LAB\ESTUDIOS`, con normalización profesional, sanitización de datos sensibles y aportes técnicos complementarios. |


## Infografía de síntesis analítica

![Infografía de síntesis analítica: Linux](./img/infografia_sintesis_analitica_linux.svg)

*Infografía didáctica de síntesis analítica: contexto, constantes, variables, relaciones, funciones, procesos, resultados y tests/pruebas.*


## Nota de mantenimiento y origen

- **Origen de datos:** `\\192.168.0.10\server-pen\ARCHIVOS-LAB\ESTUDIOS`.
- Mantener este manual actualizado ante cambios en distribuciones, herramientas y procedimientos del laboratorio.
- No incorporar credenciales, tokens, IPs sensibles o información personal en la documentación.
- Validar comandos en entorno de prueba antes de aplicarlos en producción.