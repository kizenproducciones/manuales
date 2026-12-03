# Manual de Inteligencia Artificial

> **Descripción:** Manual normalizado con formato profesional para consulta y mantenimiento.
>
> **Metadatos**
> - Versión: 1.0
> - Fecha: 2026-12-03
> - Estado: Vigente
> - Origen de datos: `\\192.168.0.10\\server-pen\\ARCHIVOS-LAB\\ESTUDIOS`

## Ficha del documento

| Campo | Detalle |
|---|---|
| Audiencia | Estudiantes, técnicos y desarrolladores |
| Alcance | Contenido del manual y sus ejemplos asociados en la carpeta del área |
| Prerrequisitos | Conocimientos base del tema tratado en el manual |
| Cómo usar este manual | Revisar la ficha, seguir el índice y consultar las secciones técnicas según necesidad |


> **Alcance:** manual regenerado a partir de fuentes originales indicadas en `\\192.168.0.10\\server-pen\\ARCHIVOS-LAB\\ESTUDIOS\03_LAB_TECNICO\Inteligencia Artificial`.
>
> **Fuentes indicadas:**
> - `Smart Fridge & Culinary Assistant_ Create a sleek cooking assistant app where users snap a photo.._` (archivo grande, 20.257.883 bytes; exportación AI Studio/JSON con prompt y contenido embebido).
> - `NotebookLM Mind Map.png` (imagen, 2.976.401 bytes).
> - `NotebookLM Mind Map (2).png` (imagen, 1.777.796 bytes).
> - `Revisión Paso a Paso de X` (archivo, 1.390.305 bytes; exportación AI Studio/Gemini en formato JSON).
>
> **Fuente relacionada presente en la misma carpeta:** `Smart Fridge Culinary Assistant` (12.845 bytes; paquete/app exportada en formato ZIP con código React/TypeScript). Se menciona solo como artefacto complementario observable; no se inventan detalles ausentes.
>
> **Referencia de estructura:** `C:\desarrollo\SINTESIS\IA\Manual_InteligenciaArtificial.md` anterior, usado solo como guía de organización.

---

## Índice

