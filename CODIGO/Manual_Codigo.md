# Manual de Código Limpio y Construcción de Software

> Síntesis didáctica y profesional de principios y prácticas para escribir, leer, mantener y refactorizar software limpio, basada en Clean Code (Robert C. Martin) y Code Complete (Steve C. McConnell).
>
> **Metadatos del documento**
> 
> | Campo | Valor |
> |---|---|
> | Versión | 1.1 |
> | Fecha | 2026-12-03 |
> | Estado | Vigente |
> | Origen de datos | `\\192.168.0.10\server-pen\ARCHIVOS-LAB\ESTUDIOS` |
> | Fuente específica | `C:\desarrollo\SINTESIS\CODIGO\Codigo completo steve mconnell 2da ed.pdf`; `C:\desarrollo\SINTESIS\CODIGO\Codigo limpio - Robert Cecil Martin.pdf` |

## Ficha del documento

| Campo | Detalle |
|---|---|
| Audiencia | Desarrolladores de software, estudiantes de programación y equipos técnicos que busquen mejorar la calidad del código. |
| Alcance | Principios de código limpio, nombres, funciones, comentarios, formato, manejo de errores, pruebas, refactorización, calidad de software, code smells y buenas prácticas. |
| Prerrequisitos | Experiencia básica en programación en al menos un lenguaje. Familiaridad con control de versiones recomendada. |
| Cómo usar este manual | Consultar por tema según la necesidad (nombrado, funciones, errores, pruebas). Usar la chuleta rápida como checklist de revisión de código. |

---

## Índice

