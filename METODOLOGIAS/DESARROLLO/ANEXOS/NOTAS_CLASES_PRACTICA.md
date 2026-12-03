# NOTAS DETALLADAS — METODOLOGÍAS Y CALIDAD DEL SOFTWARE (Semestre 4)

**Documento de estudio y aplicación.** Elaborado a partir de la extracción de texto de 20 documentos del ramo (clases, presentaciones, informes, rúbricas y guías). Docente responsable: **Carla Rojas Viveros**. Incluye todos los datos concretos (tablas, cifras, fechas, identificadores, nombres, criterios y procedimientos) encontrados en las fuentes.

---

## ÍNDICE

1. [Panorama general y fechas clave](#1-panorama-general-y-fechas-clave)
2. [Temas vistos en clases](#2-temas-vistos-en-clases)
   - 2.1 Clase del 24 de septiembre — Negociación, organización y especificación
   - 2.2 Clase del 13 de octubre — Estándares y planificación (I)
   - 2.3 Clase del 20 de octubre — Estándares y planificación (II)
   - 2.4 Clase del 17 de noviembre — Indicadores de gestión de calidad
   - 2.5 Trabajo de investigación individual (1 de septiembre de 2026)
3. [Teoría de grafos y ruta crítica (CPM)](#3-teora-de-grafos-y-ruta-crtica-cpm)
4. [Proyecto SimulaFin (informe de análisis, modelado y diseño)](#4-proyecto-simulafin)
5. [Actividad Práctica: caso MediRegion (negociación, MoSCoW e IEEE 830)](#5-actividad-prctica-caso-mediregion)
6. [Rúbrica Evaluación Nº 2 (MCSW V3)](#6-rbrica-evaluacin-2-mcsw-v3)
7. [Guía de Ejercicios: Métricas, Estándares y Gestión de Calidad](#7-gu-a-de-ejercicios-métricas-estndares-y-gestin-de-calidad)
8. [Informe de pruebas: matriz de trazabilidad y casos de prueba (teatro)](#8-informe-de-pruebas-matriz-de-trazabilidad-y-casos-de-prueba-teatro)
9. [Presentaciones de modelamiento / ingeniería de requisitos](#9-presentaciones-de-modelamiento--ingeniera-de-requisitos)
10. [Síntesis para el estudio y trampas frecuentes](#10-sntesis-para-el-estudio-y-trampas-frecuentes)
11. [Apéndice: inventario de fuentes leídas](#11-apndice-inventario-de-fuentes-ledas)

---

## 1. PANORAMA GENERAL Y FECHAS CLAVE

| Fecha | Hito / documento | Contenido central |
|---|---|---|
| 24 de septiembre | Clase (V) Ju 24_09.pptx | Negociación, organización y especificación de requisitos; caso Hospital de Pelotillehue; actividad en tríos |
| 29 de septiembre | Exposición actividad práctica | Acta de negociación + matriz MoSCoW + ficha de especificación |
| 13 de octubre | Clase 13_10.docx | ISO/IEC/IEEE 12207; PMBOK vs. ágiles; riesgos; EDT/WBS |
| 20 de octubre | Clase 20_10.docx | Estimación (PERT, puntos de función, story points); RACI; nivelación; CPM y Gantt; ejercicio de grafo |
| 21 de octubre | SimulaFinV1_21_Octubre.docx | Informe de análisis, modelado y diseño del proyecto SimulaFin |
| 17 de noviembre | Clase Ma 17_11-Indicadores.pdf | Indicadores de gestión de calidad: calidad producto/proceso, CMMI, ISO, métricas y DRE |
| 19 de noviembre de 2026 | Análisis del desarrollo de la Guía de Ejercicios | Revisión crítica de la guía; detecta error del Ejercicio 2 |
| 27 de marzo de 2026 | Fecha de entrega del informe SimulaFin | Entregable Word subido a Canvas por el líder |
| 1 de septiembre de 2026 | Presentación individual de investigación | Ingeniería de requisitos en la realidad empresarial chilena (máx. 5 min) |
| 1 de diciembre de 2026 | Entrada en vigencia Ley 21.719 | Reemplaza Ley 19.628 de protección de la vida privada (RNFE-01 de SimulaFin) |

**Equipo del proyecto SimulaFin:** Ignacio Gaete Caamaño, Ahylin González Martínez, Jorge Vera Videla. Carrera: TNS Analista Programador, Sección 2.

---

## 2. TEMAS VISTOS EN CLASES

### 2.1 Clase del 24 de septiembre — Negociación, organización y especificación de requisitos

**Caso disparador (Hospital de Pelotillehue).** Contratan una plataforma de gestión de urgencias. Tres actores con demandas incompatibles:

- **Director Financiero (DF):** exige motor de IA para predecir costos operativos *antes* de atender al paciente.
- **Jefe de Ciberseguridad (JC):** exige autenticación por biometría facial y tokens dinámicos *antes de abrir cada ficha*, por normativa de datos de salud.
- **Médicos de Urgencia (MU):** advierten que si la ficha tarda **más de 3 segundos** en mostrarse, dejarán el sistema y volverán al papel.

> "Todos los actores tienen razón desde su punto de vista, pero sus demandas son técnicamente incompatibles dentro del tiempo y presupuesto asignados. Si aceptamos todo, el proyecto fracasa por desborde de alcance (*scope creep*)."

#### 1) Negociación de requisitos (Pressman y Sommerville)

Pressman: la captura "pocas veces deja un listado limpio y listo para programar"; produce deseos imprecisos, contradictorios y sobreestimados. La negociación busca un acuerdo **win-win**.

**4 pasos de la negociación (Pressman):**

1. **Identificación de los actores clave y sus agendas:** cliente = valor de negocio; usuario final = usabilidad y eficiencia; desarrolladores = viabilidad, mantenibilidad y seguridad.
2. **Análisis de viabilidad y restricciones:** evaluación técnica y económica. Sommerville: ante un requisito inviable, la solución no es un "no" rotundo sino **concesiones mutuas**. Ejemplo textual: *"en lugar de validación biométrica única en cada clic (inviable para urgencias), se negocia una autenticación biométrica única al inicio de turno con bloqueo automático por inactividad"*.
3. **Puntuación y resolución de conflictos:** priorizar valor versus esfuerzo (costo, riesgo e impacto).
4. **Acuerdo y compromiso de alcance:** lista consensuada; requisitos se eliminan, modifican o quedan para futuras entregas.

#### 2) Organización y priorización (Sommerville)

Los requisitos no pueden quedar como lista plana. Tres niveles de agrupación:

- **Por subdominio o subsistema:** Módulo de Citas, Módulo de autenticación, Módulo de Facturación.
- **Por tipo:** Funcionales (servicios) vs. No Funcionales (desempeño, seguridad, normativos).
- **Por nivel de detalle:** Requisitos del Usuario (lenguaje natural, alto nivel, para clientes) vs. Requisitos del Sistema (especificaciones detalladas para desarrolladores).

**Método MoSCoW:**

| Categoría | Valor de negocio | Consecuencia de no incluirlo |
|---|---|---|
| **Must have** (Debe tener) | Vitales e indispensables; sin ellos el producto no puede lanzarse o es ilegal | El proyecto es un fracaso absoluto |
| **Should have** (Debería tener) | Importantes, agregan gran valor, pero hay alternativas temporales | El producto funciona, pero la experiencia es incómoda |
| **Could have** (Podría tener) | Deseables ("chiches" o mejoras); solo si sobra tiempo/presupuesto | Sin impacto grave en el negocio |
| **Won't have** (No tendrá por ahora) | Descartados explícitamente de la versión actual, pospuestos | Gestiona la expectativa del cliente evitando falsas promesas |

#### 3) Especificación formal (IEEE 830 / Sommerville)

> "El error más común en la ingeniería de requisitos es el uso de lenguaje natural ambiguo. Términos como 'rápido', 'fácil de usar', 'amigable', 'seguro' o 'eficiente' deben estar prohibidos en una especificación técnica porque no son medibles."

- **Incorrecto:** *"El sistema debe permitir a los médicos buscar la ficha del paciente de manera rápida y mostrar la información de forma clara."*
- **Correcto (estándar Sommerville):**
  - **ID:** RF-04
  - **Función:** Búsqueda y despliegue de historial clínico.
  - **Especificación:** *"El sistema debe desplegar la ficha clínica completa del paciente al ingresar su RUT en la barra de búsqueda."*
  - **Criterio de verificación:** *"El tiempo transcurrido desde la presión de la tecla Enter hasta la renderización total de los datos en pantalla debe ser menor a 2,0 segundos bajo una carga simulada de 500 usuarios concurrentes."*

**Actividad práctica:** trabajar en tríos (3 estudiantes); crear Acta de Negociación, Matriz de Priorización MoSCoW y Ficha de Especificación; exponer el **martes 29 de septiembre**.

---

### 2.2 Clase del 13 de octubre — Estándares y planificación (I)

#### ISO/IEC/IEEE 12207

Estándar internacional de referencia para el **ciclo de vida del software**. Cubre desde la conceptualización hasta el retiro del sistema. No impone metodología (no dice si usar Scrum o Cascada): define **qué procesos deben existir** para asegurar calidad y trazabilidad. Tres categorías:

1. **Procesos Principales (Primary):** Adquisición y Suministro (requerimientos contractuales, licitaciones, acuerdos); Desarrollo (análisis de requisitos, arquitectura, codificación, integración, pruebas); Operación y Mantenimiento (despliegue, soporte, corrección de bugs, actualizaciones).
2. **Procesos de Soporte (Supporting):** Aseguramiento de Calidad (QA, auditoría continua); Gestión de Configuración (control de versiones, Git, branching); Verificación y Validación.
   - **Verificación:** «¿Estamos construyendo el software correctamente?»
   - **Validación:** «¿Estamos construyendo el software correcto?»
3. **Procesos Organizacionales:** Gestión Organizacional (recursos humanos, capacitación, infraestructura, portafolio de proyectos, mejora continua).

#### PMBOK vs. Marcos Ágiles

| Criterio | PMBOK (PMI) — Tradicional | Marcos Ágiles (Scrum, Kanban, XP) |
|---|---|---|
| Enfoque principal | Predecible, estructurado, orientado al cumplimiento de procesos | Adaptativo, flexible, orientado a entrega de valor temprano |
| Manejo del alcance | Fijo desde el inicio; cambios costosos y con control formal | Variable; Product Backlog evoluciona con retroalimentación |
| Planificación | Exhaustiva y por adelantado (*Upfront Planning*) | Progresiva (*Rolling Wave*) e iterativa (Sprint a Sprint) |
| Entregables | Producto final completo al terminar las fases | Entregas continuas de software funcional (cada 1 a 4 semanas) |
| Documentación | Extensa y formal (planes, líneas base, actas) | Mínima indispensable; software funcionando sobre documentación exhaustiva |
| Manejo del riesgo | Preventivo: identificación y análisis formal inicial | Empírico: inspección y adaptación continua en ciclos cortos |

PMBOK usa 10 **Áreas de Conocimiento** (Integración, Alcance, Tiempo, Costos, Calidad, Recursos, Comunicaciones, Riesgos, Adquisiciones e Interesados) y 5 **Grupos de Procesos** (Inicio, Planificación, Ejecución, Monitoreo/Control, Cierre). Ideal cuando el costo del cambio es extremo o hay cumplimiento regulatorio estricto (software aeronáutico, sistemas bancarios centrales). Modelos secuenciales: **Cascada (Waterfall)** y **Modelo en V** (requisitos estables, alta regulación, bajo margen de cambio).

#### Gestión de riesgos

- **Definición:** eventos inciertos que impactan costo, tiempo o calidad.
- **Etapas:** Identificación (riesgos técnicos, de personal, de requisitos y operacionales) → Análisis (probabilidad vs. impacto) → Planificación de respuesta (mitigación, transferencia, aceptación o evitación).

#### EDT / WBS

- Descomposición jerárquica **orientada a entregables** de todo el trabajo del equipo.
- **Regla del 100%:** la EDT incluye el 100% del trabajo definido por el alcance, ni más ni menos.
- **Paquete de Trabajo (*Work Package*):** nivel más bajo; lo suficientemente pequeño para estimar costo, tiempo y asignar un **responsable único**.

---

### 2.3 Clase del 20 de octubre — Estándares y planificación (II)

Continúa el contenido de 12207, PMBOK/Ágiles, riesgos y EDT, y agrega:

#### Estimación de esfuerzo

Predecir horas/hombre o complejidad de cada paquete de trabajo.

- **Técnicas tradicionales:**
  - **Juicio de expertos:** experiencia previa de ingenieros senior.
  - **Puntos de Función (*Function Point Analysis*):** mide tamaño según entradas, salidas, consultas y archivos lógicos.
  - **PERT (Tres Puntos):** calcula el tiempo esperado con tres escenarios: optimista, más probable y pesimista. *(Nota: la fórmula no quedó legible en la extracción; en la práctica es `Te = (O + 4M + P) / 6`.)*
- **Técnicas ágiles:**
  - **Puntos de Historia (*Story Points*):** unidad abstracta de complejidad, esfuerzo y riesgo relativo de una User Story; secuencia de **Fibonacci: 1, 2, 3, 5, 8, 13...**
  - **Planning Poker:** consenso en equipo para evitar el sesgo de anclaje.

#### Asignación de recursos

- **Matriz RACI:**
  - **R (Responsible):** quien realiza el trabajo (ej. Desarrollador Frontend).
  - **A (Accountable):** quien aprueba y responde por el resultado; **solo 1 persona por tarea** (ej. Arquitecto/Tech Lead).
  - **C (Consulted):** experto consultado antes de decidir (ej. Especialista en Seguridad).
  - **I (Informed):** persona notificada del avance o término (ej. Product Owner).
- **Nivelación de recursos (*Resource Leveling*):** ajustar fechas de inicio y fin para resolver sobreasignación (ej. evitar 16 horas asignadas a un programador en un mismo día).

#### Cronograma

- **CPM (Critical Path Method):** secuencia de tareas dependientes que determina la duración mínima del proyecto. Las tareas de la ruta crítica tienen **holgura cero**: retrasar 1 día esa tarea retrasa 1 día el proyecto.
- **Diagrama de Gantt:** barras horizontales; eje X = tiempo, eje Y = actividades de la EDT; visibiliza dependencias, hitos y avance real.

**Ejercicio asignado:** llevar una tabla a un grafo y determinar (1) dibujo con nombre y duración en cada nodo, (2) duración del proyecto, (3) ruta crítica. → Resuelto en la sección 3.

---

### 2.4 Clase del 17 de noviembre — Indicadores de gestión de calidad

Presentación de 13 diapositivas. **Objetivo:** "Comprender que la calidad de un sistema informático no es casualidad ni se arregla 'parchando' el código al final, sino que se construye mediante procesos estandarizados y se controla con métricas objetivas."

**Caso motivador:** aplicación de venta de entradas que compila y funciona localmente, pero el día del lanzamiento se cae con **500 usuarios simultáneos**, cobra dos veces la tarjeta o pierde reservas. "¿El software tiene calidad? No."

#### Calidad del producto vs. calidad del proceso

- **Calidad del Software (Producto) — Pressman (2005):** concordancia con los requisitos funcionales y de rendimiento explícitamente establecidos, con los estándares de desarrollo documentados y con las características implícitas esperadas (usabilidad, seguridad, mantenibilidad).
- **Calidad del Proceso — Sommerville (2005):** la calidad del producto está directamente influenciada por la calidad del proceso usado. Si levantamiento, diseño, codificación y pruebas son **ordenados, repetibles y controlados**, el producto tendrá muchos menos defectos.

#### Atributos de calidad (compiten entre sí)

- **Mantenibilidad:** facilidad para corregir errores y adaptarse a cambios.
- **Confiabilidad (Fiabilidad):** operar sin fallos en entorno y tiempo determinados (incluye disponibilidad y seguridad).
- **Eficiencia:** uso óptimo de memoria, CPU, ancho de banda.
- **Usabilidad:** facilidad con que los usuarios reales aprenden y operan el sistema.
- *(La norma ISO/IEC 9126/25010 amplía a 6:* funcionalidad, fiabilidad, usabilidad, eficiencia, mantenibilidad y portabilidad. *El análisis de la guía advierte que la clase lista solo 4 en la diapositiva de atributos y 6 en la de estándares.)*

#### Mecanismos de gestión de calidad (Pressman y Sommerville)

1. **SQA (Aseguramiento de la Calidad del Software):** actividades planificadas y sistemáticas que auditan el proceso (pruebas, guías de estilo, trazabilidad).
2. **RTF (Revisiones Técnicas Formales):** inspecciones entre pares antes de pasar a la siguiente etapa. *"Encontrar un error en la fase de requisitos cuesta hasta 100 veces menos que corregirlo cuando el sistema ya está en producción."*
3. **Gestión de la Configuración y Control de Cambios:** control de versiones (Git) y protocolos formales de aprobación.
4. **Pruebas de Software:** verificación (¿construimos el producto correctamente?) y validación (¿construimos el producto correcto?).

#### Estándares

- **Estándares de Producto:** cómo deben ser los entregables (estructura IEEE 830, guías de codificación Java/Python, diseño de interfaces).
- **Estándares de Proceso:** cómo se ejecuta el trabajo técnico y administrativo (revisión de código, plan de pruebas).

**Marcos y normas internacionales:**

- **ISO 9001** (aplicado a software vía **ISO 9000-3 / ISO/IEC 90003**): certifica un Sistema de Gestión de Calidad documentado y auditable; **no evalúa el código**, sino la rigurosidad del proceso.
- **ISO/IEC 9126** (antecesora de **ISO/IEC 25010**): calidad del **producto**; características medibles: funcionalidad, fiabilidad, usabilidad, eficiencia, mantenibilidad y portabilidad.
- **CMMI (*Capability Maturity Model Integration*):** modelo de madurez con **5 niveles**, del **Nivel 1 Inicial/Caótico** al **Nivel 5 Optimizado**; mide qué tan predecibles y controlados son los proyectos.

#### Medida, métrica e indicador (Pressman, 2005)

> "Lo que no se mide, no se puede controlar ni mejorar."

- **Medida:** dato cuantitativo bruto (ej. 15 errores detectados).
- **Métrica:** relación entre dos o más medidas que da contexto (ej. 15 errores cada 1.000 líneas).
- **Indicador (KPI):** métrica o conjunto de métricas que permiten al jefe de proyecto o líder QA **tomar decisiones** (ej. densidad sobre umbral → retrasar paso a producción).

#### Métricas clave

| Categoría | Métrica / Indicador | Qué mide |
|---|---|---|
| Producto (tamaño y complejidad) | LOC y Puntos de Función (PF) | Tamaño del software para estimar esfuerzo, costos y productividad |
| Calidad del código | Complejidad Ciclomática (McCabe) | Cantidad de caminos lógicos independientes (if, while, for); mayor complejidad = más difícil de probar y mantener |
| Proceso / Defectos | Densidad de Defectos | Defectos / KLOC; calidad antes y después de pruebas |
| Eficiencia de QA | **DRE = E / (E + D)** | E = errores encontrados antes de entregar; D = errores reportados por el usuario final |
| Confiabilidad | MTBF y disponibilidad | Tiempo sin caídas y % de tiempo operativo (ej. 99,9 %) |

**Ejemplo trabajado en clase (DRE):** portal de trámites municipales en Concepción; **42 defectos (E)** detectados por QA antes de liberar; **18 defectos (D)** reportados por usuarios en los primeros dos meses. `DRE = 42 / (42 + 18) = 42 / 60 = 0,70 → 70 %`. Política mínima **85 %** → **no cumple por 15 puntos porcentuales**; el **30 %** de los defectos escapó al usuario. Recomendación: reforzar RTF en requisitos y diseño, ampliar la matriz de trazabilidad con casos de prueba de borde.

---

### 2.5 Trabajo de investigación individual (1 de septiembre de 2026)

Presentación de **no más de 5 minutos** sobre *"Ingeniería de Requisitos: aplicación en la realidad empresarial chilena — Teoría (Sommerville & Pressman) vs. Práctica Local"*. Fuentes autorizadas: Sommerville (2005, 7ª ed. o posterior), Pressman (2005, 6ª ed. o posterior) e Internet (**excluye IA**).

**Ideas centrales:**

- **El gran dilema chileno:** velocidad (*Time-to-Market*) vs. calidad. "Ser ágil a veces significa saltarse el análisis."
- **Regla de oro (Pressman):** el error en requisitos cuesta **100×** más en producción. **Sommerville:** el software es un sistema **socio-técnico** (personas + tecnología). Ambos coinciden en que los **requisitos no funcionales son clave**.
- **Costo de corregir un error:** Requisitos = **x**; Diseño = **5x**; Código = **20x**; Pruebas = **50x**; Producción = **100x**.

**Tres casos:**

1. **Fracaso — Colapso de las AFP (Retiro del 10 %, 2020-2021):** portales colapsaron por millones de usuarios concurrentes. Los requisitos funcionales (retirar monto) estaban bien, pero fallaron los no funcionales (**escalabilidad, rendimiento**). Resultado: parches millonarios y daño reputacional.
2. **Éxito — Falabella / CMR:** migración de sistemas *legacy* a microservicios. Elicitación continua con gerentes de tienda, casos de uso + historias de usuario, validación con **A/B Testing y MVPs**; tradujeron 20 años de reglas de negocio a lenguaje técnico.
3. **Éxito — Ecosistema Fintech (Fintual, Kueski, RegTechs):** innovación + regulación estricta de la **CMF**; *Design Thinking* y validación de usabilidad antes de codificar; Chile como hub Fintech de Latam (más de **USD 1.000 millones anuales** en una versión; "cientos de millones" en la otra).

**Trampa de la agilidad:** mito = "Scrum elimina el análisis"; realidad = el **Product Owner no reemplaza al analista de requisitos**. El PO define el *qué* del negocio; hace falta ingeniería para el *cómo* a nivel de sistema. RF = punta del iceberg; RNF = masa oculta. Ignorarlos genera **deuda técnica**.

**Recomendaciones:** institucionalizar los RNF (pruebas de carga y seguridad obligatorias), asegurar **trazabilidad** (del negocio al código), capacitar líderes en elicitación y negociación. *"La Ingeniería de Requisitos no es burocracia, es gestión de riesgos. Meta: pasar de la codificación ágil a la Ingeniería ágil."*

**Definición final de la presentación:**

- **Requisito:** condición o norma que se debe cumplir para lograr, acceder o hacer algo. Naturaleza: **fijo, obligatorio y medible**. Ejemplo: *"Tener título universitario es un requisito para postular al cargo"*.
- **Requerimiento:** acción y efecto de requerir, solicitar, pedir o notificar algo formalmente. Naturaleza: **petición o necesidad expresada**. Ejemplo: *"El tribunal hizo un requerimiento al acusado para que entregue los documentos"*.

*(Nota: ambas presentaciones — `DesarrolloPresModelamientoFinalEditarCompleto.pptx` y `PresentacionIR-Jorge vera.pptx` — son prácticamente idénticas; difieren en pequeños giros de texto. Contienen artefactos de codificación en la extracción, p. ej. "MÜOdÕO§IüS CŸĆUO dĆ SOA" = "MÓDULO I CICLO DE SOA"; "eÍimina eÍ anáÍisis" = "elimina el análisis"; "Reaiidad" = "Realidad"; "InstitucionaIizar" = "Institucionalizar".)*

---

## 3. TEORÍA DE GRAFOS Y RUTA CRÍTICA (CPM)

### 3.1 Ejercicio de `Grafos.pptx` — red A a H

**Tabla de actividades:**

| Actividad | Precesora | Tiempo (días) |
|---|---|---|
| A | ---- | 3 |
| B | A | 4 |
| C | A | 6 |
| D | B | 6 |
| E | B | 4 |
| F | C | 4 |
| G | D | 6 |
| H | E, F | 8 |

**Grafo:** Inicio → A → {B, C}; B → {D, E}; C → F; D → G; E → H; F → H; G/H → Fin.

**Pasada hacia adelante (ES / EF):**

| Actividad | ES | Duración | EF |
|---|---|---|---|
| Inicio | 0 | 0 | 0 |
| A | 0 | 3 | 3 |
| B | 3 | 4 | 7 |
| C | 3 | 6 | 9 |
| D | 7 | 6 | 13 |
| E | 7 | 4 | 11 |
| F | 9 | 4 | 13 |
| G | 13 | 6 | 19 |
| H | max(11, 13) = 13 | 8 | 21 |
| Fin | 21 | 0 | 21 |

**Pasada hacia atrás (LS / LF) y holgura** (LF del proyecto = 21):

| Actividad | LF | LS | Holgura (LS − ES) |
|---|---|---|---|
| H | 21 | 13 | **0** |
| G | 21 | 15 | 2 |
| F | 13 | 9 | **0** |
| E | 13 | 9 | 2 |
| D | 15 | 9 | 2 |
| C | 9 | 3 | **0** |
| B | 9 | 5 | 2 |
| A | 3 | 0 | **0** |

**Resultado textual de la diapositiva:**
> **RUTA CRITICA: A – C – F – H. Duración 21 días.**

Comprobación: 3 + 6 + 4 + 8 = **21**. Ramas alternativas: A-B-D-G = 3+4+6+6 = 19; A-B-E-H = 3+4+4+8 = 19. Los números que aparecen dispersionados en la extracción (0, 3, 7, 9, 11, 13, 15, 19, 21, 5) corresponden a ES/EF/LS/LF y holguras de este mismo grafo.

### 3.2 Ejercicio de `ruta critica en clases.xlsx` / `tablaEjercicio ruta critica.txt`

**Datos de entrada:**

| Actividad | Predecesora | Duración |
|---|---|---|
| A | -- | 8 |
| B | A | 5 |
| C | B | 3 |
| D | A-B | 7 |
| E | D | 6 |
| F | C | 5 |
| G | F | 6 |
| H | G | 4 |
| I | F-G | 3 |
| J | I | 5 |

**Red calculada (formato `ES | Actividad (d) | EF` / `LS | H:holgura | LF`):**

- **Rama principal:** `0 | A (8d) | 8` → `8 | B (5d) | 13` → `13 | C (3d) | 16` → `16 | F (5d) | 21` → `21 | G (6d) | 27` → `27 | H (4d) | 31` *(Fin secundario)*. H tiene **holgura 4d** (`31 | H:4d | 35`). Las demás de esta rama tienen H:0d.
- **Rama alta:** desde A-B (ES 13): `13 | D (7d) | 20` → `20 | E (6d) | 26` *(Fin secundario)*. D y E tienen **holgura 9d** (`22 | H:9d | 29` y `29 | H:9d | 35`).
- **Rama final crítica:** desde G (ES 27): `27 | I (3d) | 30` → `30 | J (5d) | 35` **(FIN DEL PROYECTO)**, ambos con H:0d.

**Duración total del proyecto: 35 días.**

**Ruta crítica: A – B – C – F – G – I – J** = 8 + 5 + 3 + 5 + 6 + 3 + 5 = **35 días**.

Rutas no críticas: A-B-D-E = 26 días (holgura 9); A-B-C-F-G-H = 31 días (holgura 4).

> Procedimiento aplicable a ambos ejercicios: (1) dibujar nodos con nombre y duración; (2) pasada hacia adelante: `ES = max(EF de predecesores)`, `EF = ES + duración`; (3) pasada hacia atrás desde la duración total: `LF = min(LS de sucesores)`, `LS = LF − duración`; (4) `holgura = LS − ES`; (5) la ruta crítica es la de holgura cero.

---

## 4. PROYECTO SIMULAFIN

**Fuente:** `SimulaFinV1_21_Octubre.docx` — "Proyecto para optar al certificado de módulo de programación, TNS Analista Programador". Asignatura Metodología y Calidad del Software en articulación con Taller de Nuevas Tecnologías. Entrega: **27 de marzo de 2026**.

### 4.1 Estructura del informe

- **Capítulo 1:** Análisis y planeación.
- **Capítulo 2:** Modelado de requisitos.
- **Capítulo 3:** Diseño de la solución.
- Índice de tablas (18 tablas) e ilustraciones (4: Carta Gantt, MER, casos de uso, diagrama de clases).

### 4.2 Introducción, problema y solución

- **Problema:** calcular manualmente (Excel, calculadora, papel) cuánto dura un fondo frente a gastos mensuales cambiantes; repetir cuentas al variar un monto y conservar el historial de escenarios.
- **Área de estudio:** planificación de presupuestos para emprendimientos, enfocada en evaluación financiera previa. Usuario: **representante legal del emprendimiento**. Caso tipo: **FoodTruck** equipado con fondo concursable **Sercotec** (permisos de ocupación, agua, electricidad, gas, envases, materias primas). Sin planificación precisa, el negocio se queda sin liquidez en sus primeros meses.
- **Proceso actual (4 pasos):** 1) Identificación y registro del capital; 2) Listado y desglose de gastos (fijos, servicios básicos, insumos); 3) Cálculo de cobertura y saldo; 4) Ajuste y registro de escenarios (duplicar planilla o recalcular a mano).
- **Características particulares:** recursos iniciales fijos; costos volátiles; multiplicidad de escenarios ("casos pesimistas" y "optimistas"); impacto crítico a corto plazo.
- **Solución:** app móvil Android **SimulaFin / SimulaFin Móvil**. Registro del fondo, ingreso y clasificación de gastos, proyección automatizada, gestión comparativa de simulaciones.
- **Alcance explícito:** los ingresos son **aportes únicos** al fondo inicial, **no ingresos mensuales recurrentes**; cada egreso conserva un monto mensual constante; se pueden crear/editar escenarios; el sistema **no predice variaciones futuras ni realiza operaciones bancarias**; funciona **offline** con respaldo e importación de la base local.

### 4.3 Planificación

- **6 iteraciones en 18 días:**
  1. Definir problema, usuarios, alcance y objetivos.
  2. Redactar requisitos y acordar reglas de cálculo.
  3. Elaborar MER, diseño lógico, casos de uso, clases y prototipos.
  4. Construir persistencia, acceso, catálogos, cálculo, historial y respaldo.
  5. Ejecutar pruebas y corregir fallos.
  6. Revisar informe, preparar presentación y ensayar demostración.
- **Metodología Scrum:** elegida sobre Cascada porque el plazo es corto (18 días) y el equipo es de 3 personas; en Cascada las pruebas y correcciones quedan al final. Tablero **Pendiente / En curso / Terminado**; reuniones breves; al inicio de cada iteración se eligen tareas y responsables.
- **Priorización:** primero reglas de cálculo y consistencia de datos; luego acceso, catálogos y creación de simulaciones; después historial, comparación y respaldo.
- **Entregables:** informe Word, modelos y prototipos, aplicación Android, registros de pruebas y presentación. "Terminada" = resultado revisado y coincidente con los requisitos.
- **Roles (Tabla 2):**

| Integrante | Rol propuesto | Responsabilidad |
|---|---|---|
| Ignacio Gaete | Coordinación y desarrollo | Seguimiento, integración y programación Kotlin |
| Jorge Vera | Desarrollo y pruebas | Programación, diseño de pruebas y registro de resultados |
| Ahylin González | Análisis y requisitos | Priorización, documentación y revisión de necesidades |

El **líder** sube el informe Word a **Canvas** en la fecha indicada.

### 4.4 Capítulo 2 — Requisitos

**Nombre:** sistema **SimulaFin**; aplicación **SimulaFin Móvil**.

**Objetivo general:** desarrollar una aplicación móvil Android para simulación financiera de emprendimientos, con **100 % de operatividad funcional** en cálculos y almacenamiento local, en **máximo 18 días**.

**Objetivos específicos (con métricas y plazos):**

1. Módulo de registro/acceso local con **100 % de eficacia** en inicio de sesión — primera semana.
2. Base de datos **SQLite** (CRUD de aportes y egresos) sin pérdida de información — antes del **día 12**.
3. Algoritmo de simulación con **0 % de error aritmético** — segunda semana.
4. Historial offline de escenarios comparables — operativo el **día 16**.
5. Respaldo/restauración con validación de integridad — últimos **3 días** de construcción.

**Usuario directo:** persona que administra fondos para proyectos personales (estudiantes, emprendedores, personas naturales). Perfil **local por instalación**, sin roles administrativos ni acceso compartido remoto; la cuenta representa un fondo/proyecto, no una cuenta bancaria conectada.

**Funcionalidades principales:** registro y acceso; gestión de cuentas y catálogos; selección de aportes y egresos; cálculo y guardado de simulaciones; consulta, edición, eliminación y comparación; cierre de sesión; respaldo e importación.

#### Requisitos funcionales de usuario (RFU-01 a RFU-10)

| ID | Requisito | Criterios de validación (resumen literal) |
|---|---|---|
| RFU-01 | Registrar perfil con nombre, contraseña y confirmación | Nombre 1-50 caracteres; contraseña 8-64 (RN-10); coincidencia exacta |
| RFU-02 | Acceder con contraseña y cerrar sesión | Contraseña coincide; al cerrar se bloquea ingreso sin autenticación |
| RFU-03 | Crear, consultar, editar y eliminar cuentas con nombre y monto base | Nombre no repetido ni vacío; monto entero ≥ 0 |
| RFU-04 | Crear, consultar, editar y eliminar aportes únicos | Nombre no repetido; monto entero **> 0** |
| RFU-05 | Crear, consultar, editar y eliminar egresos mensuales | Nombre no repetido; monto entero **> 0** |
| RFU-06 | Configurar simulación con cuenta, nombre, monto base, aportes opcionales y ≥ 1 egreso | Cuenta válida; nombre no duplicado en la cuenta; ≥ 1 egreso obligatorio |
| RFU-07 | Calcular y visualizar fondo disponible, egreso mensual, meses completos y saldo | Suma de egresos > 0; si no cubre 1 mes → 0 meses y total como saldo |
| RFU-08 | Guardar, consultar, editar y eliminar simulaciones | Persiste al cerrar app; eliminar solicita confirmación |
| RFU-09 | Seleccionar dos simulaciones y comparar | Exactamente dos distintas; datos de solo lectura |
| RFU-10 | Generar e importar respaldo compatible, previa confirmación | Validar formato SimulaFin; advertir antes de sobrescribir |

#### Requisitos funcionales del sistema (RFS-01 a RFS-12)

| ID | Requisito / validación clave |
|---|---|
| RFS-01 | Validar nombres, contraseñas, montos y selección; límites 1-999.999.999 (RN-01) y nombres 1-50 (RN-06) |
| RFS-02 | Persistir perfil, cuentas, catálogos, simulaciones y detalles en SQLite; intactos tras cerrar/reabrir |
| RFS-03 | Sumar aportes únicos al monto base **sin repetirlos cada mes** |
| RFS-04 | Sumar egresos y calcular meses por **división entera** de `totalDisponible / totalEgresos` |
| RFS-05 | `saldoRestante = totalDisponible − (mesesCompletos × totalEgresos)`; nunca negativo |
| RFS-06 | Guardar simulación y detalles en **una transacción** (Commit/Rollback); conservar nombres y montos históricos |
| RFS-07 | Recalcular automáticamente al editar una simulación guardada (RFS-04 y RFS-05) |
| RFS-08 | Impedir duplicados (UNIQUE ignorando mayúsculas) y mantener integridad (RESTRICT) |
| RFS-09 | Recuperar dos escenarios con consultas **solo lectura (SELECT)** |
| RFS-10 | Exportar copia consistente; validar esquema, versión e integridad antes de restaurar |
| RFS-11 | Verificador de contraseña **con sal**; nunca texto legible en la BD |
| RFS-12 | Atrapar excepciones (try-catch), mensajes claros, sin *crashes* |

#### Requisitos no funcionales

- **Producto (RNFP-01 a 06):** usuario nuevo completa simulación de prueba en **< 5 min**; operaciones habituales **< 2 s** con hasta **100 simulaciones** (respaldo medido aparte); funcionar **sin internet**; sesión válida y contraseña ilegible; **Android 8.0+** y formularios desplazables; mensajes comprensibles sin cierres inesperados.
- **Organizacionales (RNFO-01 a 05):** usar **Git y GitHub**; convención de nombres/clases/paquetes; revisión por iteración con registro de avance; trazabilidad requisitos → casos de uso → datos → pruebas; registrar pruebas y corregir fallos de flujos prioritarios antes de entregar.
- **Externos (RNFE-01 a 05):** **Ley 19.628** y **Ley 21.719** (vigencia 1-dic-2026); sin dependencia de servidores externos ni servicios obligatorios de Google Play; selector de documentos Android para respaldo; **no pedir permisos de ubicación, contactos ni cámara**; usuario controla respaldos y confirma sustitución.

#### Requisitos técnicos

- **Desarrollo (software):** Android Studio y SDK; Kotlin y Gradle; SQLite y SQLiteOpenHelper; Git/GitHub. **(hardware):** 8 GB RAM; ≥ 2 núcleos y virtualización si usa emulador; **20 GB libres** = IDE 2 GB + SDK 4 GB + imágenes AVD 8 GB + caché Gradle 6 GB; dispositivo Android 8.0+ y cable USB.
- **Puesta en marcha (software):** Android 8.0+; paquete APK; motor SQLite; selector de documentos. **(hardware):** dispositivo físico; pantalla táctil; desde 2 GB memoria; 500 MB libres.

#### Reglas de negocio (RN-01 a RN-11)

| ID | Regla |
|---|---|
| RN-01 | Montos en pesos chilenos **enteros**; base puede ser 0, aportes y egresos > 0; máximo **999.999.999** y control de desbordamiento |
| RN-02 | Fondo disponible = monto base + aportes únicos seleccionados; **no se repiten mensualmente**; no seleccionar dos veces el mismo ítem |
| RN-03 | Egreso mensual = suma de gastos seleccionados (> 0); meses completos = parte entera de `fondo / egreso` |
| RN-04 | Excedente = saldo tras financiar meses completos; si no alcanza un mes → 0 meses y fondo como saldo |
| RN-05 | La simulación no descuenta dinero ni registra movimientos; el monto base del escenario no modifica el de la cuenta |
| RN-06 | Nombres recortados en extremos, 1-50 caracteres; sin duplicados (cuentas por perfil, ítems por tipo, simulaciones por cuenta), ignorando mayúsculas |
| RN-07 | Simulaciones conservan nombres y montos al guardar; editar catálogo/cuenta no cambia el historial |
| RN-08 | No eliminar cuenta con simulaciones (RESTRICT); eliminar simulación elimina detalles en la misma transacción (CASCADE) |
| RN-09 | Eliminar ítem del catálogo no borra detalles históricos (SET NULL); nombre y valor se conservan |
| RN-10 | Un perfil por instalación; contraseña 8-64 caracteres y coincide con confirmación; tras cerrar sesión vuelve a exigir acceso |
| RN-11 | Importar sustituye todos los datos; validar y ofrecer respaldo previo; si falla, la base actual sigue disponible |

**Ejemplo numérico oficial:** monto base **$1.000.000**, aporte único **$200.000**, egresos mensuales **$250.000** → fondo **$1.200.000**, **4 meses completos**, saldo **$200.000**. Supone gastos constantes; no incluye intereses, inflación ni ingresos mensuales.

### 4.5 Capítulo 3 — Diseño de la solución

**Diseño conceptual (MER):** 7 entidades — **Usuario, Cuenta, ItemIngreso, ItemEgreso, Simulación, DetalleIngreso, DetalleEgreso**. Un usuario administra cuentas y catálogos; una cuenta agrupa simulaciones; cada simulación conserva aportes y egresos como detalles. Las relaciones de detalles con catálogos son opcionales tras eliminar un ítem (nombre y monto históricos permanecen). Una simulación **puede no tener aportes** y **debe tener al menos un egreso**.

**Diseño lógico (atributos exactos):**

| Entidad | Atributos |
|---|---|
| Usuario | `idUsuario` INTEGER PK; `nombreUsuario` TEXT NOT NULL; `claveHash` TEXT NOT NULL; `claveSal` TEXT NOT NULL |
| Cuenta | `idCuenta` INTEGER PK; `idUsuario` INTEGER FK NOT NULL; `nombreCuenta` TEXT NOT NULL; `montoBase` INTEGER NOT NULL |
| ItemIngreso | `idIngreso` INTEGER PK; `idUsuario` FK NOT NULL; `nombre` TEXT NOT NULL; `monto` INTEGER NOT NULL |
| ItemEgreso | `idEgreso` INTEGER PK; `idUsuario` FK NOT NULL; `nombre` TEXT NOT NULL; `montoMensual` INTEGER NOT NULL |
| Simulación | `idSim` INTEGER PK; `idCuenta` FK NOT NULL; `nombre` TEXT NOT NULL; `fechaCreacion` TEXT ISO 8601; `fechaEdicion` TEXT ISO 8601; `montoBase`; `totalAportes`; `totalDisponible`; `totalEgresos`; `mesesCompletos`; `saldoRestante` (todos INTEGER NOT NULL) |
| DetalleIngreso | `idDetalleIngreso` INTEGER PK; `idSim` FK NOT NULL; `idIngreso` FK **NULL**; `nombreHistorico` TEXT NOT NULL; `montoHistorico` INTEGER NOT NULL |
| DetalleEgreso | `idDetalleEgreso` INTEGER PK; `idSim` FK NOT NULL; `idEgreso` FK **NULL**; `nombreHistorico` TEXT NOT NULL; `montoHistorico` INTEGER NOT NULL |

Reglas de persistencia: PK locales; FK (Cuenta e ítems → Usuario; Simulación → Cuenta; detalles → Simulación y catálogo); **CASCADE** al eliminar simulación, **RESTRICT** al eliminar cuenta con escenarios, **SET NULL** al eliminar ítems; restricciones CHECK y UNIQUE; fecha como **texto ISO 8601 con zona horaria**; montos en **Long** en Kotlin; totales persistidos en **una sola transacción**; cambiar un catálogo **no recalcula** simulaciones previas.

**Diagrama de clases:** clases de dominio (datos), **ServicioCalculo** (reglas matemáticas), repositorio SQLite, **ServicioRespaldo**, **ServicioAutenticacion** (`registrar`, `iniciarSesion`, `cerrarSesion`), **ResultadoSimulacion** (totales y resultados). Actividades y fragmentos presentan formularios, sin reemplazar persistencia ni cálculo. No se considera conexión remota.

**Casos de uso (CU-01 a CU-16):**

| ID | Nombre | Precondición / flujo esencial | Alternativas y postcondición |
|---|---|---|---|
| CU-01 | Registrarse | Sin registro previo; abre app → pantalla registro → nombre y contraseña → valida → guarda nombre y verificador **con sal** → confirma | A1 datos incompletos → error; A2 ya registrado → sugiere login. Post: perfil en BD local |
| CU-02 | Iniciar sesión | Registrado; abre app → ingresa clave → valida → menú principal | A1 clave incorrecta → error; A2 no registrado → sugiere registro. Post: acceso |
| CU-03 | Gestionar cuentas | Sesión iniciada; opción "Cuentas" → lista → crear/editar/eliminar → valida y actualiza → confirma | A1 datos inválidos; A2 cuenta con simulaciones → bloquea hasta eliminarlas |
| CU-04 | Gestionar aportes únicos | Sesión; "Ítems de ingreso" → lista → crear/editar/eliminar → valida nombre y valor → actualiza | A1 inválidos; A2 valor vacío/negativo. Extra: si se elimina un ítem usado, nombre y monto se conservan históricamente |
| CU-05 | Gestionar egresos mensuales | Igual que CU-04 con "Ítems de egreso" | Iguales; misma restricción histórica |
| CU-06 | Crear simulación | Sesión, ≥1 cuenta y ≥1 egreso; "Nueva simulación" → selecciona cuenta y nombre → monto total → selecciona egresos → aportes opcionales → calcula → muestra → confirma y guarda | A1 sin egresos → bloquea; A2 monto inválido; A3 no guardar → descarta. Post: simulación con detalles |
| CU-07 | Seleccionar egresos | Creando/editando y ≥1 egreso; marca ítems → sistema suma y muestra total | A1 sin egresos registrados → crear primero; A2 sin selección → advertencia |
| CU-08 | Calcular resultados | Monto ingresado y ≥1 egreso; suma aportes al base y suma egresos → **división entera** → excedente → muestra | A1 egresos = 0 → bloquea; A2 fondo < egreso mensual → 0 meses y saldo = fondo. **Regla:** `mesesCompletos = totalDisponible / totalEgresos`; `saldoRestante = totalDisponible − mesesCompletos × totalEgresos` |
| CU-09 | Guardar simulación | Datos válidos; "Guardar simulación" → valida nombre, cuenta, monto y ≥1 egreso → almacena → confirma | A1 incompletos; A2 nombre duplicado. Si falla cualquier detalle → **revierte toda la transacción** |
| CU-10 | Consultar simulaciones | Sesión; lista con nombre, fecha y resultado → selecciona → detalle (cuenta, monto, egresos, meses, excedente) | A1 sin registros → informa. Solo lectura; incluye montos históricos |
| CU-11 | Editar simulación | Sesión y ≥1 simulación; selecciona → Editar → modifica nombre/monto/aportes/egresos → **recalcula** → confirma | A1 inválidos; A2 cancela → sin cambios |
| CU-12 | Eliminar simulación | Sesión y ≥1 simulación; selecciona → Eliminar → confirma → borra simulación y detalle | A1 cancela → sin eliminación |
| CU-13 | Respaldar datos | Sesión y datos almacenados; opción "Respaldar base de datos" → solicita ruta → selector de documentos → copia consistente → confirma | A1 sin espacio → error; A2 cancela |
| CU-14 | Importar respaldo | Sesión y archivo de respaldo; "Importar base de datos" → selecciona archivo → valida formato → advierte sustitución, ofrece respaldo previo y pide confirmación → restaura | A1 archivo corrupto → error sin reemplazar; A2 cancela. Si falla, conserva la original |
| CU-15 | Comparar simulaciones | Sesión y dos simulaciones guardadas; historial → selecciona dos → muestra fondo, aportes, egreso, meses y saldo de ambos → vuelve | < 2 escenarios → crear otro; mismo registro dos veces → pedir otro. Solo consulta |
| CU-16 | Cerrar sesión | Sesión iniciada; selecciona Cerrar sesión → si hay cambios sin guardar, confirma descarte → invalida sesión → pantalla acceso | Si cancela descarte, permanece. Post: pantallas protegidas exigen autenticación |

**Interfaces (diseño preliminar):** registro/acceso; cuentas y catálogos (crear/editar/eliminar con confirmación); nueva simulación (nombre, selector de cuenta, monto base editable, aportes opcionales, egresos obligatorios; Calcular muestra **cuatro resultados** y Guardar conserva; un cambio posterior exige recalcular); historial y comparación (cuenta, nombre, fecha, meses; dos escenarios → comparación); respaldo/restauración. Todas las pantallas contemplan estados de **lista vacía, datos inválidos, operación en curso, éxito y error**; conservan datos al rotar o avisan antes de descartar; textos de ayuda explican *meses completos, saldo restante y aporte único*.

**Trazabilidad (Tabla 17):**

| Requisitos | Casos de uso | Datos o servicio |
|---|---|---|
| RFU-01/02; RFS-01/11 | CU-01, 02, 16 | Usuario y autenticación |
| RFU-03; RFS-02/08 | CU-03 | Cuenta |
| RFU-04/05; RFS-02/08 | CU-04, 05 | Ítems y detalles históricos |
| RFU-06/07; RFS-03/04/05 | CU-06, 07, 08 | ServicioCalculo y detalles |
| RFU-08; RFS-06/07 | CU-09, 10, 11, 12 | Simulacion y repositorio |
| RFU-09; RFS-09 | CU-15 | Consulta de escenarios |
| RFU-10; RFS-10/12 | CU-13, 14 | ServicioRespaldo |

**Plan de validación (Tabla 18):**

| Prueba | Entrada o acción | Resultado esperado |
|---|---|---|
| P-01 | Base 1.000.000; aporte 200.000; egreso 250.000 | Fondo 1.200.000; 4 meses; saldo 200.000 |
| P-02 | Fondo 100.000; egreso 250.000 | 0 meses; saldo 100.000 |
| P-03 | Fondo 1.000.000; egreso 250.000 | 4 meses; saldo 0 |
| P-04 | Sin egresos o suma cero | Cálculo bloqueado con mensaje |
| P-05 | Monto vacío, negativo o fuera de rango | Validación impide guardar |
| P-06 | Editar un ítem después de guardar | Historial conserva su valor anterior |
| P-07 | Eliminar cuenta con simulaciones | Operación bloqueada |
| P-08 | Guardar y reiniciar app sin internet | Escenario persiste y se recupera |
| P-09 | Importar archivo corrupto | Importación rechazada; datos intactos |
| P-10 | Respaldar, modificar y restaurar | Se recuperan datos del respaldo compatible |
| P-11 | Cancelar edición o eliminación | Sin cambios persistidos |
| P-12 | Comparar dos escenarios | Valores correctos sin alterar registros |
| P-13 | Clave incorrecta y cierre de sesión | Acceso denegado; pantallas protegidas |
| P-14 | Fallo durante guardado de detalles | Transacción revertida; sin escenario parcial |
| P-15 | 100 escenarios y usuario nuevo | Medir respuesta y tarea frente a RNFP-01/02 |

**Referencias citadas:** equipo del proyecto (2026, guion y material visual); Metodología y Calidad del Software (2026, Rúbrica Evaluación Nº2 V3); Taller de Nuevas Tecnologías (2026, evaluación de módulo y ejemplos AppBoton, AppFragment, APPSpinner, AppSQLite, GPSApp, LoginApp); Pressman/Sommerville (presentaciones de síntesis). Anexo: guion de presentación (12 puntos) y autoevaluación/coevaluación con instrumentos de la docente.

---

## 5. ACTIVIDAD PRÁCTICA: CASO MEDIREGION

**Contexto:** el Servicio de Salud Regional adjudica la plataforma **"MediRegion"**, sistema de telemedicina y fichas clínicas interoperables para hospitales públicos y centros rurales. **Plazo estricto de 6 meses** para el primer *release* funcional y **presupuesto fijo**. Tres representantes con requerimientos contradictorios.

**Roles y 8 requerimientos iniciales:**

| Rol | Enfoque | Requerimientos |
|---|---|---|
| **A — Director Financiero del Hospital** | Negocio y costos | **REQ-01** IA de costos: módulo predictivo que estime costo de insumos antes de autorizar atención. **REQ-02** Facturación en línea: conexión en tiempo real con **Fonasa e Isapres** para cobrar copago antes de la videoconferencia. **REQ-03** Suscripción de Farmacia: venta y despacho de medicamentos de farmacias privadas |
| **B — Jefe de Ciberseguridad e Informática** | Riesgo y normativa | **REQ-04** Biometría estricta: validar huella dactilar **antes de ingresar a cada pestaña** de la ficha. **REQ-05** Auditoría Blockchain: todas las modificaciones registradas en red Blockchain privada para inmutabilidad total |
| **C — Médico Jefe de Urgencias y Telemedicina** | Usabilidad y operación | **REQ-06** Acceso ultrarrápido: historial en **menos de 2 segundos con no más de 2 clics**, sin pedir credenciales continuamente. **REQ-07** Modo offline rural: atender y emitir recetas sin Internet, sincronizando al regresar. **REQ-08** Videoconferencia HD: anotación en tiempo real sobre radiografías con calidad **4K** |

**Entregables (3 pasos):**

1. **Acta de Negociación:** analizar los 8 requisitos; mediante negociación y concesiones mutuas modificar, fusionar o eliminar los inviables o contradictorios (ej. *biometría por pestaña vs. acceso en menos de 2 clics*); registrar acuerdos.
2. **Matriz MoSCoW** para la versión del **mes 6**: Must (crítico para funcionamiento mínimo y legal) / Should (importante, solución manual temporal) / Could (solo si sobra tiempo o presupuesto) / Won't (postergado a **Release v2.0**).
3. **Ficha de Especificación IEEE 830 / Sommerville** para **2 requisitos Must**, con plantilla:
   - CÓDIGO DE TRAZABILIDAD (ej. RF-01 / RNF-01)
   - NOMBRE DEL REQUISITO
   - TIPO (Funcional / No Funcional)
   - ACTOR PRINCIPAL
   - DESCRIPCIÓN FORMAL: *"El sistema DEBE [Acción / Verbo operacional] + [Objeto] bajo las condiciones de [Restricción u operabilidad]."*
   - CRITERIO DE VERIFICACIÓN OBLIGATORIO MEDIBLE: métrica cuantitativa (tiempo en seg, % precisión, latencia) + condición de prueba (ej. *bajo carga simultánea de 150 usuarios*).

**Instrumentos de evaluación:**

*Pauta de cotejo (8 ítems Sí/No + observaciones):*
1. ¿Identificó conflictos clave entre usabilidad, seguridad y costos?
2. ¿Registró acuerdos que resuelven contradicciones?
3. ¿Los 8 requisitos fueron clasificados en las 4 categorías MoSCoW?
4. ¿La categoría Must no supera el **50 %** del total?
5. ¿Se completaron fichas IEEE 830 para 2 requisitos de prioridad máxima?
6. ¿Descripciones formales con verbos operacionales en modo imperativo?
7. ¿Criterios de aceptación con métricas cuantitativas comprobables?
8. ¿Se eliminaron adjetivos ambiguos como "rápido", "seguro" o "fácil"?

*Rúbrica analítica (20 puntos; 4 dimensiones × 5/3/1):*

| Dimensión | Logrado (5) | Medianamente (3) | No logrado (1) |
|---|---|---|---|
| 1. Gestión de Conflictos y Negociación (Pressman Cap. 7) | Resuelve conflictos entre los 3 roles con concesiones mutuas (*trade-offs*) viables y justificadas | Resuelve parcialmente; mantiene contradicciones entre seguridad y usabilidad | Acepta o rechaza requisitos arbitrariamente sin evidencia de negociación |
| 2. Priorización MoSCoW (Sommerville Cap. 7) | Clasificación coherente de los 8 requisitos para 6 meses; alcance ejecutable | Clasifica pero sobrecarga Must (**> 60 %**), arriesgando el plazo | No aplica MoSCoW o clasifica sin criterio de negocio |
| 3. Redacción e inambigüedad (IEEE 830 / Sommerville Cap. 6) | Estructura imperativa estandarizada; elimina términos ambiguos | Formato formal pero incluye adjetivos no medibles ("sistema intuitivo", "respuesta rápida") | Requisitos como deseos informales sin estructura técnica |
| 4. Criterios de Aceptación y Verificabilidad | Métricas cuantitativas precisas y comprobables (tiempos, %, clics) con condición de prueba | Criterios cualitativos o difíciles de medir objetivamente | Sin criterios o totalmente genéricos |

*(Nota: `Actividad_Practica_v6_PRESENTABLE.pptx` contiene 8 diapósitivas vacías — no aporta contenido adicional.)*

---

## 6. RÚBRICA EVALUACIÓN Nº 2 (MCSW V3)

**Propósito:** evaluar la documentación del proyecto de software en trabajo colaborativo entre Metodología y Calidad del Software y Taller de Nuevas Tecnologías (Evaluación de Módulo de Programación). En MCSW se realizan **análisis y diseño**, se formalizan requerimientos y se elaboran modelos; la documentación es insumo para TNT (interfaces y construcción de la app móvil/web).

**Entrega:** el **líder de equipo** sube la documentación en **formato Word a Canvas** en la fecha indicada por la docente.

**Estructura de la evaluación:** Documentación (docente) **40 %** · Presentación (docente) **40 %** · Autoevaluación **10 %** · Coevaluación **10 %**.

> **Requisito de evaluación:** "El informe y la presentación son OBLIGATORIOS, SINO PRESENTA O NO ENTREGA EL INFORME OBTENDRÁ CALIFICACIÓN MÍNIMA."

**Puntaje máximo de la rúbrica: 270 puntos.** Niveles por criterio: **Logrado 10 · Medianamente Logrado 5 · No logrado 1 · No presenta 0**.

### Sección 1 — Presentación (40 puntos)

| Criterio | Logrado (10) | Medianamente (5) | No logrado (1) | No presenta (0) |
|---|---|---|---|---|
| **Portada institucional** | Título con nombre del proyecto/app, nombres de participantes, carrera, sección, asignatura, nombre del docente y fecha de entrega | Portada institucional, pero falta hasta **dos** de los puntos | Presenta portada, pero no es formato institucional y/u omite **más de dos** elementos | No presenta portada |
| **Índices del informe** | Contenido, ilustraciones y tablas | Falta **uno** de los tipos de gráficos | Solo **uno** de los índices o índices incompletos | No presenta los índices |
| **Configuración del documento** | Numeración desde el contenido (portada e índice sin numerar); márgenes **3 cm** por lado; **Arial 11**; interlineado **1,5**; justificación | Falta **1 o 2** puntos | Más de **dos** incumplimientos | No se evidencia la configuración |
| **Introducción del proyecto** | Al menos **dos párrafos**: primero descripción narrativa de aspectos generales; segundo aspectos particulares mencionando lo que se quiere lograr | No lleva dos párrafos como mínimo o no redactados de lo particular a lo general | Introducción mínima o poco articulada; no desarrolla generales, particulares ni propósito | No presenta introducción |

### Sección 2 — Análisis y Planeación (50 puntos)

| Criterio | Logrado (10) | Medianamente (5) | No logrado (1) | No presenta (0) |
|---|---|---|---|---|
| **Introducción Capítulo I** | De lo general a lo particular, aspectos más importantes, ≥ **2 párrafos** | Igual, ≥ **1 párrafo** | Muy breve o desarticulada | No presenta |
| **Descripción del área de estudio** | Narrativa explica toda el área, los procesos de la problemática a automatizar, el problema/necesidad y sus características particulares | Incompleta o superficial: no detalla problemática, procesos o características | Menciona el área de forma muy general, sin procesos ni características | No presenta |
| **Descripción de la solución** | Describe alternativa, principal funcionalidad y cómo surgió la idea de la app | Solo alguna funcionalidad; no justifica todos los criterios | Alternativa muy general, sin funcionalidad ni relación con la problemática | No presenta |
| **Planificación del Proyecto** | Carta Gantt con **todas** las tareas en cada *sprint*, cronología e interdependencia claras; puede presentarse en MS Project | Detalladas **menos del 100 % pero más del 50 %** de las tareas | Planificación básica con **menos del 50 %** o sin cronología/interdependencia claras | No presenta carta Gantt ni planificación |
| **Definir Metodología** | Describe implementación con los 4 elementos: **entregables, priorización de tareas, responsables y roles** | Incompleto **uno** de los cuatro | Incompleto u omite **dos o tres** de los cuatro | No describe metodología ni elementos |

### Sección 3 — Modelado de Requisitos (120 puntos)

| Criterio | Logrado (10) | Medianamente (5) | No logrado (1) | No presenta (0) |
|---|---|---|---|---|
| **Introducción capítulo II** | General a particular, ≥ 2 párrafos | ≥ 1 párrafo | Muy breve/desarticulada | No presenta |
| **Nombre del Software** | Nombre adecuado y coherente para el sistema **y** nombre distintivo para la app | Solo el nombre del SW o el de la app | Nombre poco claro o poco coherente | No presenta |
| **Objetivo General** | Un **solo verbo en infinitivo**, más el **qué** y el **para qué** | Falta alguno de los elementos | Problemas importantes de formulación; no identifica qué ni para qué | No presenta |
| **Objetivos Específicos** | Mínimo **3** | Menos de 3 | Solo **un** objetivo o no relacionados claramente con el propósito | No presenta |
| **Usuarios Directos** | Nombra **y describe la funcionalidad** de los usuarios (grupo/segmento objetivo) | Solo nombra | Identificación imprecisa o incompleta | No identifica |
| **Requisitos Funcionales Usuario** | Narrativa, **≥ 4**, pertinentes | **< 4**, pertinentes | Uno o más incompletos/poco claros/escasamente pertinentes | No presenta |
| **Requisitos Funcionales Sistema** | Narrativa, **≥ 4**, pertinentes, indicando funcionalidad | **< 4**, pertinentes *(el texto de la rúbrica dice "de usuario")* | Incompletos o no describen funcionalidad | No presenta |
| **RNF de producto** | Narrativa, **≥ 4**, pertinentes | **< 4** | Incompletos/poco claros/escasamente pertinentes | No presenta |
| **RNF organizacionales** | Narrativa, **≥ 4**, pertinentes *(rúbrica dice "del sistema")* | **< 4** | Incompletos/poco claros/escasamente pertinentes | No presenta |
| **RNF externos** | Narrativa, **≥ 4**, pertinentes | **< 4** | Incompletos/poco claros/escasamente pertinentes | No presenta |
| **RNF técnicos SW-HW Desarrollo** | **≥ 4** requerimientos técnicos de SW y HW para desarrollo | **< 4** | Insuficientes o no distingue SW de HW | No presenta |
| **RNF técnicos SW-HW Puesta en marcha** | **≥ 4** requerimientos técnicos de SW y HW para puesta en marcha | **< 4** | Insuficientes o no distingue SW de HW | No presenta |

### Sección 4 — Diseño de la Solución (60 puntos)

| Criterio | Logrado (10) | Medianamente (5) | No logrado (1) | No presenta (0) |
|---|---|---|---|---|
| **Introducción capítulo III** | General a particular, ≥ 2 párrafos | ≥ 1 párrafo | Muy breve/desarticulada | No presenta |
| **Diseño conceptual (MER)** | Todas las entidades y atributos especificados en los RF del sistema | Faltan entidades o atributos | MER incompleto con omisiones relevantes de entidades, atributos o relaciones | No presenta MER |
| **Diseño Lógico** | Tipos de datos de cada atributo, PK y FK para la BD | "Falta la mitad o menos de la mitad de las entidades" *(redacción literal)* | Diseño parcial con omisiones relevantes de entidades, tipos, PK o FK | No presenta |
| **Diagramas de Casos de Uso** | Todos los usuarios y toda la funcionalidad | Más de la mitad de los casos por usuario y/o funcionalidad | Menos de la mitad o funcionalidad insuficiente | No presenta |
| **Documentación diagramas** | Documentación de todos los actores y casos de uso | Más de la mitad | Menos de la mitad o insuficiente para comprenderlos | No presenta |
| **Diagrama de clases** | Describe todos los objetos del sistema | Describe parcialmente los objetos | Incompleto o con errores importantes que impiden representar objetos y relaciones | No presenta |

*(Observación de forma: la rúbrica exige intro de proyecto "de lo particular a lo general" en el nivel medianamente, mientras que las introducciones de capítulos piden "de lo general a lo particular"; conviene redactar siempre de lo general a lo particular.)*

---

## 7. GUÍA DE EJERCICIOS: MÉTRICAS, ESTÁNDARES Y GESTIÓN DE CALIDAD

### 7.1 Enunciados originales (`Guía de Ejercicios.docx`)

**Ejercicio 1 — Densidad de defectos.** Sistema de gestión de inventario para cadena de ferreterías. Módulo A (Facturación): **12.500 líneas (12,5 KLOC), 50 defectos**. Módulo B (Control de Bodega): **4.000 líneas (4,0 KLOC), 24 defectos**. Se pide: (1) densidad de defectos de ambos; (2) cuál requiere refactorización urgente y justificación.

**Ejercicio 2 — Complejidad ciclomática.** Función Python para validar descuento en pasajes de bus interurbano:

```python
def calcular_descuento(edad, es_estudiante, dia_semana):
    descuento = 0
    if edad >= 60:                                     # Decisión 1
        descuento = 0.50
    elif es_estudiante and dia_semana != 'Domingo':    # Decisiones 2 y 3
        descuento = 0.30
    if descuento > 0:                                  # Decisión 4
        print('Aplica descuento')
    return descuento
```

Se pide: (1) `V(G)`; (2) número mínimo de casos de prueba (caminos independientes) para cobertura de ramas.

**Ejercicio 3 — Confiabilidad y disponibilidad.** Clínica dental con agenda web; semestre de **4.320 horas** de operación esperada; **3 caídas** por fallos en BD; tiempo total de reparación de las tres caídas = **9 horas**. Se pide: MTBF, MTTR y % de disponibilidad.

**Ejercicio 4 — CMMI, mecanismos de calidad y normas.** PyME en Santiago ganó licitación para app de billetera digital; **6 programadores** sin documentación, suben código directo a *main* sin revisión, prueban solo cuando el cliente reclama. Se pide: (1) nivel CMMI y justificación; (2) dos mecanismos de gestión de calidad a implementar de inmediato; (3) diferencia entre **ISO 9001** e **ISO/IEC 9126 (actual 25010)**. *(El archivo original traía un párrafo sobrante sobre 9126 pegado al final; las versiones desarrolladas lo corrigen con tabla comparativa.)*

### 7.2 Resoluciones detalladas (versiones `Desarrollada`, `Modo Oscuro`, `Entrega Final`, `v2`, `v3`)

**Recordatorio teórico:** *Medida = dato bruto · Métrica = relación entre medidas · Indicador (KPI) = métrica que apoya una decisión de gestión.*
> "Atención con la letra «E»: en `V(G) = E − N + 2` la E representa los **arcos del grafo de flujo**, mientras que en `DRE = E / (E + D)` representa los **errores detectados antes de la entrega**."

**Ejercicio 1 — Resolución:**
- A: `50 / 12,5 = 4,0 defectos/KLOC`
- B: `24 / 4,0 = 6,0 defectos/KLOC`
- Decisión: **Módulo B** requiere refactorización urgente. Aunque A tiene más defectos absolutos (50 vs. 24), al normalizar B tiene un **50 % más** de defectos por unidad de código. La densidad permite comparar módulos de distinto tamaño.

**Ejercicio 2 — Resolución:**
- Decisión 1: `if edad >= 60` → 1 punto. Decisión 2: `elif es_estudiante` → 1. Decisión 3: `and dia_semana != 'Domingo'` → 1 adicional (cortocircuito). Decisión 4: `if descuento > 0` → 1. Total **4 decisiones → V(G) = 4 + 1 = 5**.
- Comprobación: `V(G) = E − N + 2 = 12 arcos − 9 nodos + 2 = 5` *(la versión v3 agrega: si el `return` se toma como nodo final, 11 arcos y 8 nodos → también 5)*.
- **Evolución de la respuesta sobre casos mínimos (importante para el Manual):**
  - Versiones `Desarrollada`, `Modo Oscuro` y `Modo Oscuro (más oscuro)`: responden **5 casos** (criterio clásico `V(G)`), con nota al pie de que en la práctica bastan 4.
  - `Análisis del desarrollo` (19 nov 2026) detecta la inconsistencia: los casos 4 y 5 recorren el mismo camino (con `es_estudiante = Falso` hay cortocircuito y nunca se evalúa el día); además un camino teórico es inviable. Recomienda subir la nota al cuerpo, con **4 como cifra principal y 5 como cota teórica**.
  - Versiones `Entrega Final`, `v2` y `v3` corrigen: **cifra principal 4 casos** para cobertura de ramas; `V(G) = 5` queda como máximo teórico. La v3 matiza: contando D2 y D3 como decisiones separadas (cobertura a nivel de condición) bastan 4; si `es_estudiante and ...` se trata como una sola decisión, bastarían **3**. Camino inviable identificado en v3: *D1 falsa, D2 y D3 verdaderas y D4 falsa* (con descuento 0,30, `descuento > 0` no puede ser falsa).
- **Cuadro de casos (4 caminos factibles):**

| N.º | Edad | ¿Estudiante? | Día | Camino / resultado |
|---|---|---|---|---|
| 1 | 65 | No | Lunes | D1 verdadera → descuento 0,50 → imprime → retorna 0,50 |
| 2 | 20 | Sí | Lunes | D1 falsa, D2 y D3 verdaderas → descuento 0,30 → retorna 0,30 |
| 3 | 20 | Sí | Domingo | D1 falsa, D2 verdadera, D3 falsa → descuento 0 → retorna 0 |
| 4 | 20 | No | Lunes | D1 falsa, D2 falsa (cortocircuito) → descuento 0 → retorna 0 |

*(Las versiones antiguas agregan un caso 5: 20 / No / Domingo → mismo camino que el 4.)*

**Ejercicio 3 — Resolución:**
- Datos: 4.320 h totales; 3 fallos; 9 h de reparación. Uptime = **4.311 h**.
- **MTBF:** versiones `Desarrollada`/`Modo Oscuro`/`Entrega Final`/`v2` usan `4.311 / 3 = 1.437 h` y mencionan la variante simplificada `4.320 / 3 = 1.440 h`. La **v3** invierte el criterio: `MTBF = 4.320 / 3 = 1.440 h`, precisando que `4.311 / 3 = 1.437 h` es el **MTTF** y que, según Pressman, `MTBF = MTTF + MTTR = 1.437 + 3 = 1.440 h`.
- **MTTR:** `9 / 3 = 3 h` por fallo.
- **Disponibilidad:** `4.311 / 4.320 × 100 = 99,79 %`. Comprobación equivalente: `1.437 / 1.440 ≈ 99,79 %` (o `1.440 / 1.443` en v3). El sistema estuvo caído el **0,21 %** del semestre (9 de 4.320 h).
- **Conclusión del análisis:** ambas lecturas (1.437 h o 1.440 h) sostienen el 99,79 % de disponibilidad.

**Ejercicio 4 — Resolución:**
1. **CMMI Nivel 1 — Inicial (caótico):** proceso no documentado ni repetible; cada programador trabaja a su manera; sin revisiones entre pares; sin control de versiones con ramas ni control de cambios; pruebas reactivas. El resultado depende de la habilidad individual → proyectos impredecibles. Para avanzar al **Nivel 2 (Gestionado)** hay que establecer planificación, seguimiento, control de cambios y aseguramiento de la calidad.
2. **Dos mecanismos inmediatos:** (1) **RTF** — inspecciones entre pares de código, requisitos y diseño antes de integrar a *main*; detectar un error en requisitos cuesta hasta **100× menos** que en producción *(v3: corregir en producción cuesta entre 60 y 100 veces más)*. (2) **Gestión de la Configuración y Control de Cambios** — Git con ramas y *pull requests* revisados, trazabilidad de cambios. Complementos: **SQA** con auditorías y plan de pruebas sistemático (verificación + validación) en reemplazo de pruebas reactivas.
3. **ISO 9001 vs. ISO/IEC 9126/25010:** ISO 9001 certifica que la empresa hace las cosas de forma ordenada y repetible (**proceso**; SGC documentado e auditable, no evalúa código directamente); 9126/25010 indica qué propiedades debe cumplir la app (**producto**: funcionalidad, fiabilidad, usabilidad, eficiencia, mantenibilidad y portabilidad; la edición 2011 añade **seguridad y compatibilidad**). Son complementarias.

**Ejercicio 5 (refuerzo) — DRE.** Portal de trámites municipales en Concepción; **42 defectos (E)** antes de entrega, **18 (D)** en producción; umbral **85 %**.
`DRE = 42 / (42 + 18) = 42 / 60 = 0,70 → 70 %`. No cumple por **15 puntos**; escapó el **30 %**. Recomendación: reforzar RTF en etapas tempranas, ampliar matriz de trazabilidad con casos de borde y automatizar pruebas de regresión.

**Ejercicio 6 (refuerzo; solo en `Entrega Final`, `v2` y `v3`) — Medida, métrica e indicador; LOC vs. PF.** Datos: **3.000 LOC**, **12 defectos**, umbral interno **5 defectos/KLOC**.
1. Medidas: 3.000 líneas y 12 defectos (datos brutos). Métrica: densidad de defectos. Indicador: comparación con el umbral de 5 (permite decidir). El umbral es **política de calidad, no medida**.
2. `12 / 3 KLOC = 4 defectos/KLOC` → **4 < 5** → el módulo **puede pasar a producción**. Si superara el umbral, se retrasaría el paso y se reforzarían pruebas.
3. **LOC:** tamaño del código fuente; fáciles de contar pero dependen del lenguaje, estilo y comentarios. **Puntos de función:** funcionalidad ofrecida al usuario a partir de entradas, salidas, consultas, archivos e interfaces; independientes del lenguaje; sirven para estimar esfuerzo, costos y productividad y comparar proyectos.

### 7.3 Tabla de fórmulas clave

| Indicador | Fórmula | Permite decidir |
|---|---|---|
| Densidad de defectos | `Defectos / KLOC` | Comparar calidad de módulos de distinto tamaño; priorizar refactorización |
| Complejidad ciclomática `V(G)` | `N.º de decisiones + 1` o `E − N + 2` | Estimar mínimo de casos de prueba y riesgo de mantenimiento |
| MTBF | `Horas de operación / N.º de fallos` | Confiabilidad: tiempo sin caer |
| MTTR | `Tiempo total de reparación / N.º de fallos` | Capacidad de respuesta del soporte |
| Disponibilidad | `Tiempo activo / Tiempo total × 100 = MTBF / (MTBF + MTTR) × 100` | % de tiempo operativo |
| DRE | `E / (E + D)` (E = errores previos a entrega; D = errores en producción) | Eficacia detectando fallos antes del usuario |

### 7.4 Glosario de siglas

| Sigla | Significado |
|---|---|
| KLOC | Mil líneas de código (*Kilo Lines Of Code*); 1 KLOC = 1.000 líneas |
| V(G) | Complejidad ciclomática del grafo de flujo G (McCabe) |
| E y N | Arcos (*edges*) y nodos del grafo en `E − N + 2` |
| MTBF | Tiempo Medio Entre Fallos (*Mean Time Between Failures*) |
| MTTR | Tiempo Medio de Reparación (*Mean Time To Repair*) |
| DRE | Eficiencia en la Eliminación de Defectos (*Defect Removal Efficiency*) |
| KPI | Indicador Clave de Desempeño (*Key Performance Indicator*) |
| QA | Aseguramiento de la calidad (*Quality Assurance*) |
| SQA | Aseguramiento de la Calidad del Software |
| RTF | Revisiones Técnicas Formales: inspecciones entre pares |
| CMMI | Integración del Modelo de Madurez de Capacidades |
| ISO / IEC | Organización Internacional de Normalización / Comisión Electrotécnica Internacional |
| SGC | Sistema de Gestión de Calidad exigido por ISO 9001 |
| PyME | Pequeña y Mediana Empresa |

### 7.5 Análisis del desarrollo de la guía (revisión crítica, 19 nov 2026)

**Veredicto:** la guía (versión modo oscuro) es sólida: resuelve los 4 ejercicios originales más uno de refuerzo; todos los cálculos son correctos. Punto débil: **Ejercicio 2** (inconsistencia interna) y detalles de forma.

| Ejercicio | Resultado en la guía | Recalculado | Estado |
|---|---|---|---|
| 1. Densidad de defectos | A = 4,0 y B = 6,0 def/KLOC; B es 50 % peor | `50/12,5 = 4,0`; `24/4,0 = 6,0` | Correcto |
| 2. V(G) | 4 decisiones + 1 = 5 (`12 − 9 + 2 = 5`) | 5 | Correcto |
| 2. Casos mínimos | 5 (con nota de que bastan 4) | Mínimo real para cobertura de ramas = **4** | **Revisar** |
| 3. MTBF y MTTR | 1.437 h y 3 h | `4.311/3 = 1.437`; `9/3 = 3` | Correcto |
| 3. Disponibilidad | 99,79 % | `4.311/4.320 = 99,79 %` | Correcto |
| 5. DRE | 70 %, 15 puntos bajo el 85 % | `42/60 = 70 %` | Correcto |

**Cobertura frente a la clase del 17/11:** Ej 1 → diapositiva 9 (densidad); Ej 2 → diap. 9 (McCabe); Ej 3 → diap. 10 (MTBF/disponibilidad); Ej 4 → diap. 5 y 7 (CMMI, mecanismos, ISO); Ej 5 → diap. 10-12 (DRE). Las citas a Pressman/Sommerville y la regla "100 veces más barato en requisitos" son coherentes. Las fórmulas de `V(G)`, MTBF y MTTR **no aparecen en las diapositivas**: la guía las agrega (aporte real), igual que el glosario y la advertencia sobre la letra «E».

**Mejoras señaladas:**
- Ejercicio 2: subir la aclaración al cuerpo, con **4** como cifra principal y **5** como cota teórica; el enunciado mezcla "caminos independientes" con "cobertura de ramas".
- Ejercicio 4, pregunta 3: afirmaciones demasiado fuertes ("obliga", "la audita en la licitación"); mejor decir que la **certificación exige documentar y es auditable**, y que la licitación *podría* pedirla. "25010 añade seguridad y compatibilidad" vale para edición 2011; existe **revisión 2023** → fijar edición o confirmar con la docente.
- Formato modo oscuro: ejercicios 1 y 2 con buen espaciado, 3, 4 y 5 compactos; página 2 casi vacía (solo glosario); título "fórmulas clave" en minúscula; lista Pressman/Sommerville mal sangrada; sigla SGC en glosario pero no usada en el cuerpo.
- Temas no ejercitados: **Puntos de Función y LOC** y la distinción medida/métrica/indicador (en la guía final se agregaron como **Ejercicio 6**).

**Evaluación general:** exactitud *excelente*; alineación con clase *muy buena*; claridad *buena* (ejercicios 1, 3 y 5 son modelo); rigor conceptual *bueno* salvo Ejercicio 2; presentación *aceptable*. Próximo paso: aplicar correcciones al documento en modo oscuro.

---

## 8. INFORME DE PRUEBAS: MATRIZ DE TRAZABILIDAD Y CASOS DE PRUEBA (TEATRO)

**Proyecto:** Sistema de Gestión de Entradas de Teatro. **Documento:** Informe de Pruebas de Calidad (QA). **Sistemas externos integrados:** **VERIBANK** (pasarela de pagos) y **TEATROS** (catálogo en línea). Objetivo: calidad, sincronización con TEATROS y validación segura de transacciones financieras con VERIBANK. Elaborado por **Carla Rojas Viveros / Asist. Aud. de Sistemas**; revisado por **Gastón González P. / Auditor de Sistemas**; autorizado por **Francisco Fuenzalida V. / Auditor Interno**.

### 8.1 Requisitos funcionales (RF-001 a RF-016)

| ID | Nombre | Descripción funcional |
|---|---|---|
| RF-001 | Visualización de Cartelera | Muestra en pantalla principal obras en cartelera y teatros vigentes |
| RF-002 | Selección de obra y teatro | Permite seleccionar obra y teatro |
| RF-003 | Consulta de funciones por fecha | Solicita fecha y muestra todas las funciones disponibles para obra/teatro |
| RF-004 | Actualización automática de stock | Actualiza desde la BD la cantidad de localidades disponibles |
| RF-005 | Mapa de localidades | Al seleccionar función, despliega mapa gráfico con asientos disponibles |
| RF-006 | Actualización manual (F1) | Con **F1** el usuario actualiza en tiempo real el mapa |
| RF-007 | Integración con TEATROS | F1 llama al sistema externo TEATROS para obtener teatros, funciones y obras en línea |
| RF-008 | Seleccionar localidad | Permite seleccionar una localidad específica en el mapa |
| RF-009 | Captura de datos de reserva | Al elegir RESERVAR solicita nombre completo y teléfono |
| RF-010 | Generación de código de reserva | Entrega código único de confirmación |
| RF-011 | Entrega de comprobante reserva | Ofrece enviar por correo electrónico o imprimir |
| RF-012 | Captura de datos de compra | Al elegir COMPRAR solicita datos personales y de tarjeta de crédito |
| RF-013 | Integración con VERIBANK | Consulta a la pasarela para autorizar la transacción |
| RF-014 | Procesamiento de respuesta VERIBANK | Captura "Aprobado" y N° transacción, o "Rechazada" y N° justificación |
| RF-015 | Emisión de Ticket | Solo si la compra es aprobada, muestra el ticket en pantalla |
| RF-016 | Entrega Ticket de compra | Ofrece enviar el ticket por correo o imprimirlo |

### 8.2 Matriz de trazabilidad

| RF | CP | Objetivo de la prueba |
|---|---|---|
| RF-001, RF-002 | CP-01 | Verificar cartelera con obras/teatros vigentes y selección de obra y teatro |
| RF-003, RF-004 | CP-02 | Verificar solicitud de fecha, listado de funciones y actualización automática de stock desde BD |
| RF-005 | CP-03 | Verificar despliegue del mapa con localidades/asientos disponibles |
| RF-006, RF-007 | CP-04 | Verificar que F1 consulte a TEATROS (teatros, funciones y obras) |
| RF-008, RF-009, RF-010 | CP-05 | Seleccionar localidad, RESERVAR, ingresar nombre y teléfono, obtener código único |
| RF-011, RF-012, RF-013 | CP-06 | Entregar comprobante por correo o impresión; COMPRAR; datos de tarjeta; consulta a VERIBANK |
| RF-014, RF-015, RF-016 | CP-07 | Compra aprobada: capturar "Aprobado" y N° transacción, mostrar ticket, enviar/imprimir |
| RF-014, RF-015 | CP-08 | Compra rechazada: capturar "Rechazada" y N° justificación, verificar que **no** se emita ticket |

### 8.3 Casos de prueba detallados

**CP-01 — Selección de Obra y Teatro desde Cartelera** (RF-001, RF-002). *Precondición:* sistema operativo, usuario en pantalla principal, obras y teatros vigentes cargados. *Pasos:* 1) visualizar lista de obras y teatros; 2) verificar que correspondan a funciones vigentes; 3) clic sobre obra disponible; 4) seleccionar teatro con función vigente. *Esperado:* cartelera muestra obras vigentes, destaca selección y habilita ingreso de fecha.

**CP-02 — Selección de Fecha y Actualización de Stock** (RF-003, RF-004). *Precondición:* obra y teatro ya seleccionados (CP-01); BD contiene funciones y localidades. *Pasos:* 1) ingresar fecha; 2) verificar listado de funciones; 3) comparar cantidad mostrada con valor en BD; 4) repetir con fecha sin funciones. *Esperado:* muestra funciones para esa fecha; stock coincide con BD; fecha sin funciones → informa que no hay funciones.

