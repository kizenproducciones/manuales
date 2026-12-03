# Manual de Análisis de Sistemas

> **Documento regenerado** desde fuentes originales en `\\192.168.0.10\server-pen\ARCHIVOS-LAB\ESTUDIOS`.
> El manual anterior se usó solo como referencia de cobertura; este contenido se reorganizó y redactó a partir de los materiales fuente inspeccionados.

## Fuentes originales localizadas

| Ámbito | Ruta real (UNC) | Materiales clave revisados |
|---|---|---|
| Semestre 1 — Análisis de Sistemas | `\\192.168.0.10\server-pen\ARCHIVOS-LAB\ESTUDIOS\02_SEMESTRES\SEMESTRE 1- ANA-ABP-COM-ALG-MAT-DES\Analisis_de_Sistemas\` | `contenidos/sesiones JAD.docx`, `CONTENIDOS 2 RECOPILA INFORMACION/PROCESOS EN LA EMPRESA.docx`, `CONTENIDOS 2 RECOPILA INFORMACION/RECOPILACION DE DATOS(1).docx`, `Informe Análisis de sistemas v8.docx` |
| Semestre 2 — Análisis y Diseño Orientado a Objetos | `\\192.168.0.10\server-pen\ARCHIVOS-LAB\ESTUDIOS\02_SEMESTRES\SEMESTRE 2 - MATAP-MOD-ANA2-ING-PRG\Analisis_y_Diseno_Orientado_a_Objetos\` | `Análisis de Sistemas/Semana 1 - ADOO-2.pdf`, `Análisis de Sistemas/estudiando Casos de Uso Analisis_251016_105418.pdf`, `Análisis de Sistemas/DIAGRAMAS_250904_172126.pdf`, `Análisis de Sistemas/Diagrama de Entidad Relación (MER).txt`, `Análisis de Sistemas/Neo Sintesis.docx`, `Análisis de Sistemas/tipos uml.png` |
| Semestre 3 — Análisis de Sistemas 1 | `\\192.168.0.10\server-pen\ARCHIVOS-LAB\ESTUDIOS\02_SEMESTRES\SEMESTRE-3-PW-POO-TI.ING2-EMP-BD\Analisis_de_Sistemas_1\` | `CONTENIDOS 2 RECOPILA INFORMACION/recopilacion de Informacion.md`, `CONTENIDOS 2 RECOPILA INFORMACION/resumen.txt`, `CONTENIDOS 2 RECOPILA INFORMACION/Unidad2_Tecnicas_Analisis.pdf`, `TRABAJO-FINAL/...` (casos de uso, DFD, informe) |
| Semestre 3 — Análisis de Sistemas 2 | `\\192.168.0.10\server-pen\ARCHIVOS-LAB\ESTUDIOS\02_SEMESTRES\SEMESTRE-3-PW-POO-TI.ING2-EMP-BD\Analisis_de_Sistemas_2\` | `contenido clases/3-Casosde Uso 2.0.pdf`, `contenido clases/4- D. Actividades 2.0.pdf`, `contenido clases/5- D. Estados 2.0-1.pdf`, `contenido clases/6- D. de Clases 2.0.pdf`, `Sintesis/aNA2-CONTENIDOS sintesis v3.pdf` |
| Semestre 3 — Modelamiento de Datos | `\\192.168.0.10\server-pen\ARCHIVOS-LAB\ESTUDIOS\02_SEMESTRES\SEMESTRE-3-PW-POO-TI.ING2-EMP-BD\Modelamiento_de_Datos\` | `Contenido/2.Mer extendido.pdf`, `Contenido/MER Teoría 2.0 .pptx`, `Contenido/Guía Caso Normalización.pdf`, `Contenido/4 Documentacion MER (1).pdf`, `SINTESIS/Sintesis mod v3.pdf` |
| Semestre 3 — Bases de Datos | `\\192.168.0.10\server-pen\ARCHIVOS-LAB\ESTUDIOS\02_SEMESTRES\SEMESTRE-3-PW-POO-TI.ING2-EMP-BD\Bases_de_Datos\` | `sintesis/`, `CLASE1/`, `diagramasSql/` (material de apoyo para modelado físico/consultas; cobertura complementaria) |

## Índice

1. [Propósito del análisis](#1-propósito-del-análisis)
2. [Enfoques y ciclo de análisis](#2-enfoques-y-ciclo-de-análisis)
3. [Levantamiento y recopilación de información](#3-levantamiento-y-recopilación-de-información)
4. [Procesos de negocio](#4-procesos-de-negocio)
5. [Requisitos y captura de requerimientos](#5-requisitos-y-captura-de-requerimientos)
6. [Casos de uso](#6-casos-de-uso)
7. [UML: visión general y diagramas](#7-uml-visión-general-y-diagramas)
8. [MER / ER y modelamiento de datos](#8-mer--er-y-modelamiento-de-datos)
9. [Trazabilidad, validación y entregables](#9-trazabilidad-validación-y-entregables)
10. [Checklist rápida](#10-checklist-rápida)

---

## 1. Propósito del análisis

El análisis de sistemas busca **comprender el problema, el contexto organizacional y las necesidades reales** antes de diseñar o implementar una solución. El analista observa desde una perspectiva externa: no es parte directa de la operación, por lo que debe recopilar evidencia, contrastar fuentes y transformar necesidades en requisitos verificables.

| Pregunta guía | Resultado esperado |
|---|---|
| ¿Qué ocurre hoy? | Estado actual (as-is), actores, procesos, datos y restricciones |
| ¿Qué problema o necesidad existe? | Síntomas, causas, impacto y oportunidad |
| ¿Qué debe lograr el sistema? | Requisitos funcionales, no funcionales y reglas de negocio |
| ¿Cómo se representa la solución? | Modelos: procesos, casos de uso, UML, MER/ER |
| ¿Cómo se valida? | Criterios de aceptación, revisión con stakeholders, trazabilidad |

### Caso guía transversal

Para hacer el manual más didáctico, usaremos un **caso guía**: *Sistema de Registro de Solicitudes de Soporte*. No reemplaza los ejemplos de las fuentes, pero permite ver cómo un mismo problema se recorre en proceso, requisitos, casos de uso, UML, datos y pruebas.

| Etapa | Aplicación en el caso guía |
|---|---|
| Proceso | Recepción, asignación, atención y cierre de solicitudes |
| Requisito | Registrar solicitud, asignar técnico, alertar SLA |
| Caso de uso | Usuario registra; técnico resuelve; sistema notifica |
| UML | Actividad del flujo, estado de la solicitud, secuencia de registro |
| Datos | Usuario, Solicitud, Técnico, Bitácora/Historial |
| Validación | Criterios de aceptación y trazabilidad REQ → modelo → prueba |

## 2. Enfoques y ciclo de análisis

### 2.1 Ciclo típico

```text
Identificar necesidad
  -> Recopilar información
  -> Analizar procesos y requisitos
  -> Modelar (proceso/datos/comportamiento)
  -> Validar con usuarios y responsables
  -> Documentar y dar soporte a diseño/implementación
