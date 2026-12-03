# NOTAS DETALLADAS DE ESTUDIO — ELICITACIÓN, NEGOCIACIÓN Y ESPECIFICACIÓN DE REQUISITOS
### Asignatura: Metodologías y Calidad del Software (semestre 4) — Ingeniería de Sistemas / TNS Analista Programador
### Instituto Profesional Virginio Gómez — Sede Concepción, Chile
### Docente: Carla Rojas Viveros. Equipo de la actividad: Ahylin González, Ignacio Gaete, Jorge Vera

---

## 0. FUENTES ANALIZADAS Y ESTADO DE LAS MISMAS

Se leyeron íntegramente los 12 archivos de texto correspondientes al conjunto "Elicitacion_y_Especificacion_Requisitos" y "Trabajo_Metodologia_Negociacion_Elicitacion":

| # | Archivo (en `C:\desarrollo\_extraccion_temp\`) | Contenido aprovechable |
|---|---|---|
| F1 | `Elicitacion_y_Especificacion_Requisitos__Documentos_y_Blueprints__Especificacion_RequisitosV3.docx.txt` (62 líneas) | Caso de estudio de transporte regional: captura/clasificación de requisitos, RF-01 a RF-03, caso de uso CU-01, flujos alternativos, matrices de verificación RNF y de calidad |
| F2 | `Elicitacion_y_Especificacion_Requisitos__Documentos_y_Blueprints__Software_Requirements_Blueprint.pdf.txt` (3 líneas) | **Sin texto extraíble**: solo encabezado y "[Total paginas: 14]". No aporta contenido; probablemente documento escaneado o de imágenes |
| F3 | `Trabajo_Metodologia_Negociacion_Elicitacion__Borradores_y_Notas__borrador.txt.txt` (115 líneas) | Borrador de entrega: acta con 6 conflictos y 7 acuerdos, MoSCoW 4/2/1/2, 2 fichas IEEE 830, resumen de cumplimiento de pauta |
| F4 | `Trabajo_Metodologia_Negociacion_Elicitacion__Presentaciones_y_Clase__Actividad PrácticavPresenta.pptx.txt` (115 líneas) | Presentación en 10 diapositivas: contexto, roles, conflictos y acuerdos por REQ, Matriz MoSCoW, fichas RNF-04 y RNF-05 |
| F5 | `...Versiones_Documento__Actividad Práctica.docx.txt` (60 líneas) | **Enunciado base/limpio** de la actividad: consigna, 3 pasos, plantilla IEEE 830 genérica, instrumentos de evaluación |
| F6 | `...Versiones_Documento__Actividad Práctica-v1.docx.txt` (107 líneas) | Versión 1: enunciado + intento de resolución parcial (fichas REQ-04, REQ-05, REQ-06 con errores) + pauta y rúbrica |
| F7 | `...Versiones_Documento__Actividad Práctica-v2.docx.txt` (115 líneas) | Versión 2: enunciado + acta parcial (REQ-04/05) + MoSCoW parcial + fichas RNF-04/RNF-05 |
| F8 | `...Versiones_Documento__Actividad PrácticaParappt.docx.txt` (90 líneas) | Versión para armar la presentación: los 8 acuerdos por REQ + MoSCoW + fichas RNF-04/RNF-05 + "Cierre grcias…" |
| F9 | `...Versiones_Documento__Actividad Prácticav5.docx.txt` (111 líneas) | Versión 5: igual contenido que Parappt, con pauta y rúbrica al final |
| F10 | `...Versiones_Documento__Actividad Prácticav6.docx.txt` (86 líneas) | Versión 6 (documento final sin instrumentos de evaluación) |
| F11 | `...Versiones_Documento__Actividad Prácticav6.pdf.txt` (273 líneas, 7 páginas) | Versión 6 exportada a PDF: mismo contenido final, con viñetas y paginación; útil para ver la estructura visual de las diapositivas/documento |
| F12 | `...Versiones_Documento__EsquemaNegociacion_Elicitacion_MediRegion.docx.txt` (91 líneas) | **Documento base metodológico**: 4 fases, 4 conflictos, MoSCoW 37,5 %, fichas RF-01/RNF-01, guion de presentación de 9 minutos, pauta de 7 criterios |

**Aclaración terminológica importante:** en el material NO existe una metodología formal denominada "MEDIREG". **MediRegion** es el nombre del proyecto (plataforma de telemedicina). La "metodología" es el esquema de trabajo de **4 fases** descrito en F12 (Análisis de Conflictos y Elicitación → Negociación y Concesiones Mutuas → Priorización MoSCoW y Gobernanza de Alcance → Especificación Formal IEEE 830 y Preparación de Presentación).

**Nota sobre técnicas no presentes:** en este corpus **no aparece mención explícita a prototipos, brainstorming, grupos focales o casos de uso como técnica de elicitación** (el caso de uso aparece recién como artefacto de *especificación/modelado* en F1). Las técnicas de elicitación realmente documentadas son: **observación, revisión de documentación entregada por el cliente, entrevistas a la contraparte, y taller de negociación con simulación de roles (debate en vivo)**. No inventar técnicas ausentes en una respuesta de examen.

---

## 1. PANORAMA GENERAL: LA CADENA METODOLÓGICA COMPLETA

Los documentos describen dos casos de estudio complementarios que cubren todo el ciclo de ingeniería de requisitos:

```
[Elicitación]  → [Negociación / trade-offs / Acta] → [Priorización MoSCoW]
      → [Especificación formal IEEE 830 + Caso de uso] → [Criterios de aceptación medibles]
      → [Control de calidad / Matriz de verificación] → [Presentación / defensa del trabajo]
```

- **Caso A — MediRegion (F3 a F12):** telemedicina y fichas clínicas interoperables. Foco en **conflictos entre roles, negociación, priorización y redacción IEEE 830**.
- **Caso B — Sistema de pago NFC en transporte regional (F1):** validación de pasaje con pago móvil NFC en zonas de cobertura intermitente (Coronel / Lota). Foco en **captura, clasificación, modelado con caso de uso y verificación de requisitos**.

---

## 2. TÉCNICAS DE ELICITACIÓN DOCUMENTADAS

### 2.1 Observación, revisión documental y entrevistas (F1, Paso 1)
Cita textual: *"Mediante la observación, la revisión de la documentación entregada por el cliente y las entrevistas a la contraparte (operadores de buses y autoridades del transporte regional), se identificaron y estructuraron los siguientes requisitos"*.

- **Observación:** directa, en el contexto operativo (a bordo de buses, zonas sin señal).
- **Revisión de documentación:** documentación entregada por el cliente.
- **Entrevistas:** a la contraparte, identificando explícitamente dos tipos de interlocutores: **operadores de buses** y **autoridades del transporte regional**.
- Resultado de esta elicitación: *"El sistema debe permitir el manejo de distintas tarifas: estudiante, adulto mayor y público general."*

### 2.2 Taller de negociación con roles (role-playing de stakeholders) (F5, F6, F7, F9, F11)
- Consigna: *"Cada integrante del equipo deberá asumir y defender uno de los siguientes roles durante el taller"*.
- Es una **simulación de reunión de stakeholders** con intereses contrapuestos; cada participante defiende su rol y debe llegar a **concesiones mutuas (trade-offs)**.
- F12 lo formaliza como "Fase I: Análisis de Conflictos y Elicitación": *"Cada integrante defiende las prioridades de su rol (Rol A: Finanzas, Rol B: Ciberseguridad, Rol C: Urgencias) identificando los puntos donde la propuesta original bloquea la ejecución del software"*.

### 2.3 Acta de negociación como artefacto de elicitación (F3, F4, F8)
- Registro formal de **conflicto inicial + acuerdo de negociación** por cada requisito.
- Patrón repetido en todas las versiones:
  ```
  REQ-XX (Nombre)
  Conflicto inicial: <por qué el requisito es inviable/contradictorio>
  Acuerdo de negociación: <cómo se modifica, fusiona, simplifica o posterga>
  ```
- F4/F8 incluyen el encabezado: **"ACTA DE NEGOCIACION y Justificación de Trade-offs"**.

### 2.4 Simulación / debate en vivo como técnica de exposición (F12, guion)
- Min 1:30 – 4:00: *"Simulación del Taller de Negociación (Debate en Vivo)"*, con Roles A, B y C interactuando:
  - Rol C exige < 2 s y offline rural.
  - Rol B advierte riesgos de ciberseguridad y ley de datos.
  - Rol A impone el freno de presupuesto y plazo de 6 meses.
  - Se muestra cómo se llegó al consenso del Acta de Negociación.

---

## 3. CASO DE ESTUDIO MEDIREGION — PARTE 1: CONTEXTO Y ROLES

