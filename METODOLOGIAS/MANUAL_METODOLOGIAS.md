# MANUAL DE ESTUDIO — METODOLOGÍAS Y CALIDAD DEL SOFTWARE

**Asignatura:** Metodologías y Calidad del Software (MCSW) · 4.º semestre · TNS Analista Programador / Ingeniería de Sistemas  
**Instituto Profesional Virginio Gómez — Sede Concepción, Chile** · **Docente:** Carla Rojas Viveros  
**Versión:** 1.2  
**Fecha de actualización:** 2026-12-03  
**Fuente de integración:** `\\192.168.0.10\server-pen\ARCHIVOS-LAB\ESTUDIOS\02_SEMESTRES\SEMESTRE 4-TNT-CSOF-MET-MED-CUL\METODOLOGIAS` (evaluación 3 calidad/ISO 9001, ruta crítica, informes Pressman/Sommerville, guías de ejercicios).

---

## Cómo usar este manual

Este documento está diseñado para **estudiar, entender y aplicar** el ramo. Cada unidad sigue un patrón consistente:

1. **Objetivo de aprendizaje** — qué debes saber hacer.
2. **Contenido esencial** — definiciones, modelos, tablas y procedimientos.
3. **Ejemplo o aplicación** — casos del curso.
4. **Regla de oro** — lo que conviene memorizar.
5. **Trampas frecuentes** — errores típicos.
6. **Autoevaluación** — preguntas de repaso.

> **Convención:** las citas entre comillas son literales o casi literales de las fuentes del curso (Pressman, Sommerville/Rosso, clases y guías). Cuando un dato varía entre versiones del material, se indica explícitamente.

**Ruta recomendada:** Unidades 0 → 1 → 2 → 3 → 4 → 5 → 6 → 7 → 8 (teoría) y luego 9 → 10 → 11 → 12 (aplicación y repaso). Si el examen es inminente, parte por la **Unidad 12** y vuelve a la unidad que necesites.

---

## Índice general

| Unidad | Tema | Qué encontrarás |
|---|---|---|
| 0 | Mapa general del ramo | Cadena metodológica, equivalencia Pressman ↔ Sommerville, hitos |
| 1 | Naturaleza del software e ingeniería de software | Definiciones, doble rol, hardware vs. software, dominios, Web Apps, legado |
| 2 | Proceso de software y modelos | 5 actividades, 8 sombrilla, cascada, V, incremental, espiral, RUP, ágil |
| 3 | Principios que guían la práctica | Principios de proceso, práctica, comunicación, modelado, pruebas y despliegue |
| 4 | Ingeniería de requisitos | Elicitación, negociación, MoSCoW, IEEE 830, casos de uso, trazabilidad |
| 5 | Modelado y diseño | 4 dimensiones, UML, arquitectura, MVC, capas, MER, host–target |
| 6 | Construcci?n, pruebas y calidad | TDD, niveles, SQA, normas, m?tricas, ISO 9001/ITIL/CMMI, trazabilidad |
| 7 | Gestión de proyectos | 4 P, W5HH, EDT, estimación, RACI, CPM/Gantt, riesgos, valor ganado |
| 8 | Evolución y mantenimiento | Leyes de Lehman, tipos de mantenimiento, reingeniería, refactorización |
| 9 | Casos de estudio guiados | MediRegion, NFC, SimulaFin, Pelotillehue, investigación chilena |
| 10 | Instrumentos de evaluación | Rúbrica 270 pts, pauta de cotejo, rúbrica 20 pts, checklist |
| 11 | Guía de ejercicios resuelta | Densidad, McCabe, MTBF/MTTR, CMMI, DRE, LOC/PF |
| 12 | Fórmulas, glosario y repaso final | Fórmulas, cifras clave, preguntas tipo, checklist |
| A | Fuentes y advertencias | Inventario de fuentes locales y notas de uso |

---

## UNIDAD 0 — MAPA GENERAL DEL RAMO

![Cadena metodológica del software](./img/cadena_metodologica.svg)

*Cómo leer el diagrama: el software fluye por etapas conectadas; las decisiones tempranas impactan pruebas, operación y evolución.*

- **Para qué sirve:** tener una visión de extremo a extremo del desarrollo.
- **Cuándo usarlo:** al estudiar el ramo o planificar un proyecto.
- **Error común:** ver cada etapa como aislada.

**Objetivo:** Ubicar el ramo como una cadena completa, desde fundamentos hasta mantenimiento, y distinguir los aportes de Pressman, Sommerville y la práctica local.

### 0.1 Cadena metodológica

```text
FUNDAMENTOS → PROCESO → REQUISITOS → MODELADO/DISEÑO → CONSTRUCCIÓN Y PRUEBAS
            → CALIDAD → GESTIÓN → ENTREGA → EVOLUCIÓN / MANTENIMIENTO
```

Cadena específica de ingeniería de requisitos:

```text
[Elicitación] → [Negociación / trade-offs / Acta] → [Priorización MoSCoW]
    → [Especificación IEEE 830 + Caso de uso] → [Criterios de aceptación medibles]
    → [Verificación / matriz de trazabilidad] → [Presentación / defensa]
```

### 0.2 Aportes de los autores

| Autor / fuente | Aporte central |
|---|---|
| **Roger Pressman** | Naturaleza del software; proceso (5 actividades + 8 sombrilla); principios; modelos prescriptivos y ágiles; diseño; gestión (4 P, W5HH, RMMM, valor ganado); calidad; reingeniería. |
| **Ian Sommerville** | Definición de IS y proceso (4 actividades); ingeniería de requisitos; modelado UML; arquitectura; pruebas; confiabilidad/seguridad; evolución; CMMI; COCOMO II; CBSE/SOA/SaaS. |
| **Jason Rosso (tutorías Sommerville)** | Contraste 2011 vs. 2018: GitHub, Docker, nube, IA, IoT, código abierto, “teléfono roto”, “plastilina informática”, regla 75/25, documentación mínima útil. |
| **Material institucional / práctico** | MediRegion, NFC, SimulaFin, Pelotillehue, CPM, indicadores, rúbricas, casos chilenos. |

### 0.3 Equivalencia rápida Pressman ↔ Sommerville

| Concepto | Pressman | Sommerville |
|---|---|---|
| Actividades del proceso | 5: comunicación, planeación, modelado, construcción, despliegue | 4: especificación, diseño e implementación, validación, evolución |
| Actividades transversales | 8 actividades sombrilla | SQA, CM, revisiones, gestión |
| Requisitos | Elicitación, negociación, especificación, validación, administración | Estudio de viabilidad, adquisición/análisis, especificación, validación |
| Priorización | Valor vs. esfuerzo | MoSCoW |
| Calidad | SQA, FTR, métricas | Calidad del proceso → calidad del producto |
| Cambio | SCM, administración de configuración | Gestión de versiones y del cambio |

### 0.4 Hitos y fechas del material

| Fecha | Hito |
|---|---|
| 1 de septiembre de 2026 | Presentación individual de investigación |
| 24 de septiembre | Clase de negociación y especificación (Pelotillehue) |
| 29 de septiembre | Exposición de actividad práctica |
| 13 y 20 de octubre | Estándares, planificación, estimación y CPM |
| 21 de octubre | Informe SimulaFin |
| 17 de noviembre | Clase de indicadores de gestión de calidad |
| 19 de noviembre de 2026 | Análisis crítico de la Guía de Ejercicios |
| 27 de marzo de 2026 | Entrega del informe SimulaFin |
| 1 de diciembre de 2026 | Vigencia Ley 21.719 (reemplaza Ley 19.628) |

**Regla de oro:** el ramo no es una lista de temas aislados; es una cadena de decisiones técnicas y de gestión.

**Trampas:** confundir las 5 actividades de Pressman con las 4 de Sommerville; olvidar que MediRegion es un proyecto, no una metodología.