```

![Ciclo de análisis de sistemas](./img/ciclo_analisis.svg)

*Cómo leer el diagrama: el ciclo avanza desde la necesidad hasta la entrega, pero la flecha punteada indica retroalimentación. Si la validación detecta ambigüedades, se vuelve a levantar o analizar información.*

- **Para qué sirve:** ordenar el trabajo del analista y evitar saltar directo a la solución.
- **Cuándo usarlo:** al inicio del proyecto y como mapa de control durante todo el análisis.
- **Error común:** tratar el ciclo como lineal rígido; en la práctica es iterativo.

### 2.2 Enfoques presentes en las fuentes

| Enfoque | Foco | Modelos/herramientas | Fuente base |
|---|---|---|---|
| Estructurado | Procesos y flujo de datos | DFD, diccionario de datos, procesos | Sem 1 Análisis de Sistemas |
| Orientado a objetos | Objetos, comportamiento e interacción | Casos de uso, clases, actividad, estado, secuencia | Sem 2 ADOO / Sem 3 AS2 |
| Datos / ER | Entidades, atributos y relaciones | MER, MER extendido, normalización, modelo relacional | Sem 2 ADOO / Sem 3 Modelamiento de Datos / BD |

Los enfoques se complementan: un mismo proyecto puede usar levantamiento de requisitos, casos de uso, MER y reglas de negocio.

### 2.3 Análisis y diseño orientado a objetos (ADOO)

- **Análisis OO (AOO):** define **qué** debe hacer el sistema; identifica requisitos, conceptos del dominio, objetos, clases y relaciones.
- **Diseño OO (DOO):** define **cómo** lo realizará; estructura datos, comportamiento, arquitectura e implementación.
- **Principios fundamentales:**

| Principio | Definición práctica | Ejemplo |
|---|---|---|
| Abstracción | Representar lo esencial, omitiendo detalles irrelevantes | Clase `Solicitud` con número, estado y fecha, sin detalles internos de BD |
| Encapsulación | Agrupar datos y operaciones, ocultando implementación | `Solicitud` con estado privado y métodos para cambiar estado |
| Herencia | Reutilizar y especializar clases | `Usuario` -> `Solicitante`, `Técnico` |
| Polimorfismo | Misma operación con comportamientos distintos | `Notificar()` por correo, chat o sistema interno |

## 3. Levantamiento y recopilación de información

La recopilación de información es la base del análisis. Un requerimiento es una característica que el sistema debe incluir: capturar/procesar datos, generar información o controlar actividades.

![Mapa de técnicas de levantamiento](./img/mapa_tecnicas_levantamiento.svg)

*Cómo leer el diagrama: a la izquierda están las técnicas interactivas (conversación directa); a la derecha, las discretas (evidencia/observación). La buena práctica es combinar técnicas para triangular información.*

- **Para qué sirve:** seleccionar la técnica adecuada según contexto, tiempo y tipo de evidencia.
- **Cuándo usarlo:** antes de planificar entrevistas, talleres o revisiones documentales.
- **Error común:** usar una sola técnica y asumir que la información obtenida es completa.

### 3.1 Métodos interactivos

#### Entrevistas

Conversación con propósito específico para obtener opiniones, metas, sentimientos, restricciones y hechos.

**Planificación recomendada:**

1. Investigar antecedentes de la organización (web, informes, publicaciones).
2. Definir objetivos claros de la entrevista.
3. Seleccionar entrevistados clave de distintos niveles.
4. Preparar al entrevistado y la guía de preguntas.
5. Definir tipo de preguntas y estructura.
6. Redactar informe lo antes posible y validarlo.

**Estructuras de entrevista:**

| Estructura | Secuencia | Uso recomendado |
|---|---|---|
| Embudo | General -> particular (abiertas -> cerradas) | Jefaturas o personas con visión global |
| Pirámide | Cerradas -> abiertas | Poco tiempo o entrevistado inseguro |
| Diamante / doble pirámide | Cerrada -> abierta -> cerrada | Cuando hay más tiempo y se requiere precisión |

![Estructuras de entrevista](./img/estructuras_entrevista.svg)

*Cómo leer el diagrama: la forma indica cómo se abre o cierra el tipo de pregunta. Embudo abre y luego concreta; pirámide parte concreta y luego abre; diamante abre en el medio y cierra para confirmar.*

- **Para qué sirve:** elegir la secuencia de preguntas según el perfil del entrevistado.
- **Cuándo usarlo:** al preparar la guía de entrevista.
- **Error común:** usar solo preguntas cerradas y perder el contexto real del problema.

**Tipos de preguntas:**

| Tipo | Ventaja | Riesgo / cuidado | Ejemplo |
|---|---|---|---|
| Abierta | Profundidad, espontaneidad, vocabulario del usuario | Respuestas difíciles de comparar | “¿Cómo gestionan hoy las solicitudes de soporte?” |
| Cerrada | Rápida, comparable, controlable | Puede perder contexto | “¿Cuántas solicitudes reciben al día?” |
| Bipolar | Decisión clara | Puede simplificar demasiado | “¿Existe un registro formal de solicitudes?” |

#### JAD (Joint Application Design / talleres participativos)

Taller facilitado donde usuarios clave y especialistas definen requerimientos, validan procesos y buscan consenso.

**Cuándo usar JAD:**
- Hay requisitos contradictorios entre áreas.
- Se implementará algo nuevo o innovador.
- La cultura organizacional apoya colaboración.
- Las entrevistas individuales serían poco productivas.
- El personal clave puede comprometer tiempo.

**Preparación y ejecución:**
- Seleccionar 8 a 12 usuarios clave.
- Definir objetivos claros por requerimiento.
- Enviar agenda y material con anticipación.
- Usar apoyo visual: diagramas de proceso, árboles de decisión, flujos.
- Sesiones típicas de 2 a 4 días, en espacio adecuado.
- Documentar acuerdos, disensos y pendientes.

**Ventajas:** involucramiento rápido, alta retroalimentación, decisiones compartidas, diseño creativo.
**Riesgos:** falta de tiempo, mala preparación, dificultad para consensuar. Siempre cerrar con informe de seguimiento formal.

#### Encuestas

Útiles cuando hay dispersión geográfica, muchos participantes o se requiere medir opiniones generales.

- Planificar cuidadosamente: la redacción influye en la calidad de la respuesta.
- Preferir preguntas cerradas para cuantificar; usar pocas abiertas bien guiadas.
- Adecuadas en fases preliminares o para validar prioridades.

### 3.2 Métodos discretos

| Método | Qué aporta | Buenas prácticas |
|---|---|---|
| Muestreo | Reduce costo/tiempo y permite inferir patrones | Selección aleatoria o representativa; evitar conveniencia/sesgo |
| Investigación documental | Datos cuantitativos y cualitativos existentes | Revisar informes, formularios, manuales, web, correos, normativa |
| Observación | Visión del trabajo real | Observar sin interferir; contrastar con lo declarado en entrevistas |

**Muestreo:** definir variables, atributos y elementos de datos; considerar ciclo del negocio; incluir niveles y áreas relevantes. Un criterio práctico observado: entrevistar personas por nivel organizacional y por área funcional, manteniendo aleatoriedad.

**Investigación documental:** buscar discrepancias, términos recurrentes, mensajes implícitos, tendencias y evidencias de proceso.

## 4. Procesos de negocio

Un **proceso de negocio** es un conjunto estructurado de actividades o tareas interrelacionadas que transforman entradas en salidas para lograr un objetivo organizacional.

Ejemplos: ventas, remuneraciones, adquisiciones, atención al cliente, gestión de solicitudes.

### 4.1 Elementos a documentar

| Elemento | Pregunta |
|---|---|
| Objetivo | ¿Para qué existe el proceso? |
| Actores/roles | ¿Quién ejecuta, aprueba o recibe? |
| Entradas | ¿Qué información/insumos inicia el proceso? |
| Actividades | ¿Qué tareas se realizan y en qué orden? |
| Decisiones | ¿Qué reglas o condiciones cambian el flujo? |
| Salidas | ¿Qué producto, registro o resultado se genera? |
| Sistemas/documentos | ¿Qué formularios, aplicaciones o datos se usan? |
| Controles y riesgos | ¿Dónde puede fallar o desviarse? |
| Métricas | ¿Cómo se mide tiempo, calidad, costo o error? |

### 4.2 Vista simple

```text
Entrada -> [Actividad / Decisión / Validación] -> Salida
             |                |
         Responsable        Regla/Control
             |                |
          Sistema            Evidencia