**CP-03 — Despliegue del Mapa de Localidades** (RF-005). *Precondición:* obra, teatro, fecha y función con localidades (CP-02). *Pasos:* 1) seleccionar función; 2) verificar mapa gráfico; 3) verificar distinción de asientos disponibles y no disponibles. *Esperado:* mapa acorde al stock de CP-02.

**CP-04 — Actualización Manual con F1 e Integración con TEATROS** (RF-006, RF-007). *Precondición:* mapa desplegado (CP-03); TEATROS disponible. *Pasos:* 1) presionar F1; 2) verificar invocación a TEATROS; 3) verificar información en línea; 4) verificar mapa actualizado; 5) repetir con TEATROS no disponible. *Esperado:* actualización en tiempo real; si TEATROS no responde, informa error y presenta **el último mapa cargado**.

**CP-05 — Selección de Localidad, Reserva y Código de Confirmación** (RF-008, RF-009, RF-010). *Precondición:* mapa desplegado y ≥1 localidad disponible. *Pasos:* 1) seleccionar localidad; 2) elegir RESERVAR; 3) ingresar nombre completo y teléfono; 4) confirmar. *Esperado:* código único de reserva (reservas distintas → códigos distintos).

**CP-06 — Comprobante de Reserva, Datos de Compra y Consulta a VERIBANK** (RF-011, RF-012, RF-013). *Precondición:* reserva con código (CP-05); VERIBANK disponible; tarjeta de prueba. *Pasos:* 1) elegir enviar comprobante por correo; 2) elegir imprimir; 3) seleccionar COMPRAR; 4) ingresar datos personales y de tarjeta; 5) confirmar compra → consulta a VERIBANK. *Esperado:* ambas opciones de comprobante se ejecutan; al COMPRAR solicita datos y consulta a VERIBANK.

