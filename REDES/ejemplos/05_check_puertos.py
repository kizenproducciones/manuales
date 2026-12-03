#!/usr/bin/env python3
"""Escáner TCP básico para hosts autorizados.

Ejemplo:
  python 05_check_puertos.py 192.168.0.10 --ports 22,80,443,445,3389
"""

from __future__ import annotations

import argparse
import socket
from concurrent.futures import ThreadPoolExecutor, as_completed


def check_port(host: str, port: int, timeout: float) -> tuple[int, bool]:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(timeout)
        return port, s.connect_ex((host, port)) == 0


def parse_ports(value: str) -> list[int]:
    ports: list[int] = []
    for part in value.split(","):
        part = part.strip()
        if not part:
            continue
        if "-" in part:
            a, b = part.split("-", 1)
            ports.extend(range(int(a), int(b) + 1))
        else:
            ports.append(int(part))
    return sorted(set(p for p in ports if 1 <= p <= 65535))


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("host")
    ap.add_argument("--ports", default="22,53,80,443,445,3389")
    ap.add_argument("--timeout", type=float, default=1.5)
    ap.add_argument("--workers", type=int, default=100)
    args = ap.parse_args()

    ports = parse_ports(args.ports)
    print(f"Escaneo TCP autorizado: {args.host} ({len(ports)} puertos)")

    open_ports = []
    with ThreadPoolExecutor(max_workers=max(1, args.workers)) as ex:
        futures = [ex.submit(check_port, args.host, p, args.timeout) for p in ports]
        for fut in as_completed(futures):
            port, is_open = fut.result()
            if is_open:
                open_ports.append(port)
                print(f"[OPEN] {port}/tcp")

    if not open_ports:
        print("No se encontraron puertos abiertos en el rango indicado.")
    else:
        print("Abiertos:", ", ".join(str(p) for p in sorted(open_ports)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