```

### 4.3 As-Is vs To-Be (caso guía)

![Proceso As-Is vs To-Be](./img/proceso_asis_tobe.svg)

*Cómo leer el diagrama: la izquierda muestra el proceso actual con dolores operativos; la derecha muestra el proceso propuesto con controles y trazabilidad. La comparación ayuda a justificar requisitos.*

- **Para qué sirve:** visualizar brechas entre la situación actual y la mejora esperada.
- **Cuándo usarlo:** después del levantamiento inicial y antes de especificar requisitos/casos de uso.
- **Error común:** modelar el To-Be sin entender el As-Is, perdiendo restricciones y causas reales.

### 4.4 Relación con análisis de sistemas

El análisis de procesos permite detectar cuellos de botella, redundancias, controles faltantes y requisitos reales. Antes de modelar pantallas o clases, conviene entender el flujo del negocio y sus reglas.

## 5. Requisitos y captura de requerimientos

### 5.1 Tipos de requisitos

| Tipo | Describe | Ejemplo (caso guía) |
|---|---|---|
| Funcional | Qué debe hacer el sistema | Registrar solicitud, asignar técnico, emitir notificación |
| No funcional | Cómo debe comportarse | Seguridad, rendimiento, disponibilidad, usabilidad |
| Regla de negocio | Política o restricción del dominio | “Una solicitud crítica debe escalarse antes de 2 horas” |

### 5.2 Criterios de calidad

- **Claro:** sin ambigüedad.
- **Verificable:** se puede probar.
- **Necesario:** aporta valor real.
- **Factible:** posible dentro de restricciones.
- **Trazable:** se relaciona con fuente, modelo y prueba.

### 5.3 Plantilla breve de requisito

```text
ID: REQ-001
Título: Registrar solicitud de soporte
Descripción: El usuario registra una solicitud con categoría, descripción y prioridad.
Actor: Usuario solicitante
Precondición: Usuario autenticado.
Flujo principal: Completar formulario, validar datos, guardar solicitud, generar número.
Excepciones: Datos incompletos, falla de servicio, adjunto inválido.
Criterio de aceptación: La solicitud queda registrada con estado "Creada" y número único.
Prioridad: Alta
Fuente: Entrevista / JAD / procedimiento
```

- **Para qué sirve:** convertir una necesidad en una unidad verificable y priorizable.
- **Cuándo usarlo:** después de levantar información y antes/durante el modelado.
- **Error común:** redactar requisitos ambiguos (“el sistema debe ser rápido”) sin criterio medible.

## 6. Casos de uso

Un caso de uso describe una interacción entre actores y el sistema para lograr un objetivo observable. Se enfoca en **qué hace** el sistema, no en **cómo** lo implementa internamente.

### 6.1 Componentes

| Componente | Descripción |
|---|---|
| Actor | Rol externo que interactúa: persona, sistema u otro agente |
| Caso de uso | Funcionalidad/objetivo visible para el actor |
| Límite del sistema | Define qué está dentro o fuera del alcance |
| Escenario | Secuencia concreta: flujo principal, alternativo o excepción |
| Asociación | Relación actor-caso de uso |

### 6.2 Tipos de actores

- **Primario:** inicia el caso de uso para cumplir un objetivo.
- **Secundario:** apoya al sistema para completar el objetivo (por ejemplo, sistema externo).

### 6.3 Niveles de detalle

| Formato | Uso | Contenido |
|---|---|---|
| Alto nivel / general | Visión rápida | Actor, objetivo, resumen |
| Expandido | Análisis funcional detallado | Pre/postcondiciones, flujo principal, alternos, excepciones |

### 6.4 Ejemplo visual (caso guía)

![Ejemplo de diagrama de casos de uso](./img/ejemplo_casos_uso.svg)

*Cómo leer el diagrama: los actores quedan fuera del límite del sistema; los óvalos son objetivos visibles. `«include»` indica comportamiento obligatorio/reutilizado; `«extend»` indica comportamiento opcional condicionado.*

- **Para qué sirve:** mostrar el alcance funcional y las interacciones principales.
- **Cuándo usarlo:** al definir requisitos funcionales y antes de detallar escenarios.
- **Error común:** incluir detalles de interfaz o pasos técnicos internos dentro del diagrama de casos de uso.

### 6.5 Plantilla de caso de uso

| Campo | Guía |
|---|---|
| Nombre | Verbo + objeto: “Registrar solicitud”, “Consultar estado” |
| Actores | Primario y secundarios |
| Propósito | Objetivo de negocio/usuario |
| Resumen | Qué logra el caso |
| Precondiciones | Qué debe ser cierto antes |
| Flujo principal | Pasos normales numerados |
| Flujos alternos | Variantes válidas |
| Excepciones | Errores o condiciones anómalas |
| Postcondiciones | Estado final esperado |
| Reglas/referencias | REQ, reglas de negocio, pantallas, datos |

### 6.6 Buenas prácticas

- Describir el sistema como “caja negra” en el análisis: interacción observable.
- Usar lenguaje del dominio.
- Un caso de uso debe entregar valor tangible al actor.
- Modelar flujos alternativos y excepciones, no solo el camino feliz.

## 7. UML: visión general y diagramas

UML (Unified Modeling Language) es un lenguaje gráfico estándar para visualizar, especificar, construir y documentar sistemas. No reemplaza el análisis: lo hace comunicable y verificable.

### 7.1 Mapa de selección UML

![Mapa de diagramas UML](./img/mapa_uml.svg)

*Cómo leer el diagrama: clasifica UML por la pregunta que responde. Estructura = cómo se organiza; Comportamiento = qué hace/fluye; Interacción = cómo colabora en el tiempo.*

- **Para qué sirve:** elegir el diagrama correcto según la necesidad de análisis.
- **Cuándo usarlo:** antes de modelar, para evitar diagramas innecesarios.
- **Error común:** intentar cubrir todo con un solo diagrama o modelar sin objetivo.

### 7.2 Clasificación útil

| Tipo | Diagrama | Pregunta que responde |
|---|---|---|
| Estructura | Clases | ¿Qué entidades/objetos existen y cómo se relacionan? |
| Estructura | Objetos | ¿Cómo se ve una instancia en un momento dado? |
| Estructura | Componentes | ¿Cómo se organiza el software en módulos? |
| Estructura | Despliegue | ¿Dónde se ejecuta el sistema? |
| Comportamiento | Casos de uso | ¿Qué funciones ofrece el sistema a los actores? |
| Comportamiento | Actividad | ¿Cómo fluye el proceso o la operación? |
| Comportamiento | Estado | ¿Cómo cambia un objeto ante eventos? |
| Interacción | Secuencia | ¿Qué mensajes ocurren y en qué orden? |

### 7.3 Diagrama de clases

Representa la estructura estática: clases, atributos, operaciones y relaciones.

**Elementos:**
- **Clase:** nombre, atributos, métodos.
- **Visibilidad:** `+` público, `-` privado, `#` protegido, `~` paquete.
- **Asociación:** relación entre clases; puede incluir nombre, rol y multiplicidad.
- **Herencia/generalización:** una subclase especializa a una superclase.