- [Ficha del documento](#ficha-del-documento)
- [1. Por qué importa el código limpio](#1-por-qué-importa-el-código-limpio)
  - [Aportes de Clean Code](#aportes-de-clean-code)
  - [Aportes de Code Complete](#aportes-de-code-complete)
  - [Beneficios prácticos](#beneficios-prácticos)
- [2. Principios de código limpio](#2-principios-de-código-limpio)
  - [Principios clave](#principios-clave)
  - [Reglas de trabajo](#reglas-de-trabajo)
- [3. Nombres con intención](#3-nombres-con-intención)
  - [Recomendaciones de Clean Code](#recomendaciones-de-clean-code)
  - [Recomendaciones de Code Complete](#recomendaciones-de-code-complete)
  - [Ejemplos](#ejemplos)
- [4. Funciones y rutinas](#4-funciones-y-rutinas)
  - [Clean Code: funciones](#clean-code-funciones)
  - [Code Complete: rutinas de alta calidad](#code-complete-rutinas-de-alta-calidad)
  - [Comparación rápida](#comparación-rápida)
- [5. Comentarios](#5-comentarios)
  - [Cuándo sí](#cuándo-sí)
  - [Cuándo no](#cuándo-no)
  - [Regla práctica](#regla-práctica)
- [6. Formato y legibilidad](#6-formato-y-legibilidad)
  - [Clean Code](#clean-code)
  - [Code Complete](#code-complete)
  - [Prácticas recomendadas](#prácticas-recomendadas)
- [7. Objetos, estructuras de datos y clases](#7-objetos-estructuras-de-datos-y-clases)
  - [Objetos y estructuras de datos (Clean Code)](#objetos-y-estructuras-de-datos-clean-code)
  - [Clases (Clean Code)](#clases-clean-code)
  - [Clases y ADT (Code Complete)](#clases-y-adt-code-complete)
  - [Buenas interfaces de clase](#buenas-interfaces-de-clase)
- [8. Manejo de errores y programación defensiva](#8-manejo-de-errores-y-programación-defensiva)
  - [Clean Code: errores](#clean-code-errores)
  - [Code Complete: programación defensiva](#code-complete-programación-defensiva)
  - [Guía práctica](#guía-práctica)
- [9. Pruebas, TDD y refactorización](#9-pruebas-tdd-y-refactorización)
  - [Clean Code: pruebas limpias](#clean-code-pruebas-limpias)
  - [Las tres leyes de TDD](#las-tres-leyes-de-tdd)
  - [Code Complete: calidad y verificación](#code-complete-calidad-y-verificación)
  - [Refactorización segura](#refactorización-segura)
- [10. Construcción de software según Code Complete](#10-construcción-de-software-según-code-complete)
  - [10.1 Diseño en construcción](#101-diseño-en-construcción)
  - [10.2 Pseudocódigo Programming Process (PPP)](#102-pseudocódigo-programming-process-ppp)
  - [10.3 Variables y tipos de datos](#103-variables-y-tipos-de-datos)
  - [10.4 Calidad del software](#104-calidad-del-software)
  - [10.5 Construcción colaborativa](#105-construcción-colaborativa)
- [11. Code smells y heurísticas](#11-code-smells-y-heurísticas)
  - [Olores comunes de Clean Code](#olores-comunes-de-clean-code)
  - [Heurísticas prácticas](#heurísticas-prácticas)
  - [Señales de alerta en construcción (Code Complete)](#señales-de-alerta-en-construcción-code-complete)
- [12. Comparaciones prácticas](#12-comparaciones-prácticas)
  - [Cómo usar ambos libros juntos](#cómo-usar-ambos-libros-juntos)
- [13. Chuleta rápida](#13-chuleta-rápida)
  - [Antes de escribir](#antes-de-escribir)
  - [Mientras escribes](#mientras-escribes)
  - [Antes de dar por terminado](#antes-de-dar-por-terminado)
  - [Señales de refactorización](#señales-de-refactorización)
- [14. Fuentes y limitaciones](#14-fuentes-y-limitaciones)
  - [Fuentes](#fuentes)
  - [Cobertura usada para esta regeneración](#cobertura-usada-para-esta-regeneración)
  - [Limitaciones](#limitaciones)
- [Control de cambios](#control-de-cambios)
- [Nota de mantenimiento y origen](#nota-de-mantenimiento-y-origen)

---
## 1. Por qué importa el código limpio

El código se lee muchas más veces de lo que se escribe. Lo que parece un ahorro al escribir código descuidado se convierte después en costo de comprensión, depuración, modificación y riesgo.

![Código limpio vs deuda técnica](./img/deuda_tecnica_calidad.svg)

*Cómo leer el diagrama: compara dos caminos. El código descuidado acelera al inicio pero acumula deuda técnica; el código limpio mantiene velocidad sostenible.*

- **Para qué sirve:** justificar por qué la calidad interna importa en el negocio y en el equipo.
- **Cuándo usarlo:** al evaluar atajos, refactorización o estándares de calidad.
- **Error común:** creer que "después lo arreglo" sin pruebas ni tiempo asignado; la deuda se multiplica.

### Aportes de Clean Code

Robert C. Martin plantea que el código incorrecto puede frenar a un equipo hasta volverlo improductivo. La mejora no depende solo de intención: requiere disciplina, atención al detalle y la capacidad de distinguir código limpio de código problemático. La “regla del Boy Scout” resume la actitud: dejar el código un poco mejor de como se encontró.

### Aportes de Code Complete

Steve McConnell ubica la **construcción de software** como actividad central del desarrollo: incluye diseño detallado, codificación, depuración, pruebas unitarias e integración. La calidad de la construcción afecta directamente la calidad del producto. McConnell también enfatiza que la construcción es una de las pocas actividades garantizadas en todo proyecto, por lo que mejorarla tiene impacto real incluso en contextos imperfectos.

### Beneficios prácticos

| Beneficio | Impacto |
|---|---|
| Legibilidad | Reduce el tiempo para entender y modificar código. |
| Mantenibilidad | Facilita cambios seguros y evolución del sistema. |
| Menos defectos | Mejora la detección temprana y reduce regresiones. |
| Mejor colaboración | El equipo comparte un estándar común de calidad. |
| Menor deuda técnica | Evita que el costo de cambio crezca sin control. |

---

## 2. Principios de código limpio

Clean Code no define una sola regla mágica, sino un conjunto de criterios que apuntan a la claridad y la intención.

### Principios clave

| Principio | Qué significa | Señal práctica |
|---|---|---|
| **Claridad** | El código revela su intención. | Se entiende sin explicación oral. |
| **Simplicidad** | Hace lo necesario, sin complejidad accidental. | Cada pieza tiene un propósito claro. |
| **Expresividad** | Nombres y estructura comunican el diseño. | El “qué” y “por qué” son visibles. |
| **Poca duplicación** | Una idea o regla tiene una representación principal. | Cambiar una regla no requiere editar muchos lugares. |
| **Cuidado** | El autor prestó atención a detalles y errores. | No hay basura, atajos ocultos o casos ignorados. |

### Reglas de trabajo

- **Escribir para humanos primero.** El compilador acepta casi todo; el equipo no.
- **Pequeños pasos.** Cambios pequeños, verificables y reversibles.
- **Refactorizar continuamente.** La limpieza no es una fase final excepcional.
- **Dejar evidencia en pruebas.** El comportamiento esperado debe poder verificarse.
- **No justificar el desorden.** La presión de plazo no convierte el código incorrecto en profesional.

---

## 3. Nombres con intención

Los nombres son la herramienta más básica de comunicación en el código. Un buen nombre evita comentarios innecesarios y reduce errores de interpretación.

### Recomendaciones de Clean Code

- **Revelar intención:** el nombre debe decir qué es, qué hace o por qué existe.
- **Evitar desinformación:** no llamar “lista” a algo que no lo es, ni usar nombres engañosos.
- **Hacer distinciones significativas:** `data1/data2` no comunican diferencia real.
- **Usar nombres pronunciables y buscables:** facilitan conversación y búsqueda.
- **Evitar codificaciones innecesarias:** prefijos y notaciones heredadas suelen agregar ruido.
- **Una palabra por concepto:** no mezclar `fetch/get/retrieve` sin criterio.
- **Añadir contexto útil:** `state` puede ser ambiguo; `addressState` puede ser claro.
- **No añadir contexto redundante:** evitar prefijos que repiten lo obvio.

### Recomendaciones de Code Complete

McConnell dedica un capítulo completo al poder de los nombres de variables. Destaca que el mejor nombre suele ser el que describe completa y precisamente la entidad representada. También recomienda:

- Elegir nombres orientados al **problema**, no a la implementación.
- Usar longitud adecuada: ni crípticos ni excesivamente largos.
- Considerar el alcance: nombres cortos pueden ser aceptables en ámbitos pequeños.
- Usar convenciones consistentes para variables, constantes, clases y miembros.

### Ejemplos

```text
Malo:   d, calc, flag, data2, proc()
Mejor:  diasTranscurridos, calcularTotalConDescuento, esActivo, facturaPendiente, procesarPago()
```

```csharp
// Malo
int d;
bool flag;
void proc(int a, int b) { }

// Mejor
int diasDesdeUltimoPago;
bool tieneDescuentoAplicado;
decimal CalcularTotalConImpuesto(decimal subtotal, decimal tasaImpuesto) { ... }
```

---

## 4. Funciones y rutinas

Tanto Clean Code como Code Complete coinciden: las funciones/rutinas deben ser pequeñas, comprensibles y con propósito claro.

![Anatomía de una función limpia](./img/funcion_limpia.svg)

*Cómo leer el diagrama: contrasta una función enfocada con una confusa. Observa nombre, cantidad de argumentos, responsabilidad y efectos secundarios.*

- **Para qué sirve:** diseñar funciones/rutinas fáciles de leer, probar y reutilizar.
- **Cuándo usarlo:** al crear o refactorizar lógica con muchos parámetros, ramas o efectos secundarios.
- **Error común:** usar flags booleanos o funciones que hacen "de todo" en lugar de extraer responsabilidades.

### Clean Code: funciones

- **Pequeñas:** preferir funciones cortas y con poco sangrado.
- **Hacen una cosa:** una función debe tener una responsabilidad clara.
- **Un nivel de abstracción por función:** no mezclar lógica de alto nivel con detalles de bajo nivel.
- **Nombres descriptivos:** mejor un nombre largo y claro que uno corto y ambiguo.
- **Pocos argumentos:** idealmente 0–2; más argumentos aumentan complejidad.
- **Evitar argumentos bandera:** suelen indicar que la función hace más de una cosa.
- **Sin efectos secundarios ocultos:** no modificar estado inesperado.
- **Separar comando y consulta:** una función consulta o modifica, idealmente no ambas.
- **Preferir excepciones a códigos de error:** separa flujo normal del manejo de fallos.
- **No repetirse (DRY):** la duplicación multiplica el costo de cambio.

### Code Complete: rutinas de alta calidad

McConnell agrega criterios de construcción:

- **Razones válidas para crear una rutina:** reducir complejidad, evitar duplicación, ocultar secuencias, mejorar portabilidad, facilitar cambios, aislar detalles.
- **Diseño en el nivel de rutina:** cohesión fuerte, nombre claro, parámetros comprensibles.
- **Parámetros:** documentar, ordenar con criterio, evitar demasiados; usar objetos cuando tenga sentido.
- **Funciones:** si devuelve valor, que el nombre y el contrato lo hagan evidente.
- **Longitud:** no hay número mágico, pero la claridad y cohesión mandan.

### Comparación rápida

| Aspecto | Clean Code | Code Complete |
|---|---|---|
| Tamaño | Muy pequeño, una cosa. | Tan pequeña como permita la cohesión y claridad. |
| Enfoque | Legibilidad y diseño limpio. | Calidad de construcción y diseño detallado. |
| Parámetros | Minimizar; evitar flags. | Diseñar interfaz clara; documentar y ordenar. |
| Reutilización | Extraer duplicación y conceptos. | Crear rutinas por razones de diseño y mantenimiento. |

---

## 5. Comentarios

El mejor comentario es el que no hace falta porque el código se explica solo. Pero los comentarios útiles existen cuando aportan intención, advertencia o contexto que el código no puede expresar bien.

### Cuándo sí

- **Legales o de licencia**, cuando son requeridos.
- **Informativos**, con cuidado de no duplicar lo obvio.
- **Intención:** por qué se eligió una solución.
- **Clarificación:** cuando se interactúa con código externo difícil de cambiar.
- **Advertencia de consecuencias:** por ejemplo, costo, riesgo o comportamiento no evidente.
- **TODO/FIXME:** solo si son concretos y rastreables.

### Cuándo no

- **Comentarios que compensan código malo.** Mejor reescribir.
- **Redundantes:** repetir lo que el nombre ya dice.
- **Engañosos u obsoletos:** son peor que no comentar.
- **Código comentado:** debe eliminarse; para eso existe el control de versiones.
- **Marcadores de ruido:** separadores, cierres obvios, atribuciones innecesarias.

### Regla práctica

```text
Antes de comentar, preguntar:
1. ¿Puedo renombrar algo para que se entienda?
2. ¿Puedo extraer una función con nombre claro?
3. ¿El comentario explica el “por qué” y no el “qué” obvio?
``` 

---

## 6. Formato y legibilidad

El formato no es estética superficial: es una herramienta de comunicación. Un código bien formateado reduce carga cognitiva.

### Clean Code

- **Formato vertical:** separar conceptos, mantener cercanía entre código relacionado.
- **Metáfora del periódico:** lo importante arriba; detalles abajo.
- **Declaraciones cerca de su uso:** especialmente variables locales.
- **Funciones relacionadas juntas:** quien llama cerca de quien es llamado, cuando sea posible.
- **Formato horizontal:** espacios para legibilidad, líneas razonables, sangrado consistente.
- **Reglas de equipo:** el estilo compartido vale más que la preferencia individual.

### Code Complete

McConnell relaciona el formato con la comprensión del programa y la prevención de errores. El estilo consistente, el buen layout y las convenciones claras ayudan a leer la estructura y detectar anomalías.

### Prácticas recomendadas

| Práctica | Recomendación |
|---|---|
| Indentación | Consistente en todo el proyecto. |
| Longitud de línea | Evitar líneas que obliguen a desplazamiento horizontal. |
| Agrupación | Separar bloques conceptuales con espacios en blanco. |
| Convenciones | Usar un formateador/linter cuando exista. |
| Consistencia de equipo | Priorizar el estándar del repositorio. |

---

## 7. Objetos, estructuras de datos y clases

### Objetos y estructuras de datos (Clean Code)

Clean Code diferencia dos modelos:

| Modelo | Fortalezas | Costos |
|---|---|---|
| **Objetos** | Ocultan datos y exponen comportamiento; facilitan agregar nuevos tipos. | Puede ser más difícil agregar nuevas operaciones en jerarquías existentes. |
| **Estructuras de datos** | Exponen datos; facilitan agregar nuevas funciones que operan sobre ellos. | Puede ser más difícil agregar nuevos tipos sin modificar funciones. |

La **Ley de Demeter** sugiere evitar cadenas de llamadas que exponen estructura interna: no “hablar con extraños”. También advierte contra híbridos mitad objeto, mitad estructura de datos.

### Clases (Clean Code)

- **Pequeñas y cohesionadas.** Tamaño medido por responsabilidades, no solo por líneas.
- **SRP — Responsabilidad Única.** Una clase debe tener una razón clara para cambiar.
- **Alta cohesión.** Métodos y variables deben estar relacionados.
- **Organizar para el cambio.** Aislar dependencias, usar abstracciones cuando reduzcan acoplamiento.
- **Encapsulación.** Exponer lo necesario; proteger invariantes.

### Clases y ADT (Code Complete)

McConnell recomienda pensar en **Tipos de Datos Abstractos (ADT)**: una colección de datos y operaciones que definen una abstracción coherente. Beneficios:

- Ocultar detalles de implementación.
- Cambios localizados.
- Interfaz más expresiva y correcta.
- Mejor capacidad de prueba y mantenimiento.
- Trabajo en el dominio del problema, no en detalles de bajo nivel.

### Buenas interfaces de clase

- Presentar una abstracción consistente.
- Evitar exponer detalles internos innecesarios.
- Minimizar acoplamiento.
- Favorecer cohesión fuerte.
- Diseñar pensando en cómo se usará la clase, no solo en cómo se implementa.

---

## 8. Manejo de errores y programación defensiva

![Manejo de errores y programación defensiva](./img/manejo_errores_defensivo.svg)

*Cómo leer el diagrama: valida en las fronteras externas, trabaja con datos confiables dentro y maneja fallos con contexto claro.*

- **Para qué sirve:** diseñar un comportamiento robusto ante entradas inválidas y fallos.
- **Cuándo usarlo:** en APIs, formularios, lectura de archivos, red, BD y reglas de negocio.
- **Error común:** capturar excepciones y silenciarlas, o devolver `null` sin contrato claro.

### Clean Code: errores

- **Usar excepciones** en lugar de códigos de retorno cuando el lenguaje lo permita.
- **Escribir primero el flujo try/catch/finally** cuando corresponda, para definir comportamiento ante fallo.
- **Proveer contexto** en excepciones: qué operación falló y con qué datos relevantes.
- **Definir excepciones según necesidades del llamador.**
- **No devolver null** si se puede evitar; considerar objetos vacíos, Optional o contratos claros.
- **No pasar null** salvo que exista una razón muy fuerte y explícita.

### Code Complete: programación defensiva

McConnell trata la defensa como diseño consciente ante entradas inválidas, estados inesperados y defectos. Técnicas relevantes:

- **Validar entradas**, especialmente en fronteras externas.
- **Usar aserciones** para documentar y verificar supuestos internos.
- **Elegir técnica de manejo de errores:** retornar código neutral, recuperar, propagar, registrar, cerrar o usar excepciones según contexto.
- **Barricadas:** validar datos en los límites y trabajar internamente con datos confiables.
- **No abusar de la defensiva:** demasiado chequeo puede oscurecer la lógica; demasiado poco deja el sistema vulnerable.
- **Definir política para producción:** qué aserciones, logs y verificaciones permanecen activos.

### Guía práctica

| Situación | Enfoque recomendado |
|---|---|
| Entrada externa/insegura | Validar y rechazar o sanear. |
| Invariante interno | Aserción o verificación de desarrollo. |
| Error esperado del dominio | Excepción/resultado específico y manejable. |
| Fallo irrecuperable | Registrar contexto, fallar de forma segura. |
| API pública | Contrato claro: qué acepta, qué devuelve, qué errores lanza. |

---

## 9. Pruebas, TDD y refactorización

![Ciclo TDD: Red-Green-Refactor](./img/tdd_red_green_refactor.svg)

*Cómo leer el diagrama: primero una prueba falla (Red), luego se implementa lo mínimo para pasar (Green), y finalmente se mejora el diseño sin cambiar comportamiento (Refactor).*

- **Para qué sirve:** desarrollar con retroalimentación rápida y red de seguridad.
- **Cuándo usarlo:** al agregar comportamiento nuevo o corregir defectos con prueba que lo reproduzca.
- **Error común:** refactorizar sin pruebas; sin verificación, el cambio puede romper comportamiento.

### Clean Code: pruebas limpias

Las pruebas son parte del código y deben mantenerse con calidad. Una prueba sucia termina siendo un pasivo. Martin enfatiza:

- **Legibilidad, legibilidad, legibilidad** en pruebas.
- **Un concepto por prueba** o una intención clara.
- **Pruebas rápidas, independientes, repetibles, auto-validables y oportunas** (F.I.R.S.T.).
- Las pruebas habilitan el cambio: sin pruebas, refactorizar da miedo.

### Las tres leyes de TDD

1. No escribir código de producción sin una prueba fallando.
2. No escribir más prueba de la necesaria para fallar.
3. No escribir más código de producción del necesario para pasar la prueba.

El valor de TDD no es solo “tener tests”, sino obtener diseño guiado por verificabilidad y ciclos cortos de retroalimentación.

### Code Complete: calidad y verificación

McConnell muestra que la calidad no depende de una sola técnica. Inspecciones, revisiones, pruebas, diseño y prácticas de construcción se complementan. La construcción de calidad incluye verificación temprana, detección de defectos y disciplina técnica.

### Refactorización segura

```text
1. Asegurar cobertura o prueba que caracterice el comportamiento.
2. Hacer un cambio pequeño.
3. Ejecutar pruebas.
4. Revisar claridad del diseño.
5. Repetir.
``` 

Refactorizar cambia el diseño interno **sin cambiar el comportamiento observable**. Si no hay forma de verificar comportamiento, el riesgo crece.

---

## 10. Construcción de software según Code Complete

Code Complete aporta una visión amplia de la construcción como disciplina de ingeniería.

### 10.1 Diseño en construcción

- El diseño es inevitable: ocurre antes o durante la codificación.
- Es un proceso heurístico: se basa en principios, no en recetas mecánicas.
- Objetivos: manejar complejidad, facilitar mantenimiento, favorecer extensibilidad, bajo acoplamiento y alta cohesión.
- Heurísticas útiles: ocultar información, identificar áreas propensas a cambiar, usar abstracciones, separar interfaz e implementación, evitar acoplamiento excesivo.

### 10.2 Pseudocódigo Programming Process (PPP)

McConnell propone usar pseudocódigo para pensar antes de escribir código definitivo:

1. Describir la rutina en lenguaje natural/pseudocódigo.
2. Revisar el pseudocódigo.
3. Convertirlo en código real.
4. Verificar y limpiar.

Esto ayuda a separar el diseño de la escritura mecánica y a detectar problemas temprano.

### 10.3 Variables y tipos de datos

- Inicializar variables cerca de su uso.
- Mantener alcance lo más pequeño posible.
- Cada variable con un propósito claro.
- Elegir nombres descriptivos y consistentes.
- Usar tipos adecuados; evitar abusar de tipos primitivos cuando un tipo del dominio comunica mejor.
- Cuidar estructuras, punteros/referencias y datos globales: el estado compartido aumenta riesgo.

### 10.4 Calidad del software

McConnell describe características de calidad como corrección, usabilidad, eficiencia, confiabilidad, integridad, adaptabilidad, precisión, robustez y mantenibilidad. No todas pesan igual en todos los proyectos: hay que decidir conscientemente.

También destaca que las técnicas de calidad tienen efectividad relativa distinta. Las revisiones, inspecciones y pruebas se complementan; no conviene depender de una sola.

### 10.5 Construcción colaborativa

Las revisiones de código, inspecciones, pair programming y walkthroughs mejoran calidad y difunden conocimiento. La clave es usarlas con objetivo técnico claro, no como ritual burocrático.

---

## 11. Code smells y heurísticas

Los *code smells* son señales de que el diseño puede estar deteriorándose. No son pruebas absolutas, pero indican dónde mirar.

### Olores comunes de Clean Code

| Categoría | Olor | Qué revisar |
|---|---|---|
| Comentarios | Comentarios redundantes, obsoletos o de ruido | ¿El código puede expresarse mejor? |
| Entorno | Build/test complejos o frágiles | ¿Se puede construir y probar con pasos simples? |
| Funciones | Demasiados argumentos, flags, efectos secundarios | ¿La función hace una sola cosa? |
| Nombres | Ambiguos, desinformativos, inconsistentes | ¿El nombre revela intención? |
| Duplicación | Reglas o lógica repetida | ¿Se puede abstraer sin oscurecer? |
| Abstracción | Datos expuestos inapropiadamente, híbridos | ¿Respeta encapsulación? |
| Complejidad | Condicionales anidadas, código muerto | ¿Puede simplificarse? |
| Pruebas | Cobertura insuficiente, pruebas frágiles o lentas | ¿Protegen el comportamiento relevante? |

### Heurísticas prácticas

- **DRY:** no duplicar conocimiento.
- **SRP:** una razón de cambio por módulo/clase.
- **OCP:** extender cuando sea razonable, sin modificar todo.
- **DIP/abstracciones:** depender de interfaces/abstracciones donde aporten aislamiento.
- **Pequeños pasos:** refactorizar con red de seguridad.
- **Primero claridad, luego optimización:** optimizar con evidencia.

### Señales de alerta en construcción (Code Complete)

- Rutinas largas con baja cohesión.
- Variables con alcance excesivo o propósito múltiple.
- Acoplamiento alto entre módulos.
- Manejo de errores inconsistente.
- Código difícil de probar.
- Complejidad innecesaria para el problema real.

---

## 12. Comparaciones prácticas

| Situación | Clean Code aporta | Code Complete aporta | Aplicación práctica |
|---|---|---|---|
| Código difícil de leer | Nombres, funciones pequeñas, formato, eliminación de ruido. | Convenciones, layout, pseudocódigo, claridad de rutinas. | Renombrar, extraer funciones, aplicar estilo consistente. |
| Muchos defectos | Pruebas limpias, TDD, manejo claro de errores. | Programación defensiva, calidad, verificación, revisiones. | Combinar tests automatizados con validaciones y revisiones. |
| Clase demasiado grande | SRP, cohesión, refactorización. | ADT, diseño de interfaz, ocultamiento de información. | Separar responsabilidades y definir abstracciones claras. |
| Cambio riesgoso | Refactorizar con pruebas. | Diseño para el cambio, aislar áreas volátiles. | Cubrir comportamiento, luego modificar en pasos pequeños. |
| Discusión de estilo | Reglas de equipo y consistencia. | Convenciones y legibilidad estructural. | Adoptar estándar automático y documentar excepciones. |
| Diseño apresurado | Simplicidad y emergencia de buen diseño. | Diseño en construcción, heurísticas, PPP. | Pensar antes de codificar, pero sin sobreingeniería. |

### Cómo usar ambos libros juntos

- **Clean Code** es fuerte para el micro-diseño cotidiano: nombres, funciones, comentarios, clases, pruebas y smells.
- **Code Complete** es fuerte para la disciplina de construcción: diseño, variables, rutinas, defensiva, calidad, revisiones y decisiones de ingeniería.
- En la práctica, se complementan: Clean Code empuja hacia código expresivo; Code Complete empuja hacia construcción robusta y sistemática.

---

## 13. Chuleta rápida

### Antes de escribir

- ¿Entiendo el problema y el caso normal?
- ¿Cuál es la responsabilidad de esta función/clase?
- ¿Puedo escribir un nombre claro antes de implementar?

### Mientras escribes

- Funciones pequeñas y cohesionadas.
- Nombres que revelen intención.
- Evitar duplicación y efectos secundarios ocultos.
- Validar entradas en fronteras; proteger invariantes dentro.
- Manejar errores con contexto.

### Antes de dar por terminado

- ¿El código se entiende sin explicación extra?
- ¿Hay pruebas que cubran el comportamiento importante?
- ¿Se puede simplificar sin perder claridad?
- ¿El cambio sigue el estilo del proyecto?
- ¿Dejé el código mejor de lo que estaba?

### Señales de refactorización

- Necesitas comentar “qué hace” porque no se entiende.
- Una función tiene muchos parámetros o muchos niveles de sangrado.
- Cambiar una regla implica tocar muchos archivos.
- Hay miedo de modificar el código por falta de pruebas.
- La clase mezcla responsabilidades o expone detalles internos.

---

## 14. Fuentes y limitaciones

### Fuentes

- Steve McConnell, *Code Complete*, 2da edición. Archivo local: `Codigo completo steve mconnell 2da ed.pdf`.
- Robert C. Martin, *Clean Code*. Archivo local: `Codigo limpio - Robert Cecil Martin.pdf`.

### Cobertura usada para esta regeneración

- **Clean Code:** capítulos revisados por extracción: 1, 2, 3, 4, 5, 6, 7, 9, 10, 12 y 17 (parcial por truncamiento de extracción), más tabla de contenidos.
- **Code Complete:** capítulos revisados por extracción: 1, 5, 6, 7, 8, 11, 20, 21 y 33 (parcial por muestreo), más tabla de contenidos.

### Limitaciones

- La extracción automática desde PDF puede perder formato, figuras, tablas y algunos caracteres.
- Se usaron secciones clave y muestreo por tamaño de los PDF; no es una transcripción completa.
- Algunos fragmentos del PDF en español presentaron artefactos de codificación durante la extracción; el manual final fue redactado en UTF-8 limpio.
- Este documento es una síntesis técnica y didáctica; no reemplaza la lectura completa de los libros originales.

---


## Infografía de síntesis analítica

![Infografía de síntesis analítica: Buenas Prácticas de Código](./img/infografia_sintesis_analitica_codigo.svg)

*Infografía didáctica de síntesis analítica: contexto, constantes, variables, relaciones, funciones, procesos, resultados y tests/pruebas.*


## Control de cambios

| Versión | Fecha | Descripción |
|---|---|---|
| 1.1 | 2026-12-03 | Mejora didáctica visual: diagramas SVG (deuda técnica, función limpia, manejo defensivo de errores, TDD), bloques de lectura/uso/error común y normalización de imagen final a Markdown. |
| 1.0 | 2026-12-03 | Normalización profesional y trazabilidad de origen. |

## Nota de mantenimiento y origen

- **Origen de datos:** `\\192.168.0.10\server-pen\ARCHIVOS-LAB\ESTUDIOS`
- **Fuente específica:** `C:\desarrollo\SINTESIS\CODIGO\Codigo completo steve mconnell 2da ed.pdf`; `C:\desarrollo\SINTESIS\CODIGO\Codigo limpio - Robert Cecil Martin.pdf`
- Este manual se mantiene como documento de referencia derivado de las fuentes indicadas. Ante actualizaciones en el origen, revisar y versionar este archivo preservando el historial en la sección de control de cambios.
