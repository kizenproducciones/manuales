# Manuales SINTESIS

Repositorio de manuales técnicos y didácticos organizados por área. El contenido está orientado a estudio, práctica de laboratorio y referencia rápida, con enfoque en claridad, trazabilidad y uso responsable de información.

## Objetivo

Centralizar en un solo lugar manuales en formato Markdown, con recursos de apoyo (imágenes/diagramas SVG y ejemplos) para facilitar el aprendizaje y la consulta técnica.

## Índice de manuales

| Área | Manual principal | Recursos | Descripción |
|---|---|---|---|
| ANALISIS | [`ANALISIS/Manual_Analisis.md`](./ANALISIS/Manual_Analisis.md) | `img/`, `ejemplos/` | Análisis de sistemas: levantamiento, requisitos, procesos, casos de uso, UML, MER/ER, trazabilidad y validación. |
| BATS | [`BATS/Manual_BAT.md`](./BATS/Manual_BAT.md) | `img/`, `ejemplos/` | Scripts Batch/CMD en Windows, ejecución desde PowerShell, archivos/carpetas, red, automatización y Python. |
| C# | [`C#/Manual_CSharp.md`](./C#/Manual_CSharp.md) | `img/`, `ejemplos/` | Fundamentos de C#, POO, colecciones/LINQ, archivos, JSON, SQLite/ADO.NET, EF Core y buenas prácticas. |
| CODIGO | [`CODIGO/Manual_Codigo.md`](./CODIGO/Manual_Codigo.md) | `img/` | Código limpio y construcción de software: nombres, funciones, errores, pruebas, TDD, refactorización y calidad. |
| FORMULAS | [`FORMULAS/Manual_Formulas.md`](./FORMULAS/Manual_Formulas.md) | `img/`, `ejemplos/` | Matemáticas/fórmulas de apoyo: aritmética, álgebra, geometría, resolución de problemas y aplicación práctica. |
| GIT | [`GIT/Manual_Git.md`](./GIT/Manual_Git.md) | `img/`, `ejemplos/` | Git y flujo de trabajo: estados, commits, ramas, merge, remoto y buenas prácticas de colaboración. |
| HARDWARE | [`HARDWARE/Manual_Hardware.md`](./HARDWARE/Manual_Hardware.md) | `img/`, `ejemplos/` | Hardware y arquitectura: componentes, ESD, PSU, BIOS/UEFI, CPU, RAM, almacenamiento, diagnóstico y laboratorio. |
| IA | [`IA/Manual_InteligenciaArtificial.md`](./IA/Manual_InteligenciaArtificial.md) | `img/` | Fundamentos y casos de IA: pipeline, tipos de IA, evaluación y aplicación práctica. |
| IA | [`IA/Manual_Agentes_Locales_Codigo_Abierto.md`](./IA/Manual_Agentes_Locales_Codigo_Abierto.md) | `img/` | Agentes locales de código abierto: arquitectura, herramientas, privacidad, local vs nube y buenas prácticas. |
| KOTLIN | [`KOTLIN/Manual_Kotlin.md`](./KOTLIN/Manual_Kotlin.md) | `img/`, `ejemplos/` | Kotlin: sintaxis, null safety, funciones, clases, colecciones, Android, Retrofit/corrutinas y persistencia. |
| LINUX | [`LINUX/Manual_Linux.md`](./LINUX/Manual_Linux.md) | `img/`, `ejemplos/` | Linux: arquitectura, terminal, archivos, permisos, procesos, paquetes, redes y administración básica. |
| METODOLOGIAS | [`METODOLOGIAS/MANUAL_METODOLOGIAS.md`](./METODOLOGIAS/MANUAL_METODOLOGIAS.md) | `img/` | Metodologías y calidad de software: proceso, requisitos, diseño, pruebas, gestión, evolución y casos. |
| PYTHON | [`PYTHON/Manual_Python.md`](./PYTHON/Manual_Python.md) | `img/`, `ejemplos/` | Python: fundamentos, estructuras, funciones, módulos, archivos, persistencia y ejercicios prácticos. |
| REDES | [`REDES/Manual_Redes.md`](./REDES/Manual_Redes.md) | `img/`, `ejemplos/` | Redes: OSI/TCP-IP, IP/DNS, dispositivos, protocolos, diagnóstico Windows/Linux, VPN/Tailscale y laboratorio. |
| SQL | [`SQL/Manual_SQL.md`](./SQL/Manual_SQL.md) | `img/` | SQL: consultas SELECT, filtros, orden, funciones, JOINs y práctica con esquema de empleados. |
| TABLET | [`TABLET/Manual_Tablet.md`](./TABLET/Manual_Tablet.md) | `img/` | Uso y configuración de Samsung Galaxy Tab S6 Lite: inicio, redes, seguridad, apps y mantenimiento. |
| WEB | [`WEB/Manual_Web.md`](./WEB/Manual_Web.md) | `img/`, `ejemplos/` | Desarrollo web: HTML, CSS, JavaScript, HTTP, MVC, persistencia, CRUD y buenas prácticas. |

## Estructura del repositorio

```text
.
├── README.md
├── ANALISIS/
│   ├── Manual_Analisis.md
│   ├── img/
│   └── ejemplos/
├── BATS/
├── C#/
├── CODIGO/
├── FORMULAS/
├── GIT/
├── HARDWARE/
├── IA/
├── KOTLIN/
├── LINUX/
├── METODOLOGIAS/
├── PYTHON/
├── REDES/
├── SQL/
├── TABLET/
└── WEB/
```

Cada área puede contener:

- `Manual_*.md` / `MANUAL_*.md`: manual principal.
- `img/`: diagramas SVG e imágenes de apoyo.
- `ejemplos/`: scripts, código, plantillas o ejercicios.
- Material de referencia adicional (PDFs u otros recursos) cuando aplica.

## Convenciones

- **Formato:** Markdown (`.md`), codificación UTF-8.
- **Diagramas:** preferentemente SVG para facilitar visualización y versionado.
- **Didáctica:** los manuales incluyen explicaciones, tablas, diagramas y bloques “para qué sirve/cuándo usar/error común” cuando aplica.
- **Trazabilidad:** los manuales incluyen metadatos/control de cambios y referencia de origen cuando corresponde.
- **Sanitización:** no se deben incluir credenciales, tokens, claves Wi-Fi, datos personales o información sensible de laboratorio.

## Cómo usar

1. Elige el área en la tabla de índice.
2. Abre el manual principal (`Manual_*.md`).
3. Revisa `img/` para diagramas y `ejemplos/` para práctica.
4. Ejecuta ejemplos en un entorno de prueba antes de usarlos en sistemas reales.

## Origen y mantenimiento

- Parte del contenido fue sintetizado y normalizado desde materiales de estudio/laboratorio en `\\192.168.0.10\server-pen\ARCHIVOS-LAB\ESTUDIOS` (cuando aplica por manual).
- Los manuales se actualizan de forma incremental, manteniendo control de cambios y coherencia entre índice, contenido y recursos.
- Antes de publicar cambios, revisar: enlaces internos, rutas de imágenes, codificación UTF-8 y ausencia de datos sensibles.

## Contribución

- Mantener el estilo del manual existente.
- Agregar diagramas en `img/` y referenciarlos con rutas relativas.
- Incluir ejemplos ejecutables o reproducibles en `ejemplos/`.
- Documentar cambios relevantes en la sección de control de cambios del manual.