### 3.1 Contexto (idéntico en F3–F12)
> *"El Servicio de Salud Regional ha adjudicado a su equipo el desarrollo de la plataforma 'MediRegion', un sistema de telemedicina y gestión de fichas clínicas interoperables para la red de hospitales públicos y centros de salud rurales. El proyecto cuenta con un plazo estricto de 6 meses para la entrega del primer release funcional y un presupuesto fijo. En la primera ronda de elicitación, los tres representantes clave del hospital presentaron requerimientos con un alto grado de contradicción e incompatibilidad técnica y operativa."*

**Restricciones del desafío técnico (F12, Tabla 2):**
- Plazo de entrega: **estricto de 6 meses** para el Release v1.0 funcional.
- Presupuesto: **fijo e inamovible** asignado por el Servicio de Salud.
- Escenario inicial: **8 requerimientos fuertemente contradictorios** presentados por 3 áreas clave con intereses contrapuestos.
- F12 añade el contexto geográfico: **red de hospitales del Biobío**, zonas rurales sin señal; F12/Conflicto 4 habla de **redes móviles 3G/rurales del Biobío**.

### 3.2 Roles y matriz de requisitos en conflicto (8 requisitos)

| Rol | Nombre / enfoque | Estudiante | Requisitos |
|---|---|---|---|
| **Rol A** | Director Financiero del Hospital (Enfoque: Negocio y Costos) | Ignacio Gaete | REQ-01, REQ-02, REQ-03 |
| **Rol B** | Jefe de Ciberseguridad e Informática (Enfoque: Riesgo y Normativa) | Jorge Vera | REQ-04, REQ-05 |
| **Rol C** | Médico Jefe de Urgencias y Telemedicina (Enfoque: Usabilidad y Operación) | Ahylin González | REQ-06, REQ-07, REQ-08 |

**Texto literal de los 8 requerimientos (F5, F8, F10, F11):**

- **REQ-01 (IA de Costos):** *"El sistema debe incorporar un módulo predictivo con IA que estime el costo de los insumos médicos antes de autorizar la atención."*
- **REQ-02 (Facturación en línea):** *"El sistema debe conectarse en tiempo real con Fonasa e Isapres para cobrar automáticamente el copago antes de abrir la videoconferencia."*
- **REQ-03 (Suscripción de Farmacia):** *"Se debe permitir la venta y despacho de medicamentos de farmacias privadas desde la plataforma."*
- **REQ-04 (Biometría Estricta):** *"Para cumplir con la ley de protección de datos sensibles, el médico debe validar su huella dactilar antes de ingresar a cada pestaña de la ficha."*
- **REQ-05 (Auditoría Blockchain):** *"Todas las modificaciones de la ficha clínica deben registrarse en una red Blockchain privada para garantizar inmutabilidad total."*
- **REQ-06 (Acceso Ultrarrápido):** *"El sistema debe desplegar el historial del paciente en menos de 2 segundos con no más de 2 clics, sin pedir credenciales continuamente."*
- **REQ-07 (Modo Offline Rural):** *"Los médicos en rondas rurales deben poder atender y emitir recetas sin conexión a Internet, sincronizando al regresar al hospital."*
- **REQ-08 (Videoconferencia HD):** *"La videollamada debe incluir herramientas de anotación en tiempo real sobre radiografías con calidad 4K."*

**Anotaciones de defensa de roles que aparecen en versiones avanzadas (F6, F7, F8, F9, F10, F11):**

- REQ-04 (F6/F7): *"(Pedir huella dactilar al cambiar de pestaña bloquea la atención de urgencia médica y genera una latencia inaceptable. Además, el hardware biométrico en postas rurales es inexistente.)"* y *"(Sustituir la biometría por pestaña por Autenticación Única (SSO) con token de sesión firmado al inicio de turno y cifrado de datos locales. Garantiza velocidad (<2s) y seguridad legal)"*.
- REQ-05 (F6/F7): *"Implementar modelos predictivos de IA y nodos Blockchain en 6 meses excede el presupuesto y plazo estricto. Añade complejidad operacional innecesaria para el MVP."* y *"(Reemplazar Blockchain por un Registro de Auditoría (Audit Log) inmutable en base de datos relacional con firmas digitales. Postergar la IA a Release 2.0 e incluir reportes estadísticos simples)"*.
- REQ-06: *"(Se mantiene. Es vital para una urgencia médica, se sugiere eliminar REQ-04 o fusionar y modificar, ejemplo, en tiempos de inactividad de 15 minutos bloquear las pestañas)"* (F6/F7) o *"(Se fusiona. …)"* (F8/F9/F10/F11).
- REQ-07: *"(Se mantiene. se podrá emitir recetas sin conexión a internet mediante una base de datos local y una vez conectada a la red se sincroniza)"*.
- REQ-08: *"(Se modifica. Al ser hospitales públicos y centros de salud rurales, radiografías en 4K no es viable, se ajusta a un rango entre 360p y 1080p según ancho de banda disponible)"*.

---

## 4. CASO MEDIREGION — PARTE 2: METODOLOGÍA DE 4 FASES (F12)

> *"Para asegurar el cumplimiento del 100% de la Pauta de Cotejo e Instrumentos de Evaluación del docente, el equipo debe ejecutar el trabajo en 4 fases secuenciales"* (F12, §2).

| Fase | Nombre | Objetivo | Actividad concreta |
|---|---|---|---|
| **Fase I** | Análisis de Conflictos y Elicitación | Identificar incompatibilidades entre **usabilidad** (operación rápida en urgencias/zonas rurales), **ciberseguridad** (Ley de Protección de Datos) y **viabilidad financiera** (presupuesto y plazo) | Cada integrante defiende las prioridades de su rol, detectando dónde la propuesta original bloquea la ejecución del software |
| **Fase II** | Negociación y Concesiones Mutuas (Acta de Negociación) | Aplicar el principio de **Trade-off** (compensación técnica y funcional) para reformular, fusionar o simplificar requisitos inviables | Consenso donde ningún rol sacrifica la operatividad esencial ni la seguridad legal |
| **Fase III** | Priorización MoSCoW y Gobernanza de Alcance | Clasificar los 8 requisitos en Must / Should / Could / Won't | **Regla de Oro:** *"Asegurar que la categoría 'Must Have' NO supere el 50% del total de requerimientos (máximo 3 o 4 requerimientos indispensables para el primer release del mes 6)"* |
| **Fase IV** | Especificación Formal IEEE 830 y Preparación de Presentación | Redactar la ficha técnica estandarizada IEEE 830 / Sommerville para los 2 Must Have, con métricas cualitativas y cuantitativas | Ensayar guion de presentación de **5–10 minutos** demostrando articulación técnica, vocabulario imperativo y resolución pacífica de conflictos |

**Entregables clave (F12, Tabla 1):** 1. Acta de Negociación / 2. Matriz MoSCoW (v1.0) / 3. Fichas IEEE 830 (Must Have) / 4. Guión de Presentación.
**Fecha de presentación:** *"Entrega Taller de Elicitación (Simulación 6 meses)"*.

---

## 5. CASO MEDIREGION — PARTE 3: MATRIZ DE CONFLICTOS

### 5.1 Versión del documento base (F12, Tabla 3) — 4 ejes de conflicto

| Conflicto detectado | Requerimientos involucrados | Análisis de inviabilidad técnica / negocio | Acuerdo de negociación (concesión consensuada) |
|---|---|---|---|
| **1. Biometría vs. Acceso Ultrarrápido** | REQ-04 (biometría por pestaña) vs. REQ-06 (acceso < 2 s / 2 clics) | *"Pedir huella dactilar al cambiar de pestaña bloquea la atención de urgencia médica y genera una latencia inaceptable. Además, el hardware biométrico en postas rurales es inexistente."* | *"Sustituir la biometría por pestaña por Autenticación Única (SSO) con token de sesión firmado al inicio de turno y cifrado de datos locales. Garantiza velocidad (<2s) y seguridad legal."* |
| **2. IA y Blockchain vs. Plazo y Presupuesto** | REQ-01 (IA de Costos), REQ-05 (Blockchain privada) vs. plazo 6 meses y presupuesto fijo | *"Implementar modelos predictivos de IA y nodos Blockchain en 6 meses excede el presupuesto y plazo estricto. Añade complejidad operacional innecesaria para el MVP."* | *"Reemplazar Blockchain por un Registro de Auditoría (Audit Log) inmutable en base de datos relacional con firmas digitales. Postergar la IA a Release 2.0 e incluir reportes estadísticos simples."* |
| **3. Facturación En Línea vs. Modo Offline Rural** | REQ-02 (copago Fonasa/Isapre en vivo), REQ-03 (farmacias privadas) vs. REQ-07 (offline rural) | *"Exigir facturación e integración bancaria/Isapre en tiempo real invalida la atención clínica en rondas rurales sin señal de Internet. Vender fármacos privados no es prioridad de salud pública."* | *"Priorizar la atención clínica offline. La verificación de cobros y facturación Fonasa se ejecutará en modo asíncrono en background al sincronizar la ficha, sin bloquear la atención médica."* |
| **4. Videoconferencia 4K vs. Conectividad Rural** | REQ-08 (video 4K e imágenes) vs. ancho de banda rural | *"Transmitir video 4K en tiempo real es inviable en redes móviles 3G/rurales del Biobío, saturando la red y provocando caídas de la videollamada."* | *"Implementar streaming de video adaptativo (de 360p a 720p HD según ancho de banda detectado) con compresión eficiente de herramientas de anotación médica."* |