```text
+---------------------+
|      Solicitud      |
+---------------------+
| -id: int            |
| -estado: String     |
| -fecha: Date        |
+---------------------+
| +registrar()        |
| +asignar()          |
| +cerrar()           |
+---------------------+
```

- **Para qué sirve:** definir la estructura conceptual o de diseño del dominio.
- **Cuándo usarlo:** cuando se necesita claridad sobre entidades, responsabilidades y relaciones.
- **Error común:** confundir diagrama de clases con modelo de base de datos sin considerar comportamiento.

### 7.4 Diagrama de actividad

Muestra el flujo de trabajo paso a paso, incluyendo decisiones, bifurcaciones y concurrencia.

- Inicio/fin.
- Actividades como acciones.
- Transiciones con flechas.
- Decisiones/guardas.
- Barras de fork/join para concurrencia.
- Carriles (swimlanes) para responsabilidades por actor.

![Ejemplo de diagrama de actividad](./img/uml_actividad_ejemplo.svg)

*Cómo leer el diagrama: sigue las flechas desde el inicio; los diamantes representan decisiones; los carriles separan quién realiza cada acción.*

- **Para qué sirve:** entender el flujo operativo y los caminos alternativos.
- **Cuándo usarlo:** para procesos de negocio o para detallar un caso de uso complejo.
- **Error común:** no modelar excepciones o decisiones, dejando solo el “camino feliz”.