**Autoevaluación:** (1) Dibuja la cadena de IR. (2) ¿Qué aporta Pressman y qué Sommerville? (3) ¿Qué diferencia hay entre actividad estructural y sombrilla?

---

## UNIDAD 1 — NATURALEZA DEL SOFTWARE E INGENIERÍA DE SOFTWARE

**Objetivo:** Definir software e ingeniería de software, explicar su doble rol, diferenciarlo del hardware y reconocer dominios, Web Apps y software heredado.

### 1.1 Definiciones fundamentales

**Software (Pressman):** producto que construyen los profesionales y mantienen en el tiempo; incluye:

1. **Programas** que se ejecutan en una computadora.
2. **Contenido/datos** que se presentan o procesan.
3. **Información descriptiva** (documentación, en papel o virtual).

**Ingeniería de software (Pressman):** “proceso, un conjunto de métodos, prácticas y un arreglo de herramientas que permite a los profesionales elaborar software de cómputo de alta calidad”.

**Ingeniería de software (Sommerville):** disciplina de la ingeniería interesada en todos los aspectos de la producción de software, desde la especificación hasta el mantenimiento después de su puesta en operación.

**Proceso de software (Sommerville):** “conjunto coherente de actividades interrelacionadas cuyo fin es la producción, especificación, validación y evolución de un sistema de software”.

### 1.2 Doble rol del software

| Como producto | Como vehículo |
|---|---|
| Potencial de cómputo y transformación de información. | Controla hardware (SO), habilita redes y permite crear otros programas. |

> “El software distribuye el producto más importante de nuestro tiempo: información.”

### 1.3 Software vs. hardware

| # | Característica | Implicancia |
|---|---|---|
| 1 | **Se desarrolla, no se manufactura** | Los costos se concentran en ingeniería; no se gestiona como manufactura. |
| 2 | **No se desgasta, pero sí se deteriora** | El hardware sigue curva de tina; el software tiene picos por cambios. |
| 3 | **No hay refacciones** | Toda falla indica error de diseño/codificación/proceso; mantenimiento más complejo. |
| 4 | **Componentes reutilizables aún limitados** | La reutilización existe, pero un componente software integra datos + procesamiento. |

```text
TASA DE FALLAS
  |  \                 /       |        /\    /\
  |   \_______________/        |_______/  \__/  \___
  +-------------------->       +------------------------>
     CURVA DE TINA (HW)            DETERIORO REAL (SW)
```

### 1.4 Siete dominios del software (Pressman)

| Dominio | Ejemplo / idea clave |
|---|---|
| Sistemas | Compiladores, editores, SO, redes, telecomunicaciones. |
| Aplicación | Soluciones de negocio: punto de venta, control administrativo. |
| Ingeniería y ciencias | CAD, simulación, algoritmos numéricos, astronomía, biología. |
| Incrustado (*embedded*) | Microondas, automóvil, frenos, controladores. |
| Línea de productos | Procesadores de texto, hojas de cálculo, BD, finanzas personales. |
| Aplicaciones web | Hipertexto + cómputo + integración con BD corporativas. |
| Inteligencia artificial | Algoritmos no numéricos: robótica, expertos, reconocimiento, redes neuronales. |

### 1.5 Web Apps: 11 atributos

1. Uso intensivo de redes.  
2. Concurrencia.  
3. Carga impredecible (ej.: “100 el lunes, 10.000 el jueves”).  
4. Rendimiento.  
5. Disponibilidad (cercana a 24/7/365).  
6. Orientadas a datos.  
7. Contenido sensible/estético.  
8. Evolución continua.  
9. Inmediatez (plazos de días/semanas).  
10. Seguridad.  
11. Estética.

### 1.6 Software heredado (*legacy*)

- Sistemas antiguos, modificados continuamente, a menudo críticos para el negocio.
- **Regla:** si satisface a los usuarios, corre confiable y no requiere cambio significativo, “la única respuesta razonable es no hacer nada”.
- **Razones para reingeniería:** nuevo ambiente tecnológico, nuevos requerimientos de negocio, interoperabilidad con sistemas modernos, rediseño de arquitectura para red.

### 1.7 Ética profesional (ACM/IEEE)

Principios: Público, Cliente y empleador, Producto, Juicio, Gestión, Profesión, Colegas, Uno mismo. La confidencialidad y protección de información del cliente es crítica.

**Regla de oro:** el software es un sistema lógico: se construye con intelecto, se deteriora por cambios y exige ingeniería.

**Trampas:** confundir “no se desgasta” con “no se degrada”; olvidar el cuarto componente de la definición de Pressman (herramientas); administrar software como manufactura.

**Autoevaluación:** (1) Enumera los 3 componentes del software. (2) Explica la curva de tina vs. deterioro real. (3) Nombra los 7 dominios. (4) Da 5 atributos de Web Apps. (5) ¿Cuándo conviene no tocar un legacy?

---

## UNIDAD 2 — PROCESO DE SOFTWARE Y MODELOS

**Objetivo:** Comprender la jerarquía del proceso, las actividades estructurales/sombrilla y seleccionar modelos de proceso según contexto.

### 2.1 Jerarquía del proceso

| Nivel | Definición | Ejemplo |
|---|---|---|
| **Proceso** | Conjunto de actividades, acciones y tareas para crear un producto de trabajo. | Desarrollo de SimulaFin. |
| **Actividad** | Objetivo amplio, independiente del dominio. | Aseguramiento de calidad. |
| **Acción** | Conjunto de tareas que produce un producto importante. | Diseño de arquitectura. |
| **Tarea** | Objetivo pequeño y bien definido con resultado tangible. | Ejecutar prueba unitaria. |

> “Un proceso no es una prescripción rígida… es un enfoque adaptable”.

### 2.2 Actividades estructurales

| Pressman (5) | Sommerville (4) | Relación |
|---|---|---|
| Comunicación | Especificación | Descubrir/definir necesidades. |
| Planeación | (distribuida en proceso/gestión) | Organizar trabajo y riesgos. |
| Modelado | Diseño e implementación (parcial) | Representar y diseñar solución. |
| Construcción | Diseño e implementación / Validación | Codificar y probar. |
| Despliegue | Validación / Evolución | Entregar, operar y retroalimentar. |

### 2.3 Ocho actividades sombrilla (Pressman)

1. Seguimiento y control del proyecto.  
2. Administración del riesgo.  
3. Aseguramiento de la calidad (SQA).  
4. Revisiones técnicas.  
5. Medición.  
6. Administración de la configuración (SCM).  
7. Administración de la reutilización.  
8. Preparación y producción del producto de trabajo.

### 2.4 Modelos prescriptivos

| Modelo | Idea central | Ventaja | Riesgo / límite |
|---|---|---|---|
| **Cascada** | Flujo lineal secuencial; fases cerradas. | Visible y gestionable. | Rígido ante cambios. |
| **Modelo en V** | Cascada con prueba apareada a cada fase. | Verificación/validación temprana. | Misma rigidez base. |
| **Incremental** | Entregas progresivas con valor operativo. | Valor temprano; menor costo de cambio. | Puede degradar arquitectura sin refactorización. |
| **Prototipado** | Prototipo para descubrir requisitos. | Aclara necesidades difusas. | Confundir prototipo con producto final. |
| **Espiral** | Iteraciones guiadas por riesgo. | Bueno para alta incertidumbre. | Exige experiencia en gestión de riesgos. |
| **Concurrente** | Actividades en estados simultáneos. | Refleja trabajo real paralelo. | Mayor complejidad de coordinación. |
| **RUP** | 4 fases: concepción, elaboración, construcción, transición. | Combina rigor e iteración. | Pesado para equipos pequeños. |
| **CBSE/Reutilización** | Integrar/configurar componentes COTS. | Menor costo/tiempo/riesgo. | Compromisos de requisitos y dependencia del proveedor. |

### 2.5 Modelos ágiles