### 5.2 Versión del borrador (F3, Paso 1) — 6 conflictos numerados C1–C6

| Conflicto | Roles enfrentados | Naturaleza |
|---|---|---|
| **C1:** Biometría por pestaña vs. Acceso en 2 clics | Rol B (REQ-04) vs. Rol C (REQ-06) | *"Contradicción directa: la biometría constante impide la velocidad exigida"* |
| **C2:** IA de costos previa a la atención | Rol A (REQ-01) vs. Rol C (REQ-06) | *"Incompatibilidad operativa: en urgencias no hay tiempo para predicciones previas"* |
| **C3:** Facturación en tiempo real antes de videollamada | Rol A (REQ-02) vs. Rol C (REQ-06/REQ-08) | *"Riesgo de bloquear la atención clínica por procesos administrativos"* |
| **C4:** Blockchain para cada modificación | Rol B (REQ-05) vs. plazo/presupuesto | *"Inviable técnicamente en 6 meses con presupuesto fijo"* |
| **C5:** Modo Offline vs. Auditoría Blockchain y Biometría | Rol C (REQ-07) vs. Rol B (REQ-04/05) | *"El modo offline impide validación biométrica en línea y registro blockchain inmediato"* |
| **C6:** Farmacia privada y Videoconferencia 4K vs. presupuesto | Rol A (REQ-03) y Rol C (REQ-08) vs. restricción de plazo/costo | *"Requisitos que consumen recursos desproporcionados para el primer release"* |

---

## 6. CASO MEDIREGION — PARTE 4: ACTA DE NEGOCIACIÓN Y ACUERDOS

### 6.1 Los 7 acuerdos formales del borrador (F3)

1. **ACUERDO 1 — Autenticación (resuelve C1 y C5):** *"Se elimina la biometría por pestaña (REQ-04). Se reemplaza por autenticación biométrica única al inicio de turno, con bloqueo automático por inactividad a los 5 minutos. Esto satisface la seguridad (Rol B) sin sacrificar la usabilidad en urgencias (Rol C). Concesión de B, beneficio para C."*
2. **ACUERDO 2 — Auditoría (resuelve C4):** *"Se descarta Blockchain privada (REQ-05) por inviabilidad en plazo. Se sustituye por registro de auditoría inmutable con hash SHA-256 y sellado de tiempo en base de datos centralizada. Cumple el principio de inmutabilidad y trazabilidad legal. Concesión de B, beneficio para el plazo del proyecto."*
3. **ACUERDO 3 — IA de Costos (resuelve C2):** *"Se modifica REQ-01: la IA de costos no operará antes de la atención de urgencia. Se ejecutará post-atención para análisis financiero retrospectivo y en atenciones programadas (no urgentes). Concesión de A, beneficio para C."*
4. **ACUERDO 4 — Facturación (resuelve C3):** *"Se modifica REQ-02: la conexión con Fonasa/Isapres se ejecutará después de la videoconferencia, no antes. Se permite registro diferido del copago. Concesión de A, beneficio para C."*
5. **ACUERDO 5 — Modo Offline (resuelve C5):** *"Se mantiene REQ-07 pero con alcance limitado: recetas y atenciones básicas offline. La sincronización incluirá validación biométrica diferida y registro de auditoría al reconectar. Concesión de B, beneficio para C."*
6. **ACUERDO 6 — Farmacia y 4K (resuelve C6):** *"REQ-03 y REQ-08 se postergan para v2.0. Se prioriza el núcleo clínico del sistema. Concesión de A y C, beneficio para el plazo."*
7. **ACUERDO 7 — Acceso Ultrarrápido (REQ-06):** *"Se mantiene como requisito crítico: historial en < 2 segundos con máximo 2 clics, tras autenticación única de turno. Beneficio para C, aceptado por A y B."*

**Patrón de negociación a destacar:** cada acuerdo indica explícitamente **quién concede y quién se beneficia** ("Concesión de B, beneficio para C", etc.). Es un detalle que la pauta evalúa como "concesiones mutuas (trade-offs) viables y justificadas".

### 6.2 Los 8 acuerdos por REQ de la versión final (F4, F8, F9, F10, F11)

| REQ | Conflicto inicial | Acuerdo de negociación |
|---|---|---|
| **REQ-01 (IA de costos)** | *"La implementación de un módulo predictivo con inteligencia artificial aumenta la complejidad, el costo y el tiempo de desarrollo, lo que puede afectar el cumplimiento del plazo de 6 meses y del presupuesto fijo del proyecto."* | *"Se modifica el requisito, reemplazando inicialmente la IA predictiva por una estimación básica de costos basada en valores registrados de insumos y procedimientos. La implementación completa de inteligencia artificial queda sujeta a disponibilidad de tiempo y presupuesto."* |
| **REQ-02 (Facturación en línea)** | *"Exigir el cobro automático del copago antes de iniciar la videoconferencia puede retrasar o impedir una atención médica, especialmente en situaciones que requieran atención inmediata. Además, depende de la disponibilidad de los servicios externos de Fonasa e Isapres."* | *"Se mantiene la integración con Fonasa e Isapres para consultar y gestionar el copago, pero se elimina la obligación de realizar el pago antes de iniciar la videoconferencia, permitiendo continuar con la atención cuando sea necesario."* |
| **REQ-03 (Suscripción de Farmacia)** | *"Incorporar la venta y despacho de medicamentos desde farmacias privadas aumenta el alcance del proyecto y requiere integraciones externas y procesos adicionales que pueden superar el presupuesto y el plazo establecido."* | *"Se posterga la integración con farmacias privadas para una futura versión del sistema, priorizando en el primer release las funciones directamente relacionadas con la telemedicina y la gestión de fichas clínicas."* |
| **REQ-04 (Autenticación y Seguridad de Acceso)** | *"La propuesta original de pedir validación de huella dactilar por cada pestaña cambiada generaba una latencia inaceptable para urgencias y era inviable por falta de hardware biométrico en postas rurales."* | *"Se sustituye la biometría por pestaña por un sistema de autenticación única (SSO) con token de sesión firmado al inicio del turno. Se incluye un bloqueo automático de pantalla tras 15 minutos de inactividad para garantizar la protección de datos sensibles sin entorpecer la labor médica."* |
| **REQ-05 (Auditoría e Inmutabilidad de Fichas Clínicas)** | *"Implementar una red Blockchain privada para registrar cada cambio excede el presupuesto y el plazo estricto de 6 meses del proyecto."* | *"Se reemplaza la Blockchain por un Registro de Auditoría (Audit Log) inmutable alojado en la base de datos relacional del sistema. Para asegurar el cumplimiento de la ley de trazabilidad y el no repudio, cada registro se acompaña de una firma digital y marca temporal."* |
| **REQ-06 (Acceso Ultrarrápido)** | *"La propuesta original busca mejorar el acceso rápido al historial del paciente siendo contradictorio con el REQ-04 que busca mejorar la seguridad y privacidad del paciente."* | *"Se fusiona con REQ-04."* |
| **REQ-07 (Modo offline rural)** | *"Atender y realizar recetas en modo offline."* | *"Se mantiene, se podrá emitir recetas sin conexión a internet mediante una base de datos local y una vez conectada a la red se sincroniza."* |
| **REQ-08 (Videoconferencia HD)** | *"La propuesta inicial busca realizar videoconferencias con revisión de radiografías en 4K lo cual no es viable para zonas rurales."* | *"Se ajusta la calidad a una aceptable para zonas rurales seleccionables entre 360p a 1080p."* |

### 6.3 Versiones intermedias del acta (F7)
F7 contiene solo REQ-04 y REQ-05 con la misma redacción de 6.2, y una clasificación parcial:
- **Must Have (Release v1.0 – Mes 6):** REQ-04 (modificado) SSO con token cifrado y bloqueo por inactividad; REQ-05 (modificado) Audit Log inmutable con firmas digitales.
- **Won't Have (Release v2.0):** REQ-04 original (biometría estricta por pestaña) y REQ-05 original (Blockchain privada). Este es un detalle útil: **la versión original del requisito se registra explícitamente como postergada**, no solo eliminada.