### 7.5 Diagrama de estado

Modela los estados de un objeto y las transiciones provocadas por eventos.

- **Estado:** condición del objeto en un momento.
- **Evento:** dispara transición.
- **Guarda:** condición lógica `[condición]`.
- **Acción:** efecto asociado a la transición.
- Aplicable a objetos con comportamiento significativo.

![Ejemplo de diagrama de estado](./img/uml_estado_ejemplo.svg)

*Cómo leer el diagrama: los rectángulos redondeados son estados; las flechas indican eventos que provocan transición. Las guardas `[condición]` limitan cuándo ocurre el cambio.*

- **Para qué sirve:** controlar el ciclo de vida de objetos con reglas de transición.
- **Cuándo usarlo:** cuando un objeto cambia de estado y esas transiciones importan al negocio (solicitud, pedido, ticket).
- **Error común:** modelar estados técnicos irrelevantes o no definir quién puede disparar cada transición.

### 7.6 Diagrama de secuencia

Representa la interacción entre objetos/actores en el tiempo. Es útil para detallar escenarios de casos de uso, mensajes, orden de llamadas y respuestas.

![Ejemplo de diagrama de secuencia](./img/uml_secuencia_ejemplo.svg)

*Cómo leer el diagrama: el tiempo baja verticalmente; cada columna es un participante; las flechas sólidas son mensajes y las punteadas son retornos.*