| Modelo | Claves |
|---|---|
| **XP** | Valores: simplicidad, comunicación, retroalimentación, respeto. Prácticas: historias de usuario, CRC, pair programming, refactorización, TDD/pruebas de aceptación, integración continua, cliente cercano. |
| **Scrum** | Sprints 1–4 semanas; Product Backlog; incremento operativo; Daily, Review, Retrospective. Equipos autoorganizados. |
| **ASD/DAS** | Especulación, colaboración y aprendizaje. |
| **FDD** | Desarrollo impulsado por características con valor de negocio. |
| **Lean** *(complemento académico, no desarrollado en fuentes)* | Eliminar desperdicio, amplificar aprendizaje, decidir tarde, entregar rápido, empoderar, calidad integrada, ver el todo. |

### 2.6 Selección de modelo

| Situación | Modelo recomendado |
|---|---|
| Requisitos estables, alta regulación | Cascada / V |
| Cambios frecuentes, valor temprano | Incremental / evolutivo |
| Requisitos inciertos | Prototipado |
| Alto riesgo e incertidumbre | Espiral |
| Equipo pequeño, entregas rápidas | Scrum / XP |
| Componentes maduros disponibles | CBSE / reutilización |

**Regla de oro:** no hay modelo “mejor”; hay modelo adecuado al problema, proyecto, equipo y organización.

**Trampas:** tratar el proceso como dogma; decir que RUP es lo mismo que las 4 actividades de Sommerville; presentar Lean como contenido desarrollado en las fuentes.

**Autoevaluación:** (1) Define proceso/actividad/acción/tarea. (2) Enumera las 8 sombrilla. (3) Compara cascada, incremental y espiral. (4) ¿Cuándo usar XP/Scrum?

---

## UNIDAD 3 — PRINCIPIOS QUE GUÍAN LA PRÁCTICA

**Objetivo:** Aplicar principios generales y por actividad para tomar decisiones de ingeniería.

### 3.1 Principios que guían el proceso (Pressman)

1. **Ser ágil** — economía de acción, simplicidad, productos concisos.  
2. **Centrarse en la calidad en cada etapa** — la calidad es condición de salida.  
3. **Estar listo para adaptar** — el proceso no es dogma.  
4. **Formar un equipo eficaz** — respeto, confianza, autoorganización.

### 3.2 Principios que guían la práctica

Objetivo: **“entregar a tiempo software operativo de alta calidad”**.

1. **Divide y vencerás**.  
2. **Entender la abstracción**.  
3. **Buscar coherencia/consistencia**.  
4. **Buscar patrones**.  
5. **Representar el problema desde varias perspectivas** (datos, función, comportamiento).  
6. **Mantener bajo acoplamiento y alta cohesión** *(criterio de diseño complementario enfatizado en diseño)*.  
7. **Planear con adaptación** (la planeación es interactiva).

> Estrategia: `Problema complejo → Separación → Abstracción → Patrones → Solución cohesiva`.

### 3.3 Principios por actividad

#### Comunicación
- Escuchar activamente; preguntar si algo es confuso.  
- Prepararse antes de comunicarse (investigar vocabulario del cliente).  
- Preferir cara a cara con apoyo visual.  
- Dibujar cuando las palabras no basten.  
- Evitar el **“teléfono roto”**: minimizar intérpretes y adaptar el mensaje por perfil.

#### Planeación
- Entender alcance, metas y objetivos antes de planificar.  
- Involucrar participantes y negociar prioridades, costo y tiempo.  
- Ajustar el plan ante cambios.

#### Modelado
- Modelar con propósito explícito; modelos útiles, no perfectos.  
- “Elaborar software, no crear modelos”: evitar rendimientos decrecientes.  
- Confiar en criterio profesional si el modelo no sirve.

#### Construcción
- Preparación: entender problema y arquitectura.  
- Codificación: lógica simple, estándares locales.  
- Probar mientras se construye.

#### Pruebas
1. **Rastreabilidad** a requisitos.  
2. **Planificar antes de codificar**.  
3. **Pareto 80/20**: 80 % de errores en 20 % de componentes.  
4. **De lo pequeño a lo grande**.  
5. **No exhaustividad**.

#### Despliegue
1. Manejar expectativas.  
2. Ensamblar y probar paquete completo.  
3. Establecer apoyo.  
4. Proveer materiales de aprendizaje.  
5. **Corregir defectos conocidos antes de entregar; no prometer “lo arreglamos en la próxima versión”**.

**Regla de oro:** equilibrio entre agilidad del proceso y rigor técnico.

**Trampas:** aplicar Pareto al revés; entregar con fallos conocidos; confundir “bajo acoplamiento” con “baja cohesión”.

**Autoevaluación:** (1) Enumera principios de proceso y práctica. (2) Explica Pareto en pruebas. (3) ¿Qué significa rendimientos decrecientes en modelado? (4) Da 3 principios de despliegue.

---

## UNIDAD 4 — INGENIERÍA DE REQUISITOS

![Requisitos y calidad](./img/requisitos_calidad.svg)

*Cómo leer el diagrama: la calidad nace en requisitos claros y verificables, no solo en pruebas finales.*

- **Para qué sirve:** conectar ingeniería de requisitos con calidad.
- **Cuándo usarlo:** al levantar, especificar y validar requisitos.
- **Error común:** aceptar requisitos sin criterios de aceptación medibles.

**Objetivo:** Ejecutar el ciclo de IR: elicitar, analizar, negociar, priorizar, especificar, validar y gestionar cambios.

### 4.1 Definiciones y tipos

**IR (Sommerville):** proceso de descubrir, analizar, documentar y verificar servicios y restricciones operacionales.

| Tipo | Definición | Ejemplo |
|---|---|---|
| **Funcional** | Qué debe hacer el sistema. | “El sistema debe enviar el informe diario a las 17:30”. |
| **No funcional** | Restricciones/cualidades del sistema. | Rendimiento, seguridad, disponibilidad, normas. |

| Nivel | Audiencia | Forma |
|---|---|---|
| **Requisitos de usuario** | Clientes/usuarios | Lenguaje natural, diagramas intuitivos. |
| **Requisitos de sistema** | Desarrolladores/contrato | Especificación detallada, verificable. |

**Clasificación de RNF (Sommerville):** del producto, organizacionales, externos.

> Distinción del material: **requisito** = condición fija/obligatoria/medible; **requerimiento** = petición formal. En la práctica del curso suelen usarse como sinónimos; conviene ser consistente.

### 4.2 Proceso de IR

**Espiral de IR (Sommerville):**
1. Estudio de factibilidad.  
2. Adquisición y análisis.  
3. Especificación.  
4. Validación.  
→ Realimentación continua.

**Técnicas documentadas en el material:** observación, revisión documental, entrevistas, taller de negociación con roles (*role-playing*), plastilina informática.  
**No inventar** como técnicas de elicitación en este corpus: prototipos, brainstorming o focus groups (salvo que el enunciado lo pida explícitamente).

### 4.3 Negociación

**Pressman (4 pasos):**
1. Identificar actores y agendas.  
2. Analizar viabilidad y restricciones (no responder con “no” rotundo; buscar concesiones).  
3. Puntuar y resolver conflictos (valor vs. esfuerzo/riesgo).  
4. Acordar y comprometer alcance (*win-win*).

**Acta de negociación:** por cada requisito registrar `Conflicto inicial` y `Acuerdo de negociación`, indicando **quién concede y quién se beneficia**.

### 4.4 Priorización MoSCoW

| Categoría | Significado | Si no se incluye |
|---|---|---|
| **Must** | Crítico/legal/mínimo viable | Fracaso del release |
| **Should** | Importante, con alternativa temporal | Funciona, pero incómodo |
| **Could** | Deseable si sobra tiempo/presupuesto | Bajo impacto |
| **Won't (por ahora)** | Postergado a versión futura | Gestiona expectativas |