---

## 7. CASO MEDIREGION — PARTE 5: PRIORIZACIÓN MoSCoW (TRES VERSIONES)

### 7.1 Versión del borrador (F3) — 4 Must / 2 Should / 1 Could / 2 Won't = 50 %

| Categoría | Requisito | Código | Justificación |
|---|---|---|---|
| MUST HAVE (≤ 50 %) | Acceso ultrarrápido al historial (< 2 seg, ≤ 2 clics) | REQ-06 | *"Crítico: sin esto los médicos no usan el sistema"* |
| MUST HAVE | Autenticación biométrica única al inicio de turno (modificado de REQ-04) | REQ-04' | *"Legal: protección de datos sensibles"* |
| MUST HAVE | Modo Offline Rural para recetas y atenciones básicas (alcance limitado) | REQ-07 | *"Crítico: centros rurales sin conectividad"* |
| MUST HAVE | Registro de auditoría inmutable con hash SHA-256 (reemplaza REQ-05) | REQ-05' | *"Legal: trazabilidad de ficha clínica"* |
| SHOULD HAVE | IA de Costos post-atención (modificado de REQ-01) | REQ-01' | *"Valioso pero existe solución manual (planillas)"* |
| SHOULD HAVE | Facturación diferida post-videollamada (modificado de REQ-02) | REQ-02' | *"Importante, pero se puede facturar manualmente"* |
| COULD HAVE | Videoconferencia HD con anotación en radiografías (calidad reducida a 1080p) | REQ-08' | *"Deseable, solo si sobra presupuesto"* |
| WON'T HAVE | Suscripción y despacho de farmacia privada | REQ-03 | *"Postergado a v2.0"* |
| WON'T HAVE | Blockchain privada para auditoría | REQ-05 | *"Descartado por inviabilidad técnica/plazo"* |

> *"Verificación del criterio: Must Have = 4 de 8 = 50% (no supera el 50% exigido). ✔"*

### 7.2 Versión final PPTX / v5 / v6 (F4, F8, F9, F10, F11) — 2 Must / 3 Should / 1 Could / 1 Won't

- **Must Have (obligatorio para Release v1.0 – Mes 6):**
  - REQ-04 (REQ-06) **fusionado**: Autenticación Única (SSO) con token cifrado y bloqueo automático por inactividad.
  - REQ-05 (modificado): Registro de Auditoría (Audit Log) inmutable en base de datos relacional con firmas digitales.
- **Should Have (deseable):**
  - REQ-07 (se mantiene): Modo offline para rondas rurales y posterior sincronización.
  - REQ-08 (modificado): calidad de videoconferencia ajustada de 4K a seleccionable entre 360p y 1080p.
  - REQ-02 (modificado): integración con Fonasa e Isapre se mantiene, pero se elimina la obligación de cobrar el copago antes de la videoconferencia.
- **Could Have (opcional):** REQ-01 (modificado): módulo predictivo de inteligencia artificial.
- **Won't Have (postergado a Release v2.0):** REQ-03 (modificado): integración con farmacias privadas.

*(Nota: en F10/F11 el ítem "Won't Have" queda como encabezado sin la línea de REQ-03; en F4/F8/F9 sí aparece.)*

### 7.3 Versión del documento base (F12) — 3 Must / 2 Should / 1 Could / 2 Won't = 37,5 %

> *"Aplicando la regla de gobernanza donde la categoría Must Have representa exactamente el 37.5% (3 de 8 requerimientos, respetando el límite máximo del 50%), la distribución estratégica para el Release v1.0 es:"*

| Categoría | Código y requerimiento post-negociación | Justificación estratégica / técnica | Impacto |
|---|---|---|---|
| **MUST HAVE (obligatorio – 37,5 %) – crítico para inicio** | 1. REQ-06 (modificado): Acceso Ultrarrápido y Autenticación SSO (<2s / 2 clics). 2. REQ-07: Modo Offline Rural con Sincronización Asíncrona. 3. REQ-05 (modificado): Audit Log Inmutable en BD para Ficha Clínica. | REQ-06: esencial para operatividad en urgencias clínicas. REQ-07: núcleo del servicio en zonas rurales del Biobío sin señal. REQ-05: exigencia legal de trazabilidad según ley de derechos del paciente. | INCLUIDO / Release v1.0 (Mes 6) |
| **SHOULD HAVE (deseable) – alta prioridad con alternativa** | 4. REQ-08 (modificado): Videoconferencia Adaptativa (HD/SD con anotación). 5. REQ-02 (modificado): Validación y Cobro Fonasa/Isapre en línea/background. | REQ-08: facilita telemedicina, pero se puede iniciar con audio/video estándar. REQ-02: importante para finanzas, pero existe procedimiento de regularización posterior. | INCLUIDO (si el avance técnico lo permite) |
| **COULD HAVE (opcional) – si sobra tiempo/presupuesto** | 6. REQ-01 (modificado): Módulo Estadístico Básico de Estimación de Costos de Insumos. | *"Proporciona valor analítico a finanzas mediante cálculos matemáticos tradicionales sin IA."* | OPCIONAL / Release v1.1 |
| **WON'T HAVE (postergado) – fuera del v1.0** | 7. REQ-03: Suscripción y Venta en Farmacias Privadas. 8. REQ-04 / REQ-01 / REQ-05 originales: biometría por pestaña, IA predictiva y Blockchain privada. | REQ-03 desvía el foco de salud pública; biometría/Blockchain/IA inviables por costo, latencia y plazo de 6 meses. | EXCLUIDO / Postergado para Release v2.0 |

**Definiciones de las categorías (F5, consigna):**
- **Must Have (Obligatorio):** crítico para el funcionamiento mínimo y legal.
- **Should Have (Deseable):** importante, pero existe solución manual temporal.
- **Could Have (Opcional):** se incluirá solo si sobra tiempo/presupuesto.
- **Won't Have (Postergado):** queda fuera de la primera versión (Release v2.0).

---

## 8. CASO MEDIREGION — PARTE 6: FICHAS DE ESPECIFICACIÓN IEEE 830

### 8.1 Plantilla genérica del enunciado (F5) — la que hay que memorizar

```
FICHA DE ESPECIFICACIÓN DE REQUISITO (Estándar IEEE 830 / Sommerville)
CÓDIGO DE TRAZABILIDAD:      [ Ej: RF-01 / RNF-01]
NOMBRE DEL REQUISITO:        [ Nombre descriptivo]
TIPO DE REQUISITO:           [ Funcional / No Funcional]
ACTOR PRINCIPAL:             [ Ej: Médico / Paciente / Administrador]
DESCRIPCIÓN FORMAL:
"El sistema DEBE [Acción / Verbo operacional] + [Objeto] bajo las condiciones de [Restricción u operabilidad]."
CRITERIO DE VERIFICACIÓN / ACEPTACIÓN (OBLIGATORIO MEDIBLE):
- Métrica Cuantitativa: [ Tiempo en seg, % de precisión, latencia, etc.]
- Condición de Prueba: [ Ej: Bajo carga simultánea de 150 usuarios]
```

**Consigna:** *"Seleccionen los 2 Requisitos clasificados como 'Must' y redacten su especificación formal en la siguiente plantilla"*.

### 8.2 Ficha técnica REQ-04 / RNF-04 — Autenticación Única SSO (F4, F7, F8, F9, F10, F11)

- **CÓDIGO DE TRAZABILIDAD:** RNF-04
- **NOMBRE DEL REQUISITO:** Autenticación Única (SSO) con Token Cifrado
- **TIPO DE REQUISITO:** No Funcional (Seguridad)
- **ACTOR PRINCIPAL:** Jefe de Ciberseguridad e Informática / Médico Operativo
- **DESCRIPCIÓN FORMAL:**
  > *"El sistema DEBE autenticar al usuario médico mediante un esquema de Autenticación Única (SSO) únicamente al iniciar su turno laboral, Y DEBE mantener la sesión activa utilizando un token cifrado localmente sin requerir reautenticación al cambiar de pestaña, ejecutando un bloqueo automático de la interfaz tras 15,0 minutos continuos de inactividad."*
- **CRITERIO DE VERIFICACIÓN / ACEPTACIÓN (MEDIBLE Y COMPROBABLE):**
  - Métrica Cuantitativa:
    - *"Tiempo de validación del token de sesión en segundo plano ≤ 1,0 segundos por cambio de pestaña."* (presente en F4, F8, F9, F10, F11; omitido en F7)
    - *"Tiempo límite de inactividad para bloqueo automático = 15,0 minutos exactos."*
  - Condición de Prueba: *"Prueba de estrés ejecutada bajo una carga simulada de 150 usuarios concurrentes en la red de área local (LAN) hospitalaria."*

