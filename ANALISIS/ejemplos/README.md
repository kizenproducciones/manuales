# Ejemplos - Análisis

Estos ejemplos apoyan la práctica del manual. No reemplazan los modelos de análisis (casos de uso, UML, MER), pero sirven para **recopilar evidencia, analizar datos y documentar hallazgos**.

| Archivo | Tipo | Relación con el manual | Uso |
|---|---|---|---|
| `01_checklist_analisis.py` | Python | Secciones 3, 5, 9, 10 | Genera una plantilla/checklist de análisis en Markdown |
| `02_analisis_csv.py` | Python (stdlib) | Sección 3.2 y 9 (evidencia) | Analiza un CSV: columnas, nulos, duplicados, métricas y frecuencias |
| `03_reporte_diagnostico.bat` | Batch | Sección 3.2 y 9 (evidencia técnica) | Captura evidencia técnica básica en Windows para diagnóstico |
| `analisis_cuentas.html` | HTML | Apoyo de visualización de datos | Ejemplo de análisis/visualización en página local; útil como artefacto de análisis de datos, no como modelo UML/MER de sistemas |

## Comandos

```bash
python 01_checklist_analisis.py --proyecto "Sistema Solicitudes" --salida checklist.md
python 02_analisis_csv.py datos.csv --salida reporte.json
python 02_analisis_csv.py datos.csv --columna estado --csv salida_resumen.csv
03_reporte_diagnostico.bat
```

## Recomendación didáctica

Al usar estos ejemplos, registra la trazabilidad:

- **Fuente:** archivo, sistema, entrevista u observación.
- **Hallazgo:** qué se detectó en los datos/evidencia.
- **Requisito/decisión:** qué implica para el sistema.
- **Validación:** cómo se comprobará.
