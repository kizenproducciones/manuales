"""02 - Variables, entrada y bucles (equivalente al BAT)."""
from __future__ import annotations

import sys


def main() -> None:
    print("=" * 42)
    print("  02 - VARIABLES, ENTRADA Y ENTORNO")
    print("=" * 42)

    curso = "Python"
    print(f"Curso: {curso}")

    nombre = input("Ingresa tu nombre (Enter para 'Invitado'): ").strip() or "Invitado"
    print(f"Hola, {nombre}!")

    print()
    print(f"Script: {sys.argv[0]}")
    print(f"Argumento 1: {sys.argv[1] if len(sys.argv) > 1 else ''}")
    print(f"Todos los argumentos: {sys.argv[1:]}")

    a, b = 5, 3
    print()
    print(f"Aritmetica: {a} + {b} = {a + b}")

    print()
    print("Contando:")
    for i, item in enumerate(["alpha", "beta", "gamma"], start=1):
        print(f"  {i}. {item}")


if __name__ == "__main__":
    main()