### 8.3 Ficha técnica REQ-05 / RNF-05 — Audit Log inmutable (F4, F7, F8, F9, F10, F11)

- **CÓDIGO DE TRAZABILIDAD:** RNF-05
- **NOMBRE DEL REQUISITO:** Registro de Auditoría (Audit Log) Inmutable con Firma Digital
- **TIPO DE REQUISITO:** No Funcional (Seguridad y Normativa)
- **ACTOR PRINCIPAL:** Jefe de Ciberseguridad e Informática
- **DESCRIPCIÓN FORMAL:**
  > *"El sistema DEBE registrar de forma automática e inalterable cada acción de creación, lectura, modificación o eliminación efectuada sobre una ficha clínica dentro de una tabla de auditoría (Audit Log) en la base de datos relacional, Y DEBE adjuntar la firma digital del usuario y la marca temporal (timestamp) en la misma transacción."*
- **CRITERIO DE VERIFICACIÓN / ACEPTACIÓN:**
  - Métrica Cuantitativa:
    - *"Porcentaje de transacciones registradas exitosamente en la tabla de auditoría = 100,0%."*
    - *"Tasa de pérdida o corrupción de registros de auditoría = 0,0%."*
  - Condición de Prueba: *"Prueba de carga generando 500 solicitudes de modificación de fichas clínicas enviadas de manera concurrente desde distintos nodos sobre una red de 10 Mbps."*

### 8.4 Fichas del documento base (F12): RF-01 y RNF-01

**Ficha 1 — Requisito Funcional (RF-01, basado en REQ-07)**

| Campo | Contenido |
|---|---|
| CÓDIGO DE TRAZABILIDAD | RF-01 (Basado en REQ-07) |
| NOMBRE DEL REQUISITO | Sincronización Asíncrona de Fichas Clínicas y Recetas en Modo Offline Rural |
| TIPO DE REQUISITO | Requisito Funcional (RF) |
| ACTOR PRINCIPAL | Médico Cirujano / Enfermero de Ronda Rural |
| DESCRIPCIÓN FORMAL | *"El sistema DEBE almacenar localmente en el dispositivo cliente de forma cifrada las fichas clínicas, atenciones y recetas médicas generadas durante la sesión sin conexión, Y DEBE sincronizar automáticamente dichos datos con el servidor central de MediRegion en un periodo menor a 5 segundos tras detectar el restablecimiento de la conexión a Internet."* |
| CRITERIO DE VERIFICACIÓN / ACEPTACIÓN | **Métrica Cuantitativa:** *"Tiempo total de sincronización <= 5,0 segundos para un paquete acumulado de hasta 50 atenciones clínicas. Tasa de pérdida de datos = 0,0% (Integridad transaccional garantizada)."* **Condición de Prueba:** *"Prueba realizada simulando la reconexión desde una red móvil 3G con latencia de 250 ms e intermitencia de paquetes bajo carga de sincronización en segundo plano."* |

**Ficha 2 — Requisito No Funcional (RNF-01, basado en REQ-06; clasificación Sommerville: Del Producto – Rendimiento)**

| Campo | Contenido |
|---|---|
| CÓDIGO DE TRAZABILIDAD | RNF-01 (Basado en REQ-06 / Clasificación Sommerville: Del Producto - Rendimiento) |
| NOMBRE DEL REQUISITO | Tiempo de Respuesta y Despliegue de Historial Clínico en Urgencias |
| TIPO DE REQUISITO | Requisito No Funcional (RNF) — Rendimiento y Usabilidad |
| ACTOR PRINCIPAL | Médico Jefe de Urgencias / Personal Médico Operativo |
| DESCRIPCIÓN FORMAL | *"El sistema DEBE desplegar el historial clínico consolidado del paciente en la interfaz gráfica en un tiempo de respuesta menor a 2,0 segundos, requiriendo no más de 2 clics de interacción desde el menú principal del médico y sin solicitar credenciales redundantes durante la misma sesión activa."* |
| CRITERIO DE VERIFICACIÓN / ACEPTACIÓN | **Métrica Cuantitativa:** *"Tiempo de renderizado e inicio de interacción <= 1,8 segundos en el percentil 95 (p95) de las solicitudes. Cantidad máxima de clics de navegación = 2 clics."* **Condición de Prueba:** *"Prueba de esfuerzo bajo una carga simultánea de 150 usuarios médicos concurrentes ejecutando consultas de fichas clínicas en la red de área local (LAN) hospitalaria."* |

### 8.5 Fichas del borrador (F3) — dos Must Have con otra numeración

**Ficha N° 1:**
| Campo | Contenido |
|---|---|
| CÓDIGO DE TRAZABILIDAD | RF-01 |
| NOMBRE DEL REQUISITO | Despliegue ultrarrápido del historial clínico |
| TIPO DE REQUISITO | Funcional |
| ACTOR PRINCIPAL | Médico de Urgencias / Telemedicina |
| DESCRIPCIÓN FORMAL | *"El sistema DEBE desplegar la ficha clínica completa del paciente en un máximo de 2 clics desde la pantalla principal y en un tiempo inferior a 2,0 segundos, bajo las condiciones de autenticación biométrica única ya validada al inicio de turno."* |
| CRITERIO DE VERIFICACIÓN | **Métrica Cuantitativa:** *"Tiempo de renderización < 2,0 segundos; número de clics ≤ 2; tasa de éxito de carga ≥ 99,5%."* **Condición de Prueba:** *"Bajo carga simultánea de 500 usuarios concurrentes, medido con la herramienta JMeter desde la presión de la tecla Enter hasta la visualización completa de los datos."* |

**Ficha N° 2:**
| Campo | Contenido |
|---|---|
| CÓDIGO DE TRAZABILIDAD | RNF-01 |
| NOMBRE DEL REQUISITO | Autenticación biométrica única por turno con bloqueo por inactividad |
| TIPO DE REQUISITO | No Funcional (Seguridad) |
| ACTOR PRINCIPAL | Médico / Administrador del sistema |
| DESCRIPCIÓN FORMAL | *"El sistema DEBE validar la huella dactilar del médico una única vez al inicio de cada turno, y DEBE bloquear automáticamente la sesión tras 5 minutos de inactividad, bajo las condiciones de cumplimiento de la Ley de Protección de Datos Sensibles."* |
| CRITERIO DE VERIFICACIÓN | **Métrica Cuantitativa:** *"Tiempo de validación biométrica < 1,5 segundos; tasa de falsos rechazos < 1%; bloqueo automático exacto a los 300 segundos (± 5 seg) de inactividad."* **Condición de Prueba:** *"Prueba con 100 médicos reales en 3 hospitales, registrando tiempo de autenticación y verificando el bloqueo automático con cronómetro."* |

### 8.6 Fichas defectuosas de la versión 1 (F6) — ejemplos de lo que NO se debe hacer
F6 incluye tres fichas incompletas/erróneas, útiles para identificar errores típicos:
- **REQ-04:** código RNF-04, nombre "Biometría Estricta", tipo "No funcional (Usabilidad)" (clasificación incorrecta: es seguridad). Descripción: *"La Autenticación Única (SSO) con token de sesión firmado al inicio de turno y cifrado de datos locales. Garantiza velocidad (<2s) y seguridad legal"* — **no usa "El sistema DEBE"**. Métrica: *"Tiempo de registro medico de turno velocidad (<2s) y seguridad legal"* — no medible. Condición: *"Prueba de carga con 50 pacientes simultáneos navegando desde distintos hospitales de la red pública, utilizando una red de 10 Mbps"*.
- **REQ-05:** código RNF-05, nombre "Auditoría Blockchain", tipo "No funcional (Usabilidad)". Descripción mezcla ideas: *"El sistema debe desplegar las fichas con firmas digitales. Postergar la IA a Release 2.0 e incluir reportes estadísticos simples"* y luego *"El sistem debe desplegar la ficha clínica bajo las condiciones de un tiempo de respuesta de 2 segundos y un máximo de 2 clics, manteniendo la sesión activa sin bloquear y en tiempos de inactividad superior a 15 minutos bloquear la pestaña."* (error de tipeo "sistem", uso de "debe" minúscula, duplicación con REQ-06).
- **REQ-06:** código RNF-01, nombre "[ Nombre descriptivo]" sin completar, tipo "No funcional (Usabilidad)", actor "Médico de urgencias". Misma descripción que REQ-05 y mismas métricas (*"Tiempo de recarga de la pestaña ≤ 2s. Acceso a la ficha desde el inicio ≤ 2 clics."*) y condición de prueba de 50 pacientes / 10 Mbps.

---

