"""03 - Manejo de archivos y carpetas (equivalente al BAT)."""
from __future__ import annotations

import shutil
import tempfile
from pathlib import Path


def main() -> None:
    print("=" * 42)
    print("  03 - MANEJO DE ARCHIVOS Y CARPETAS")
    print("=" * 42)

    base = Path(tempfile.gettempdir()) / "DemoPython_Archivos"
    if base.exists():
        shutil.rmtree(base)
    (base / "docs").mkdir(parents=True)
    (base / "backup").mkdir()

    print("[1] Creando archivo...")
    nota = base / "docs" / "nota.txt"
    nota.write_text(
        "Linea 1 - Hola Python\nLinea 2 - Manejo de archivos\nLinea 3 - ERROR de ejemplo\n",
        encoding="utf-8",
    )

    print("[2] Copiando archivo...")
    copia = base / "backup" / "nota_copia.txt"
    shutil.copy2(nota, copia)

    print("[3] Renombrando/moviendo...")
    renombrada = base / "backup" / "nota_renombrada.txt"
    copia.replace(renombrada)

    print("[4] Listando estructura...")
    for p in sorted(base.rglob("*")):
        tipo = "DIR " if p.is_dir() else "FILE"
        print(f"  {tipo} {p.relative_to(base)}")

    print("\n[5] Buscando 'ERROR'...")
    for i, line in enumerate(nota.read_text(encoding="utf-8").splitlines(), start=1):
        if "error" in line.lower():
            print(f"  {i}: {line}")

    print("\n[6] Limpieza...")
    shutil.rmtree(base)
    print("Carpeta demo eliminada correctamente.")


if __name__ == "__main__":
    main()