**CP-07 — Compra Aprobada, Emisión y Entrega de Ticket** (RF-014, RF-015, RF-016). *Precondición:* solicitud enviada (CP-06) con tarjeta que genera respuesta aprobada. *Pasos:* 1) verificar respuesta; 2) verificar ticket en pantalla; 3) elegir enviar por correo; 4) elegir imprimir. *Esperado:* captura "Aprobado" y N° transacción; ticket en pantalla; envío e impresión correctos.

**CP-08 — Compra Rechazada sin Emisión de Ticket** (RF-014, RF-015). *Precondición:* solicitud (CP-06) con tarjeta que genera respuesta rechazada. *Pasos:* 1) verificar respuesta capturada; 2) verificar mensaje; 3) verificar que no se permita enviar ni imprimir ticket. *Esperado:* captura "Rechazada" y N° justificación; **no se emite ticket** (solo se emite ante compra aprobada).

---

## 9. PRESENTACIONES DE MODELAMIENTO / INGENIERÍA DE REQUISITOS

Ambos archivos (`DesarrolloPresModelamientoFinalEditarCompleto.pptx` y `PresentacionIR-Jorge vera.pptx`) contienen la misma presentación de 12 diapósitivas (contenido desarrollado en §2.5). **Estudiante:** Jorge Vera Videla. **Fecha:** 1 de septiembre de 2026.