## 9. REGLAS DE REDACCIÓN Y CRITERIOS DE CALIDAD (pauta institucional)

Extraídos de la pauta de cotejo (F3, F5, F6, F7, F9):

1. **Verbos operacionales en modo imperativo:** patrón obligatorio **"El sistema DEBE [verbo]…"** (F12: *"Utilización del patrón obligatorio 'El sistema DEBE [Verbo]…'"*). En las fichas finales se usa además la conjunción **"Y DEBE…"** para encadenar acciones.
2. **Criterios de aceptación con métricas cuantitativas comprobables:** tiempos en segundos, porcentajes, cantidad de clics, carga de usuarios, integridad de datos.
3. **Eliminar adjetivos ambiguos:** no usar *"rápido", "seguro", "fácil"*, ni expresiones no medibles como *"sistema intuitivo"*, *"respuesta rápida"*.
4. **Toda métrica debe llevar aparejada su condición de prueba** (carga, herramienta, red, escenario).
5. **Regla de gobernanza MoSCoW:** Must Have ≤ 50 % del total (4/8 = 50 % aceptado en F3; 3/8 = 37,5 % en F12).
6. **Los 8 requisitos deben clasificarse en las 4 categorías**, ninguna puede quedar sin categoría.
7. **Deben identificarse los conflictos clave entre usabilidad, seguridad y costos**, y registrarse acuerdos que resuelvan las contradicciones.
8. **Deben completarse fichas IEEE 830 para 2 requisitos de prioridad máxima (Must).**

---

## 10. INSTRUMENTOS DE EVALUACIÓN

### 10.1 Pauta de cotejo — evaluación rápida de entregables (8 criterios, F5/F6/F7/F9)

| N° | Criterio de verificación |
|---|---|
| 1 | ¿El equipo identificó los conflictos clave entre usabilidad, seguridad y costos? |
| 2 | ¿Se registraron acuerdos de negociación que resuelven las contradicciones? |
| 3 | ¿Los 8 requisitos fueron clasificados formalmente en las 4 categorías MoSCoW? |
| 4 | ¿La categoría Must Have no supera el 50% del total de requisitos? |
| 5 | ¿Se completaron las fichas IEEE 830 para 2 requisitos de prioridad máxima? |
| 6 | ¿Las descripciones formales utilizan verbos operacionales en modo imperativo? |
| 7 | ¿Los criterios de aceptación incluyen métricas cuantitativas comprobables? |
| 8 | ¿Se eliminaron adjetivos ambiguos como "rápido", "seguro" o "fácil"? |

Columnas de la tabla: `N° | Criterio de Verificación | Cumple (Sí) | No Cumple (No) | Observaciones`.

**Variante de 7 criterios (F12, Tabla 8):** omite el criterio 8 (adjetivos ambiguos) y exige **evidencia** en cada fila ("Estado de Cumplimiento y Evidencia en este Documento"). F12 marca todos como "CUMPLIDO" indicando la sección donde está la evidencia (Sección 3, Sección 4, Sección 5).

**Resumen de cumplimiento del borrador (F3):** 6 conflictos, 7 acuerdos, 4M/2S/1C/2W, Must = 50 %, fichas RF-01 y RNF-01, verbos imperativos Sí, métricas Sí, sin adjetivos ambiguos Sí.

### 10.2 Rúbrica analítica — 20 puntos (4 dimensiones × 5/3/1, F5–F9)

| Criterio / Dimensión | Logrado (5 pts) | Medianamente Logrado (3 pts) | No Logrado (1 pt) |
|---|---|---|---|
| **1. Gestión de Conflictos y Negociación (Pressman Cap. 7)** | Resuelve los conflictos entre los 3 roles de forma equilibrada mediante concesiones mutuas (trade-offs) viables y justificadas | Resuelve parcialmente los conflictos, pero mantiene contradicciones entre la seguridad y la usabilidad | Acepta o rechaza requisitos de forma arbitraria sin evidencia de negociación entre roles |
| **2. Priorización MoSCoW (Sommerville Cap. 7)** | Clasifica coherente y realista los 8 requisitos para un plazo de 6 meses, manteniendo un alcance ejecutable | Clasifica los requisitos, pero sobrecarga la categoría Must Have (>60% de los ítems), arriesgando el plazo | No aplica la metodología MoSCoW o clasifica sin criterio de prioridad de negocio |
| **3. Redacción e Inambigüedad (IEEE 830 / Sommerville Cap. 6)** | Redacta las especificaciones con estructura imperativa estandarizada, eliminando totalmente términos ambiguos | Redacta en formato formal, pero incluye adjetivos no medibles ("sistema intuitivo", "respuesta rápida") | Redacta los requisitos como deseos informales en lenguaje natural sin estructura técnica |
| **4. Criterios de Aceptación y Verificabilidad** | Define métricas cuantitativas, precisas y comprobables (tiempos, %, clics) con su condición de prueba asociada | Define criterios de verificación, pero estos son cualitativos o difíciles de medir en una prueba objetiva | No incluye criterios de verificación o estos son totalmente genéricos |

**Referencias bibliográficas citadas en la rúbrica:** Pressman Cap. 7 (negociación), Sommerville Cap. 7 (priorización/MoSCoW), IEEE 830 / Sommerville Cap. 6 (redacción).

---

## 11. GUION Y PLAN ESTRATÉGICO DE PRESENTACIÓN (F12, Tabla 7)

Presentación de **9 minutos** (la Fase IV habla de 5–10 minutos). Guion cronometrado:

| Tiempo | Sección / Actividad | Rol responsable | Puntos clave a exponer |
|---|---|---|---|
| **0:00 – 1:30 (1,5 min)** | Introducción y Contexto del Proyecto MediRegion | Rol A (Director Financiero) | Presentar el desafío: 6 meses, presupuesto fijo, red de hospitales del Biobío; explicar que la elicitación inicial reveló conflictos críticos que ponían en riesgo el proyecto |
| **1:30 – 4:00 (2,5 min)** | Simulación del Taller de Negociación (Debate en Vivo) | Roles A, B y C | Rol C exige <2 s y offline rural; Rol B advierte riesgos de ciberseguridad y ley de datos; Rol A impone el freno de presupuesto y plazo; mostrar cómo se llegó al consenso del Acta |
| **4:00 – 6:00 (2,0 min)** | Presentación de la Matriz MoSCoW (Gobernanza) | Rol B (Jefe Ciberseguridad) | Explicar por qué Must Have es solo 37,5 % (cumpliendo la regla <50 %); justificar la postergación de Blockchain, IA y biometría por pestaña al Release 2.0 |
| **6:00 – 8:00 (2,0 min)** | Definición Formal IEEE 830 y Criterios Medibles | Rol C (Médico Urgencias) | Proyectar las fichas RF-01 y RNF-01; enfatizar la redacción en verbo imperativo ("El sistema DEBE…") y los criterios medibles (5 seg, 150 usuarios) |
| **8:00 – 9:00 (1,0 min)** | Conclusiones y Verificación de Criterios | Todos los integrantes | Resumir que la ingeniería de requisitos salvó el proyecto de un colapso en desarrollo; cierre profesional invitando a preguntas |

**Estructura de la presentación PPTX (F4):** diapositiva 1 = portada + contexto; diapositivas 2, 3, 4 = roles A, B, C con sus REQ; diapositivas 5 y 6 = acta de negociación y justificación de trade-offs (REQ-01/02/03 y REQ-04/05/06/07/08 respectivamente); diapositiva 7 = matriz MoSCoW; diapositivas 8 y 9 = fichas RNF-04 y RNF-05; diapositiva 10 = cierre (sin contenido extraído).

---

## 12. CASO DE TRANSPORTE REGIONAL (F1) — ESPECIFICACIÓN DE REQUISITOS

Este caso complementa el anterior con la **parte técnica de especificación y verificación**. El sistema valida pagos de pasaje mediante **NFC** a bordo de buses, con cobertura intermitente en el tramo **Coronel / Lota**.

### 12.1 Paso 1: Captura y clasificación de requisitos

**Requisitos funcionales (RF):**

**RF-01: Validación de Pago Móvil NFC a Cargo del Validador**
- Descripción: *"El validador (persona a bordo) procesa el pago del pasaje mediante un lector móvil al acercar a este el teléfono del pasajero con la tecnología NFC activada."*
- Criterio de Aceptación: *"El dispositivo valida la transacción e informa el resultado mediante una señal sonora o visual en ≤ 0,4 segundos (400 ms) en zonas de baja cobertura y en ≤ 0,3 segundos (300 ms) en zonas de cobertura estable. El registro local se guarda en ≤ 0,1 segundos (100 ms)."*