**Gobernanza de alcance:** Must Have no debe superar el **50 %** del total (la rúbrica penaliza > 60 %). En el material aparecen 50 % y 37,5 % como variantes válidas.

### 4.5 Especificación IEEE 830 / Sommerville

**Regla:** prohibir adjetivos ambiguos (“rápido”, “fácil”, “seguro”, “amigable”, “intuitivo”, “eficiente”) salvo que se vuelvan medibles.

**Plantilla:**

```text
CÓDIGO DE TRAZABILIDAD: [RF-XX / RNF-XX]
NOMBRE DEL REQUISITO: [Nombre descriptivo]
TIPO DE REQUISITO: [Funcional / No Funcional]
ACTOR PRINCIPAL: [Rol]
DESCRIPCIÓN FORMAL:
  "El sistema DEBE [verbo operacional] + [objeto] bajo las condiciones de [restricción]."
CRITERIO DE VERIFICACIÓN / ACEPTACIÓN:
  - Métrica cuantitativa: [s, %, clics, usuarios, integridad...]
  - Condición de prueba: [carga, red, herramienta, escenario]
```

**Ejemplo correcto:** “El sistema DEBE desplegar la ficha clínica completa al ingresar el RUT. Criterio: renderización total < 2,0 s bajo carga simulada de 500 usuarios concurrentes”.

### 4.6 Caso de uso y trazabilidad

**Caso de uso:** código, nombre, actor principal, secundarios, propósito, precondiciones, flujo principal numerado, flujos alternativos/excepciones (FA-1/1a...), postcondición.

**Matriz de trazabilidad:** Requisito → Caso de uso → Dato/servicio → Caso de prueba. Toda prueba debe rastrearse a un requisito.

**Regla de oro:** si no se puede medir, no está especificado.

**Trampas:** Must > 50 % sin justificación; fichas sin condición de prueba; confundir técnica de elicitación con artefacto de especificación; mezclar versiones de MediRegion.

**Autoevaluación:** (1) Enumera las 4 etapas de la espiral de IR. (2) Escribe un acuerdo de negociación con concesión/beneficio. (3) Redacta una ficha IEEE 830. (4) ¿Qué es MoSCoW y su regla?

---

## UNIDAD 5 — MODELADO Y DISEÑO DE LA SOLUCIÓN

**Objetivo:** Transformar requisitos en modelos y decisiones de diseño técnico.

### 5.1 Puente requisitos → diseño

| Modelo de requisitos | Modelo de diseño |
|---|---|
| Escenarios (casos de uso) | Diseño de interfaz |
| Clases (UML) | Diseño de clases/datos |
| Flujo (DFD/PSPEC) | Diseño arquitectónico |
| Comportamiento (estados/secuencia) | Diseño de componentes |

### 5.2 Enfoques y dimensiones

| Enfoque | Enfasis | Notación |
|---|---|---|
| **Estructurado** | Datos y procesos separados | DER, DFD |
| **Orientado a objetos** | Clases, atributos, comportamiento, colaboración | UML |

**4 dimensiones (Pressman):** escenarios, datos, clases, comportamiento.  
**4 perspectivas (Sommerville):** contexto, interacción, estructural, comportamiento.

> El tutor Rosso advierte un vacío frecuente: el modelo de datos/base de datos es crítico; un proyecto mediano puede tener 100–200 clases, pero el mapa de datos sostiene el sentido del sistema.

### 5.3 Conceptos de diseño

1. **Abstracción** (datos/procedimiento).  
2. **Arquitectura** (estructura, componentes, relaciones).  
3. **Patrones**.  
4. **Modularidad** (balance entre costo de desarrollo e integración).  
5. **Ocultamiento de información**.  
6. **Independencia funcional**: alta cohesión + bajo acoplamiento.  
7. **Refinamiento / aspectos** (preocupaciones transversales).

### 5.4 Arquitectura

**Decisiones clave:** rendimiento, consumo de recursos, seguridad, disponibilidad, mantenibilidad.  
**Disponibilidad:** “tener un plan B en caso de que el plan A falla”.

**MVC:**

| Componente | Responsabilidad |
|---|---|
| Modelo | Estado y lógica de datos; representa la base de datos. |
| Vista | Presentación/interfaz. |
| Controlador | Gestiona interacción y coordina modelo/vista. |

> Regla práctica: evitar cálculos de negocio en clases del modelo; usar controladores/servicios.

**Arquitectura en capas:** UI → autenticación/seguridad/interfaz → lógica de aplicación → soporte de sistema/BD/OS. Cada capa depende de la inferior.

**Host–target:** desarrollo en máquina potente (host) y ejecución en máquina destino (target); en embebidos se usan simuladores.

**MDSD:** se intentó generar código desde modelos UML; en la experiencia del tutor no funcionó bien por costo/recursos y herramientas que abandonaron ese enfoque.

### 5.5 Diseño de datos: SimulaFin

**7 entidades:** Usuario, Cuenta, ItemIngreso, ItemEgreso, Simulación, DetalleIngreso, DetalleEgreso.

| Entidad | Claves/atributos relevantes |
|---|---|
| Usuario | `idUsuario` PK, `nombreUsuario`, `claveHash`, `claveSal` |
| Cuenta | `idCuenta` PK, `idUsuario` FK, `nombreCuenta`, `montoBase` |
| Simulación | `idSim` PK, `idCuenta` FK, fechas ISO 8601, totales y resultados |
| DetalleIngreso/Egreso | PK, `idSim` FK, FK catálogo NULL, `nombreHistorico`, `montoHistorico` |

**Reglas:** PK/FK; CASCADE al eliminar simulación; RESTRICT cuenta con simulaciones; SET NULL al eliminar ítem de catálogo; CHECK/UNIQUE; fechas ISO 8601; totales persistidos en una sola transacción.

**Regla de oro:** modela para entender y comunicar; no para decorar.

**Trampas:** confundir cohesión con acoplamiento; poner lógica de negocio en el modelo; olvidar costo de integración de módulos.

**Autoevaluación:** (1) Completa la tabla requisitos→diseño. (2) Explica MVC. (3) Da las 4 dimensiones de modelado. (4) ¿Qué reglas de integridad usa SimulaFin?

---

## UNIDAD 6 — CONSTRUCCIÓN, PRUEBAS Y CALIDAD

**Objetivo:** Aplicar pruebas, calidad de proceso/producto, normas y métricas.

### 6.1 Construcción, integración y TDD

- Construcción = codificación + pruebas.  
- En equipos grandes, integrar ramas requiere control experimentado.  
- **TDD (XP):** escribir pruebas automatizadas antes del código; pasar prueba → refactorizar.  
- Regla práctica del tutor: **75 % desarrollo/compilación y 25 % pruebas** (referencia empírica, no ley universal).

### 6.2 Niveles y tipos de prueba

| Nivel | Quién | Verifica |
|---|---|---|
| Unidad | Desarrollo | Funciones/clases aisladas. |
| Componentes | Desarrollo | Interfaces entre unidades. |
| Sistema | Desarrollo | Interacciones globales. |
| Release testing | Equipo independiente | Sistema antes de distribuir. |
| Aceptación/usuario | Cliente | Si sirve al negocio. |
| Alfa | Usuarios en sitio del desarrollador | Prueba controlada. |
| Beta | Usuarios externos | Uso real previo/temprano. |

**Verificación:** “¿Construimos el producto correctamente?”  
**Validación:** “¿Construimos el producto correcto?”

### 6.3 Calidad de producto y proceso

| Calidad de producto (Pressman) | Calidad de proceso (Sommerville) |
|---|---|
| Cumple requisitos funcionales/rendimiento, estándares y atributos implícitos. | Proceso ordenado, repetible y controlado reduce defectos. |

**Atributos:** mantenibilidad, confiabilidad/fiabilidad, eficiencia, usabilidad; ISO 9126/25010 agrega funcionalidad y portabilidad (25010 incorpora también seguridad y compatibilidad).

