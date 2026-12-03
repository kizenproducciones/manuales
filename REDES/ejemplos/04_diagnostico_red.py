#!/usr/bin/env python3
"""Diagnóstico básico de red multiplataforma.

Uso autorizado solamente. Realiza checks DNS, ping, y puertos TCP.
"""

from __future__ import annotations

import argparse
import platform
import socket
import subprocess
from datetime import datetime


def ping(host: str, count: int = 2, timeout: int = 2) -> bool:
    system = platform.system().lower()
    if "windows" in system:
        cmd = ["ping", "-n", str(count), "-w", str(timeout * 1000), host]
    else:
        cmd = ["ping", "-c", str(count), "-W", str(timeout), host]
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout * count + 3)
        return r.returncode == 0
    except Exception:
        return False


def resolve_dns(name: str) -> str:
    try:
        return socket.gethostbyname(name)
    except Exception as e:
        return f"ERROR: {e}"


def tcp_open(host: str, port: int, timeout: float = 2.0) -> bool:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(timeout)
        return s.connect_ex((host, port)) == 0


def main() -> int:
    p = argparse.ArgumentParser(description="Diagnóstico de red básico")
    p.add_argument("--gateway", default="192.168.0.1")
    p.add_argument("--hosts", nargs="*", default=[])
    p.add_argument("--ports", nargs="*", type=int, default=[80, 443, 445])
    p.add_argument("--dns", default="google.com")
    args = p.parse_args()

    targets = [args.gateway, "8.8.8.8"] + args.hosts
    # dedupe preserving order
    seen = set()
    targets = [t for t in targets if not (t in seen or seen.add(t))]

    print(f"== Diagnóstico de red == {datetime.now().isoformat(timespec='seconds')}")
    print(f"Sistema: {platform.platform()}")
    print(f"Host local: {socket.gethostname()}")

    print("\n[DNS]")
    print(f"{args.dns} -> {resolve_dns(args.dns)}")

    print("\n[Ping]")
    for t in targets:
        ok = ping(t)
        print(f"{t:20} {'OK' if ok else 'FALLA'}")

    print("\n[Puertos TCP]")
    for t in targets:
        for port in args.ports:
            ok = tcp_open(t, port)
            print(f"{t:20} {port:>5} {'OPEN' if ok else 'CLOSED/FILTERED'}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