- **Para qué sirve:** detallar cómo se colabora para cumplir un escenario.
- **Cuándo usarlo:** al bajar un caso de uso a diseño técnico o validar integraciones.
- **Error común:** incluir demasiados detalles de implementación en una etapa temprana de análisis.

### 7.7 Diagrama de componentes

Describe elementos físicos/lógicos de implementación y sus dependencias: componentes, interfaces, ejecutables, bibliotecas o servicios.

- **Para qué sirve:** visualizar la estructura de implementación y sus dependencias.
- **Cuándo usarlo:** en transición de análisis a diseño/arquitectura.
- **Error común:** usarlo como diagrama de despliegue; componentes no son lo mismo que servidores/nodos.

## 8. MER / ER y modelamiento de datos

El modelo entidad-relación (MER/ER) representa datos del dominio: entidades, atributos, identificadores y relaciones. Es clave para pasar de requisitos a un diseño de datos coherente.

### 8.1 Elementos básicos

| Elemento | Descripción | Ejemplo |
|---|---|---|
| Entidad | Objeto/concepto del dominio | Usuario, Bitácora, Registro |
| Atributo | Propiedad de la entidad | nombre, fecha, estado |
| Identificador (PK) | Atributo que identifica unívocamente | `id` |
| Relación | Asociación entre entidades | Usuario tiene Perfil |
| Cardinalidad | Cuántas instancias participan | 1:1, 1:N, N:M |
| FK | Referencia a PK de otra entidad | `id_usuario` |