### 6.4 Mecanismos de calidad

- **SQA:** auditoría planificada del proceso.  
- **RTF:** revisión entre pares; pequeña parte del producto; preparación previa; **< 2 horas**; genera lista de pendientes e informe.  
- **SCM:** control de versiones, ramas, cambios, trazabilidad.  
- **Pruebas:** verificación y validación.

**Costo de corregir errores:** `Requisitos = x → Diseño = 5x → Código = 20x → Pruebas = 50x → Producción = 100x`.

### 6.5 Normas y modelos

| Norma/modelo | Eval?a | Foco principal |
|---|---|---|
| **ISO 9001** (v?a 9000-3/ISO 90003) | Proceso / SGC certificable | ?La organizaci?n tiene procesos definidos, documentados y orientados al cliente? |
| **ISO/IEC 9126 ? 25010** | Calidad del producto | Funcionalidad, fiabilidad, usabilidad, eficiencia, mantenibilidad, portabilidad/seguridad/compatibilidad. |
| **IEEE 730 / IEEE 830** | Calidad en ciclo de vida / requisitos | SQA plan y estructura de requisitos. |
| **CMMI** | Madurez y control de procesos | ?Qu? tan madura y predecible es la forma de construir software? |
| **ITIL 4** | Operaci?n y servicio TI (ITSM) | ?C?mo se opera, soporta y mejora el software en producci?n? |

**ISO 9001:2015 (aplicado a software):**
- **Enfoque basado en procesos:** entradas (requisitos) ? procesos controlados ? salidas (software/servicio).
- **Ciclo PHVA/Deming:** Planificar (objetivos, riesgos, procedimientos), Hacer (ejecutar), Verificar (auditor?as, m?tricas, satisfacci?n), Actuar (corregir y estandarizar mejoras).
- **7 principios de gesti?n de calidad:** enfoque al cliente, liderazgo, compromiso de las personas, enfoque a procesos, mejora, toma de decisiones basada en evidencia, gesti?n de las relaciones.
- **Informaci?n documentada:** pol?ticas, registros de pruebas, actas de revisi?n y control de cambios. Certifica el SGC; **no** certifica directamente el c?digo ni prescribe t?cnicas de programaci?n.

**CMMI (niveles de madurez 1-5, representaci?n escalonada):**
| Nivel | Nombre | Caracter?stica |
|---:|---|---|
| 1 | Inicial | Procesos impredecibles/reactivos; ?xito depende de h?roes. |
| 2 | Administrado | Proyectos planificados y controlados a nivel b?sico. |
| 3 | Definido | Procesos estandarizados y documentados en la organizaci?n. |
| 4 | Gestionado cuantitativamente | Control con m?tricas estad?sticas y objetivos cuantitativos. |
| 5 | Optimizado | Mejora continua e innovaci?n basada en causas ra?z. |

> **Nota de fuente:** algunas fuentes presentan escala 0-5 (incluyendo Incompleto). En examen/informe, declarar la escala usada y no mezclarlas.

**ITIL 4 (ITSM):**
- **SVS (Sistema de Valor del Servicio):** principios gu?a, gobernanza, cadena de valor del servicio, pr?cticas, mejora continua.
- **Pr?cticas clave:** Gesti?n de Incidentes (restaurar servicio), Gesti?n de Problemas (causa ra?z), Gesti?n de Cambios/Change Enablement (controlar despliegues), Mesa de Servicios (punto ?nico de contacto), Gesti?n de Niveles de Servicio (SLA).
- **Ejemplos SLA:** disponibilidad ? 99,9% mensual; respuesta a incidente cr?tico ? 2 horas (seg?n acuerdo).

### 6.6 Métricas e indicadores

| Concepto | Definición | Ejemplo |
|---|---|---|
| **Medida** | Dato bruto. | 15 errores. |
| **Métrica** | Relación entre medidas. | 15 errores / 1 KLOC. |
| **Indicador/KPI** | Métrica para decidir. | Densidad sobre umbral → no pasar a producción. |

| Indicador/KPI | Fórmula / Definición | Umbral/referencia | Frecuencia típica |
|---|---|---|---|
| **DRE** | `E/(E+D)` (E=errores antes de entrega; D=defectos en producción) | ≥ 85% (referencia de clase) | Por liberación/cierre de pruebas |
| **Densidad de defectos** | `Defectos / KLOC` | Umbral definido por proyecto/equipo | Por iteración / antes-después de pruebas |
| **Disponibilidad** | `Tiempo activo / Tiempo total × 100` | ≥ 99,9% (referencia SLA) | Continua/mensual |
| **MTBF** | `Tiempo operativo / N° fallos` | Según SLA | Mensual/por incidente |
| **MTTR** | `Tiempo reparación / N° fallos` | Según SLA | Por incidente |
| **Complejidad ciclomática (McCabe)** | `V(G)=Decisiones+1=E-N+2` | Baja para facilitar pruebas/mantenimiento | En revisión de código |
| **Tiempo respuesta incidente crítico** | Tiempo desde registro ticket hasta respuesta inicial | ≤ 2 horas (ejemplo SLA) | Por incidente/mensual |

> **Trampa:** la `E` de McCabe son arcos; la `E` de DRE son errores detectados antes de entrega. `MTBF = MTTF + MTTR` (MTTF es tiempo hasta falla; MTTR es reparación).

### 6.7 Caso teatro (trazabilidad)

Sistema de entradas de teatro con **TEATROS** (catálogo) y **VERIBANK** (pagos). 16 RF y 8 CP. Ejemplos: CP-04 con F1 actualiza mapa desde TEATROS; si falla, muestra último mapa cargado. CP-07 compra aprobada emite ticket; CP-08 rechazada no emite ticket.

**Regla de oro:** la calidad se construye en el proceso y se controla con métricas.

**Trampas:** decir que ISO 9001 evalúa código; confundir MTBF con MTTF; normalizar mal la densidad; omitir condición de prueba.

**Autoevaluación:** (1) Diferencia verificación/validación. (2) Enumera niveles de prueba. (3) Calcula DRE con E=42, D=18. (4) ¿Qué evalúa ISO 9001? (5) ¿Qué es una RTF?

### 6.8 Aplicación integrada de modelos de calidad (caso de curso)

Ejemplo de aplicación gradual (sistema web de reservas/entradas, caso de evaluación):

| Fase | Modelo/mecanismo | Aplicación |
|---|---|---|
| Requisitos y planificación (Sem. 1-3) | ISO 9001 (Plan PHVA), CMMI (Req/Plan) | Formalizar reglas de reserva/cobro, estimaciones, riesgos y control documental. |
| Construcción y pruebas (Sem. 4-11) | SQA, RTF, Git/SCM, V&V, ISO 9001 (Check) | Revisiones, pruebas, control de versiones, métricas DRE/densidad. |
| Producción y soporte (Sem. 12+) | ITIL 4 (Incidentes, Problemas, Cambios, SLA, Service Desk), ISO 9001 (Act) | Controlar despliegues, restablecer servicio, analizar causa raíz, mejorar continuamente. |

**Idea clave:** ISO 9001, CMMI e ITIL no compiten; cubren dimensiones distintas (gestión/SGC, madurez de ingeniería, operación/servicio). Su adopción viable es gradual y modular.

---

## UNIDAD 7 — GESTIÓN DE PROYECTOS DE SOFTWARE

**Objetivo:** Planificar, estimar, asignar, controlar y gestionar riesgos.

### 7.1 Las 4 P y W5HH

| P | Contenido |
|---|---|
| **Personal** | Factor humano más influyente; People-CMM. |
| **Producto** | Alcance, límites, restricciones, alternativas. |
| **Proceso** | Marco adaptable de actividades. |
| **Proyecto** | Planificar, monitorear, controlar y coordinar. |