1. [Objetivo del manual](#1-objetivo-del-manual)
2. [Fuentes inspeccionadas](#2-fuentes-inspeccionadas)
3. [Smart Fridge & Culinary Assistant](#3-smart-fridge--culinary-assistant)
4. [Artefacto relacionado: app Smart Fridge Culinary Assistant](#4-artefacto-relacionado-app-smart-fridge-culinary-assistant)
5. [Revisión Paso a Paso de X](#5-revisión-paso-a-paso-de-x)
6. [NotebookLM Mind Maps](#6-notebooklm-mind-maps)
7. [Conceptos de IA observados](#7-conceptos-de-ia-observados)
8. [Flujo de trabajo inferido](#8-flujo-de-trabajo-inferido)
9. [Límites, riesgos y buenas prácticas](#9-límites-riesgos-y-buenas-prácticas)
10. [Chuleta rápida](#10-chuleta-rápida)

---

## 1. Objetivo del manual

![Pipeline básico de un proyecto de IA](./img/pipeline_ia.svg)

*Cómo leer el diagrama: el modelo es solo una etapa; los datos, la evaluación y el monitoreo determinan el valor real.*

- **Para qué sirve:** entender el ciclo completo de una solución de IA.
- **Cuándo usarlo:** al planificar un proyecto o evaluar una propuesta de IA.
- **Error común:** concentrarse solo en el modelo y descuidar datos y métricas.

Este documento sintetiza evidencia observable en las fuentes indicadas sobre usos de Inteligencia Artificial en laboratorio: generación de aplicaciones asistidas por IA, análisis multimodal (imagen + texto), asistencia culinaria, y resolución explicada paso a paso de problemas.

El contenido prioriza lo verificable en los archivos inspeccionados. Cuando una fuente es una imagen y no puede leerse textualmente, se describe solo por nombre, metadatos visibles o contexto; no se inventa su contenido.

## 2. Fuentes inspeccionadas

| Fuente | Tipo observable | Evidencia verificable | Uso en este manual |
|---|---|---|---|
| `Smart Fridge & Culinary Assistant_ Create a sleek cooking assistant app where users snap a photo.._` | Exportación AI Studio/JSON (grande) | Contiene `chunkedPrompt` con prompt de usuario solicitando app culinaria; incluye referencia a imagen embebida (`arquitectura.png`, base64) y fragmentos de código generados. | Base para describir el caso de uso y requisitos de la app. |
| `Smart Fridge Culinary Assistant` | Paquete ZIP con app web | Contiene `metadata.json`, `index.html`, `index.tsx`, `App.tsx`, `types.ts`, `services/geminiService.ts` y componentes React. | Artefacto relacionado: confirma implementación generada. |
| `Revisión Paso a Paso de X` | Exportación AI Studio/Gemini JSON | `runSettings` indica `model: models/gemini-2.5-flash-image`, `responseModalities: [IMAGE, TEXT]`; prompt: "Revisa y resuelve paso a paso explicando"; respuesta modela problema de trigonometría con escalera/bombero. | Ejemplo de resolución paso a paso con modelo multimodal. |
| `NotebookLM Mind Map.png` | Imagen PNG | Nombre y tamaño observables; contenido visual no extraído textualmente. | Mencionada por contexto de nombre. |
| `NotebookLM Mind Map (2).png` | Imagen PNG | Nombre y tamaño observables; contenido visual no extraído textualmente. | Mencionada por contexto de nombre. |

## 3. Smart Fridge & Culinary Assistant

![Tipos de IA y casos de uso](./img/tipos_ia.svg)

*Cómo leer el diagrama: relaciona tipos de IA con problemas típicos; el caso Smart Fridge combina visión, recomendación y NLP.*

- **Para qué sirve:** mapear capacidades de IA a necesidades concretas.
- **Cuándo usarlo:** al definir alcance y componentes de una solución.
- **Error común:** elegir técnica por moda en vez de por problema/datos.

### 3.1 Caso de uso solicitado

El prompt observado en la exportación grande solicita:

- Crear una app de asistente culinario elegante.
- El usuario toma una foto de su heladera abierta.
- La IA identifica ingredientes visibles.
- Sugerir una lista desplazable de tarjetas de recetas.
- Incluir dificultad, tiempo estimado de preparación y calorías.
- Incluir filtro lateral para restricciones dietarias (ejemplos: vegetariana, keto).
- Al seleccionar una receta, abrir modo "Step-by-Step" con texto grande y lectura en voz alta para uso manos libres.
- Si falta un ingrediente esencial, permitir agregarlo con un clic a una pestaña simple "Shopping List".

### 3.2 Capacidades de IA implicadas

| Capacidad | Rol en la app | Evidencia |
|---|---|---|
| Visión por computadora / análisis de imagen | Identificar ingredientes desde foto de heladera. | Prompt solicita "snap a photo..." e "identify visible ingredients". |
| Generación de recetas con LLM | Proponer recetas, pasos, dificultad, tiempo y calorías. | Prompt solicita recipe cards y step-by-step mode. |
| Personalización por restricciones | Filtrar sugerencias por dieta. | Prompt menciona sidebar filter: vegetarian, keto. |
| Texto a voz / asistencia manos libres | Leer instrucciones durante la cocción. | Prompt solicita read-aloud capabilities. |
| Gestión de estado/UX | Lista de compras para faltantes. | Prompt solicita one-click addition to Shopping List. |

### 3.3 Valor práctico

El caso combina IA multimodal y UX orientada a tarea cotidiana: pasar de una imagen de ingredientes disponibles a una decisión accionable (receta, pasos, compras faltantes).

## 4. Artefacto relacionado: app Smart Fridge Culinary Assistant

El ZIP `Smart Fridge Culinary Assistant` contiene una implementación web observable:

### 4.1 Estructura observada

```text
metadata.json
index.tsx
index.html
types.ts
services/geminiService.ts
App.tsx
components/
  Sidebar.tsx
  Header.tsx
  FridgeScanner.tsx
  RecipeGrid.tsx
  CookingMode.tsx
  ShoppingList.tsx
```

### 4.2 Metadatos y permisos

`metadata.json` declara:

- Nombre: `Smart Fridge Culinary Assistant`.
- Descripción: tomar foto de la heladera y recibir sugerencias de recetas con IA.
- Permisos solicitados: `camera`, `microphone`.

### 4.3 Integración Gemini observada

`services/geminiService.ts` muestra:

- Uso de `@google/genai`.
- `analyzeFridgeImage(...)` envía imagen en base64 y prompt con restricciones dietarias.
- Solicita salida JSON estructurada con ingredientes y recetas (`name`, `difficulty`, `prepTime`, `calories`, `ingredients`, `steps`, `description`, `isMissing`).
- Modelo usado en generación de contenido: `gemini-3-pro-preview`.
- `speakText(...)` usa `gemini-2.5-flash-preview-tts` y configura audio (`Modality.AUDIO`, voz preconfigurada).

### 4.4 Componentes y experiencia de usuario

| Componente | Función observable |
|---|---|
| `Sidebar.tsx` | Filtros dietarios: Vegetarian, Vegan, Keto, Gluten Free, Paleo, Low Carb. |
| `FridgeScanner.tsx` | Carga/captura de imagen, estado de análisis, manejo de error. |
| `RecipeGrid.tsx` | Tarjetas con dificultad, tiempo, calorías y descripción. |
| `CookingMode.tsx` | Paso a paso, ingrediente faltante, botón de lectura en voz alta. |
| `ShoppingList.tsx` | Lista de compras, marcar/completar/eliminar, persistencia local. |
| `App.tsx` | Orquesta pestañas: Fridge, Recipes, Shopping. |

### 4.5 Nota técnica

La presencia de código generado no implica validación completa de seguridad, costos, privacidad o exactitud nutricional. Debe tratarse como prototipo o base de laboratorio.

## 5. Revisión Paso a Paso de X

### 5.1 Qué es el archivo

`Revisión Paso a Paso de X` es una exportación JSON de AI Studio/Gemini. Los campos observados incluyen:

- `runSettings.model`: `models/gemini-2.5-flash-image`.
- `responseModalities`: `["IMAGE", "TEXT"]`.
- Prompt de usuario: `Revisa y resuelve paso a paso explicando`.
- Contenido asociado a imagen de entrada (`driveImage` con id) y respuesta textual del modelo.

### 5.2 Problema observado en la respuesta

La respuesta visible comienza resolviendo un problema de trigonometría:

- Escalera hidráulica de bombero, longitud máxima 30 m.
- Ángulo máximo de elevación 60°.
- Persona en piso 14, altura 32 m.
- Preguntas: altura máxima alcanzada por la escalera; si la base se ubica a 3 m del edificio, si es posible el rescate.
- Cálculo mostrado: `sen(60°) = altura / 30`, resultado aproximado `25.98 m`.

### 5.3 Valor didáctico

Este artefacto evidencia un uso de IA multimodal para apoyar resolución explicada paso a paso. También muestra una limitación importante: la exportación incluye un `errorMessage: "An internal error has occurred."` en una parte del chunk modelado, por lo que no debe asumirse que la salida esté completa o validada.

## 6. NotebookLM Mind Maps

Se indicaron dos imágenes:

- `NotebookLM Mind Map.png`
- `NotebookLM Mind Map (2).png`

### 6.1 Lo verificable

- Existen en la carpeta fuente indicada.
- Sus nombres sugieren mapas mentales generados o exportados desde NotebookLM.
- La presencia de dos versiones "(2)" sugiere iteración o variante del mismo tipo de artefacto.

### 6.2 Límite de descripción

No se realizó extracción OCR ni interpretación visual en este entorno. Por política del pedido, **no se inventa** el contenido interno de los mapas. Para documentación detallada, conviene revisar manualmente los PNG y añadir los nodos/temas reales observados.

## 7. Conceptos de IA observados

| Concepto | Evidencia en fuentes | Observación |
|---|---|---|
| IA multimodal | Imagen de heladera en Smart Fridge; imagen/texto en Revisión Paso a Paso. | La IA recibe entradas visuales y genera salida útil. |
| LLM / modelo generativo | Generación de recetas, pasos y explicación trigonométrica. | La calidad depende del prompt y validación. |
| Prompting | Prompt detallado de app; prompt corto de resolución paso a paso. | La especificidad del prompt cambia el resultado. |
| Salida estructurada | Esquema JSON para ingredientes/recetas en `geminiService.ts`. | Facilita integrar IA en UI. |
| TTS (Text-to-Speech) | `speakText` con modelo TTS. | Habilita uso manos libres. |
| Prototipado asistido por IA | Exportación grande + ZIP de app. | Útil para acelerar MVP; requiere revisión humana. |

## 8. Flujo de trabajo inferido

```text
1. Definir necesidad
   - Ej.: asistente culinario desde foto de heladera.
   - Ej.: resolver problema con explicación paso a paso.

2. Preparar entrada
   - Imagen (heladera, ejercicio, diagrama).
   - Texto/prompt con objetivo y restricciones.

3. Invocar modelo de IA
   - Modelo multimodal o generativo según tarea.
   - Solicitar formato de salida útil (texto, JSON, audio).

4. Integrar en aplicación o documento
   - UI con escaneo, tarjetas, filtros, modo paso a paso.
   - Exportar/registrar resultado para revisión.

5. Validar
   - Verificar ingredientes, recetas, calorías, cálculos y completitud.
   - Revisar errores de exportación o respuestas incompletas.
```

## 9. Límites, riesgos y buenas prácticas

- **No inventar contenido visual:** los mapas mentales solo se describen por nombre/contexto.
- **Verificar exactitud:** recetas, calorías y cálculos matemáticos deben revisarse antes de uso real.
- **Completitud de exportaciones:** la exportación de Gemini muestra un error interno; revisar archivos antes de usarlos como evidencia única.
- **Privacidad:** fotos de heladera, cámaras y micrófonos implican datos personales/sensibles; definir consentimiento y retención.
- **Seguridad de API:** no exponer claves; usar backend/proxy y controles de acceso.
- **Dependencia del modelo:** fijar versión de modelo, evaluar costos y tener fallback.
- **Accesibilidad:** el modo voz y texto grande son positivos; validar contraste, navegación y soporte móvil.

## 10. Chuleta rápida

| Necesidad | Enfoque observado | Fuente |
|---|---|---|
| Generar recetas desde foto | IA multimodal + salida JSON + UI de recetas | Smart Fridge & Culinary Assistant |
| Aplicar restricciones dietarias | Filtros en sidebar + prompt con restricciones | Smart Fridge Culinary Assistant |
| Cocinar manos libres | Modo paso a paso + TTS | Smart Fridge Culinary Assistant |
| Comprar faltantes | Marcar ingrediente faltante y agregar a Shopping List | Smart Fridge Culinary Assistant |
| Explicar problema paso a paso | Prompt directo + modelo Gemini multimodal | Revisión Paso a Paso de X |
| Sintetizar temas visualmente | Mapas mentales NotebookLM (solo nombre/contexto) | NotebookLM Mind Map PNGs |


## Infografía de síntesis analítica

![Infografía de síntesis analítica: Inteligencia Artificial](./img/infografia_sintesis_analitica_ia.svg)

*Infografía didáctica de síntesis analítica: contexto, constantes, variables, relaciones, funciones, procesos, resultados y tests/pruebas.*


## Control de cambios

| Versión | Fecha | Descripción |
|---|---|---|
| 1.1 | 2026-12-03 | Mejora didáctica: diagramas SVG de pipeline IA y tipos/casos de uso, bloques de lectura/uso/error común y normalización de imagen final a Markdown. |
| 1.0 | 2026-12-03 | Normalización profesional y trazabilidad de origen. |

## Nota de mantenimiento y origen

- **Origen de datos:** `\\192.168.0.10\\server-pen\\ARCHIVOS-LAB\\ESTUDIOS`.
- Mantener este manual actualizado cuando cambien los materiales fuente o los procedimientos técnicos.
- Preservar la trazabilidad de rutas, ejemplos y referencias del área correspondiente.
