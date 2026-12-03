#!/usr/bin/env python3
"""Análisis básico de CSV con biblioteca estándar.

Ejemplo:
  python 02_analisis_csv.py datos.csv --columna estado --salida reporte.json
"""

from __future__ import annotations

import argparse
import csv
import json
from collections import Counter, defaultdict
from pathlib import Path
from statistics import mean


def is_number(value: str) -> bool:
    try:
        float(value)
        return True
    except Exception:
        return False


def analyze(path: Path, category_col: str | None) -> dict:
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        rows = list(reader)
        fields = reader.fieldnames or []

    report = {
        "archivo": str(path),
        "filas": len(rows),
        "columnas": fields,
        "nulos_por_columna": {},
        "duplicados": 0,
        "numericas": {},
        "frecuencia_categoria": {},
    }

    # nulos
    for col in fields:
        report["nulos_por_columna"][col] = sum(1 for r in rows if (r.get(col) or "").strip() == "")

    # duplicados (fila completa)
    seen = set()
    dup = 0
    for r in rows:
        key = tuple((r.get(c) or "").strip() for c in fields)
        if key in seen:
            dup += 1
        else:
            seen.add(key)
    report["duplicados"] = dup

    # métricas numéricas
    for col in fields:
        vals = [float((r.get(col) or "").strip()) for r in rows if is_number((r.get(col) or "").strip())]
        if vals:
            report["numericas"][col] = {
                "count": len(vals),
                "min": min(vals),
                "max": max(vals),
                "avg": mean(vals),
            }

    # frecuencia categórica
    if category_col and category_col in fields:
        c = Counter((r.get(category_col) or "").strip() or "(vacío)" for r in rows)
        report["frecuencia_categoria"] = dict(c.most_common())

    return report


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("csv", help="Archivo CSV a analizar")
    ap.add_argument("--columna", help="Columna categórica para frecuencia", default=None)
    ap.add_argument("--salida", help="Guardar reporte JSON", default="")
    ap.add_argument("--csv", dest="csv_out", help="Guardar resumen numérico en CSV", default="")
    args = ap.parse_args()

    report = analyze(Path(args.csv), args.columna)
    print(json.dumps(report, indent=2, ensure_ascii=False))

    if args.salida:
        Path(args.salida).write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
        print(f"\nJSON guardado: {args.salida}")

    if args.csv_out:
        with open(args.csv_out, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(["columna", "count", "min", "max", "avg"])
            for col, m in report["numericas"].items():
                w.writerow([col, m["count"], m["min"], m["max"], m["avg"]])
        print(f"CSV guardado: {args.csv_out}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
