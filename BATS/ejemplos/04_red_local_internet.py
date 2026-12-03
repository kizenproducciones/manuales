"""04 - Diagnóstico de red local e Internet (equivalente al BAT)."""
from __future__ import annotations

import platform
import socket
import subprocess
import tempfile
from datetime import datetime
from pathlib import Path
from urllib.request import urlopen


def ping(host: str, count: int = 2, timeout: int = 1000) -> bool:
    system = platform.system().lower()
    if system == "windows":
        cmd = ["ping", "-n", str(count), "-w", str(timeout), host]
    else:
        cmd = ["ping", "-c", str(count), host]
    r = subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=False)
    return r.returncode == 0


def dns_resolve(host: str) -> bool:
    try:
        socket.getaddrinfo(host, None)
        return True
    except OSError:
        return False


def http_status(url: str) -> str:
    try:
        with urlopen(url, timeout=10) as r:  # noqa: S310 - URL fija de ejemplo
            return str(getattr(r, "status", 200))
    except Exception as exc:  # noqa: BLE001 - script didáctico
        return f"ERROR {exc}"


def main() -> None:
    print("=" * 42)
    print("  04 - RED LOCAL E INTERNET")
    print("=" * 42)
    print("Uso: solo en equipos/redes propias o autorizadas.\n")

    checks = [
        ("Localhost", ping("127.0.0.1")),
        ("Internet/IP 8.8.8.8", ping("8.8.8.8")),
        ("DNS example.com", dns_resolve("example.com")),
    ]
    for name, ok in checks:
        print(f"[{'OK' if ok else 'FALLO'}] {name}")
    print(f"[HTTP] example.com -> {http_status('https://example.com')}")

    log = Path(tempfile.gettempdir()) / "demo_red_python.txt"
    log.write_text(
        f"Diagnostico {datetime.now().isoformat(sep=' ', timespec='seconds')}\n"
        + "\n".join(f"{n}: {ok}" for n, ok in checks),
        encoding="utf-8",
    )
    print(f"\nLog generado: {log}")


if __name__ == "__main__":
    main()