**RF-02: Selección y Manejo de Tarifas Diferenciadas**
- Descripción: *"El validador selecciona o confirma en el dispositivo la tarifa correspondiente al pasajero (Adulto Mayor, Estudiante o Público General)."*
- Criterio de Aceptación: *"La selección de la tarifa responde en ≤ 0,05 segundos (50 ms). El 100% de las transacciones registradas incluye la tarifa cobrada y el ID del validador que procesó el cobro."*

**RF-03: Devolución Automática y Control de Cobros Duplicados**
- Descripción: *"El sistema previene lecturas accidentales consecutivas en el dispositivo del validador y gestiona las devoluciones automáticas de cobros duplicados por intermitencias de la red."*
- Criterio de Aceptación: *"Si se intenta validar el mismo token en ≤ 10 segundos, el equipo muestra la alerta 'Pago ya registrado' en ≤ 0,2 segundos (200 ms), sin efectuar un nuevo cobro. Si la duplicación se debe a una falla de red, la devolución automática se ejecuta en el servidor en ≤ 30 segundos tras recuperar la señal."*

**Tarifas identificadas en la elicitación:** estudiante, adulto mayor y público general.

### 12.2 Paso 2: Modelado con caso de uso formalizado

**CU-01: Validar el Pago del Pasaje mediante NFC por Parte del Validador en una Zona de Cobertura Intermitente**
- **Actor Principal:** Validador (Persona a bordo del bus)
- **Actores Secundarios:** Pasajero, Chofer, Dispositivo POS Móvil, Sistema Central / Pasarela de Pago
- **Propósito:** *"Permitir al validador registrar y cobrar el pasaje del usuario mediante el dispositivo portátil NFC en un tiempo ≤ 0,4 segundos (400 ms), asegurando la continuidad del cobro en sectores sin señal (Coronel / Lota)."*
- **Precondiciones:**
  1. *"El validador (persona) ha iniciado sesión en el dispositivo POS portátil con su ID de operador y tiene cargada la tabla de tarifas."*
  2. *"El pasajero dispone de un teléfono móvil con tecnología NFC habilitada y saldo disponible."*
- **Flujo Principal:**
  1. El pasajero aborda la unidad e indica la tarifa que le corresponde pagar (Estudiante, Adulto Mayor o General).
  2. El validador selecciona la tarifa en la pantalla del dispositivo POS en ≤ 0,05 segundos (50 ms).
  3. El pasajero acerca su teléfono móvil al lector del dispositivo sostenido por el validador (distancia ≤ 4 cm).
  4. El dispositivo lee el token NFC en ≤ 0,15 segundos (150 ms).
  5. El dispositivo procesa el cobro localmente y registra el evento (GPS, fecha, hora, patente, línea y tarifa) en la memoria interna en ≤ 0,1 segundos (100 ms).
  6. El dispositivo emite una señal sonora y una luz verde en un tiempo acumulado ≤ 0,4 segundos (400 ms).
  7. El validador confirma visualmente el cobro y autoriza el ingreso del pasajero.
  8. El dispositivo intenta la transmisión asíncrona al servidor central con un tiempo máximo de espera de 2 segundos.
- **Flujos alternativos y excepciones:**
  - **FA-1: Indisponibilidad de Red Celular (Modo Offline)**
    1a. Si no detecta la red en 2 segundos, el equipo almacena la transacción en la cola local codificada.
    2a. Reintenta la conexión en segundo plano cada 15 segundos sin interrumpir la labor del validador.
    3a. Al recuperar la red, sincroniza el lote completo con el servidor central en ≤ 60 segundos.
  - **FA-2: Intento de Cobro Duplicado por Reintento**
    1b. El pasajero acerca nuevamente el celular en ≤ 10 segundos.
    2b. El dispositivo despliega la alerta *'Pago ya registrado'* en ≤ 0,2 segundos y no realiza un descuento adicional del saldo.
    3b. El validador informa verbalmente al pasajero que el pago ya fue procesado.
  - **FA-3: Fallo de Lectura NFC o Saldo Insuficiente (Pago en Efectivo)**
    1c. El token es inválido o el pasajero no dispone de saldo suficiente.
    2c. El dispositivo emite una luz roja y un tono de error en ≤ 0,2 segundos.
    3c. El validador solicita el pago en efectivo al pasajero, emite el boleto manual y registra el evento en el equipo.

### 12.3 Paso 3: Control de Calidad y Revisión de Requisitos

**Matriz de Verificación de Requisitos — requisitos no funcionales (clasificación según Sommerville):**

| Código | Clasificación (según Sommerville) | Descripción del RNF | Criterio de verificación |
|---|---|---|---|
| **RNF-01** | Del Producto | Operatividad offline del equipo móvil del validador en sectores con señal nula o intermitente (tramo Coronel / Lota) | *"Almacenamiento local de al menos 10.000 transacciones durante hasta 12 horas sin conexión. Inicio de la sincronización en ≤ 5 segundos tras recuperar la red, a una velocidad de ≥ 50 registros/segundo."* |
| **RNF-02** | Del Producto | Tiempo de respuesta del dispositivo de validación portátil en ruta | *"Tiempo de validación ≤ 0,4 segundos (400 ms) en zonas de baja cobertura y ≤ 0,3 segundos (300 ms) en zonas de cobertura estable. Tiempo máximo de espera para la lectura: 1,5 segundos."* |
| **RNF-03** | Organizacional | Sincronización y consistencia de las transacciones entre el equipo del validador, la pasarela bancaria y la aplicación del pasajero | *"Desfase máximo de 60 segundos para reflejar el saldo en la aplicación tras recuperar la red. Conciliación entre el supervisor y el equipo con un 0% de discrepancia en ≤ 300 segundos (5 min) al finalizar el recorrido."* |

**Matriz de verificación de calidad (estado final: todos "Conforme"):**

| Requisito | Criterio de verificación de calidad | Estado |
|---|---|---|
| RF-01 | Validación en ≤ 0,4 s en baja cobertura y ≤ 0,3 s en cobertura estable con registro local en ≤ 0,1 s | Conforme |
| RF-02 | Respuesta a la selección de tarifa en ≤ 0,05 s e identificación del operador y de la tarifa cobrada | Conforme |
| RF-03 | Alerta de cobro duplicado en ≤ 0,2 s y devolución automática en el servidor en ≤ 30 s tras la reconexión | Conforme |
| RNF-01 | Almacenamiento local de 10.000 transacciones durante 12 h y sincronización a ≥ 50 reg/s | Conforme |
| RNF-02 | Tiempo máximo de lectura de 1,5 s y operación fluida en zonas de baja cobertura | Conforme |
| RNF-03 | Actualización del saldo en la aplicación en ≤ 60 s tras recuperar la red y conciliación con 0 % de discrepancia en ≤ 300 s | Conforme |

### 12.4 Resumen de métricas del caso NFC (para memorizar)

| Métrica | Valor |
|---|---|
| Validación (baja cobertura / cobertura estable) | ≤ 400 ms / ≤ 300 ms |
| Registro local | ≤ 100 ms |
| Selección de tarifa | ≤ 50 ms |
| Transacciones con tarifa + ID de validador | 100 % |
| Distancia de lectura NFC | ≤ 4 cm |
| Lectura del token | ≤ 150 ms |
| Alerta "Pago ya registrado" | ≤ 200 ms |
| Ventana de duplicado | ≤ 10 s |
| Devolución automática por falla de red | ≤ 30 s tras recuperar señal |
| Espera máxima para transmisión asíncrona | 2 s |
| Reintento en segundo plano (offline) | cada 15 s |
| Sincronización del lote al recuperar red | ≤ 60 s |
| Almacenamiento local offline | ≥ 10.000 transacciones / hasta 12 h |
| Inicio de sincronización | ≤ 5 s |
| Velocidad de sincronización | ≥ 50 registros/s |
| Tiempo máximo de espera de lectura | 1,5 s |
| Refresco de saldo en app | ≤ 60 s |
| Conciliación supervisor/equipo | 0 % discrepancia en ≤ 300 s (5 min) |

---

## 13. PLANTILLAS Y FORMATOS REUTILIZABLES (resumen)