**W5HH (Boehm):** Why, What, When, Who, Where, How, How much. (El material a veces agrupa What/When; en examen conviene nombrar las 7).

### 7.2 EDT/WBS

- Descomposición jerárquica **orientada a entregables**.  
- **Regla del 100 %:** incluye todo el trabajo del alcance, ni más ni menos.  
- **Paquete de trabajo:** nivel más bajo, estimable, con responsable único.

### 7.3 Estimación

| Técnica | Uso |
|---|---|
| Juicio de expertos | Experiencia senior. |
| Puntos de Función | EE, SE, CE, ALI, AIE + FAV; independiente del lenguaje. |
| PERT | `Te = (O + 4M + P) / 6`. |
| COCOMO II | Composición de aplicación, diseño temprano, posarquitectura. |
| Story points / Planning Poker | Estimación relativa ágil (Fibonacci). |

**Ejemplo de estimación formal (caso de curso, sistema reservas/entradas):**
- **Esfuerzo:** 1.200 horas/hombre (análisis, desarrollo, QA, soporte).
- **Cronograma:** 12 semanas (Req/Diseño 1-3; Construcción/Integración 4-8; Pruebas/QA 9-11; Puesta en marcha 12).
- **Costo:** tarifa $25.000 CLP/hora → total $30.000.000 CLP.
- **Impacto QA:** 20% del esfuerzo (240 h/h, $6.000.000 CLP) en RTF, pruebas y SQA. Costo preventivo que reduce riesgo de defectos tardíos (corregir en producción puede costar hasta 100x según Pressman) y pérdidas operativas (caídas, cobros duplicados, sobreventa).

> **Sanitización:** valores de ejemplo didáctico; no corresponden a costos contractuales reales.

### 7.4 RACI y cronograma

| RACI | Significado | Regla |
|---|---|---|
| R | Responsible | Hace el trabajo. |
| A | Accountable | Aprueba y responde; **solo 1 por tarea**. |
| C | Consulted | Se consulta antes de decidir. |
| I | Informed | Se informa. |

**Nivelación de recursos:** ajusta fechas para evitar sobreasignación.

### 7.5 CPM y Gantt

**CPM:**
1. `ES = max(EF predecesores)`; `EF = ES + duración`.  
2. `LF = min(LS sucesores)`; `LS = LF - duración`.  
3. `Holgura = LS - ES`.  
4. **Ruta crítica:** holgura cero.

**Ejercicio A–H:** ruta crítica **A–C–F–H = 21 días**.  
**Ejercicio A–J:** ruta crítica **A–B–C–F–G–I–J = 35 días** (H holgura 4; D/E holgura 9).

### 7.6 Riesgos y valor ganado

**Riesgo:** evento incierto que impacta costo, tiempo o calidad.  
**ER:** `ER = P × C`.  
**RMMM:** Mitigación, Monitoreo, Manejo (con disparador).

**Valor ganado (EVM):**
- `CPTC` = planeado; `CPTR` = ganado; `CRTR` = real.  
- `IRC = CPTR / CPTC` (tiempo).  
- `IRCS = CPTR / CRTR` (costo/presupuesto).

### 7.7 PMBOK vs. ágil

| PMBOK | Ágil |
|---|---|
| Predictivo, alcance más fijo, planificación upfront, documentación extensa. | Adaptativo, backlog evolutivo, rolling wave, entregas frecuentes. |
| 5 grupos de procesos y 10 áreas de conocimiento. | Scrum/Kanban/XP; inspección y adaptación. |

**Regla de oro:** el cronograma lo manda la ruta crítica; el control usa valor ganado; el riesgo se gestiona con ER y RMMM.

**Trampas:** holgura como `ES-LS`; más de un Accountable por tarea; confundir CPTC con CRTR.

**Autoevaluación:** (1) ¿Qué es la regla del 100 %? (2) Resuelve un CPM simple. (3) Calcula ER con P=0,7, C=100. (4) Interpreta IRC < 1 e IRCS > 1.

---

## UNIDAD 8 — EVOLUCIÓN Y MANTENIMIENTO

**Objetivo:** Comprender por qué el software cambia y cómo se mantiene sin colapsar.

### 8.1 Leyes de Lehman

1. **Cambio continuo:** un sistema usado en el mundo real debe cambiar o se vuelve inútil.  
2. **Complejidad creciente:** la estructura se degrada si no se invierte en refactorización.  
4. **Estabilidad organizacional:** la tasa de desarrollo a largo plazo tiende a ser constante.

### 8.2 Tipos de mantenimiento

- **Correctivo:** reparar fallos.  
- **Adaptativo:** adaptar a nuevas plataformas/entornos.  
- **Perfectivo/evolutivo:** agregar funcionalidad por nuevos requerimientos.

### 8.3 Reingeniería y refactorización

**Reingeniería (5 pasos):**
1. Análisis de inventario.  
2. Reestructuración de documentos.  
3. Ingeniería inversa.  
4. Reestructuración de código/datos.  
5. Ingeniería hacia adelante.

**BPR** redefine procesos de negocio; no es lo mismo que reingeniería de software.

**Refactorización:** mejorar estructura interna sin cambiar comportamiento observable. Hacerlo de forma incremental; reestructurar todo puede ser costoso.

**Regla de oro:** “No hacer nada” es válido solo si el legacy funciona, es confiable y no requiere cambio significativo.

**Trampas:** confundir reingeniería con mantenimiento menor; ignorar degradación del código; cambiar sin controlar configuración.

**Autoevaluación:** (1) Enuncia leyes 1, 2 y 4 de Lehman. (2) Da 3 tipos de mantenimiento. (3) Enumera los 5 pasos de reingeniería. (4) Diferencia BPR y reingeniería.

---

## UNIDAD 9 — CASOS DE ESTUDIO GUIADOS

**Objetivo:** Aplicar la teoría a los casos reales del curso.

### 9.1 MediRegion (telemedicina)

**Contexto:** plataforma de telemedicina y fichas clínicas interoperables para hospitales públicos y centros rurales. **Plazo: 6 meses**. **Presupuesto fijo**. 8 requisitos contradictorios.

**Roles:** A Director Financiero (costos), B Jefe Ciberseguridad (riesgo/normativa), C Médico Urgencias/Telemedicina (usabilidad/operación).

| Req. | Rol | Requisito inicial |
|---|---|---|
| REQ-01 | A | IA predictiva de costos antes de atender. |
| REQ-02 | A | Cobro automático con Fonasa/Isapres antes de videoconferencia. |
| REQ-03 | A | Venta/despacho de farmacias privadas. |
| REQ-04 | B | Huella dactilar antes de cada pestaña. |
| REQ-05 | B | Auditoría en Blockchain privada. |
| REQ-06 | C | Historial en < 2 s y ≤ 2 clics, sin credenciales continuas. |
| REQ-07 | C | Modo offline rural con sincronización. |
| REQ-08 | C | Videoconferencia con anotación en 4K. |

**Metodología (4 fases):** análisis de conflictos/elicitación → negociación y trade-offs → priorización MoSCoW → especificación IEEE 830 y presentación.

**Acuerdos típicos (versión final):** REQ-01 se simplifica/pospone IA; REQ-02 no bloquea atención; REQ-03 se posterga; REQ-04 pasa a SSO con token y bloqueo por inactividad; REQ-05 pasa a Audit Log con firma digital y timestamp; REQ-06 se fusiona con REQ-04; REQ-07 se mantiene; REQ-08 baja a 360p–1080p adaptativo.

**MoSCoW (citar variante):**

| Variante | Distribución | Nota |
|---|---|---|
| Borrador | 4M/2S/1C/2W = 50 % | Cumple límite. |
| PPTX/v5/v6 | 2M/3S/1C/1W | Menos Must. |
| Documento base | 3M/2S/1C/2W = 37,5 % | Dentro de gobernanza. |

**Cuidado:** bloqueo por inactividad aparece como **5 min** en borrador y **15 min** en versiones finales; no mezclar cifras.