Estructura: portada ("MÓDULO I CICLO DE SOA / TRABAJO DE INVESTIGACIÓN"); dilema chileno velocidad vs. calidad; marco teórico Pressman/Sommerville; costos x → 5x → 20x → 50x → 100x; Caso 1 AFP (fracaso por escalabilidad); Caso 2 Falabella/CMR (éxito con microservicios, elicitación continua, casos de uso, A/B testing y MVPs); Caso 3 Fintech (Fintual, Kueski, RegTechs; CMF; Design Thinking); diapositiva 8 vacía; trampa de la agilidad y dilución del iceberg RF/RNF; recomendaciones y meta "de la codificación ágil a la Ingeniería ágil"; diapositiva 11 vacía; diapositiva 12 con la instrucción de la actividad, las fuentes autorizadas y las definiciones de **requisito** vs. **requerimiento**.

**Diferencias menores entre versiones:**
- `DesarrolloPresModelamientoFinalEditarCompleto`: "Chile: **Líder en adopción Digital**"; fintech con "**más de USD 1.000 millones anuales**"; Falabella "**lideran el e-commerce en Latinoamérica**".
- `PresentacionIR-Jorge vera`: "Chile es **uno de los países con mayor desarrollo tecnológico de la región**"; fintech "**cientos de millones**"; Falabella "**referente de transformación digital en el retail chileno**"; caso AFP matizado ("requisitos funcionales estaban correctos en lo operativo").

