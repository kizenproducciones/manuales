"""01 - Hola mundo en Python (equivalente al BAT)."""
from datetime import datetime
import getpass
import os
import platform
from pathlib import Path


def main() -> None:
    print("=" * 42)
    print("  01 - HOLA MUNDO PYTHON")
    print("=" * 42)
    print("Hola, mundo desde un script Python.")
    print()
    print(f"Fecha/Hora: {datetime.now().isoformat(sep=' ', timespec='seconds')}")
    print(f"Usuario: {getpass.getuser()}")
    print(f"Equipo: {platform.node()}")
    print(f"Directorio actual: {Path.cwd()}")
    print(f"Carpeta del script: {Path(__file__).resolve().parent}")
    print(f"SO: {platform.system()} {platform.release()}")


if __name__ == "__main__":
    main()