### 8.2 Ejemplo MER (fuente Sem 2 ADOO)

```mermaid
erDiagram
    USUARIO ||--o| PERFIL : tiene
    USUARIO ||--o{ BITACORA : posee
    BITACORA ||--o{ BITACORA_REGISTROS : contiene
    REGISTROS ||--o{ BITACORA_REGISTROS : pertenece
    MOTIVOS ||--o{ REGISTROS : categoriza

    USUARIO {
        int id PK
        string nombre
        string hash_password
        string fecha_registro
        int id_perfil FK
    }
    PERFIL {
        int id PK
        string nombre
    }
    BITACORA {
        int id PK
        string nombre
        int id_usuario FK
    }
    MOTIVOS {
        int id PK
        string nombre
        string color
    }
    REGISTROS {
        int id PK
        int id_motivo FK
        string palabra_clave
        string descripcion
        string centro_vital
        string fecha
        string hora
        string estado_color
    }
    BITACORA_REGISTROS {
        int id_bitacora FK
        int id_registro FK
    }
```

**Lectura rápida:** un usuario tiene un perfil y puede poseer varias bitácoras; una bitácora contiene registros mediante una tabla de relación; los motivos categorizan registros.

### 8.3 Puente MER → modelo relacional

![Puente MER a modelo relacional](./img/mer_a_relacional.svg)

