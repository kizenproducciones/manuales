# Ejemplos de diagnóstico de redes

Ejemplos didácticos para acompañar `../Manual_Redes.md`. Ejecutar solo en redes/equipos propios o con autorización.

| Archivo | Plataforma | Qué hace |
|---|---|---|
| `01_diagnostico_red_windows.bat` | Windows (CMD) | Genera reporte de red: ipconfig, ARP, rutas, netstat, SMB, ping, firewall |
| `02_diagnostico_red_powershell.ps1` | Windows (PowerShell) | Diagnóstico moderno con `Get-NetIPConfiguration`, `Test-NetConnection`, DNS |
| `03_diagnostico_red_linux.sh` | Linux | IP, rutas, DNS, ping, traceroute, sockets, nmap opcional |
| `04_diagnostico_red.py` | Multiplataforma | Chequeos DNS, gateway, hosts y puertos TCP; salida legible |
| `05_check_puertos.py` | Multiplataforma | Escáner TCP básico para host autorizado |
| `06_diagnostico_red_menu.bat` | Windows (CMD) | Menú interactivo para comandos de diagnóstico de red |
| `07_reporte_red_json.py` | Multiplataforma | Reporte de ping/DNS/puertos TCP en JSON y CSV |

## Uso rápido

```powershell
# Windows CMD
.\01_diagnostico_red_windows.bat
.\06_diagnostico_red_menu.bat

# PowerShell
powershell -ExecutionPolicy Bypass -File .\02_diagnostico_red_powershell.ps1 -Gateway 192.168.0.1 -Targets 192.168.0.10,192.168.0.11

# Linux
bash ./03_diagnostico_red_linux.sh 192.168.0.1 192.168.0.10

# Python
python ./04_diagnostico_red.py --gateway 192.168.0.1 --hosts 192.168.0.10 192.168.0.11 --ports 22 80 443 445
python ./05_check_puertos.py 192.168.0.10 --ports 22,80,443,445,3389
python ./07_reporte_red_json.py --hosts 192.168.0.1 8.8.8.8 --ports 53 80 443 445 --json reporte.json --csv reporte.csv
```