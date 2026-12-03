#!/usr/bin/env python3
"""Genera un reporte de diagnóstico de red en JSON/CSV.

Uso:
  python 06_reporte_red_json.py --hosts 192.168.0.1 8.8.8.8 --ports 80 443 445 --json reporte.json --csv reporte.csv
"""

from __future__ import annotations

import argparse
import csv
import json
import platform
import socket
import subprocess
from datetime import datetime
from pathlib import Path


def ping(host: str) -> bool:
    is_win = platform.system().lower() == "windows"
    cmd = ["ping", "-n", "1", "-w", "1500", host] if is_win else ["ping", "-c", "1", "-W", "2", host]
    try:
        return subprocess.run(cmd, capture_output=True, text=True, timeout=5).returncode == 0
    except Exception:
        return False


def tcp_open(host: str, port: int, timeout: float = 1.5) -> bool:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(timeout)
        return s.connect_ex((host, port)) == 0


def resolve(host: str) -> str:
    try:
        return socket.gethostbyname(host)
    except Exception as e:
        return f"ERROR:{e}"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--hosts", nargs="*", default=["192.168.0.1", "8.8.8.8"])
    ap.add_argument("--ports", nargs="*", type=int, default=[53, 80, 443, 445])
    ap.add_argument("--json", dest="json_out", default="")
    ap.add_argument("--csv", dest="csv_out", default="")
    args = ap.parse_args()

    rows = []
    for host in args.hosts:
        ip = resolve(host)
        alive = ping(host)
        for port in args.ports:
            rows.append({
                "fecha": datetime.now().isoformat(timespec="seconds"),
                "host": host,
                "ip": ip,
                "ping": alive,
                "port": port,
                "tcp_open": tcp_open(host, port),
            })

    report = {
        "meta": {
            "generated_at": datetime.now().isoformat(timespec="seconds"),
            "system": platform.platform(),
            "local_host": socket.gethostname(),
        },
        "results": rows,
    }

    print(json.dumps(report, indent=2, ensure_ascii=False))

    if args.json_out:
        Path(args.json_out).write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
        print(f"\nJSON guardado en: {args.json_out}")
    if args.csv_out:
        with open(args.csv_out, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0].keys()) if rows else ["fecha","host","ip","ping","port","tcp_open"])
            w.writeheader()
            w.writerows(rows)
        print(f"CSV guardado en: {args.csv_out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
