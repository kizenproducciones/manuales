# Manuales Técnicos — Biblioteca de Síntesis

> Biblioteca profesional de manuales técnicos, guías prácticas y ejemplos para estudio, laboratorio y referencia operativa.  
> **Repositorio:** [kizenproducciones/manuales](https://github.com/kizenproducciones/manuales)

## Descripción

Este repositorio reúne manuales normalizados en Markdown, material de apoyo (imágenes, scripts, ejemplos y PDFs de referencia) organizados por áreas temáticas. El objetivo es contar con una base de conocimiento clara, didáctica y mantenible para aprendizaje y trabajo técnico.

## Origen y trazabilidad

- **Origen principal de datos:** `\\192.168.0.10\server-pen\ARCHIVOS-LAB\ESTUDIOS`
- Los manuales fueron sintetizados, normalizados y profesionalizados a partir de materiales de laboratorio/fuentes institucionales y aportes técnicos complementarios.
- Cuando se incorporó material de laboratorio, se **sanitizó información sensible** (credenciales, IPs internas, datos personales).
- Algunos contenidos fuente presentaban truncamiento o daño de codificación; esos casos se documentan en los propios manuales cuando aplica.

## Índice de áreas

| Área | Manual principal | Contenido destacado |
|---|---|---|
| [ANALISIS](./ANALISIS/) | [`Manual_Analisis.md`](./ANALISIS/Manual_Analisis.md) | Análisis técnico, diagnóstico y ejemplos |
| [BATS](./BATS/) | [`Manual_BAT.md`](./BATS/Manual_BAT.md) | Batch/CMD ejecutable desde PowerShell, archivos/carpetas, red local/Internet, avanzado y ejemplos BAT+Python |
| [C#](./C%23/) | [`Manual_CSharp.md`](./C%23/Manual_CSharp.md) | Fundamentos C#, OOP, colecciones, LINQ, persistencia (archivos/JSON/CSV/SQLite/EF Core/Repository) |
| [CODIGO](./CODIGO/) | [`Manual_Codigo.md`](./CODIGO/Manual_Codigo.md) | Buenas prácticas de código y referencias |
| [FORMULAS](./FORMULAS/) | [`Manual_Formulas.md`](./FORMULAS/Manual_Formulas.md) | Fórmulas y material técnico de referencia |
| [GIT](./GIT/) | [`Manual_Git.md`](./GIT/Manual_Git.md) | Flujo Git, comandos, buenas prácticas y ejemplos |
| [HARDWARE](./HARDWARE/) | [`Manual_Hardware.md`](./HARDWARE/Manual_Hardware.md) | Diagnóstico y fundamentos de hardware |
| [IA](./IA/) | [`Manual_InteligenciaArtificial.md`](./IA/Manual_InteligenciaArtificial.md), [`Manual_Agentes_Locales_Codigo_Abierto.md`](./IA/Manual_Agentes_Locales_Codigo_Abierto.md) | IA, agentes locales y recursos relacionados |
| [KOTLIN](./KOTLIN/) | [`Manual_Kotlin.md`](./KOTLIN/Manual_Kotlin.md) | Kotlin/Android, UI, Retrofit, persistencia (archivos/DataStore/JSON/SQLite/Room/SQL Server vía API) |
| [LINUX](./LINUX/) | [`Manual_Linux.md`](./LINUX/Manual_Linux.md) | Linux completo: CLI, permisos, procesos, paquetes, redes, SSH, seguridad, scripting, troubleshooting; incluye `img/` y `ejemplos/` |
| [METODOLOGIAS](./METODOLOGIAS/) | [`MANUAL_METODOLOGIAS.md`](./METODOLOGIAS/MANUAL_METODOLOGIAS.md) | Metodologías e ingeniería de software |
| [PYTHON](./PYTHON/) | [`Manual_Python.md`](./PYTHON/Manual_Python.md) | Python desde fundamentos a algoritmos, mini-proyecto GPS QR y persistencia (archivos/pathlib/CSV/JSON/SQLite/SQLAlchemy) |
| [REDES](./REDES/) | [`Manual_Redes.md`](./REDES/Manual_Redes.md) | Redes, diagnóstico y scripts de ejemplo |
| [SQL](./SQL/) | [`Manual_SQL.md`](./SQL/Manual_SQL.md) | SQL, consultas, modelado y práctica |
| [TABLET](./TABLET/) | [`Manual_Tablet.md`](./TABLET/Manual_Tablet.md) | Uso/configuración de tablet y material de apoyo |
| [WEB](./WEB/) | [`Manual_Web.md`](./WEB/Manual_Web.md) | Fundamentos web y ejemplos |

## Estructura del repositorio

```text
manuales/
├── README.md
├── ANALISIS/
├── BATS/
│   ├── Manual_BAT.md
│   ├── README.md
│   └── ejemplos/               # .bat y .py ejecutables
├── C#/
├── CODIGO/
├── FORMULAS/
├── GIT/
├── HARDWARE/
├── IA/
├── KOTLIN/
├── LINUX/
│   ├── Manual_Linux.md
│   ├── README.md
│   ├── img/                    # imágenes de apoyo
│   └── ejemplos/               # scripts de ejemplo
├── METODOLOGIAS/
├── PYTHON/
├── REDES/
│   └── ejemplos/               # scripts BAT de diagnóstico
├── SQL/
├── TABLET/
└── WEB/
```

> La estructura puede variar por área: algunas incluyen `ejemplos/`, `img/`, PDFs o material complementario.

## Convenciones de formato

Los manuales siguen un estándar profesional común:

- **Metadatos:** versión, fecha, estado, origen de datos.
- **Ficha del documento:** audiencia, alcance, prerrequisitos, uso.
- **Índice/TOC:** navegación por secciones.
- **Contenido técnico:** explicado paso a paso, con ejemplos y buenas prácticas.
- **Control de cambios:** historial de versiones.
- **Nota de mantenimiento y origen:** trazabilidad y criterios de actualización.

## Cómo usar este repositorio

1. **Navega por área:** entra a la carpeta del tema y abre su `Manual_*.md` o `README.md`.
2. **Lee en orden para aprender:** usa la TOC del manual para seguir el flujo didáctico.
3. **Usa como referencia rápida:** busca comandos, chuletas, checklists o tablas.
4. **Ejecuta ejemplos en entorno seguro:** especialmente scripts BAT, Shell, Python o comandos administrativos.
5. **Verifica antes de producción:** adapta rutas, credenciales, IPs y políticas a tu entorno.

## Requisitos sugeridos

Dependiendo del área, puedes necesitar:

- **Windows:** CMD/PowerShell para ejemplos BAT.
- **Linux/WSL/VM:** bash/shell para ejemplos Linux.
- **Python 3:** para scripts `.py`.
- **Git:** para manual y ejemplos de control de versiones.
- **.NET SDK / JDK / Kotlin / SQL tools:** según el manual correspondiente.
- **Visor Markdown/PDF:** VS Code, Obsidian, navegador o lector PDF.

## Buenas prácticas de seguridad

- No ejecutar scripts sin revisarlos previamente.
- No usar credenciales reales, tokens o IPs sensibles en ejemplos/documentación.
- Probar comandos destructivos o administrativos en entorno de laboratorio.
- Mantener respaldos antes de aplicar cambios de sistema/red/base de datos.
- Usar solo en equipos y redes propias o autorizadas las prácticas de diagnóstico/seguridad.

## Mantenimiento

- Actualizar el **Control de cambios** al modificar un manual.
- Preservar la trazabilidad al origen cuando se incorpore material nuevo.
- Mantener coherencia entre TOC, encabezados, enlaces y ejemplos.
- Evitar duplicar contenido: preferir referencias entre manuales.
- Normalizar codificación a UTF-8 en archivos Markdown.

## Contribución

1. Crear una rama para el cambio.
2. Editar el manual o agregar ejemplos con el formato estándar.
3. Verificar enlaces, rutas relativas y renderizado Markdown.
4. Actualizar versión/fecha/control de cambios del manual afectado.
5. Abrir Pull Request con descripción clara del cambio.

## Estado

- **Tipo:** Biblioteca de documentación técnica.
- **Formato principal:** Markdown (`.md`), con recursos complementarios (`.bat`, `.py`, `.sh`, imágenes, PDFs).
- **Última actualización relevante:** 2026-12-03.

---

> Este repositorio es una base de conocimiento viva: prioriza claridad, precisión técnica, seguridad y trazabilidad.