*Cómo leer el diagrama: a la izquierda está el modelo conceptual; a la derecha, su transformación a tablas. Observa cómo una relación 1:N se convierte en FK y una N:M en tabla asociativa.*

- **Para qué sirve:** conectar el análisis conceptual con la implementación en base de datos.
- **Cuándo usarlo:** al pasar de MER/ER a diseño lógico/SQL.
- **Error común:** implementar relaciones N:M con campos multivalorados o columnas repetidas.

### 8.4 MER extendido: jerarquías/generalización

En modelamiento extendido, una superclase puede especializarse en subclases.

- **Superclase:** entidad general (ej. `Alumnos`).
- **Subclases:** especializaciones (ej. `PreGrado`, `PostGrado`).
- **Cobertura:**
  - **Total/parcial:** toda instancia de la superclase pertenece o no a alguna subclase.
  - **Exclusiva/superpuesta:** una instancia puede pertenecer a una sola subclase o a varias.

### 8.5 Checklist de calidad MER

- Entidades con nombre claro y significado único.
- PK definida para cada entidad.
- FK y cardinalidades coherentes con reglas de negocio.
- Atributos obligatorios/opcionales identificados.
- Relaciones N:M resueltas con entidad asociativa cuando corresponda.
- Nombres y tipos consistentes.
- Validado con casos de uso y procesos.

## 9. Trazabilidad, validación y entregables

### 9.1 Trazabilidad mínima

```text
Fuente (entrevista/JAD/documento/proceso)
  -> Requisito (REQ)
  -> Modelo (Caso de uso / UML / MER)
  -> Criterio de aceptación / prueba
```

![Matriz visual de trazabilidad](./img/trazabilidad_req_modelo_prueba.svg)

*Cómo leer el diagrama: cada fila sigue un requisito desde su origen hasta su validación. Si falta una columna, hay riesgo de requisito sin sustento, sin modelo o sin prueba.*

- **Para qué sirve:** asegurar cobertura y verificación de requisitos.
- **Cuándo usarlo:** durante todo el proyecto, especialmente antes de validar o implementar.
- **Error común:** documentar requisitos pero no vincularlos a pruebas o modelos.

### 9.2 Validación

- Revisar modelos con usuarios clave y responsables técnicos.
- Confirmar que cada requisito tenga origen y forma de verificación.
- Verificar consistencia entre proceso, caso de uso, datos y reglas.
- Registrar supuestos, riesgos y decisiones.

### 9.3 Entregables habituales

| Entregable | Contenido |
|---|---|
| Acta de levantamiento | Participantes, objetivos, hallazgos, acuerdos |
| Documento de requisitos | REQ funcionales/no funcionales, reglas, prioridades |
| Modelo de procesos | Flujo as-is/to-be, roles, decisiones |
| Modelo de casos de uso | Diagrama y especificaciones |
| Modelo UML | Clases, actividad, estado, secuencia según necesidad |
| Modelo de datos | MER/ER, diccionario de datos, reglas de integridad |
| Matriz de trazabilidad | Fuente-REQ-modelo-prueba |

## 10. Checklist rápida

- [ ] Se identificaron stakeholders, alcance y objetivo.
- [ ] Se aplicó levantamiento interactivo y/o discreto según contexto.
- [ ] Se documentaron procesos, entradas, salidas, reglas y responsables.
- [ ] Los requisitos son claros, verificables y priorizados.
- [ ] Los casos de uso describen interacción actor-sistema con valor observable.
- [ ] Los diagramas UML elegidos responden preguntas concretas del sistema.
- [ ] El MER/ER define entidades, PK/FK, cardinalidades y reglas.
- [ ] Existe trazabilidad desde fuente hasta validación.
- [ ] Se validó el resultado con usuarios clave.

## Infografía de síntesis analítica

![Infografía de síntesis analítica: Análisis de Sistemas](./img/infografia_sintesis_analitica_analisis.svg)

*Infografía didáctica de síntesis analítica: contexto, constantes, variables, relaciones, funciones, procesos, resultados y tests/pruebas.*
