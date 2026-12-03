#!/usr/bin/env bash
# Diagnóstico básico de red en Linux.
# Uso: bash 03_diagnostico_red_linux.sh [gateway] [host1 host2 ...]
# Ejecutar solo en redes/equipos propios o autorizados.

set -u
GATEWAY="${1:-192.168.0.1}"
shift || true
TARGETS=("$@")
if [ ${#TARGETS[@]} -eq 0 ]; then
  TARGETS=("8.8.8.8")
fi

section() { printf '\n==== %s ====\n' "$1"; }
has() { command -v "$1" >/dev/null 2>&1; }

section "Fecha / Host"
date
hostname
whoami

section "Interfaces e IP"
if has ip; then ip addr show; else ifconfig -a || true; fi

section "Rutas"
if has ip; then ip route; else route -n || true; fi

section "DNS"
if [ -f /etc/resolv.conf ]; then cat /etc/resolv.conf; fi

section "Vecinos ARP/NDP"
if has ip; then ip neigh; else arp -a || true; fi

section "Conectividad"
for t in "$GATEWAY" "${TARGETS[@]}"; do
  if ping -c 2 -W 2 "$t" >/dev/null 2>&1; then
    echo "[OK] ping $t"
  else
    echo "[FALLA] ping $t"
  fi
done

section "DNS resolución"
if has getent; then getent hosts google.com || true; fi
if has dig; then dig +short google.com | head -n 5; elif has nslookup; then nslookup google.com || true; fi

section "Puertos/sockets locales"
if has ss; then ss -tulpen | head -n 40; elif has netstat; then netstat -tulpen | head -n 40; fi

section "Traceroute (opcional)"
if has traceroute; then traceroute -m 10 8.8.8.8 | head -n 15; else echo "traceroute no instalado"; fi

section "Nmap discovery (opcional, autorizado)"
if has nmap; then
  echo "Ejemplo: nmap -sn 192.168.0.0/24"
  echo "Ejemplo: nmap -sV <host-autorizado>"
else
  echo "nmap no instalado"
fi
