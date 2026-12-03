# Ejemplos - Análisis

| Archivo | Tipo | Uso |
|---|---|---|
| `analisis_cuentas.html` | HTML | Ejemplo rescatado de análisis visual/financiero en página local |
| `01_checklist_analisis.py` | Python | Genera plantilla/checklist de análisis en Markdown |
| `02_analisis_csv.py` | Python (stdlib) | Analiza un CSV: columnas, nulos, duplicados, métricas y frecuencias |
| `03_reporte_diagnostico.bat` | Batch | Captura evidencia técnica básica en Windows para análisis |

## Comandos

```bash
python 01_checklist_analisis.py --proyecto "Sistema Ventas" --salida checklist.md
python 02_analisis_csv.py datos.csv --salida reporte.json
python 02_analisis_csv.py datos.csv --columna estado --csv salida_resumen.csv
03_reporte_diagnostico.bat
```