---

## 10. SÍNTESIS PARA EL ESTUDIO Y TRAMPAS FRECUENTES

### Fórmulas que hay que saber ejecutar

1. `Densidad de defectos = Defectos / KLOC`
2. `V(G) = Decisiones + 1 = E − N + 2`
3. `MTBF = Horas de operación / N.º de fallos` (distinguir de `MTTF`; `MTBF = MTTF + MTTR`)
4. `MTTR = Tiempo total de reparación / N.º de fallos`
5. `Disponibilidad = Tiempo activo / Tiempo total × 100 = MTBF / (MTBF + MTTR) × 100`
6. `DRE = E / (E + D)`
7. `mesesCompletos = totalDisponible / totalEgresos` (división entera); `saldoRestante = totalDisponible − mesesCompletos × totalEgresos`
8. CPM: `ES = max(EF predecesores)`; `EF = ES + duración`; `LF = min(LS sucesores)`; `LS = LF − duración`; `holgura = LS − ES`; ruta crítica = holgura 0.

### Números que suelen caer en prueba

- Densidades: **4,0** y **6,0 def/KLOC** (B 50 % peor).
- `V(G) = 5`; casos: **4 reales / 3 con ramas estrictas / 5 cota teórica**.
- Clínica dental: 4.320 h, 3 fallos, 9 h → **1.437 h (o 1.440 h MTBF)**, **3 h MTTR**, **99,79 %**, 0,21 % caído.
- DRE: 42 y 18 → **70 %** vs umbral 85 % (15 puntos, 30 % escapado).
- Ejercicio 6: 3.000 LOC, 12 defectos, umbral 5 → **4 def/KLOC → pasa**.
- CPM 1: **21 días**, ruta **A-C-F-H**. CPM 2: **35 días**, ruta **A-B-C-F-G-I-J** (holguras: H 4, D y E 9).
- SimulaFin: 1.000.000 + 200.000 − 4 × 250.000 → **4 meses, saldo 200.000**; **18 días / 6 iteraciones**; **7 entidades**; **16 casos de uso**; **15 pruebas P-01…P-15**.