**Ficha modelo (RNF SSO):** “El sistema DEBE autenticar al usuario médico mediante SSO al inicio de turno, Y DEBE mantener sesión activa con token cifrado localmente, ejecutando bloqueo automático tras 15,0 minutos de inactividad”. Métricas: token ≤ 1,0 s; bloqueo = 15,0 min. Prueba: 150 usuarios concurrentes en LAN.

### 9.2 NFC Transporte Regional (Coronel/Lota)

**Elicitación:** observación, revisión documental, entrevistas a operadores y autoridades.

| Req. | Criterio clave |
|---|---|
| RF-01 Validación NFC | ≤ 400 ms baja cobertura / ≤ 300 ms estable; registro local ≤ 100 ms. |
| RF-02 Tarifas | Selección ≤ 50 ms; 100 % incluye tarifa e ID validador. |
| RF-03 Duplicados | Alerta “Pago ya registrado” ≤ 200 ms si ≤ 10 s; devolución ≤ 30 s tras reconexión. |

**CU-01:** precondiciones (sesión validador, NFC y saldo pasajero); flujo principal con lectura ≤ 150 ms, distancia ≤ 4 cm, señal en ≤ 400 ms, transmisión asíncrona espera máx. 2 s.  
**FA-1:** sin red → cola local, reintento cada 15 s, sincroniza lote ≤ 60 s.  
**FA-2:** duplicado → alerta ≤ 200 ms.  
**FA-3:** token inválido/saldo insuficiente → luz roja ≤ 200 ms, pago en efectivo.

**RNF:** RNF-01 offline 10.000 tx/12 h, inicio sync ≤ 5 s, ≥ 50 reg/s; RNF-02 tiempos de lectura; RNF-03 refresco saldo ≤ 60 s, conciliación 0 % discrepancia ≤ 300 s. Estado: **Conforme**.

### 9.3 SimulaFin

**Problema:** calcular manualmente duración de un fondo ante gastos cambiantes.  
**Solución:** app Android offline para simular escenarios; no hace banca ni predice variaciones.

**Plan:** 6 iteraciones en 18 días, Scrum, equipo de 3.  
**Alcance:** aportes únicos (no mensuales); egresos constantes; comparar escenarios; respaldo/importación.

**Ejemplo oficial:**
`base $1.000.000 + aporte $200.000 = $1.200.000`; `egreso $250.000` → `4 meses completos`; `saldo $200.000`.

**Modelo:** 7 entidades (Usuario, Cuenta, ItemIngreso, ItemEgreso, Simulación, DetalleIngreso, DetalleEgreso).  
**Artefactos:** 16 CU (CU-01…CU-16), 15 pruebas (P-01…P-15), trazabilidad requisitos→CU→datos/servicio→prueba.

**Reglas críticas:** división entera para meses; saldo nunca negativo; historial conserva nombres/montos históricos; transacción única al guardar; importación valida y puede sustituir datos previa confirmación.

### 9.4 Pelotillehue

Conflicto: Director Financiero (IA antes de atender), Ciberseguridad (biometría/token por cada ficha), Urgencia (ficha > 3 s = vuelven al papel). Enseña **negociación, scope creep y trade-offs**.

### 9.5 Investigación chilena

- **AFP/Retiro 10 %:** fallaron RNF de escalabilidad/rendimiento.  
- **Falabella/CMR:** éxito por elicitación continua, microservicios, A/B testing, MVP.  
- **Fintech:** innovación bajo regulación CMF, Design Thinking, validación de usabilidad.

> “La ingeniería de requisitos no es burocracia, es gestión de riesgos”.

**Regla de oro:** en casos, siempre cita la variante, las métricas y la condición de prueba.

**Trampas:** mezclar 5 min/15 min de MediRegion; olvidar que SimulaFin no usa aportes mensuales; decir que NFC emite ticket (ese es el caso teatro).

**Autoevaluación:** (1) Escribe un acuerdo de MediRegion. (2) Resuelve el ejemplo SimulaFin. (3) Enumera 3 métricas NFC. (4) ¿Qué RNF falló en el caso AFP?

---

## UNIDAD 10 — INSTRUMENTOS DE EVALUACIÓN

**Objetivo:** Entregar según los criterios de corrección.

### 10.1 Rúbrica Evaluación N° 2 MCSW V3 (270 pts)

- **Ponderación:** Documentación 40 % · Presentación 40 % · Autoevaluación 10 % · Coevaluación 10 %.  
- **Niveles:** Logrado 10 · Medianamente 5 · No logrado 1 · No presenta 0.  
- **Entrega:** líder sube Word a Canvas.  
- **Advertencia:** informe y presentación son obligatorios; no presentar puede implicar calificación mínima.

| Sección | Puntos | Foco |
|---|---:|---|
| Presentación | 40 | Portada institucional, índices, formato, introducción ≥ 2 párrafos. |
| Análisis y planeación | 50 | Área, problema, solución, Gantt 100 %, metodología con entregables/priorización/responsables/roles. |
| Modelado de requisitos | 120 | Nombres, objetivo general, ≥3 específicos, usuarios, ≥4 RFU, ≥4 RFS, ≥4 RNF prod/org/ext, RNF técnicos SW/HW dev y puesta en marcha. |
| Diseño | 60 | MER completo, diseño lógico tipos/PK/FK, casos de uso, documentación, diagrama de clases. |

### 10.2 Pauta MediRegion (8 criterios)

1. Conflictos identificados. 2. Acuerdos registrados. 3. 8 requisitos clasificados en MoSCoW. 4. Must ≤ 50 %. 5. 2 fichas IEEE 830. 6. Verbos imperativos. 7. Métricas cuantitativas. 8. Sin adjetivos ambiguos.

### 10.3 Rúbrica analítica MediRegion (20 pts)

| Dimensión | Logrado (5) | Medianamente (3) | No logrado (1) |
|---|---|---|---|
| Negociación | Trade-offs viables y justificados. | Parcial, contradicciones. | Arbitrario. |
| MoSCoW | Coherente, ejecutable. | Must sobrecargado (>60 %). | Sin criterio. |
| Redacción IEEE 830 | Imperativa, sin ambigüedad. | Adjetivos no medibles. | Informal. |
| Verificabilidad | Métricas + condición de prueba. | Cualitativo. | Sin criterios. |

**Checklist de entrega:** portada; índices; márgenes 3 cm; Arial 11; interlineado 1,5; numeración desde contenido; citas de variante; fichas medibles; trazabilidad.

**Regla de oro:** escribe para que el corrector pueda verificar, no para que “suene bien”.

**Autoevaluación:** (1) ¿Cuántos puntos vale la rúbrica MCSW V3? (2) ¿Qué pasa si no se entrega informe/presentación? (3) Nombra 4 criterios de la pauta MediRegion.

---

## UNIDAD 11 — GUÍA DE EJERCICIOS RESUELTA

**Objetivo:** Dominar los cálculos y la interpretación.

### Ejercicio 1 — Densidad de defectos

Datos: A 12,5 KLOC/50 defectos; B 4,0 KLOC/24 defectos.  
`A = 50/12,5 = 4,0 def/KLOC` · `B = 24/4,0 = 6,0 def/KLOC`.  
**Decisión:** refactorizar **B** (50 % peor por KLOC), aunque A tenga más defectos absolutos.

### Ejercicio 2 — Complejidad ciclomática

Código con 4 decisiones (incluye `and` como condición).  
`V(G)=4+1=5`. Comprobación: `E-N+2=12-9+2=5`.  
**Cobertura de ramas:** 4 casos principales. `V(G)=5` es cota teórica de caminos independientes; algunos caminos pueden ser inviables.

| Caso | Edad | Est. | Día | Resultado |
|---:|---:|---|---|---|
| 1 | 65 | No | Lunes | 0,50 |
| 2 | 20 | Sí | Lunes | 0,30 |
| 3 | 20 | Sí | Domingo | 0 |
| 4 | 20 | No | Lunes | 0 (cortocircuito) |

