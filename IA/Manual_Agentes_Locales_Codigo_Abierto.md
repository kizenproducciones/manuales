# Guía Profesional para Agentes Locales de Código Abierto Gratuito

Guía didáctica para implementar y usar asistentes de programación con IA que se ejecuten localmente, con herramientas de código abierto y sin costo.

> **Metadatos del documento**
> - **Versión:** 1.0
> - **Fecha:** 2026-12-03
> - **Estado:** Vigente
> - **Origen de datos:** `\\192.168.0.10\server-pen\ARCHIVOS-LAB\ESTUDIOS`
> - **Fuente específica:** `\\192.168.0.10\server-pen\ARCHIVOS-LAB\ESTUDIOS` (contexto de estudios/laboratorio) y documentación técnica recopilada en este manual. Fuente específica en carpeta de IA del laboratorio: `\\192.168.0.10\server-pen\ARCHIVOS-LAB\ESTUDIOS\03_LAB_TECNICO\Inteligencia Artificial`.

## Ficha del documento

| Campo | Detalle |
|---|---|
| Audiencia | Estudiantes, desarrolladores, laboratorios y equipos técnicos con equipos básicos. |
| Alcance | Arquitectura, requisitos, selección de herramientas/modelos, instalación, configuración, uso y buenas prácticas para agentes locales. |
| Prerrequisitos | Conocimientos básicos de línea de comandos, Git y edición de código; equipo con capacidad para ejecutar modelos locales. |
| Cómo usar este manual | Seguir las secciones en orden para una implementación completa, o consultar la sección específica según la herramienta o problema. |

## Índice

- [Ficha del documento](#ficha-del-documento)
- [1. Introducción](#1-introducción)
- [2. Qué es un agente local de código abierto y por qué usarlo](#2-qué-es-un-agente-local-de-código-abierto-y-por-qué-usarlo)
  - [2.1 Diferencia clave: local vs. en la nube](#21-diferencia-clave:-local-vs-en-la-nube)
  - [2.2 Qué puede hacer un agente local](#22-qué-puede-hacer-un-agente-local)
- [3. Arquitectura de un agente local](#3-arquitectura-de-un-agente-local)
- [Control de cambios](#control-de-cambios)

## 1. Introducción

![Arquitectura de un agente local](./img/agente_local_arquitectura.svg)

*Cómo leer el diagrama: el LLM local razona y llama herramientas en un bucle hasta producir un resultado.*

- **Para qué sirve:** entender los componentes mínimos de un agente.
- **Cuándo usarlo:** al diseñar o evaluar un agente local.
- **Error común:** confundir chatbot (solo responde) con agente (planifica y actúa).

Un **agente local de código abierto gratuito** es un asistente de programación basado en IA que corre **enteramente en tu equipo**, usando modelos de lenguaje (LLM) de código abierto instalados localmente. No requiere crear cuenta, no envía tu código a servidores externos y no cobra por uso.

**¿Para quién es esta guía?**

- Estudiantes y equipos de desarrollo con recursos limitados.

- Laboratorios y escuelas con equipos básicos.

- Cualquier desarrollador que quiera privacidad y control sobre su código.

**Qué podrás hacer con este manual:**

- Instalar un asistente de IA local en tu computadora.

- Generar, explicar, refactorizar y probar código sin internet.

- Integrar el agente en tu flujo de trabajo con Git.

- Elegir el modelo adecuado según la memoria RAM y GPU de tu equipo.

---

## 2. Qué es un agente local de código abierto y por qué usarlo

![Agente local vs nube](./img/local_vs_nube.svg)

*Cómo leer el diagrama: compara ventajas y costos. La decisión depende del caso de uso, no de una moda.*

- **Para qué sirve:** elegir estrategia local, nube o híbrida.
- **Cuándo usarlo:** antes de seleccionar modelo/plataforma.
- **Error común:** enviar datos sensibles a la nube sin evaluación.

### 2.1 Diferencia clave: local vs. en la nube

| Característica | IA en la nube (GitHub Copilot, ChatGPT, etc.) | Agente local de código abierto |

|---|---|---|

| Costo | Suscripción mensual o pago por uso | Gratis (código abierto) |

| Privacidad | Tu código sale de tu equipo | Tu código nunca sale del equipo |

| Conexión | Requiere internet constante | Solo para descargar el modelo una vez |

| Control | Terceros gestionan el modelo | Tú eliges y controlas el modelo |

| Hardware | Servidores remotos | Tu propia computadora |

### 2.2 Qué puede hacer un agente local

- Escribir funciones nuevas a partir de una descripción en lenguaje natural.

- Explicar código legacy o desconocido paso a paso.

- Refactorizar código para mejorar legibilidad y mantenimiento.

- Generar pruebas unitarias y de integración.

- Detectar posibles errores o vulnerabilidades.

- Traducir código entre lenguajes (ej. Python a C#).

- Escribir documentación y comentarios.

---

## 3. Arquitectura de un agente local

Un agente local combina tres capas que residen en tu máquina:

```

┌─────────────────────────────────────────────────────────────────┐

│                      TU EQUIPO (localhost)                      │

│                                                                   │

│  ┌──────────────────┐      ┌──────────────┐      ┌──────────┐   │

│  │  Agente / UI     │      │  Motor de    │      │ Modelo   │   │

│  │  (CLI o Ext.)    │─────▶│  inferencia  │─────▶│ LLM      │   │

│  │  Aider / Cline   │      │  Ollama      │      │ Qwen     │   │

│  │  Continue / Tabby│      │  LM Studio   │      │ DeepSeek │   │

│  └──────────────────┘      └──────────────┘      └──────────┘   │

│           │                         ▲                             │

│           ▼                         │                             │

│  ┌─────────────────────────────────────────────────────────┐   │

│  │  Repositorio local (Git) + archivos de código fuente    │   │

│  └─────────────────────────────────────────────────────────┘   │

└─────────────────────────────────────────────────────────────────┘

```

> **Figura:** Arquitectura de un agente local de código abierto.

>

---


## Infografía de síntesis analítica

![Infografía de síntesis analítica: Agentes Locales Open Source](./img/infografia_sintesis_analitica_agentes.svg)

*Infografía didáctica de síntesis analítica: contexto, constantes, variables, relaciones, funciones, procesos, resultados y tests/pruebas.*


## Control de cambios

| Versión | Fecha | Descripción |
|---|---|---|
| 1.1 | 2026-12-03 | Mejora didáctica: diagramas SVG de arquitectura de agente local y comparación local/nube, bloques de lectura/uso/error común y normalización de imagen final a Markdown. |
| 1.0 | 2026-12-03 | Normalización profesional y trazabilidad de origen. |

> **Nota de mantenimiento:** Este manual conserva el contenido técnico original, con mejoras de formato, navegación y trazabilidad. Origen de datos: `\\192.168.0.10\server-pen\ARCHIVOS-LAB\ESTUDIOS`. Validar versiones de herramientas/modelos antes de actualizar instrucciones de instalación.