### Trampas y precisiones

- **Medida ≠ Métrica ≠ Indicador:** el umbral es política, no medida.
- La **E** de `V(G)` son arcos; la **E** del DRE son errores.
- **"Caminos independientes" ≠ "cobertura de ramas":** el enunciado de la guía mezcla ambos; responder 4 como principal y 5 como teórico (o 3 si se evalúa la condición compuesta como una sola decisión).
- **Verificación vs. Validación:** "¿construimos el producto correctamente?" vs. "¿construimos el producto correcto?".
- **ISO 9001 = proceso; 9126/25010 = producto.** No decir que ISO 9001 "obliga" a una PyME; decir que la **certificación** exige documentación y es auditable. Fijar edición 2011 o revisión 2023 de 25010.
- **CMMI Nivel 1** se justifica con ausencia de documentación, revisiones, control de cambios y pruebas reactivas.
- En especificaciones, **prohibir** adjetivos no medibles ("rápido", "fácil", "seguro", "amigable", "intuitivo"); usar verbos operacionales en imperativo + métrica + condición de prueba.
- En MoSCoW, la pauta de cotejo exige **Must ≤ 50 %**; la rúbrica analítica penaliza **Must > 60 %**.
- En SimulaFin: los aportes son **únicos** (no mensuales); editar catálogo **no** recalcula simulaciones guardadas; la importación **sustituye** todos los datos y requiere validación + confirmación.

