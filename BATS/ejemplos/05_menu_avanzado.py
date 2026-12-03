"""05 - Menú avanzado con logging (equivalente al BAT)."""
from __future__ import annotations

import ctypes
import os
import platform
import subprocess
import tempfile
from datetime import datetime
from pathlib import Path


LOG = Path(__file__).resolve().parent / "demo_avanzado_python.log"


def log(msg: str) -> None:
    LOG.parent.mkdir(parents=True, exist_ok=True)
    with LOG.open("a", encoding="utf-8") as f:
        f.write(f"[{datetime.now().isoformat(sep=' ', timespec='seconds')}] {msg}\n")


def is_admin() -> bool:
    if platform.system().lower() != "windows":
        return os.geteuid() == 0  # type: ignore[attr-defined]
    try:
        return bool(ctypes.windll.shell32.IsUserAnAdmin())
    except Exception:
        return False


def ping(host: str = "8.8.8.8") -> bool:
    cmd = ["ping", "-n", "2", host] if platform.system().lower() == "windows" else ["ping", "-c", "2", host]
    return subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=False).returncode == 0


def main() -> None:
    log("Inicio")
    actions = {
        "1": ("Info sistema", lambda: print(f"{platform.node()} | {platform.system()} {platform.release()}")),
        "2": ("Crear demo en TEMP", lambda: print((Path(tempfile.gettempdir()) / "DemoPython_Menu").mkdir(exist_ok=True) or Path(tempfile.gettempdir()) / "DemoPython_Menu")),
        "3": ("Listar .py en carpeta", lambda: print("\n".join(p.name for p in Path(__file__).parent.glob("*.py")))),
        "4": ("Ping 8.8.8.8", lambda: print("OK" if ping() else "FALLO")),
        "5": ("Fecha actual", lambda: print(datetime.now())),
        "6": ("Es admin", lambda: print(is_admin())),
    }
    while True:
        print("\n=== 05 - MENU AVANZADO PYTHON ===")
        for k, (name, _) in actions.items():
            print(f"{k}. {name}")
        print("0. Salir")
        op = input("Opción: ").strip()
        if op == "0":
            log("Fin")
            break
        action = actions.get(op)
        if not action:
            print("Opción inválida")
            log(f"Opcion invalida: {op}")
            continue
        name, fn = action
        fn()
        log(name)


if __name__ == "__main__":
    main()
