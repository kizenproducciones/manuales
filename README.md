# SINTESIS — Biblioteca Técnica de Estudio

> **Versión:** 1.0  
> **Fecha de actualización:** 2026-12-03  
> **Origen de datos:** `\\192.168.0.10\server-pen\ARCHIVOS-LAB\ESTUDIOS`  
> **Ubicación local:** `C:\desarrollo\SINTESIS`

## Propósito

Este directorio centraliza manuales técnicos, guías prácticas y material de apoyo para estudio, laboratorio y consulta rápida. El contenido está organizado por áreas temáticas, con un formato profesional homogéneo para facilitar lectura, mantenimiento y reutilización.

## Alcance

- Manuales en Markdown (`Manual_*.md` / `MANUAL_*.md`) como fuente principal.
- Ejemplos ejecutables o de referencia (scripts, código fuente, HTML, imágenes).
- Material complementario (PDF, DOCX, CSV) cuando aporta valor de referencia.

## Estructura del repositorio

| Área | Manual principal | Contenido de apoyo | Estado |
|---|---|---|---|
| `ANALISIS/` | `Manual_Analisis.md` | Scripts Python/BAT, ejemplo HTML | Activo |
| `BATS/` | `README.md` | *(pendiente)* | En preparación |
| `C#/` | `Manual_CSharp.md` | Ejemplos C#, PDF | Activo |
| `CODIGO/` | `Manual_Codigo.md` | PDFs de referencia | Activo |
| `FORMULAS/` | `Manual_Formulas.md` | Script Python, PDF | Activo |
| `GIT/` | `Manual_Git.md` | Ejemplos Git, `.gitignore` | Activo |
| `HARDWARE/` | `Manual_Hardware.md` | Imágenes, checklist, BAT, CSV | Activo |
| `IA/` | `Manual_InteligenciaArtificial.md`, `Manual_Agentes_Locales_Codigo_Abierto.md` | *(sin carpeta de ejemplos)* | Activo |
| `KOTLIN/` | `Manual_Kotlin.md` | Ejemplos Kotlin | Activo |
| `LINUX/` | `README.md` | *(pendiente)* | En preparación |
| `METODOLOGIAS/` | `MANUAL_METODOLOGIAS.md` | DOCX, PDFs, anexos en `DESARROLLO/` | Activo |
| `PYTHON/` | `Manual_Python.md` | Ejemplos por tema y mini-proyecto | Activo |
| `REDES/` | `Manual_Redes.md` | Scripts BAT/PS1/SH/PY, imágenes | Activo |
| `SQL/` | `Manual_SQL.md` | Scripts SQL, PDF | Activo |
| `TABLET/` | `Manual_Tablet.md` | PDF guía Samsung | Activo |
| `WEB/` | `Manual_Web.md` | Ejemplos HTML/CSS/JS/C#/Razor, imágenes | Activo |

## Estándar de formato profesional

Todos los manuales deben cumplir, como mínimo, con:

1. **Encabezado profesional**: título, descripción, versión, fecha, origen, audiencia y alcance.
2. **Tabla de contenidos** clara y navegable.
3. **Estructura coherente**: objetivos, conceptos, procedimientos, ejemplos, buenas prácticas, troubleshooting/FAQ cuando aplique.
4. **Trazabilidad**: referencia al origen de datos (`\\192.168.0.10\server-pen\ARCHIVOS-LAB\ESTUDIOS`) y a fuentes específicas cuando existan.
5. **Formato limpio**: Markdown consistente, tablas legibles, bloques de código con lenguaje, rutas y comandos claros.
6. **Mantenimiento**: sección final con control de cambios o nota de mantenimiento.

## Convenciones editoriales

- **Idioma:** español técnico, claro y directo.
- **Codificación:** UTF-8.
- **Estilo:** títulos jerárquicos (`#`, `##`, `###`), listas cortas, tablas para comparaciones.
- **Código:** usar fences con lenguaje (`bash`, `powershell`, `python`, `sql`, `csharp`, etc.).
- **Rutas Windows:** usar backticks para rutas y comandos.
- **Imágenes:** incluir texto alternativo y ubicación relativa.

## Flujo de mantenimiento

1. Revisar fuente origen en `\\192.168.0.10\server-pen\ARCHIVOS-LAB\ESTUDIOS`.
2. Actualizar contenido técnico y ejemplos.
3. Normalizar formato según el estándar de esta biblioteca.
4. Verificar enlaces relativos, rutas y legibilidad.
5. Registrar fecha de actualización y cambios relevantes en el manual.

## Nota

Las carpetas `BATS/` y `LINUX/` se mantienen en la estructura para completar la cobertura temática. Su contenido será incorporado cuando se consolide el material fuente correspondiente.