---

## 11. APÉNDICE: INVENTARIO DE FUENTES LEÍDAS

| # | Archivo (`C:\desarrollo\_extraccion_temp\`) | Uso en estas notas |
|---|---|---|
| 1 | `Documentos_Generales_Raiz__Clase 13_10.docx.txt` | §2.2 (ISO 12207, PMBOK vs ágiles, riesgos, EDT) |
| 2 | `Documentos_Generales_Raiz__Clase 20_10.docx.txt` | §2.3 (estimación, RACI, CPM, Gantt) |
| 3 | `Documentos_Generales_Raiz__SimulaFinV1_21_Octubre.docx.txt` | §4 (594 líneas: 18 tablas, 16 CU, 15 pruebas) |
| 4 | `Documentos_Generales_Raiz__Grafos.pptx.txt` | §3.1 (ejercicio A-H, ruta 21 días) |
| 5 | `Documentos_Generales_Raiz__ruta critica en clases.xlsx.txt` | §3.2 (ejercicio A-J, 35 días) |
| 6 | `Documentos_Generales_Raiz__tablaEjercicio ruta critica.txt.txt` | §3.2 (grafo con holguras) |
| 7 | `Documentos_Generales_Raiz__Rubrica_Evaluacion_2_MCSW V3.pdf.txt` | §6 (6 páginas, 270 pts, 27 criterios) |
| 8 | `Documentos_y_Presentaciones_Raiz__Actividad Práctica.docx.txt` | §5 (caso MediRegion, 8 REQ, pauta y rúbrica) |
| 9 | `Documentos_y_Presentaciones_Raiz__Actividad_Practica_v6_PRESENTABLE.pptx.txt` | §5 (8 diapósitivas vacías) |
| 10 | `Documentos_y_Presentaciones_Raiz__Clase (V) Ju 24_09.pptx.txt` | §2.1 (Pelotillehue, MoSCoW, RF-04) |
| 11 | `GUIAejerciciosEntregar__Guía de Ejercicios.docx.txt` | §7.1 (enunciados originales) |
| 12 | `GUIAejerciciosEntregar__Clase Ma 17_11-Indicadores .pdf.txt` | §2.4 (13 diapósitivas) |
| 13 | `GUIAejerciciosEntregar__Guía de Ejercicios - Desarrollada.docx.txt` | §7.2 (5 casos) |
| 14 | `GUIAejerciciosEntregar__Guía de Ejercicios - Desarrollada (con acrónimos).docx.txt` | §7.2 y §7.4 (glosario) |
| 15 | `GUIAejerciciosEntregar__Guía de Ejercicios - Entrega Final.docx.txt` | §7.2 (corrección a 4 casos, Ej. 6) |
| 16 | `GUIAejerciciosEntregar__Guía de Ejercicios - Entrega Final v2.docx.txt` | §7.2 (Edición 2011/2023 de 25010) |
| 17 | `GUIAejerciciosEntregar__Guía_de_Ejercicios_-_Entrega_Final_v3.docx.txt` | §7.2 (MTTF vs MTBF, 11/8 arcos-nodos, 3/4/5 casos) |
| 18 | `GUIAejerciciosEntregar__Guía de Ejercicios - Modo Oscuro.docx.txt` | §7.2 y §7.5 (versión revisada) |
| 19 | `GUIAejerciciosEntregar__Guía de Ejercicios - Modo Oscuro (más oscuro).docx.txt` | §7.2 y §7.5 |
| 20 | `GUIAejerciciosEntregar__Análisis del desarrollo de la Guía de Ejercicios.docx.txt` | §7.5 (revisión crítica) |
| 21 | `Informe_de_Pruebas_Matriz_y_Casos-jorgeVera.docx.txt` | §8 (16 RF, 8 CP, firmas) |
| 22 | `Materiales_para_Presentacion__...__DesarrolloPresModelamientoFinalEditarCompleto.pptx.txt` | §2.5 y §9 |
| 23 | `Materiales_para_Presentacion__...__PresentacionIR-Jorge vera.pptx.txt` | §2.5 y §9 (variante) |

**Fin del documento.**