### Ejercicio 3 — Confiabilidad

4.320 h, 3 fallos, 9 h reparación.  
`Uptime=4311 h`. `MTTR=9/3=3 h`. `MTTF=4311/3=1437 h`. `MTBF=MTTF+MTTR=1440 h`.  
`Disponibilidad=4311/4320×100=99,79 %`.

### Ejercicio 4 — CMMI e ISO

- PyME sin documentación, sin revisiones, pruebas reactivas: **CMMI Nivel 1 (Inicial/caótico)**.  
- Mecanismos inmediatos: RTF + SCM/Git con ramas y PR; complementar con SQA.  
- **ISO 9001** = proceso/SGC; **ISO 9126/25010** = producto. Complementarias.

### Ejercicio 5 — DRE

`E=42, D=18, umbral 85 %`. `DRE=42/(42+18)=70 %`. No cumple por 15 puntos; 30 % escapó.

### Ejercicio 6 — Medida, métrica, indicador

3.000 LOC, 12 defectos, umbral 5 def/KLOC. Medidas: 3000 y 12. Métrica: densidad. Indicador: comparación con umbral. `12/3=4 def/KLOC` → pasa.

**Regla de oro:** calcula, interpreta y decide; la métrica sin decisión es solo un número.

**Autoevaluación:** Repite los 6 ejercicios sin mirar y explica la decisión de gestión en cada uno.

---

## UNIDAD 12 — FÓRMULAS, GLOSARIO Y REPASO FINAL

### 12.1 Fórmulas

```text
Densidad        = Defectos / KLOC
V(G)            = Decisiones + 1 = E - N + 2
MTTF            = Horas operación / N.º fallos
MTTR            = Tiempo reparación / N.º fallos
MTBF            = MTTF + MTTR
Disponibilidad  = Tiempo activo / Tiempo total × 100
DRE             = E / (E + D)
ER              = P × C
PERT Te         = (O + 4M + P) / 6
IRC             = CPTR / CPTC
IRCS            = CPTR / CRTR
CPM             = ES=max(EF prev); EF=ES+d; LF=min(LS suc); LS=LF-d; Holgura=LS-ES
SimulaFin       = meses = piso(totalDisponible / totalEgresos)
                  saldo = totalDisponible - meses*totalEgresos
```

### 12.2 Cifras clave

| Tema | Cifra |
|---|---|
| Pressman / Sommerville / sombrilla | 5 / 4 / 8 |
| Dominios / Web Apps | 7 / 11 |
| Adaptación de proceso | 9 |
| Pareto | 80/20 |
| RTF | < 2 h |
| MediRegion | 6 meses, 8 REQ, 3 roles, 4 fases, Must ≤ 50 % |
| NFC | 400/300 ms, 100 ms, 50 ms, 10 s, 30 s, 15 s, 60 s, 10.000 tx/12 h |
| SimulaFin | 18 días, 6 iteraciones, 7 entidades, 16 CU, 15 pruebas |
| CPM | 21 días A-C-F-H; 35 días A-B-C-F-G-I-J |
| Guía | 4,0 y 6,0 def/KLOC; V(G)=5; 99,79 %; DRE 70 % |

### 12.3 Glosario esencial

| Término | Definición breve |
|---|---|
| **SQA** | Aseguramiento de la calidad del software. |
| **SCM** | Administración de la configuración del software. |
| **RTF** | Revisión técnica formal entre pares. |
| **RMMM** | Mitigación, monitoreo y manejo del riesgo. |
| **EDT/WBS** | Descomposición jerárquica orientada a entregables. |
| **RACI** | Responsible, Accountable, Consulted, Informed. |
| **COTS/CBSE** | Componentes comerciales / ingeniería basada en componentes. |
| **SOA/SaaS** | Arquitectura orientada a servicios / software como servicio. |
| **Host–target** | Máquina de desarrollo vs. máquina de ejecución. |
| **Legacy** | Sistema heredado, crítico y antiguo. |
| **Plastilina informática** | Boceto simple que reemplaza explicaciones verbales ambiguas. |

### 12.4 Preguntas tipo

1. ¿Qué diferencia hay entre verificación y validación?  
2. ¿Por qué el software se deteriora pero no se desgasta?  
3. ¿Qué es MoSCoW y cuál es su regla de gobernanza?  
4. Redacta una ficha IEEE 830 con métrica y condición de prueba.  
5. ¿Cuándo conviene cascada, incremental, espiral o Scrum?  
6. Calcula densidad, V(G), disponibilidad y DRE.  
7. Determina ruta crítica dada una tabla de precedencias.  
8. ¿Qué diferencia hay entre ISO 9001 y ISO/IEC 25010?  
9. ¿Qué acuerdos resuelven el conflicto biometría vs. urgencia en MediRegion?  
10. ¿Qué hace el sistema NFC ante falta de red o cobro duplicado?

### 12.5 Checklist final

- [ ] Sé explicar Pressman vs. Sommerville.  
- [ ] Domino actividades, modelos y principios.  
- [ ] Puedo redactar requisitos verificables.  
- [ ] Puedo justificar MoSCoW y trade-offs.  
- [ ] Puedo resolver CPM y métricas.  
- [ ] Puedo distinguir calidad de proceso/producto.  
- [ ] Puedo aplicar los casos MediRegion, NFC y SimulaFin.  

---

## APÉNDICE A — FUENTES LOCALES Y ADVERTENCIAS

### Fuentes usadas (prioridad)

**Anexos sintetizados (base principal):**
- `DESARROLLO/ANEXOS/NOTAS_PRESSMAN.md`
- `DESARROLLO/ANEXOS/NOTAS_SOMMERVILLE.md`
- `DESARROLLO/ANEXOS/NOTAS_ELICITACION_NEGOCIACION.md`
- `DESARROLLO/ANEXOS/NOTAS_CLASES_PRACTICA.md`

**Apoyo y cobertura:**
- `DESARROLLO/FICHA_RAPIDA.md`
- `DESARROLLO/README.md`
- `MANUAL_METODOLOGIAS.md` (versión anterior, solo referencia de cobertura)
- PDFs locales presentes en carpeta (no extraídos directamente por tamaño; se usaron anexos ya sintetizados): `ingenieria-del-software-roger-s-pressman.pdf`, `Sommerville-Ingenieria de Software-Ian Somerville-9 edicion.pdf`

### Advertencias

- Las transcripciones de videos pueden contener errores de reconocimiento; se priorizaron definiciones y cifras contrastadas en anexos.  
- En MediRegion existen variantes con cifras distintas (5 min/15 min, 50 %/37,5 %, fichas RF/RNF distintas): **citar siempre la variante**.  
- CMMI aparece con escalas 1–5 y 0–5 según fuente; no mezclarlas sin aclaración.  
- No se modificó `MANUAL_METODOLOGIAS.docx` ni otros manuales.


## Infografía de síntesis analítica

![Infografía de síntesis analítica: Metodologías de Desarrollo](./img/infografia_sintesis_analitica_metodologias.svg)

*Infografía didáctica de síntesis analítica: contexto, constantes, variables, relaciones, funciones, procesos, resultados y tests/pruebas.*

## Control de cambios

| Versión | Fecha | Descripción |
|---|---|---|
| 1.2 | 2026-12-03 | Integración de contenido desde `02_SEMESTRES/SEMESTRE 4-TNT-CSOF-MET-MED-CUL/METODOLOGIAS`: ISO 9001 (PHVA, 7 principios), ITIL 4 (SVS/prácticas/SLA), CMMI niveles 1-5, KPI ampliados, ejemplo de estimación/QA en CLP, aplicación integrada por fases y actualización de fuentes. |
| 1.1 | 2026-12-03 | Normalización didáctica previa y síntesis analítica. |