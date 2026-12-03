#!/usr/bin/env python3
"""Genera una plantilla Markdown para análisis de sistemas/datos/diagnóstico."""

from __future__ import annotations

import argparse
from datetime import date
from pathlib import Path


TEMPLATE = """# Checklist de Análisis — {proyecto}

- Fecha: {fecha}
- Responsable: ____________________
- Fuente/evidencia: ____________________

## 1. Contexto
- [ ] Problema definido
- [ ] Alcance definido (qué incluye / qué no)
- [ ] Stakeholders identificados

## 2. Levantamiento
- [ ] Entrevistas realizadas
- [ ] Taller/JAD (si aplica)
- [ ] Encuestas/observación/documentos revisados
- [ ] Hallazgos registrados

## 3. Requisitos
- [ ] Requisitos funcionales
- [ ] Requisitos no funcionales
- [ ] Reglas de negocio
- [ ] Criterios de aceptación
- [ ] Priorización (Must/Should/Could/Won't)

## 4. Modelado
- [ ] Proceso actual (as-is)
- [ ] Proceso propuesto (to-be)
- [ ] DFD / Caso de uso / UML (según aplique)
- [ ] MER/DER (si aplica)

## 5. Datos / Evidencia
- [ ] Fuente de datos identificada
- [ ] Calidad de datos revisada (nulos, duplicados, formato)
- [ ] Métricas calculadas
- [ ] Evidencia adjunta

## 6. Riesgos y validación
- [ ] Riesgos identificados
- [ ] Mitigaciones propuestas
- [ ] Validación con usuario/stakeholder
- [ ] Trazabilidad requisito-modelo-prueba

## 7. Conclusiones y acciones
- Hallazgos clave:
  - 
- Recomendaciones:
  - 
- Próximos pasos:
  - 
"""


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--proyecto", default="Proyecto")
    ap.add_argument("--salida", default="checklist_analisis.md")
    args = ap.parse_args()

    content = TEMPLATE.format(proyecto=args.proyecto, fecha=date.today().isoformat())
    Path(args.salida).write_text(content, encoding="utf-8")
    print(f"Checklist generado: {args.salida}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