1. **Acta de negociación:** tabla `Conflicto | Roles enfrentados | Naturaleza` + lista de acuerdos numerados indicando concesión y beneficio.
2. **Acta por requisito (formato F4/F8):** `REQ-XX` → `Conflicto inicial:` → `Acuerdo de negociación:`.
3. **Matriz de conflictos (F12):** `Conflictos Detectados | Requerimientos Involucrados | Análisis de Inviabilidad Técnica / Negocio | Acuerdo de Negociación (Concesión Consensuada)`.
4. **Matriz MoSCoW:** `Categoría | Requisito | Código | Justificación` (F3) o `Categoría MoSCoW | Código & Requerimiento Post-Negociación | Justificación Estratégica / Técnica | Impacto en Release v1.0` (F12). Siempre verificar el porcentaje de Must Have.
5. **Ficha IEEE 830:** código de trazabilidad, nombre, tipo (Funcional/No Funcional), actor principal, descripción formal con "El sistema DEBE…", métrica cuantitativa, condición de prueba.
6. **Caso de uso formalizado:** código, nombre, actor principal, actores secundarios, propósito, precondiciones, flujo principal numerado, flujos alternativos/excepciones numerados con letras (FA-1/1a, FA-2/1b, FA-3/1c).
7. **Matriz de verificación:** `Código | Clasificación (Sommerville) | Descripción del RNF | Criterio de verificación` y `Requisito | Criterio de verificación de calidad | Estado`.
8. **Guion de presentación:** `Tiempo | Sección/Actividad | Rol Responsable | Puntos Clave a Exponer`.

---

## 14. GLOSARIO Y CONCEPTOS CLAVE

- **Elicitación:** proceso de obtención de requisitos mediante observación, documentos y entrevistas con la contraparte.
- **Trade-off:** compensación técnica y funcional; concesión mutua entre roles para resolver un conflicto sin sacrificar lo esencial.
- **MoSCoW:** Must / Should / Could / Won't; técnica de gobernanza de alcance. Regla: Must ≤ 50 %.
- **IEEE 830:** estándar de especificación de requisitos de software; en la asignatura se usa como plantilla de ficha con descripción formal y criterios verificables.
- **Sommerville:** clasificación de requisitos no funcionales en **Del Producto** (rendimiento, operatividad), **Organizacionales** (sincronización/consistencia, procesos) y **Externos** (no aparecen en estos documentos). Cap. 6 = redacción; Cap. 7 = priorización.
- **Pressman Cap. 7:** gestión de conflictos y negociación.
- **SSO (Single Sign-On):** autenticación única al inicio de turno con token de sesión cifrado; evita la reautenticación por pestaña.
- **Audit Log:** registro de auditoría inmutable; alternativa a Blockchain. Incluye firma digital y marca temporal (timestamp); en el borrador se propone hash SHA-256.
- **No repudio / trazabilidad:** justificación legal del registro de auditoría (Ley de Protección de Datos Sensibles, derechos del paciente).
- **p95 (percentil 95):** métrica de rendimiento usada en la ficha RNF-01 (≤ 1,8 s).
- **Streaming adaptativo:** video de 360p a 720p/1080p según ancho de banda (según versión).
- **MVP / Release v1.0:** primer entregable funcional al mes 6; Release v2.0/2.1 para lo postergado.
- **JMeter:** herramienta de prueba de carga citada en la ficha del borrador.

---

## 15. DIFERENCIAS ENTRE VERSIONES — PRECAUCIONES PARA EL EXAMEN

Las versiones no son totalmente consistentes. Si se pregunta por "el resultado final", conviene citar la variante y no mezclarlas:

| Tema | Borrador (F3) | PPTX / v5 / v6 (F4, F8–F11) | Documento base (F12) |
|---|---|---|---|
| Cantidad de conflictos | 6 (C1–C6) | 8 conflictos por REQ | 4 ejes de conflicto |
| Cantidad de acuerdos | 7 | 8 (uno por REQ) | 4 concesiones (una por eje) |
| MoSCoW | 4M / 2S / 1C / 2W = 50 % | 2M / 3S / 1C / 1W | 3M / 2S / 1C / 2W = 37,5 % |
| Must Have | REQ-06, REQ-04', REQ-07, REQ-05' | REQ-04+REQ-06 fusionado, REQ-05 | REQ-06 modificado, REQ-07, REQ-05 modificado |
| Bloqueo por inactividad | **5 minutos** (300 s ± 5 s) | **15 minutos exactos** | 15 minutos (mencionado en fichas de la actividad) |
| Técnica de autenticación | Biométrica única al inicio de turno | SSO con token cifrado/firmado | SSO con token (REQ-06 modificado) |
| Auditoría | hash **SHA-256** + sellado de tiempo | firma digital + timestamp en BD relacional | BD relacional con firmas digitales |
| Calidad de video | 1080p (Could Have) | 360p–1080p seleccionable | 360p–720p HD adaptativo |
| IA de costos | post-atención (Should) | módulo predictivo (Could) | módulo estadístico básico sin IA (Could, v1.1) |
| Farmacia | v2.0 (Won't) | v2.0 (Won't) | v2.0 (Won't) |
| Fichas seleccionadas | RF-01 (historial) y RNF-01 (biometría) | RNF-04 (SSO) y RNF-05 (Audit Log) | RF-01 (sincronización) y RNF-01 (rendimiento) |
| Carga de prueba | 500 usuarios (JMeter) / 100 médicos | 150 usuarios concurrentes LAN / 500 modificaciones en red 10 Mbps | 150 usuarios médicos LAN / 50 atenciones en 3G con 250 ms |

**Otras contradicciones menores:**
- REQ-06 aparece unas veces como "Se mantiene" (F6/F7), otras como "Se fusiona" con REQ-04 (F8/F9/F10/F11), y en F12 como "REQ-06 (Modificado): Acceso Ultrarrápido y Autenticación SSO".
- En F3 labiometría se elimina pero se conserva "autenticación biométrica única al inicio de turno"; en F4/F8 se sustituye por SSO (sin huella).
- En F10/F11 el Won't Have queda sin contenido; en F4/F8/F9 incluye REQ-03.
- F12 afirma 7 criterios de pauta; F5–F9 y F3 afirman 8.
- F12 habla de "métricas cualitativas y cuantitativas probables" en la Fase IV, pero las fichas presentadas son cuantitativas.
- Las fichas de F6 tienen errores deliberados (ver §8.6): no usarlas como modelo.

---

## 16. CHECKLIST FINAL PARA ARMAR LA ENTREGA / ESTUDIAR

- [ ] Contexto mencionado: 6 meses, presupuesto fijo, red de hospitales públicos y centros rurales, Servicio de Salud Regional / Biobío.
- [ ] 3 roles con nombres y enfoques (Negocio y Costos / Riesgo y Normativa / Usabilidad y Operación) y sus 8 REQ textuales.
- [ ] 4 fases de la metodología aplicadas en orden.
- [ ] Conflictos identificados (usabilidad vs. seguridad vs. costo) y acuerdos con "quién concede / quién se beneficia".
- [ ] Los 8 requisitos clasificados en MoSCoW con justificación; Must Have ≤ 50 % y porcentaje calculado (50 % o 37,5 %).
- [ ] 2 fichas IEEE 830 completas con los 6 campos; descripción con "El sistema DEBE… Y DEBE…"; sin adjetivos ambiguos.
- [ ] Cada ficha con métrica cuantitativa + condición de prueba (carga, red, herramienta).
- [ ] Guion de presentación cronometrado con participación de los 3 roles.
- [ ] Para el caso NFC: RF-01/02/03, CU-01 completo con 3 flujos alternativos, RNF-01/02/03 con clasificación Sommerville y matrices en estado "Conforme".

### Preguntas tipo probables
1. ¿Cómo se resuelve el conflicto entre biometría por pestaña y acceso en <2 s / 2 clics? (SSO + token al inicio de turno + bloqueo por inactividad; antes 5 min, en la versión final 15 min).
2. ¿Por qué se descarta Blockchain y se reemplaza por Audit Log? (plazo de 6 meses y presupuesto fijo; se mantiene inmutabilidad con firma digital/timestamp o SHA-256).
3. ¿Qué porcentaje máximo debe tener Must Have y por qué? (≤ 50 % para mantener alcance ejecutable en 6 meses; 3/8 = 37,5 % en el documento base).
4. ¿Cómo se redacta un requisito verificable? ("El sistema DEBE [verbo]… bajo condiciones de…", métrica en segundos/%/clics + condición de prueba).
5. ¿Qué técnicas de elicitación se usaron en el caso de transporte? (observación, revisión documental, entrevistas a operadores de buses y autoridades regionales).
6. ¿Qué sucede al intentar un cobro duplicado en ≤ 10 s? (alerta "Pago ya registrado" en ≤ 200 ms, sin nuevo cobro; si es falla de red, devolución en ≤ 30 s).
7. ¿Cómo se comporta el sistema NFC sin cobertura? (cola local codificada, reintento cada 15 s, sincronización del lote en ≤ 60 s, hasta 10.000 transacciones / 12 h).

---

*Documento elaborado a partir de los 12 archivos de texto listados en §0. Los dos blueprint en PDF (`Software_Requirements_Blueprint.pdf` y `Cybernetic_Requirements_Blueprint.pdf`, este último revisado adicionalmente) no contienen texto extraíble en los archivos del repositorio, por lo que no se les atribuye contenido alguno.*
