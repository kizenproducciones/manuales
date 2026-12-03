# NOTAS DETALLADAS Y ESTRUCTURADAS â€” RAMO "METODOLOGÃAS" (4.Âº SEMESTRE, INGENIERÃA DE SOFTWARE)
## Doctrina de Roger S. Pressman: naturaleza del software, proceso, principios, modelos y prÃ¡cticas

> **PropÃ³sito.** Material de estudio exhaustivo construido a partir de siete archivos de texto extraÃ­dos. Conserva definiciones textuales, modelos, fases, actividades, principios, prÃ¡cticas, cifras, tablas, ejemplos numÃ©ricos, citas y procedimientos. No se pretende un resumen breve: se busca que con estas notas se pueda armar un manual de estudio completo sin volver a abrir los originales.

---

## 0. Alcance, fuentes y criterio de extracciÃ³n

### 0.1 Inventario de fuentes

| CÃ³d. | Archivo | Naturaleza | ExtensiÃ³n | Contenido principal |
|---|---|---|---|---|
| **F1** | `...PRESSMAN1.TXT.txt.txt` | TranscripciÃ³n de video/audio con marcas de tiempo | 62 lÃ­neas | IntroducciÃ³n: "el software ha muerto", definiciÃ³n de software y de ingenierÃ­a de software, ley de las consecuencias inesperadas |
| **F2** | `...PRESSMAN2.TXT.txt.txt` | TranscripciÃ³n de video/audio con marcas de tiempo | 139 lÃ­neas | Naturaleza dual, 4 diferencias con el hardware, 7 dominios, desafÃ­os emergentes, software heredado |
| **F3** | `...PRESSMAN3.TXT.txt.txt` | TranscripciÃ³n de video/audio con marcas de tiempo | 36 lÃ­neas | Naturaleza Ãºnica de las Web Apps: 11 atributos |
| **FA** | `...PRESSMAN-A.TXT.txt.txt` | TranscripciÃ³n de video/audio con marcas de tiempo | 62 lÃ­neas | Principios fundamentales: proceso, prÃ¡ctica, comunicaciÃ³n, planeaciÃ³n, modelado, construcciÃ³n, pruebas, despliegue |
| **FC** | `...PRESSMAN-C.TXT.txt.txt` | TranscripciÃ³n de video/audio con marcas de tiempo | 79 lÃ­neas | El proceso del software: jerarquÃ­a, 5 actividades estructurales, 8 actividades sombrilla, adaptaciÃ³n, prescriptivos vs. Ã¡giles, notas y citas |
| **MI** | `...informe-ingenieria-software.md.txt` | Documento Markdown elaborado (informe pedagÃ³gico, 6 secciones) | 267 lÃ­neas | ReestructuraciÃ³n didÃ¡ctica de F1â€“F3, FA, FC con esquemas ASCII y referencias `[n]` |
| **M2** | `...informe-ingenieria-software-v2.md.txt` | Documento Markdown elaborado ("Manual Completo", 5 unidades, ediciÃ³n modo oscuro, basado en 7.Âª ediciÃ³n) | 328 lÃ­neas | AmplÃ­a con modelos de proceso (cascada, V, incremental, prototipado, espiral, concurrente, XP, Scrum, ASD/DAS, FDD), diseÃ±o, gestiÃ³n, riesgo, estimaciÃ³n, calidad y reingenierÃ­a |

### 0.2 Criterio de lectura y advertencias

1. **F1â€“F3, FA y FC son transcripciones automÃ¡ticas sin puntuaciÃ³n** y con errores de reconocimiento de voz. Se citan fragmentos **literalmente** entre comillas, seÃ±alando cuando el sentido es reconstruible. Ejemplo: `web up` = *Web App*; `Aunque no es razonable esperar una disponibilidad de 100%` se conserva tal cual; `no fallan y necesita repararse` (F2, 17:25) es claramente una errata por *"no falla y no necesita repararse"*.
2. **FA contiene pasajes daÃ±ados** (2:19â€“3:37 y 3:53â€“4:37), donde la transcripciÃ³n se vuelve ininteligible ("todos los prisiones presentados de decisiÃ³n cuando puntos principio pudo escuchar...", "un participante de gÃ©nero y mojado como en temporada"). Se conservan los **principios identificables** por nÃºmero y se marca el daÃ±o; el sentido se completa con MI Â§4.1â€“4.2, que reproduce los mismos principios de forma legible.
3. **MI y M2 son documentos derivados** con numeraciÃ³n de referencia `[n]` que no coincide entre sÃ­ (p. ej., el papel dual es `[62]` en M2 y `[65]` en MI). En estas notas se prioriza el **contenido** y se cita la fuente por cÃ³digo (F1â€¦M2), no el nÃºmero de referencia original.
4. **M2 afirma "siete preguntas" para W5HH pero enumera seis** (M2 Â§5.2). Se consigna la discrepancia y se da la formulaciÃ³n canÃ³nica como ayuda de estudio, marcÃ¡ndola como tal.
5. Se conservan **todas las cifras** que aparecen: 100 / 10 000 usuarios, 80 % / 20 %, 24Ã—365, 1990â€“1995, dÃ©cada de 1960, 1999, < 2 horas, 70 %, siete dominios, cinco actividades, ocho sombrilla, cuatro razones de reingenierÃ­a, cuatro P, cinco pasos de reingenierÃ­a, etc.

---

# PARTE I â€” EXTRACCIÃ“N DETALLADA POR ARCHIVO

## 1. F1 â€” IntroducciÃ³n: el software no ha muerto; definiciÃ³n y estructura de la ingenierÃ­a de software

### 1.1 El diÃ¡logo inicial y la tesis "el software ha muerto"
Un alto ejecutivo de una compaÃ±Ã­a importante de software (descrito como "a la mitad de los 40 con las sienes comenzando a encarecer, esbelto y atlÃ©tico con ojos que penetraban al observador", F1 0:08) afirma: **"el software ha muerto"**. Ante la rÃ©plica de que el mundo se dirige con software, aclara: **"no estÃ¡ muerto, estÃ¡ vivo y en desarrollo"**, pero **"no estÃ¡ muerto al menos como lo conocimos"** (F1 0:26â€“0:43).

El concepto antiguo se resume asÃ­ (F1 0:43â€“0:58):
> "el concepto antiguo del software lo compras lo posee si tu trabajo consiste en administrar lo estÃ¡ llegando a su fin hoy dÃ­a con web 2.0 y la computaciÃ³n ubicua cada vez mÃ¡s fuerte"

Consecuencias descritas:
- Se distribuirÃ¡ por Internet y **"se verÃ¡ exactamente como si estuviera instalado el equipo de cÃ³mputo de cada usuario, pero se encontrarÃ¡ en un servidor remoto"** (F1 1:05).
- **"solo la versiÃ³n mÃ¡s reciente estarÃ¡ en nuestros servidores"**; al hacer un cambio o correcciÃ³n se actualiza funcionalidad y contenido **"a cada usuario todos lo tendrÃ¡n en forma instantÃ¡nea"** (F1 1:21â€“1:29).
- Riesgo gemelo: **"si cometes un error todos lo tendrÃ¡n tambiÃ©n instantÃ¡neamente"** (F1 1:37), lo que obliga a "redoblar esfuerzos para hacer una ingenierÃ­a de software aÃºn mejor" porque **"el mercado se ha acelerado en cada Ã¡rea de aplicaciÃ³n"** (F1 1:45â€“1:58).

### 1.2 DefiniciÃ³n exacta de "software de computadora" (F1 2:05â€“2:23)
Cita textual (sin puntuaciÃ³n en el original):

> "el software de computadora es el producto que construyen los programadores profesionales y al que despuÃ©s le dan mantenimiento durante un largo tiempo incluye programas que se ejecutan en una computadora de cualquier tamaÃ±o y arquitectura contenido que se presenta a medida de que se ejecutan los programas de cÃ³mputo e informaciÃ³n descriptiva tanto en una copia dura como en formatos virtuales que engloban virtualmente a cualesquiera medios electrÃ³nicos"

**Desglose para estudio** (tres componentes):
1. Programas que se ejecutan en computadora de **cualquier tamaÃ±o y arquitectura**.
2. Contenido que se presenta a medida que se ejecutan los programas.
3. InformaciÃ³n descriptiva, en copia dura y en formatos virtuales (cualesquiera medios electrÃ³nicos).

### 1.3 DefiniciÃ³n exacta de "ingenierÃ­a de software" (F1 2:30)
> "la ingenierÃ­a de software estÃ¡ formada por un proceso un conjunto de mÃ©todos prÃ¡cticas y un arreglo de herramientas que permite a los profesionales elaborar software de cÃ³mputo de alta calidad"

**Cuatro componentes canÃ³nicos: PROCESO + MÃ‰TODOS + PRÃCTICAS + HERRAMIENTAS.** El cierre del archivo repite la trÃ­ada simplificada: "la estructura incluye un proceso, un conjunto de mÃ©todos y unas herramientas que llamamos ingenierÃ­a de software" (F1 7:27â€“7:34).

### 1.4 QuiÃ©n lo hace y por quÃ© es importante (F1 2:39â€“3:12)
- Lo hacen los **ingenieros de software**, que elaboran y dan mantenimiento al software; "virtualmente cada persona lo emplea en el mundo industrializado ya sea en forma directa o indirecta".
- "el software es importante porque afecta a casi todos los aspectos de nuestras vidas y ha invadido nuestro comercio, cultura y actividades cotidianas".
- "la ingenierÃ­a de software es importante porque nos permite **construir sistemas complejos en un tiempo razonable y con alta calidad**".

### 1.5 Los pasos: proceso Ã¡gil y adaptable (F1 3:12â€“3:29)
> "el software de computadora se construye del mismo modo que cualquier producto exitoso con la aplicaciÃ³n de un proceso Ã¡gil y adaptable para obtener un resultado de mucha calidad que satisfaga a las necesidades de las personas que usarÃ¡n el producto"

### 1.6 Producto final: dos perspectivas (F1 3:29â€“3:49)
| Perspectiva | Producto final |
|---|---|
| **Ingeniero de software** | "el conjunto de programas, contenido, datos y otros productos terminados que constituyen el software de computadora" |
| **Usuario** | "la informaciÃ³n resultante que de algÃºn modo hace mejor el mundo en el que vive" |

El consejo final del capÃ­tulo: "lea el resto de este libro, seleccione aquellas ideas que sean aplicables al software que usted hace y aplÃ­quelas a su trabajo" (F1 3:49â€“3:57).

### 1.7 La "trilema" rÃ¡pido / bien hecho / barato (F1 4:05â€“4:21)
> "puedes tenerlo rÃ¡pido o bien hecho o barato, escoge dos de estas caracterÃ­sticas"

El interlocutor elige **rÃ¡pido y bien hecho**, y ante la pregunta "Â¿realmente necesitas ingenierÃ­a de software?" responde "ya lo sÃ©", reconociendo que el problema es convencer a "otra generaciÃ³n mÃ¡s de tÃ©cnicos" de que asÃ­ es.

### 1.8 Ley de las consecuencias inesperadas (F1 4:35â€“6:12)
El software es descrito como "un ejemplo magnÃ­fico de la ley de las consecuencias inesperadas". Encuesta de lo que **nadie pudo predecir hace 50 aÃ±os** (lista literal agrupada):

- Que el software se convertirÃ­a en tecnologÃ­a indispensable para **negocios, ciencias e ingenierÃ­a**.
- Que permitirÃ­a la **creaciÃ³n de tecnologÃ­as nuevas**: ingenierÃ­a genÃ©tica, nanotecnologÃ­a.
- La **ampliaciÃ³n de tecnologÃ­as ya existentes**: telecomunicaciones.
- El **cambio radical de tecnologÃ­as antiguas**: la industria de la impresiÃ³n.
- Que serÃ­a la fuerza que impulsarÃ­a la **revoluciÃ³n de las computadoras personales**.
- Que productos de software empaquetados se comprarÃ­an en **supermercados**.
- Que evolucionarÃ­a poco a poco **de producto a servicio**: compaÃ±Ã­as de software sobre pedido proporcionan funcionalidad **justo a tiempo a travÃ©s de un navegador web**.
- Que una compaÃ±Ã­a de software serÃ­a **mÃ¡s grande y tendrÃ­a mÃ¡s influencia que casi todas las empresas de la era industrial**.
- Que una vasta red llamada **Internet** serÃ­a operada con software y cambiarÃ­a todo: investigaciÃ³n en bibliotecas, compra de productos de consumo, discurso polÃ­tico, hÃ¡bitos de encuentro de adultos jÃ³venes y no tan jÃ³venes.
- Que habrÃ­a software **incrustado** en sistemas de transporte, mÃ©dicos, telecomunicaciones, militares, industriales, entretenimiento, mÃ¡quinas de oficina: "la lista es casi infinita".

### 1.9 El mantenimiento como carga dominante (F1 6:12â€“6:29)
> "nadie podÃ­a anticipar que millones programas de computadora tendrÃ­an que ser corregidos adaptados y mejorados a medida que transcurriera el tiempo ni que la carga de ejecutar estas actividades de mantenimiento absorberÃ­a mÃ¡s personas y recursos que todo el trabajo aplicado a la creaciÃ³n de software nuevo"

### 1.10 TecnologÃ­as orientadas a abaratar y acelerar el software (F1 6:36â€“7:19)
- **Dominio especÃ­fico de aplicaciones**: diseÃ±o e implantaciÃ³n de un sitio web.
- **Dominio tecnolÃ³gico**: sistemas orientados a objetos, programaciÃ³n orientada a aspectos.
- **Base amplia**: sistemas operativos como Linux.
- ConclusiÃ³n: **"todavÃ­a falta por desarrollarse una tecnologÃ­a de software que haga todo esto y hay pocas probabilidades de que surja en el futuro"**.
- Cierre Ã©tico: "las personas basan sus trabajos, confort, seguridad, diversiones, decisiones y sus propias vidas en software de computadora, **mÃ¡s vale que estÃ© bien hecho**" (F1 7:19).

---

## 2. F2 â€” Naturaleza del software actual: papel dual, diferencias con el hardware, dominios y heredados

### 2.1 Papel dual del software (F2 0:07â€“1:22)
> "el software tiene un papel dual es un producto y al mismo tiempo es el vehÃ­culo para entregar un producto"

**(A) Como producto.** Brinda el potencial de cÃ³mputo incorporado en el hardware de cÃ³mputo o, mÃ¡s ampliamente, en una red de computadoras a la que se accede por hardware local ("ya sea que resida en un telÃ©fono mÃ³vil, [en el] interior de una computadora central"). Es un **transformador de informaciÃ³n**:

> "produce administra adquiere modifica despliega o transmite informaciÃ³n que puede ser tan simple como un solo bit o tan compleja como una presentaciÃ³n con multimedios generada a partir de datos obtenidos de decenas de fuentes independientes"

**(B) Como vehÃ­culo.** Base para:
- el **control de la computadora**: sistemas operativos;
- la **comunicaciÃ³n de informaciÃ³n**: redes;
- la **creaciÃ³n y control de otros programas**: herramientas y ambientes de software.

> "el software distribuye el producto mÃ¡s importante de nuestro tiempo informaciÃ³n"

Funciones concretas citadas: transforma datos personales y transacciones financieras para hacerlos mÃ¡s Ãºtiles en contexto local; administra informaciÃ³n de negocios para mejorar la competitividad; provee vÃ­a para las redes mundiales de informaciÃ³n (Internet); brinda medios para obtener informaciÃ³n en todas sus formas.

### 2.2 Cambio en el Ãºltimo medio siglo y las preguntas que siguen vigentes (F2 1:31â€“2:51)
Causas de la sofisticaciÃ³n creciente:
- notables mejoras en el funcionamiento del hardware;
- profundos cambios en las arquitecturas de computadora;
- gran incremento en memoria y capacidad de almacenamiento;
- amplia variedad de opciones de entrada/salida exÃ³ticas.

Cuando el sistema tiene Ã©xito, la sofisticaciÃ³n produce resultados deslumbrantes **pero plantea problemas enormes** a quienes deben construirlo. La industria se ha convertido en factor dominante en las economÃ­as industrializadas; **equipos de especialistas** (cada uno centrado en una parte de la tecnologÃ­a) han reemplazado al programador solitario de los primeros tiempos.

**Las cinco preguntas del programador (sigue vigentes hoy):**
1. Â¿Por quÃ© se requiere tanto tiempo para terminar el software?
2. Â¿Por quÃ© son tan altos los costos de desarrollo?
3. Â¿Por quÃ© no podemos detectar todos los errores antes de entregar el software a los clientes?
4. Â¿Por quÃ© dedicamos tanto tiempo y esfuerzo a mantener los programas existentes?
5. Â¿Por quÃ© seguimos con dificultades para medir el avance mientras se desarrolla y mantiene el software?

Estas preguntas "denotan la preocupaciÃ³n sobre el software y la manera en que se desarrolla, preocupaciÃ³n que ha llevado a la adopciÃ³n de la prÃ¡ctica de la ingenierÃ­a del software" (F2 2:51).

### 2.3 DefiniciÃ³n formal de software (F2 3:07â€“3:47)
> "el software es uno instrucciones programas de cÃ³mputo que cuando se ejecutan proporcionan las caracterÃ­sticas funciÃ³n y desempeÃ±o buscados dos estructuras de datos que permiten que los programas manipulen en forma adecuada la informaciÃ³n y tres informaciÃ³n descriptiva tanto en papel como en formas virtuales que describen la operaciÃ³n y uso de los programas"

Los tres elementos numerados por el propio texto:
1. **Instrucciones** (programas) â†’ caracterÃ­sticas, funciÃ³n y desempeÃ±o buscados.
2. **Estructuras de datos** â†’ manipulaciÃ³n adecuada de la informaciÃ³n.
3. **InformaciÃ³n descriptiva** (papel y formas virtuales) â†’ operaciÃ³n y uso de los programas.

Advertencia didÃ¡ctica del propio Pressman: "no hay duda de que podrÃ­an darse definiciones mÃ¡s completas, pero es probable que una definiciÃ³n mÃ¡s formal no mejore de manera apreciable nuestra comprensiÃ³n".

### 2.4 Cuatro caracterÃ­sticas que diferencian al software del hardware (F2 3:55â€“8:32)
El software es **elemento de un sistema lÃ³gico y no de uno fÃ­sico**. Tabla-resumen:

| # | CaracterÃ­stica | Detalle concreto |
|---|---|---|
| 1 | **Se desarrolla o modifica con el intelecto; no se manufactura** | En hardware y software la alta calidad se logra con buen diseÃ±o, pero la manufactura fÃ­sica introduce problemas de calidad que en software no existen o se corrigen fÃ¡cilmente. Ambas dependen de personas, pero la relaciÃ³n entre individuos dedicados y trabajo logrado es "diferente por completo" (cap. 24). Los **costos del software se concentran en la ingenierÃ­a** â†’ los proyectos de software **no pueden administrarse como proyectos de manufactura**. |
| 2 | **No se desgasta, pero sÃ­ se deteriora** | Hardware: curva de tina. Software: curva idealizada y curva real con picos por cambios. Ver Â§2.4.1. |
| 3 | **No hay refacciones** | Hardware desgastado â†’ se sustituye por repacciÃ³n/refacciÃ³n. Toda falla de software indica un error de diseÃ±o o del proceso que tradujo el diseÃ±o a cÃ³digo ejecutable â†’ el mantenimiento (incluidas peticiones de cambio) tiene complejidad "considerablemente mayor" que el del hardware. |
| 4 | **A medida vs. componentes reutilizables** | La ingenierÃ­a tradicional usa miles de componentes estÃ¡ndar (tornillos y circuitos integrados son "sÃ³lo dos de los miles" que usan ingenieros mecÃ¡nicos y elÃ©ctricos). Reutilizar permite concentrarse en lo verdaderamente innovador. En software "apenas ha empezado a hacerse a gran escala". Un componente debe diseÃ±arse e implementarse para usarse en muchos programas: incorpora **datos + procesamiento**. Ejemplo: interfaces grÃ¡ficas con ventanas, menÃºs desplegables y mecanismos de interacciÃ³n; estructuras y procesamiento contenidos en una librerÃ­a de componentes reusables. |

#### 2.4.1 Curvas de tasa de fallas (detalle muy importante para examen)
**Hardware â€” curva de tina (F2 5:00â€“5:38):**
- Tasa relativamente elevada al inicio de la vida, por defectos de diseÃ±o o manufactura;
- los defectos se corrigen y la tasa baja a un **nivel estable**;
- con el tiempo vuelve a subir por efectos acumulativos de **suciedad, vibraciÃ³n, abuso, temperaturas extremas** y otros inconvenientes ambientales â†’ desgaste fÃ­sico.

**Software â€” curva idealizada (figura 2, F2 5:38â€“6:13):**
- No es susceptible a problemas ambientales;
- los defectos ocultos ocasionan tasas elevadas al comienzo, se corrigen y la curva **se aplana**;
- "la curva idealizada es una gran simplificaciÃ³n de los modelos reales de las fallas del software".

**Software â€” curva real (figura 1, F2 6:20â€“6:53):**
- "el software no se desgasta, pero sÃ­ se deteriora";
- durante su vida el software sufre cambios; cada cambio introduce errores â†’ **aumentos sÃºbitos** en la tasa de fallas;
- antes de que la curva vuelva a su tasa original de estado estable, surge otra solicitud de cambio y la dispara otra vez;
- "poco a poco el nivel mÃ­nimo de la tasa de fallas comienza a aumentar: el software se estÃ¡ deteriorando como consecuencia del cambio".

RepresentaciÃ³n ASCII de MI Â§1.2 y M2 Â§1.2 (se conserva la idea, no el arte exacto):

```
 TASA [â–²]
      |  \                 /       \     /^\     /^\   <-- picos por cambios
      |   \               /         \   /   \   /   \
      |    \_____________/           \ /     \_/     \____________________
      +------------------------->     +----------------------------------->
                 TIEMPO                                 TIEMPO
         [CURVA DE TINA]                     [DETERIORO REAL]
         (desgaste hardware)                 (deterioro software)
```

### 2.5 Las siete grandes categorÃ­as / dominios del software (F2 9:06â€“12:58)
Texto: "actualmente hay siete grandes categorÃ­as de software de computadora que plantean retos continuos a los ingenieros de software".

| # | Dominio | DefiniciÃ³n y ejemplos literalmente citados |
|---|---|---|
| 1 | **Software de sistemas** | "conjunto de programas escritos para dar servicio a otros programas". Deterministas: compiladores, editores, herramientas para administrar archivos; "procesa estructuras de informaciÃ³n complejas pero deterministas". Otras aplicaciones: componentes de sistemas operativos, manejadores, software de redes, procesadores de telecomunicaciones, que "procesan sobre todo datos indeterminados". CaracterÃ­sticas: gran interacciÃ³n con el hardware, uso intensivo por usuarios mÃºltiples, operaciÃ³n concurrente que requiere secuenciaciÃ³n de recursos compartidos y administraciÃ³n de proceso sofisticado, estructuras complejas de datos e interfaces externas mÃºltiples. |
| 2 | **Software de aplicaciÃ³n** | "programas aislados que resuelven una necesidad especÃ­fica de negocios"; procesan datos comerciales o tÃ©cnicos para facilitar operaciones de negocios o toma de decisiones administrativas o tÃ©cnicas. AdemÃ¡s del procesamiento convencional, controlan funciones de negocios en tiempo real: **procesamiento de transacciones en punto de venta**, **control de procesos de manufactura en tiempo real**. |
| 3 | **Software de ingenierÃ­a y ciencias** | Caracterizado por "algoritmos de borradores de nÃºmeros" (algoritmos numÃ©ricos). Aplicaciones: de la astronomÃ­a a la vulcanologÃ­a; anÃ¡lisis de tensiones en automÃ³viles; dinÃ¡mica orbital del transbordador espacial; biologÃ­a molecular; manufactura automatizada. Las modernas abandonan los algoritmos numÃ©ricos convencionales: **diseÃ±o asistido por computadora (CAD), simulaciÃ³n de sistemas** y otras aplicaciones interactivas "han comenzado a hacerse en tiempo real e incluso han tomado caracterÃ­sticas del software de sistemas". |
| 4 | **Software incrustado (embedded)** | "reside dentro de un producto y se usa para implementar y controlar caracterÃ­sticas y funciones para el usuario final y para el sistema en sÃ­". Funciones limitadas y particulares: control del tablero de un horno de microondas. Capacidad significativa: funciones digitales en un automÃ³vil â€” control del combustible, tablero de control y sistemas de frenado. |
| 5 | **Software de lÃ­nea de productos** | Proporciona capacidad especÃ­fica para uso de muchos consumidores diferentes. Mercado limitado/particular: control del inventario de productos. Mercados masivos: procesamiento de textos, hojas de cÃ¡lculo, grÃ¡ficas por computadora, multimedios, entretenimiento, administraciÃ³n de base de datos, aplicaciones de finanzas personales o de negocios. |
| 6 | **Aplicaciones web (web apps)** | CategorÃ­a "centrada en redes". En su forma mÃ¡s simple, conjunto de hipertexto vinculados con texto y grÃ¡ficas limitadas. Desde **Web 2.0** evolucionan hacia ambientes de cÃ³mputo sofisticados que no solo proveen caracterÃ­sticas aisladas, funciones de cÃ³mputo y contenido al usuario final, sino que estÃ¡n **integradas con bases de datos corporativas y aplicaciones de negocios**. |
| 7 | **Software de inteligencia artificial** | Usa **algoritmos no numÃ©ricos** para resolver problemas complejos "que no son fÃ¡ciles de tratar computacionalmente o con anÃ¡lisis directo". Aplicaciones: robÃ³tica, sistemas expertos, reconocimiento de patrones, imagen y voz, redes neurales artificiales, demostraciÃ³n de teoremas y juegos. |

Contexto adicional (F2 13:06â€“13:39): hay millones de ingenieros trabajando en proyectos de una o mÃ¡s categorÃ­as; en algunos casos se elaboran sistemas nuevos, pero en muchos otros **se corrigen, adaptan y mejoran aplicaciones ya existentes**; "es raro que una joven ingeniera de software trabaje en un programa de mayor edad que la de ella". Las generaciones pasadas dejaron un legado en cada categorÃ­a; se espera que la generaciÃ³n actual aligere la carga de los futuros ingenieros.

### 2.6 Nuevos desafÃ­os (F2 13:39â€“15:28)
Tres frentes, todos sujetos a la ley de las consecuencias imprevistas:

1. **ComputaciÃ³n en un mundo abierto.** El rÃ¡pido crecimiento de redes inalÃ¡mbricas llevarÃ¡ a computaciÃ³n "verdaderamente ubicua y distribuida". Reto: desarrollar software de sistemas y aplicaciÃ³n que permita a **dispositivos mÃ³viles, computadoras personales y sistemas empresariales comunicarse a travÃ©s de redes enormes**.
2. **ConstrucciÃ³n de redes.** La World Wide Web se estÃ¡ convirtiendo "tanto en un motor de cÃ³mputo como en un proveedor de contenido". Reto: hacer **arquitecturas sencillas** (ej. planeaciÃ³n financiera personal) y aplicaciones sofisticadas que den beneficio a mercados objetivo de usuarios finales.
3. **Mundo fuente abierta.** Tendencia creciente a distribuir cÃ³digo fuente de aplicaciones de sistemas (sistemas operativos, bases de datos, ambientes de desarrollo) para que mucha gente contribuya. Retos: (a) cÃ³digo fuente **autodescriptivo**; (b) tÃ©cnicas para que consumidores y desarrolladores sepan **quÃ© cambios se hicieron y cÃ³mo se manifiestan dentro del software**.

PreparaciÃ³n recomendada: "desarrollar un proceso que sea **Ã¡gil y suficientemente adaptable** para que acepte los cambios profundos en la tecnologÃ­a y las reglas de los negocios que seguramente surgirÃ¡n en la dÃ©cada siguiente" (F2 15:13â€“15:28).

### 2.7 Software heredado (legacy software) (F2 15:28â€“18:21)
- "Cientos de miles de programas de cÃ³mputo caen en uno de los siete dominios amplios de aplicaciÃ³n"; algunos muy nuevos, otros "mÃ¡s viejos, en ciertos casos muy viejos". Han sido centro de atenciÃ³n y preocupaciÃ³n **desde la dÃ©cada de 1960**.

**DefiniciÃ³n citada (Kayani, Fard y colegas, 1999):**
> "los sistemas de software heredado fueron desarrollados hace varias dÃ©cadas y han sido modificados de manera continua para que satisfagan los cambios en los requerimientos de los negocios y plataformas de computaciÃ³n"

La proliferaciÃ³n "es causa de dolores de cabeza para las organizaciones grandes a las que resulta costoso mantenerlos y riesgoso hacerlos evolucionar".

**Liu y colegas:** muchos sistemas heredados "continÃºan siendo un apoyo para las funciones bÃ¡sicas del negocio y son indispensables para este"; se caracterizan por su **longevidad** e **importancia crÃ­tica para el negocio**.

**El problema de calidad (F2 16:42â€“17:08):** en ocasiones aparece mala calidad: diseÃ±os no susceptibles de extenderse, cÃ³digo confuso, documentaciÃ³n mala o inexistente, casos y resultados de pruebas que nunca se archivaron, historia de cambios mal administrada. Aun asÃ­, dan apoyo a funciones bÃ¡sicas y son indispensables.

**Regla del ingeniero (F2 17:08â€“17:25):**
> "la Ãºnica respuesta razonable es hacer nada al menos hasta que el sistema heredado tenga un cambio significativo si el software heredado satisface las necesidades de sus usuarios y corre de manera confiable entonces no falla y no necesita repararse" *(texto corregido de la errata de transcripciÃ³n)*

**Cuatro razones de evoluciÃ³n â†’ reingenierÃ­a obligatoria (F2 17:32â€“17:58):**
1. Adaptarse a **nuevos ambientes del cÃ³mputo y de la tecnologÃ­a**.
2. Mejorarse para implementar **nuevos requerimientos del negocio**.
3. Ampliarse para ser **operable con otros sistemas o bases de datos modernos**.
4. RediseÃ±ar la **arquitectura** para hacerla viable en un **ambiente de red**.

Cuando ocurre cualquiera de estos modos de evoluciÃ³n, "debe hacerse la reingenierÃ­a del sistema heredado para que sea viable en el futuro".

**Meta final (F2 18:06â€“18:21):**
> "desarrollar metodologÃ­as que se basan en el concepto de evoluciÃ³n, es decir, el concepto de que los sistemas de software cambian continuamente, que los nuevos sistemas de software se desarrollan a partir de los antiguos y que todo debe operar entre sÃ­ y cooperar con cada uno de los demÃ¡s"

---

## 3. F3 â€” La naturaleza Ãºnica de las Web Apps

### 3.1 Contexto histÃ³rico (F3 0:09â€“0:55)
- **1990â€“1995:** los sitios web consistÃ­an "en poco mÃ¡s que un conjunto de archivos de hipertexto vinculados que presentaban la informaciÃ³n con el empleo de texto y grÃ¡ficas limitadas".
- El aumento de HTML por medio de herramientas de desarrollo permitiÃ³ a los ingenieros web "brindar capacidad de cÃ³mputo junto con contenido de informaciÃ³n": **nacieron los sistemas y aplicaciones basados en la Web**.
- Hoy son herramientas sofisticadas de cÃ³mputo que no solo proveen funciones aisladas al usuario final, sino que estÃ¡n integradas con bases de datos corporativas y aplicaciones de negocios.

### 3.2 Una mezcla de disciplinas (F3 0:55â€“1:18)
> "las webs son diferentes... involucran una mezcla entre las publicaciones impresas y el desarrollo de software, entre la mercadotecnia y la computaciÃ³n, entre las comunicaciones internas y las relaciones exteriores y entre el arte y la tecnologÃ­a"

### 3.3 Los once atributos de las Web Apps (F3 1:18â€“4:09)
| # | Atributo | DefiniciÃ³n / dato concreto del texto |
|---|---|---|
| 1 | **Uso intensivo de redes** | "reside en una red y debe atender las necesidades de una comunidad diversa de clientes"; la red permite acceso y comunicaciÃ³n mundial o limitados. |
| 2 | **Concurrencia** | "a la web puede acceder un gran nÃºmero de usuarios a la vez"; los patrones de uso entre usuarios finales varÃ­an mucho. |
| 3 | **Carga impredecible** | "el nÃºmero de usuarios de la web cambia en varios Ã³rdenes de magnitud de un dÃ­a a otro: **el lunes tal vez la utilicen 100 personas, el jueves quizÃ¡ 10,000**". |
| 4 | **Rendimiento** | "si un usuario de la web debe esperar demasiado, Ã©l o ella quizÃ¡ decidan irse a otra parte". |
| 5 | **Disponibilidad** | "aunque no es razonable esperar una disponibilidad de 100%, es frecuente que los usuarios de web Apps populares demanden acceso **las 24 horas de los 365 dÃ­as del aÃ±o**"; usuarios en Australia o Asia demandan acceso en horas en que las aplicaciones internas tradicionales en NorteamÃ©rica no estÃ¡n en lÃ­nea por mantenimiento. |
| 6 | **Orientadas a los datos** | FunciÃ³n principal: uso de hipertexto/hipermedios para presentar contenido en forma de texto, grÃ¡ficas, audio y video; ademÃ¡s se usan para acceder a informaciÃ³n en bases de datos que no son parte integral del ambiente basado en Web. |
| 7 | **Contenido sensible** | "la calidad y naturaleza estÃ©tica del contenido constituye un rasgo importante de la calidad de una web". |
| 8 | **EvoluciÃ³n continua** | A diferencia del software de aplicaciÃ³n convencional (que evoluciona en etapas planeadas y separadas cronolÃ³gicamente), las aplicaciones web evolucionan en forma continua; "no es raro que cierto contenido se actualice minuto a minuto... [o] se calcula en cada solicitud". |
| 9 | **Inmediatez** | "es frecuente que las webs tengan plazos de algunos dÃ­as o semanas para llegar al mercado" (aunque la inmediatez es caracterÃ­stica en muchos dominios). |
| 10 | **Seguridad** | Al estar disponibles con acceso a una red, "difÃ­cil o imposible limitar la poblaciÃ³n de usuarios finales que pueden acceder"; deben implementarse medidas estrictas de seguridad **en la infraestructura de apoyo y dentro de la aplicaciÃ³n misma** para proteger contenido sensible y brindar modos seguros de transmisiÃ³n de datos. |
| 11 | **EstÃ©tica** | "parte innegable del atractivo de una web app es su apariencia y percepciÃ³n"; al diseÃ±ar para comercializar o vender productos o ideas, "la estÃ©tica tiene tanto que ver con el Ã©xito como el diseÃ±o tÃ©cnico". |

*(M2 Â§1.5 agrupa estos atributos en 8 categorÃ­as: uso intensivo de redes, concurrencia extrema, carga impredecible, disponibilidad total, inmediatez y evoluciÃ³n continua, estÃ©tica y contenido sensible. Escribe "AestÃ©tica" con error tipogrÃ¡fico.)*

---

## 4. FC â€” El proceso del software

### 4.1 JerarquÃ­a: proceso â†’ actividad â†’ acciÃ³n â†’ tarea (FC 0:08â€“0:57)
Definiciones exactas:

- **Proceso:** "un conjunto de actividades, acciones y tareas que se Ejecutan cuando va a crearse algÃºn producto del trabajo".
- **Actividad:** "Busca lograr un objetivo amplio por ejemplo comunicaciÃ³n con los participantes, y se desarrolla sin importar El dominio de la aplicaciÃ³n, tamaÃ±o del proyecto, complejidad del esfuerzo o grado de rigor con el que se usarÃ¡ la ingenierÃ­a de software".
- **AcciÃ³n:** "diseÃ±o de la arquitectura es un conjunto de tareas que producen un producto importante del trabajo por ejemplo un modelo del diseÃ±o de la arquitectura".
- **Tarea:** "se centra en un objetivo pequeÃ±o pero bien definido por ejemplo realizar una prueba unitaria, que produce un resultado tangible".

**CarÃ¡cter del proceso (FC 0:41â€“1:05):**
> "en el contexto de la ingenierÃ­a de software un proceso no es una prescripciÃ³n rÃ­gida de cÃ³mo elaborar software de cÃ³mputo por el contrario es un enfoque adaptable que permite que las personas que hacen el trabajo, el equipo de software, busquen y elijan el conjunto apropiado de acciones y tareas para el trabajo"

Objetivo permanente: "entregar el software en forma oportuna y en calidad suficiente para satisfacer a quienes patrocinaron su creaciÃ³n y aquellos que lo usarÃ¡n".

La **estructura del proceso** (FC 1:05â€“1:29) se construye con: (a) un nÃºmero pequeÃ±o de **actividades estructurales** aplicables a todos los proyectos sin importar tamaÃ±o o complejidad; y (b) **actividades sombrilla** aplicables a travÃ©s de todo el proceso.

Diagrama jerÃ¡rquico (MI Â§2.1):

```
[PROCESO]   ---> Estructura adaptable para crear productos de trabajo.
  [ACTIVIDAD] ---> Objetivo amplio e independiente del tamaÃ±o (ej. SQA).
    [ACCIÃ“N]   ---> Conjunto de tareas que producen un modelo o diseÃ±o.
      [TAREA]   ---> Objetivo pequeÃ±o y bien definido con un resultado.
```

### 4.2 Las cinco actividades estructurales genÃ©ricas (FC 1:36â€“3:23)

| # | Actividad | DefiniciÃ³n textual / propÃ³sito |
|---|---|---|
| 1 | **ComunicaciÃ³n** | "antes de que comience cualquier trabajo tÃ©cnico tiene importancia crÃ­tica comunicarse y [colaborar] con el cliente y con otros participantes"; se busca "entender los objetivos de los participantes respecto del proyecto y reunir los requerimientos que ayuden a definir las caracterÃ­sticas y funciones del Software". |
| 2 | **PlaneaciÃ³n** | "cualquier viaje complicado necesita un mapa, un proyecto de software es un viaje difÃ­cil y la actividad de planeaciÃ³n crea un mapa que guÃ­a al equipo mientras viaja". El mapa = **plan del proyecto de software**, que "Define el trabajo de ingenierÃ­a de software al describir las tareas tÃ©cnicas por realizar, los riesgos probables, los recursos que se requieren, los productos del trabajo que se obtendrÃ¡n y una programaciÃ³n de las actividades". |
| 3 | **Modelado** | AnalogÃ­a: diseÃ±ador de paisaje, constructor de puentes, ingeniero aeronÃ¡utico, carpintero o arquitecto "trabaja con modelos, crea un bosquejo del objeto por hacer afÃ­n de entender el panorama general: cÃ³mo se verÃ¡ arquitectÃ³nicamente, cÃ³mo ajustan entre sÃ­ las partes constituyentes"; si se requiere, refina el bosquejo con mÃ¡s detalles. "Un ingeniero de software hace lo mismo al crear modelos a fin de entender mejor los requerimientos del software y el diseÃ±o que lo satisfarÃ¡". |
| 4 | **ConstrucciÃ³n** | "combina la generaciÃ³n de cÃ³digo, ya sea manual o automatizada, y las pruebas que se requieren para descubrir errores". |
| 5 | **Despliegue** | "el software como entidad completa o como un incremento parcialmente terminado se entrega al consumidor, que lo evalÃºa y que le da retroalimentaciÃ³n, misma que se basa en dicha evaluaciÃ³n". |

Flujo lineal genÃ©rico (MI Â§2.2): `ComunicaciÃ³n â†’ PlaneaciÃ³n â†’ Modelado â†’ ConstrucciÃ³n â†’ Despliegue`.

Estas cinco actividades se usan tanto en programas pequeÃ±os y sencillos, como en aplicaciones web grandes y en ingenierÃ­a de sistemas enormes y complejos; "los detalles del proceso serÃ¡n distintos en cada caso, pero las actividades estructurales las mismas" (FC 3:23â€“3:31).

### 4.3 IteraciÃ³n e incrementos (FC 3:39â€“4:11)
> "para muchos proyectos de software las actividades estructurales se aplican en forma iterativa a medida que avanza el proyecto, es decir, la comunicaciÃ³n, la planeaciÃ³n, el modelado, la construcciÃ³n y el despliegue se Ejecutan a travÃ©s de cierto nÃºmero de repeticiones del proyecto, cada iteraciÃ³n produce un incremento del software a los participantes, un subconjunto de caracterÃ­sticas y funcionalidades generales del Software, conforme se produce cada incremento el software se hace mÃ¡s y mÃ¡s completo"

Flujo iterativo (MI Â§2.2):

```
[ComunicaciÃ³n] â†’ [PlaneaciÃ³n] â†’ [Modelado]
       â†‘                            â†“
[Despliegue] â†------------- [ConstrucciÃ³n]
       |                            |
       +==> [Incremento completo o parcial] <+
```

### 4.4 Las ocho actividades sombrilla (FC 4:11â€“5:51)
Se aplican "a lo largo de un proyecto de software y ayudan al equipo que lo lleva a cabo a administrar y controlar el avance, la calidad, el cambio y el riesgo".

| # | Actividad sombrilla | FunciÃ³n exacta (FC) |
|---|---|---|
| 1 | **Seguimiento y control del proyecto de software** | "permite que el equipo de software evalÃºe el progreso comparÃ¡ndolo con el plan del proyecto y tome cualquier acciÃ³n necesaria para apegarse a la programaciÃ³n de actividades". |
| 2 | **AdministraciÃ³n del riesgo** | "evalÃºa los riesgos que puedan afectar el resultado del proyecto o la calidad del producto". |
| 3 | **Aseguramiento de la calidad del software (SQA)** | "Define y ejecuta las actividades requeridas para garantizar la calidad del Software". |
| 4 | **Revisiones tÃ©cnicas** | Revisan "los productos del trabajo de la ingenierÃ­a de software a fin de descubrir y eliminar errores antes de que se propaguen a la siguiente actividad". |
| 5 | **MediciÃ³n** | "define, reÃºne mediciones del proceso, proyecto y producto para ayudar al equipo a entregar el Software que satisfaga las necesidades de los participantes"; "puede usarse junto con todas las demÃ¡s actividades estructurales y sombrilla". |
| 6 | **AdministraciÃ³n de la configuraciÃ³n del software (SCM)** | "administra los efectos del cambio a lo largo del proceso del Software". |
| 7 | **AdministraciÃ³n de la reutilizaciÃ³n** | "Define criterios para volver a usar el producto del trabajo, incluso en los componentes del software, y establece mecanismos para obtener componentes reutilizables". |
| 8 | **PreparaciÃ³n y producciÃ³n del producto del trabajo** | "agrupa las actividades requeridas para crear productos del trabajo tales como modelos, documentos, registros, formatos y listas". |

### 4.5 AdaptaciÃ³n del proceso: nueve diferencias entre proyectos (FC 5:51â€“7:03)
El proceso "debe ser Ã¡gil y adaptable al problema, al proyecto, al equipo y a la cultura organizacional; por tanto, un proceso adoptado para un proyecto puede ser significativamente distinto de otro". Diferencias enumeradas:

1. Flujo general de las actividades, acciones y tareas, asÃ­ como sus interdependencias.
2. Grado en que las acciones y tareas estÃ¡n definidas dentro de cada actividad estructural.
3. Grado en que se identifican y requieren los productos del trabajo.
4. Forma en que se aplican las actividades de aseguramiento de la calidad.
5. Manera en que se realizan las actividades de seguimiento y control del proyecto.
6. Grado general de detalle y rigor con que se describe el proceso.
7. Grado con que el cliente y otros participantes se involucran con el proyecto.
8. Nivel de autonomÃ­a que se da al equipo de software.
9. Grado con que se prescriben la organizaciÃ³n y los roles del equipo.

### 4.6 Modelos prescriptivos vs. modelos Ã¡giles (FC 7:03â€“8:12)

**Prescriptivos (capÃ­tulo 2 del libro):** enfatizan la definiciÃ³n, identificaciÃ³n y aplicaciÃ³n detalladas de actividades y tareas del proceso. Objetivos: mejorar la calidad del sistema, desarrollar proyectos mÃ¡s manejables, hacer mÃ¡s predecibles las fechas de entrega y los costos, y guiar a los equipos. Advertencia: "si los modelos prescriptivos se aplican en forma dogmÃ¡tica y sin adaptaciÃ³n pueden incrementar el nivel de burocracia asociada con el desarrollo de sistemas basados en computadora y crear inadvertidamente dificultades para todos los participantes".

**Ãgiles (capÃ­tulo 3):** "Ponen el Ã©nfasis en la agilidad del proyecto y siguen un conjunto de principios que conducen a un enfoque mÃ¡s informal pero no menos efectivo, dicen sus defensores". Se llaman Ã¡giles porque "acentÃºan la maniobrabilidad y la adaptabilidad"; son apropiados para muchos tipos de proyectos y **Ãºtiles en particular cuando se hace ingenierÃ­a sobre aplicaciones web**.

### 4.7 Nota sobre "participante", puntos clave, preguntas y citas (FC 8:12â€“10:01)

**Nota 1 â€” participante / stakeholder:** "cualquier persona que tenga algo que ver en el resultado exitoso del proyecto: gerentes del negocio, usuarios finales, ingenieros de software, personal de apoyo, etcÃ©tera". Chiste del texto: "un participante es una persona que blande una Estaca grande y aguda; si no ves mÃ¡s lejos que los participantes ya sabes dÃ³nde terminarÃ¡ la Estaca". **Nota del traductor:** juego de palabras con *stake* (estaca) y *stakeholder* (quien blande la estaca, participante).

**Puntos clave:**
1. Las actividades sombrilla ocurren a lo largo del proceso de software y se centran sobre todo en la administraciÃ³n, el seguimiento y el control del proyecto.
2. La adaptaciÃ³n del proceso de software es esencial para el Ã©xito del proyecto.

**Preguntas de repaso del propio texto:**
1. Â¿CuÃ¡les son los elementos de un proceso de software?
2. Â¿CuÃ¡les son las cinco actividades estructurales del proceso?
3. Â¿QuÃ© diferencias existen entre los modelos del proceso?
4. Â¿QuÃ© caracteriza a un proceso Ã¡gil?

**Citas recogidas en FC:**
1. "Un proceso define quiÃ©n hace quÃ©, cuÃ¡ndo y cÃ³mo para alcanzar cierto objetivo" â€” *Ever Jacobson, Grady Booch, James Rumbaugh*.
2. Einstein afirmaba que debÃ­a haber una explicaciÃ³n sencilla de la naturaleza porque Dios no es caprichoso ni arbitrario; "al ingeniero de software no lo conforta una fe parecida; gran parte de la complejidad que debe doblegar es de origen arbitrario" â€” *Fred Brooks*.
3. "Siento que una receta es solo un tema que una cocinera inteligente ejecuta con una variaciÃ³n en cada ocasiÃ³n" â€” *Madame [apellido truncado en la transcripciÃ³n]*.

---

## 5. FA â€” Principios fundamentales que guÃ­an la prÃ¡ctica

### 5.1 DefiniciÃ³n (FA 0:19â€“0:34)
> "los principios fundamentales se definen como un conjunto de valores y reglas que sirven como guÃ­a cuando se analiza un problema, se diseÃ±a una soluciÃ³n, se implementa y Ã©sta se prueba y cuando al final se entrega el software a la comunidad de usuarios"

ClasificaciÃ³n:
- **Principios que guÃ­an el proceso** â†’ se aplican "a la estructura y por extensiÃ³n a todo el proceso de software".
- **Principios que guÃ­an la prÃ¡ctica** â†’ el objetivo general de la prÃ¡ctica es **"entregar a tiempo software operativo de alta calidad"**.
- **Principios que guÃ­an cada actividad estructural** (comunicaciÃ³n, planeaciÃ³n, modelado, construcciÃ³n, prueba, despliegue).

MI Â§3 da la misma definiciÃ³n y aÃ±ade que los principios abarcan anÃ¡lisis, diseÃ±o, implementaciÃ³n, pruebas y entrega.

### 5.2 Principios que guÃ­an el proceso (FA 0:42â€“1:21)
| # | Principio | Texto |
|---|---|---|
| 1 | **Ser Ã¡gil** | "todo aspecto del trabajo que se haga debe poner el Ã©nfasis en la economÃ­a de acciÃ³n y mantener el enfoque tÃ©cnico tan sencillo como sea posible y hacer los productos del trabajo que se generan tan concisos como se puedan". |
| 2 | **En cada etapa centrarse en la calidad** | "la condiciÃ³n de salida para toda actividad, acciÃ³n y tarea del proceso debe centrarse en la calidad del producto del trabajo que se ha generado". |

M2 Â§3.1 aÃ±ade dos principios de proceso mÃ¡s (provenientes de la doctrina ampliada del libro, no del video FA):
- **3. Estar listo para adaptar:** "el proceso no es un dogma ni una experiencia religiosa; debe adaptarse en funciÃ³n de las personas, el problema y las restricciones del proyecto".
- **4. Formar un equipo eficaz:** "el objetivo fundamental de todo proceso y prÃ¡ctica tÃ©cnica son las personas; debe fomentarse el respeto mutuo, la confianza y la autoorganizaciÃ³n".

### 5.3 Principios que guÃ­an la prÃ¡ctica (FA 1:28â€“2:18)
Objetivo general: "entregar a tiempo software operativo de alta calidad".

| # | Principio | Texto / explicaciÃ³n |
|---|---|---|
| 1 | **Divide y vencerÃ¡s** | "el anÃ¡lisis y el diseÃ±o siempre deben enfatizar la separaciÃ³n de entidades, un problema grande es mÃ¡s fÃ¡cil de resolver si se divide en un conjunto de elementos". |
| 2 | **Reconocer que la planeaciÃ³n es interactiva** | "para cuando comience el trabajo es muy probable que las cosas hayan cambiado; en consecuencia el plan deberÃ¡ ajustarse para dichos cambios". |

M2 Â§3.2 amplÃ­a la lista de principios de prÃ¡ctica (numeraciÃ³n del propio archivo: 1, 2, 3, 5, 6, 7):
- **1. Divide y vencerÃ¡s** (separaciÃ³n de entidades).
- **2. Entender el uso de la abstracciÃ³n:** "una simplificaciÃ³n de algÃºn elemento complejo de un sistema usada para comunicar significado en niveles macroscÃ³picos"; el diseÃ±o comienza en niveles altos de abstracciÃ³n y los refina sucesivamente en detalles concretos.
- **3. Buscar la coherencia (consistencia):** un contexto familiar â€”nombres coherentes, colocaciÃ³n estandarizada de menÃºs, esquemas de colorâ€” hace el software ergonÃ³mico, legible y fÃ¡cil de usar.
- **5. Mantener el acoplamiento tan bajo como sea posible:** poco acoplamiento con otros mÃ³dulos, fuentes de datos y elementos ambientales reduce propagaciÃ³n de errores y facilita mantenimiento.
- **6. Buscar patrones:** aprovechar el cuerpo de conocimientos acumulado para resolver problemas de diseÃ±o recurrentes en un contexto determinado.
- **7. Representar el problema y su soluciÃ³n desde varias perspectivas:** ver el sistema desde puntos de vista orientados a **datos, funciÃ³n y comportamiento** reduce la probabilidad de omitir requerimientos.

Estrategia de prÃ¡ctica sÃ³lida (M2): `Problema Complejo â†’ [SeparaciÃ³n de Entidades] â†’ AbstracciÃ³n â†’ Patrones de DiseÃ±o â†’ SoluciÃ³n Cohesiva`.

### 5.4 Principios por actividad estructural

#### 5.4.1 ComunicaciÃ³n (FA 2:34â€“3:28; MI Â§4.1 â€” versiÃ³n legible)
| # | Principio | Contenido |
|---|---|---|
| 1 | **Escuchar** | "Centrarse por completo en las palabras del hablante sin apresurarse a preparar respuestas defensivas; si algo es confuso, preguntar de inmediato; evitar interrupciones constantes que desvÃ­en la conversaciÃ³n" (FA: "trate de sentarse las palabras del hablante en lugares dando respuesta a dichas palabras... si algo no estÃ¡ claro preguntÃ©"). |
| 2 | **Prepararse antes de comunicarse** | Dedicar tiempo a investigar y entender el problema o las necesidades del cliente antes de la interacciÃ³n; comprender el vocabulario profesional del interlocutor (FA: "si es necesario haga algunas investigaciones para entender con [el] vocabulario [del] profesiÃ³n [del] interlocutor"). |
| 4 | **La comunicaciÃ³n cara a cara es mejor** | Funciona mejor cuando se complementa con otra representaciÃ³n relevante (pizarrÃ³n, dibujo, objeto) que sirva como centro de la discusiÃ³n. *(FA 3:14 estÃ¡ daÃ±ado: "un participante de gÃ©nero y mojado como en temporada que sirva como centro tiene la discusiÃ³n".)* |
| 8 | **Dibujar cuando algo no estÃ¡ claro** | "La comunicaciÃ³n verbal tiene sus lÃ­mites; con frecuencia se necesita un dibujo cuando las palabras no son suficientes para aclarar una parte del trabajo" (FA 3:20â€“3:28). |

MI Â§4.1 aÃ±ade el marco: "la comunicaciÃ³n define el mapa del proyecto; permite comprender el alcance y los objetivos generales (aunque estos cambien con el tiempo)".

#### 5.4.2 PlaneaciÃ³n (FA 3:28â€“3:55; M2 Â§3.3)
- Los objetivos generales estÃ¡n sujetos al cambio, pero **comprender metas y objetivos es lo primero que hay que hacer para definir un plan** que permita lograrlos.
- **Principio 1: Entender el alcance del proyecto** â€” es imposible trazar el mapa sin comprender el alcance (FA: "es imposible ser el mapa el equipo de software", transcripciÃ³n daÃ±ada).
- **Involucrar a los participantes en la planeaciÃ³n** (M2): clientes y usuarios finales establecen prioridades y restricciones de presupuesto y tiempo; el plan debe **negociarse en conjunto**.

#### 5.4.3 Modelado (FA 3:55â€“4:37; MI Â§4.2; M2 Â§3.3)
- **Principio 7: Elaborar software, no crear modelos.** Al construir modelos se alcanza un **punto de rendimientos decrecientes**: "el esfuerzo requerido para entender por completo el modelo internamente consistente deja de beneficiarse por tener muchas propiedades". MI: "el esfuerzo adicional para hacer que un modelo sea internamente consistente o excesivamente perfecto deja de aportar beneficios reales a la entrega final".
- **Principio 9: Si el modelo no es el correcto, confiar en el instinto.** "A pesar de que se vea bien en el papel hay razones para ser cauteloso; si usted es [un] ingeniero de software experimentado confÃ­e en su instinto" (FA 4:11â€“4:28).
- M2 aÃ±ade: **enunciar un propÃ³sito explÃ­cito para cada modelo** â€” si no comunica informaciÃ³n de valor real para el equipo, no se pierda tiempo en Ã©l; **construir modelos Ãºtiles, no modelos perfectos**.

#### 5.4.4 ConstrucciÃ³n: codificaciÃ³n (FA 4:37â€“5:33; MI Â§4.3.A)
> "la construcciÃ³n integra un ciclo de codificaciÃ³n y pruebas en el que se crea cÃ³digo fuente para cierto componente y este es sometido a pruebas"

Tareas generales antes, durante y despuÃ©s de escribir cÃ³digo:

| Grupo | Contenido |
|---|---|
| **Principios de preparaciÃ³n** | "buscan tener bases para implementar el cÃ³digo; es necesario comprender el problema y usar las herramientas que satisfagan las necesidades del software que se va a elaborar". |
| **Principios de programaciÃ³n** | "es necesario entender la arquitectura de software y mantener una lÃ³gica condicional tan sencilla como sea posible". |

M2 Â§3.4 agrega: entender los principios de diseÃ±o que guiarÃ¡n la lÃ³gica y **usar los estÃ¡ndares locales de codificaciÃ³n**.

#### 5.4.5 Pruebas: definiciÃ³n y cinco principios (FA 5:33â€“6:32; MI Â§4.3.B)
DefiniciÃ³n textual:
> "la prueba es el proceso que ejecuta un programa con el objetivo de encontrar un error... [una prueba exitosa] es la que descubre un error no detectado hasta el momento"

| # | Principio de prueba | Texto exacto / consecuencia |
|---|---|---|
| 1 | **Rastreabilidad** | "todas las pruebas deben poder rastrearse hasta los requerimientos del cliente". |
| 2 | **PlanificaciÃ³n anticipada** | "las pruebas deben planearse mucho antes de que den comienzo [la codificaciÃ³n]". |
| 3 | **Principio de Pareto** | "El 80 por ciento de todos los errores no detectados durante las pruebas se relacionan con el 20% de todos los componentes de programas". Orientar el esfuerzo a los mÃ³dulos mÃ¡s complejos. |
| 4 | **Gradualidad** | "las pruebas deben comenzar en lo pequeÃ±o y avanzar a lo grande" (unitarias â†’ integraciÃ³n â†’ sistema). |
| 5 | **No exhaustividad** | "no son posibles las pruebas exhaustivas" (no se pueden cubrir todas las combinaciones de caminos de ejecuciÃ³n). |

Diagrama de Pareto (MI Â§4.3):

```
+-------|---------------------------+
        v
+-------|---------------------------+
|  +----v-----------------------+   |
|  |            80%             | <-- 80% de todos los fallos
|  |    Errores Acumulados      |   |
```

#### 5.4.6 Despliegue: cinco principios (FA 6:42â€“7:24; MI Â§4.4)
DefiniciÃ³n: "el despliegue ocurre cuando se presenta [al cliente] un incremento de software que incluye la entrega, apoyo y retroalimentaciÃ³n".

| # | Principio | Texto FA / MI |
|---|---|---|
| 1 | **Manejar expectativas** | "debe manejarse las expectativas de los clientes": alinear lo que el usuario espera con las capacidades reales de la versiÃ³n entregada. |
| 2 | **Ensamblar y probar el paquete completo** | "debe ensamblarse y probarse el paquete completo que se entregarÃ¡" (no solo cÃ³digo: documentaciÃ³n e instaladores). |
| 3 | **Establecer rÃ©gimen de apoyo** | "antes de entregar el software debe establecerse un rÃ©gimen de apoyo" (canal de asistencia tÃ©cnica). |
| 4 | **Materiales de aprendizaje** | "se deben proporcionar a los usuarios finales materiales de aprendizaje apropiados" (manuales y guÃ­as). |
| 5 | **Corregir antes de entregar** | FA: "el software defectuoso debe corregirse primero y despuÃ©s de entregarse" *(errata de transcripciÃ³n)*; MI Â§4.4 y M2 Â§3.4 lo aclaran: "el software defectuoso y con errores conocidos debe corregirse primero dentro de la ingenierÃ­a y ser entregado Ãºnicamente despuÃ©s de su depuraciÃ³n; **nunca entregarse con la promesa de repararse en la siguiente versiÃ³n**". |

---

## 6. MI â€” Informe pedagÃ³gico "Principios y Procesos de la IngenierÃ­a de Software"

Estructura en 6 secciones. Aporta esquemas ASCII y una sÃ­ntesis final. Su contenido coincide con F1â€“F3/FA/FC; se registran aquÃ­ los **elementos propios o especialmente Ãºtiles para el manual**:

### 6.1 Estructura del informe
1. La naturaleza dual y las caracterÃ­sticas del software.
2. El proceso de software: definiciÃ³n y estructura.
3. Principios fundamentales.
4. Principios orientados a las actividades estructurales.
5. Casos especiales: heredados y Web Apps.
6. Conclusiones y resumen para el estudiante.

### 6.2 Esquemas que conviene reproducir en el manual

**Doble rol del software (MI Â§1.1):**
```
                      |         EL DOBLE ROL DEL SOFTWARE     |
                 v                                                 v
   |     COMO UN PRODUCTO      |                     |      COMO UN VEHÃCULO     |
   | * Potencial de cÃ³mputo.   |                     | * Control del hardware    |
   | * Transformador de datos. |                     |   (Sistemas Operativos).  |
   | * Produce, modifica,      |                     | * Redes y comunicaciÃ³n.   |
   |   adquiere y transmite    |                     | * Soporte y creaciÃ³n de   |
   |   informaciÃ³n de entrada. |                     |   otras herramientas.     |
```

**JerarquÃ­a del proceso (MI Â§2.1):** ver Â§4.1 de estas notas.
**Flujo iterativo (MI Â§2.2):** ver Â§4.3 de estas notas.
**Pareto 80/20 (MI Â§4.3):** ver Â§5.4.5 de estas notas.

### 6.3 Aportes de redacciÃ³n del informe
- Diferencia hardware/software formulada como "no se desgasta, pero sÃ­ se deteriora" con las dos curvas enfrentadas (MI Â§1.2).
- "Es imperativo asimilar las caracterÃ­sticas lÃ³gicas que diferencian al software de los objetos fÃ­sicos" (MI Â§1.2).
- Las preguntas vigentes del programador se enumeran de forma explÃ­cita (ver Â§2.2 de estas notas).
- ConclusiÃ³n del estudiante (MI Â§6): "la ingenierÃ­a de software no es un conjunto rÃ­gido de recetas dogmÃ¡ticas, sino una disciplina cientÃ­fica y metodolÃ³gica que busca el equilibrio entre la **agilidad de sus procesos** y el **rigor de sus prÃ¡cticas tÃ©cnicas**". Claves: dividir problemas complejos, centrarse obstinadamente en la calidad en cada etapa, mantener comunicaciÃ³n fluida con los participantes y adaptar el proceso al entorno real del proyecto.

---

## 7. M2 â€” Manual completo de ingenierÃ­a de software (5 unidades, 7.Âª ediciÃ³n de Pressman)

### 7.0 Mapa de contenido (M2, "Mapa de contenido y estructura didÃ¡ctica")
1. **Unidad I:** Naturaleza dual, caracterÃ­sticas y clasificaciÃ³n del software (diferencias con hardware, deterioro por cambio, heredados).
2. **Unidad II:** Estructura y dinÃ¡mica del proceso (jerarquÃ­a, 5 actividades, flujos, ingenierÃ­a Ã¡gil).
3. **Unidad III:** Principios fundamentales que guÃ­an la prÃ¡ctica tÃ©cnica.
4. **Unidad IV:** Modelado de requerimientos y diseÃ±o detallado (escenarios, clases, flujo, comportamiento; principios de diseÃ±o, modularidad, cohesiÃ³n).
5. **Unidad V:** GestiÃ³n, estimaciÃ³n, calidad y mantenimiento (4 P, estimaciÃ³n de esfuerzo, riesgos, mÃ©tricas, SQA, pruebas, reingenierÃ­a).

> Nota de configuraciÃ³n del manual: "optimizado con bloques de cÃ³digo, citas de alto contraste y grÃ¡ficos estructurados en ASCII/Unicode que simulan terminales oscuras... Cada postulado conceptual estÃ¡ estrictamente trazado y referenciado a la doctrina de Roger S. Pressman".

### 7.1 Unidad I â€” Naturaleza dual, caracterÃ­sticas y clasificaciÃ³n
Ya cubierta en Â§Â§2â€“3 de estas notas. Puntos que M2 enfatiza:
- "El software no es meramente un programa de cÃ³mputo; en la actualidad posee un **papel dual** que lo define como un catalizador tecnolÃ³gico global".
- "El software es un elemento de **sistema lÃ³gico** y no de uno fÃ­sico. Esta naturaleza abstracta genera diferencias insalvables con cualquier producto fÃ­sico o manufacturado".
- GrÃ¡fico de tasas de falla con picos por modificaciÃ³n: ver Â§2.4.1.
- Regla del heredado: "Si el software heredado funciona de manera confiable, satisface al usuario y no requiere cambios significativos, **la Ãºnica respuesta razonable es no hacer nada**".
- Atributos Web Apps resumidos en 8 categorÃ­as (ver Â§3.3).

### 7.2 Unidad II â€” Estructura y dinÃ¡mica del proceso

**Flujos comparados (M2 Â§2.4):**
```
[LINEAL]     ---> [Com] ---> [Plan] ---> [Mod] ---> [Const] ---> [Despl]

[ITERATIVO]  ---> [Com] <---> [Plan] ---> [Mod] <---> [Const] ---> [Despl]
                    ^                                               |
                    +------------------ Retorno --------------------+

[EVOLUTIVO]  ---> Se ejecuta en espirales continuas; cada revoluciÃ³n produce
                  una versiÃ³n mÃ¡s completa del software.
```

#### 7.2.1 Modelos prescriptivos (M2 Â§2.4.A)
CaracterÃ­stica comÃºn: "enfatizan el orden, la consistencia, la identificaciÃ³n exhaustiva de tareas y la generaciÃ³n de productos de trabajo formales".

| Modelo | DefiniciÃ³n (M2) |
|---|---|
| **Cascada** | "Flujo lineal y secuencial estructurado; asume que todos los requerimientos son estables y conocidos desde el principio". |
| **Modelo en V** | "Variante de la cascada que asocia de forma directa cada fase de desarrollo con una fase de prueba correspondiente, enfatizando la verificaciÃ³n y validaciÃ³n temprana". |
| **Incremental** | "Entrega el software en avances progresivos (incrementos), donde cada incremento aÃ±ade una funcionalidad completa y operativa de valor de negocios para el cliente". |
| **ConstrucciÃ³n de prototipos** | "Ideal cuando el cliente posee metas generales pero no requerimientos detallados; permite al usuario evaluar un prototipo para solidificar requerimientos antes del diseÃ±o". |
| **Espiral** | "Enfoque cÃ­clico que evalÃºa rigurosamente el riesgo en cada revoluciÃ³n antes de avanzar a una versiÃ³n evolutiva mÃ¡s completa del software". |
| **Concurrente** | "Representa las actividades del proceso como estados que ocurren de manera simultÃ¡nea en diferentes fases de desarrollo (ej. en desarrollo, en revisiÃ³n, en espera de cambios)". |

#### 7.2.2 Modelos de proceso Ã¡giles (M2 Â§2.4.B)
CarÃ¡cter comÃºn: "ponen el Ã©nfasis en la maniobrabilidad del proyecto, la adaptabilidad al cambio y la reducciÃ³n de la burocracia".

| Modelo | PrÃ¡cticas y valores (M2) |
|---|---|
| **ProgramaciÃ³n Extrema (XP)** | Valores: **simplicidad, comunicaciÃ³n, retroalimentaciÃ³n y respeto**. PrÃ¡cticas: **historias de usuario**, **tarjetas CRC** para modelar, **programaciÃ³n por parejas**, **refactorizaciÃ³n de cÃ³digo** y **diseÃ±o de pruebas de aceptaciÃ³n antes de escribir el cÃ³digo**. |
| **Scrum** | Equipos **autoorganizados**; trabajo dividido en bloques de tiempo (**Sprints**) para entregar **incrementos de software operativos** a partir de una **lista priorizada de requerimientos (Product Backlog)**. |
| **Desarrollo Adaptativo de Software (DAS / ASD)** | "Enfatiza la **especulaciÃ³n**, la **colaboraciÃ³n** y el **aprendizaje continuo** de los errores y Ã©xitos como la clave para los requerimientos emergentes". |
| **Desarrollo Impulsado por las CaracterÃ­sticas (FDD/DIC)** | "Descompone el problema en una lista de caracterÃ­sticas especÃ­ficas que representan valor directo para el negocio". |

### 7.3 Unidad III â€” Principios fundamentales

**Principios de proceso (4):** ser Ã¡gil; centrarse en la calidad en cada etapa; estar listo para adaptar; formar un equipo eficaz (detalle en Â§5.2 de estas notas).

**Principios de prÃ¡ctica (M2 enumera 1, 2, 3, 5, 6, 7):** divide y vencerÃ¡s; entender el uso de la abstracciÃ³n; buscar coherencia; mantener acoplamiento bajo; buscar patrones; representar el problema desde varias perspectivas (detalle en Â§5.3).

**ComunicaciÃ³n, planeaciÃ³n y modelado (M2 Â§3.3):**
- PreparaciÃ³n previa a la comunicaciÃ³n: investigar, entender el vocabulario del negocio, preparar agenda formal.
- Involucrar participantes en la planeaciÃ³n: prioridades y restricciones de presupuesto/tiempo negociadas.
- PropÃ³sito explÃ­cito para cada modelo.
- Modelos Ãºtiles, no perfectos (rendimientos decrecientes).
- Confiar en el instinto profesional.

**ConstrucciÃ³n y despliegue (M2 Â§3.4):** ver Â§5.4.4â€“5.4.6. En particular, la **regla del despliegue**: "El software con fallos conocidos debe corregirse primero dentro de la ingenierÃ­a y **nunca entregarse con la promesa de repararse en la siguiente versiÃ³n**".

### 7.4 Unidad IV â€” Modelado de requerimientos y diseÃ±o detallado

> "El modelado del anÃ¡lisis de requerimientos es un puente tÃ©cnico que une la descripciÃ³n inicial del sistema con el modelo de diseÃ±o detallado necesario para la construcciÃ³n".

#### 7.4.1 TraducciÃ³n del modelo al diseÃ±o (tabla literal de M2 Â§4)
| Modelo de requerimientos | â†’ Modelo de diseÃ±o |
|---|---|
| Basado en escenarios (casos de uso) | DiseÃ±o de la interfaz |
| Basado en clases (diagramas UML) | DiseÃ±o de clases/datos |
| Orientado al flujo (DFD / PSPEC) | DiseÃ±o arquitectÃ³nico |
| Comportamiento (estados / secuencias) | DiseÃ±o de componentes |

#### 7.4.2 Dos filosofÃ­as de modelado (M2 Â§4.1)
| Enfoque | CaracterÃ­sticas |
|---|---|
| **AnÃ¡lisis estructurado** | "Considera que los datos y los procesos que los transforman son entidades separadas". Objetos de datos â†’ **diagramas entidad-relaciÃ³n (DER)**; procesos â†’ **diagramas de flujo de datos (DFD)**. |
| **AnÃ¡lisis orientado a objetos** | "Se centra en definir las clases, sus atributos, comportamientos y la manera en la que colaboran entre sÃ­". NotaciÃ³n **UML**: casos de uso, diagramas de clase, diagramas de secuencia y diagramas de estado. |

#### 7.4.3 Cuatro dimensiones del modelado de requerimientos (M2 Â§4.2)
1. **Basado en escenarios:** perspectiva del usuario final; casos de uso informales y formales, diagramas de actividades y **diagramas de canales (swimlane)** que dividen responsabilidades de acciones entre clases o actores.
2. **De datos (estructura de informaciÃ³n):** objetos de datos, sus atributos y la **cardinalidad y modalidad** de sus relaciones, mediante DER.
3. **Basado en clases:** objetos, operaciones (mÃ©todos) y colaboraciones; **tarjetas clase-responsabilidad-colaborador (CRC)**, diagramas de colaboraciÃ³n y **paquetes de anÃ¡lisis** para categorizar clases en sistemas grandes.
4. **De comportamiento:** dinÃ¡mica del sistema como funciÃ³n de **eventos y tiempo**; diagramas de **estado** y de **secuencia** (paso de mensajes entre objetos).

#### 7.4.4 Conceptos fundamentales del diseÃ±o (M2 Â§4.3) â€” siete conceptos
| Concepto | DefiniciÃ³n de M2 |
|---|---|
| **AbstracciÃ³n** | "Permite concentrarse en lo esencial de la soluciÃ³n sin perderse en detalles de bajo nivel"; hay abstracciones de **datos** y de **procedimiento**. |
| **Arquitectura** | "Estructura general del software: cÃ³mo se organizan los componentes, las relaciones entre ellos y las propiedades que los conectan". |
| **Patrones** | "Soluciones comprobadas para problemas de diseÃ±o recurrentes aplicadas dentro de un contexto y sistema de fuerzas determinado". |
| **Modularidad** | "Dividir el software en componentes direccionables individualmente". **El coste total de desarrollo disminuye conforme aumenta el nÃºmero de mÃ³dulos, pero el costo de integraciÃ³n sube**; el diseÃ±o busca el **balance de coste Ã³ptimo**. |
| **Ocultamiento de informaciÃ³n** | DiseÃ±ar mÃ³dulos de modo que detalles algorÃ­tmicos y estructuras de datos internas sean inaccesibles para otros componentes; comunicaciÃ³n **exclusivamente a travÃ©s de interfaces controladas**. |
| **Independencia funcional** | "El criterio de oro de la modularidad efectiva": **cohesiÃ³n** = grado en que un componente se concentra en una sola funciÃ³n (se busca **alta cohesiÃ³n**); **acoplamiento** = grado de conexiÃ³n con otros mÃ³dulos y el mundo exterior (se busca **bajo acoplamiento** para evitar propagaciÃ³n de errores). |
| **Aspectos (preocupaciones de interferencia)** | Requerimientos que abarcan todo el sistema (seguridad, validaciÃ³n de accesos) y no pueden dividirse de forma aislada en mÃ³dulos convencionales; el diseÃ±o moderno debe identificarlos e implementarlos de manera controlada. |

### 7.5 Unidad V â€” GestiÃ³n, estimaciÃ³n, calidad y mantenimiento

#### 7.5.1 Las 4 P del espectro administrativo (M2 Â§5.1)
| P | Contenido |
|---|---|
| **Personal** | "El factor humano es el elemento mÃ¡s influyente en la calidad de los sistemas". El **People-CMM** guÃ­a a las organizaciones a madurar sus procesos para **atraer, motivar y conservar personal calificado**. |
| **Producto** | Antes de cualquier plan tÃ©cnico, definir con claridad el **alcance**, lÃ­mites, restricciones y **soluciones alternativas**. |
| **Proceso** | "Marco conceptual genÃ©rico que proporciona el esqueleto y las actividades del ciclo de vida adaptable al problema y al equipo". |
| **Proyecto** | "PlanificaciÃ³n, monitoreo, control y coordinaciÃ³n de las actividades humanas y tÃ©cnicas para garantizar la entrega oportuna". |

#### 7.5.2 Principio W5HH de Barry Boehm (M2 Â§5.2)
El archivo dice: "siete preguntas clave que sirven para estructurar y organizar cualquier proyecto de software", y lista:

1. *Why is the system being developed?* â€” Â¿Por quÃ© se desarrolla el sistema?
2. *What will be done, by when?* â€” Â¿QuÃ© se harÃ¡ y para cuÃ¡ndo? (agrupa What y When)
3. *Who is responsible for a function?* â€” Â¿QuiÃ©n es responsable de cada funciÃ³n?
4. *Where are they organizationally located?* â€” Â¿DÃ³nde estÃ¡n ubicados organizativamente?
5. *How will the job be done technically and managerially?* â€” Â¿CÃ³mo se harÃ¡ el trabajo tÃ©cnica y administrativamente?
6. *How much of each resource is needed?* â€” Â¿QuÃ© cantidad de cada recurso se requiere?

**Nota de estudio (discrepancia):** al ser W5HH = Why / What / When / Who / Where / How / How much, la formulaciÃ³n canÃ³nica tiene **siete** preguntas; el archivo las reduce a seis al combinar *What* y *When* en un solo Ã­tem. Conviene memorizar la versiÃ³n canÃ³nica de siete para examen.

#### 7.5.3 GestiÃ³n y control de riesgos â€” Plan RMMM (M2 Â§5.3)
**Proceso:**
1. **IdentificaciÃ³n de riesgos:** riesgos de **proyecto, tÃ©cnicos, comerciales y de producto** mediante listas de control especÃ­ficas.
2. **ProyecciÃ³n de riesgos:** evaluar **probabilidad de ocurrencia** e **impacto en el proyecto**, que se clasifica como **catastrÃ³fico, crÃ­tico, marginal o despreciable**.
3. **ExposiciÃ³n al riesgo (ER):** fÃ³rmula

   $$ER = P \times C$$

   donde $P$ = probabilidad de ocurrencia del riesgo y $C$ = costo real del impacto (en dinero o tiempo).

4. **Plan RMMM** = *Risk Mitigation, Monitoring and Management* (MitigaciÃ³n, Monitoreo y Manejo):
   - **MitigaciÃ³n:** pasos preventivos para evitar de raÃ­z que ocurra el riesgo.
   - **Monitoreo:** seguimiento constante de indicadores para detectar si el riesgo se vuelve mÃ¡s probable.
   - **Manejo / contingencia:** lÃ³gica y acciones tÃ©cnicas preestablecidas que se activan mediante un **disparador** si el riesgo ocurre, para mitigar el impacto.

**Ejemplo concreto (hoja de informaciÃ³n de riesgo, M2 Â§5.3):**
```
ID: R01-V3   | PROB: 70% | IMPACTO: CrÃ­tico | FECHA: 28/08/2026
DESCRIPCIÃ“N: Retraso en especificaciÃ³n de componentes reusables.
MITIGACIÃ“N:  Uso de interfaces estandarizadas y diseÃ±o de stubs.
DISPARADOR:  La tarea no aprueba la revisiÃ³n tÃ©cnica al final de Sem 3.
```
*(Con ER = P Ã— C, este riesgo tiene P = 0,70; el archivo no da el valor monetario de C, por lo que ER queda expresado como 0,70 Ã— C.)*

#### 7.5.4 EstimaciÃ³n de esfuerzo y calendario (M2 Â§5.4)
- **Puntos de FunciÃ³n (PF):** mÃ©trica indirecta de tamaÃ±o basada en cinco tipos: **entradas externas (EE), salidas externas (SE), consultas externas (CE), archivos lÃ³gicos internos (ALI) y archivos de interfaz externos (AIE)**, ponderados por un **factor de ajuste de valor (FAV)**.
- **CalendarizaciÃ³n:** asignaciÃ³n de esfuerzo y tareas en el tiempo; **grÃ¡fico de Gantt** y tablas de proyecto con inicio y tÃ©rmino planeado de cada tarea y **hitos** (p. ej., conclusiÃ³n exitosa de una revisiÃ³n tÃ©cnica).
- **AnÃ¡lisis de Valor Ganado (AVG / EVM):** monitoreo cuantitativo con tres variables:
  | Variable | Significado |
  |---|---|
  | **CPTC** (Costo Presupuestado del Trabajo Calendarizado) | esfuerzo planeado asignado a cada tarea en el tiempo *t*. |
  | **CPTR** (Costo Presupuestado del Trabajo Realizado) | valor de las tareas completadas exitosamente hasta *t*. |
  | **CRTR** (Costo Real del Trabajo Realizado) | esfuerzo real acumulado consumido hasta *t*. |
  
  Ãndices de control:
  - **IRC = CPTR / CPTC** â†’ indica si se va adelantado o retrasado en tiempo.
  - **IRCS = CPTR / CRTR** â†’ indica si se estÃ¡ dentro o fuera del presupuesto.

#### 7.5.5 Control de calidad y revisiones tÃ©cnicas formales (M2 Â§5.5)
- **SQA:** actividad sombrilla de alta prioridad tÃ©cnica que "diseÃ±a, audita e impone estÃ¡ndares de calidad en todo el ciclo de vida del proyecto".
- **FTR (Revisiones TÃ©cnicas Formales):** actividades de control de calidad para descubrir errores lÃ³gicos, funcionales o sintÃ¡cticos en los productos de trabajo antes de que se propaguen.
- **Puntos clave de la FTR:** se centran en **una parte pequeÃ±a** del producto de trabajo; requieren **preparaciÃ³n previa** de los revisores; **duran menos de dos horas**; el resultado se consolida en una **lista de pendientes** y un **informe tÃ©cnico**.

#### 7.5.6 Mantenimiento y reingenierÃ­a (M2 Â§5.6)
- **BPR (ReingenierÃ­a de Procesos de Empresa):** actividad de negocios e ingenierÃ­a de alto nivel para **redefinir, simplificar y automatizar** flujos de trabajo organizacionales y mejorar la competitividad.
- **Proceso de reingenierÃ­a de software â€” 5 pasos (cÃ­clico):**
  1. **AnÃ¡lisis de inventario:** identificar aplicaciones con mayor criticidad o problemas de mantenimiento.
  2. **ReestructuraciÃ³n de documentos:** organizar y actualizar de manera consistente la documentaciÃ³n tÃ©cnica.
  3. **IngenierÃ­a inversa:** analizar el cÃ³digo "sucio" o no documentado para extraer abstracciones **lÃ³gicas, de datos, de procesamiento e interfaces**.
  4. **ReestructuraciÃ³n de cÃ³digo y datos:** transformar cÃ³digo no estructurado o bases de datos relacionales rÃ­gidas en lÃ³gica de programaciÃ³n estructurada o bases de datos orientadas a objetos.
  5. **IngenierÃ­a hacia adelante:** usar el diseÃ±o extraÃ­do para volver a implementar el software con alta calidad, facilidad de mantenimiento y nueva funcionalidad requerida por el negocio.

---

# PARTE II â€” SÃNTESIS TRANSVERSAL PARA EL MANUAL DE ESTUDIO

## 8. Tablas maestras

### 8.1 Modelos de proceso (ficha rÃ¡pida)

| Modelo | Tipo | Idea central | CuÃ¡ndo conviene / riesgo |
|---|---|---|---|
| **Cascada** | Prescriptivo | Flujo lineal secuencial; requisitos estables y conocidos desde el inicio | RÃ­gido ante cambios |
| **Modelo en V** | Prescriptivo | Cascada con fase de prueba apareada a cada fase de desarrollo; verificaciÃ³n y validaciÃ³n tempranas | Ã‰nfasis en calidad temprana |
| **Incremental** | Prescriptivo / evolutivo | Entregas progresivas; cada incremento aÃ±ade funcionalidad operativa de valor de negocio | Requiere planes de versiÃ³n |
| **Prototipado** | Prescriptivo | Cliente tiene metas generales sin requisitos detallados; prototipo para solidificarlos antes del diseÃ±o | Riesgo de confundir prototipo con producto |
| **Espiral** | Prescriptivo / evolutivo | CÃ­clico; evalÃºa riesgos en cada revoluciÃ³n antes de avanzar | Adecuado para proyectos de alto riesgo |
| **Concurrente** | Prescriptivo | Actividades como estados simultÃ¡neos (en desarrollo, en revisiÃ³n, en espera de cambios) | Complejidad de coordinaciÃ³n |
| **XP** | Ãgil | Valores: simplicidad, comunicaciÃ³n, retroalimentaciÃ³n, respeto; historias, CRC, parejas, refactorizaciÃ³n, pruebas de aceptaciÃ³n | Equipos pequeÃ±os, cambio frecuente |
| **Scrum** | Ãgil | Equipos autoorganizados, Sprints, incrementos operativos, Product Backlog priorizado | Muy usado en Web Apps |
| **ASD / DAS** | Ãgil | EspeculaciÃ³n, colaboraciÃ³n, aprendizaje de errores y Ã©xitos; requisitos emergentes | Incertidumbre alta |
| **FDD** | Ãgil | DescomposiciÃ³n en caracterÃ­sticas con valor directo para el negocio | Orientado a entrega por funcionalidad |

> Regla transversal de FC: los modelos prescriptivos buscan calidad, manejabilidad, predictibilidad de fechas y costos, pero **si se aplican dogmÃ¡ticamente aumentan la burocracia**; los Ã¡giles acentÃºan maniobrabilidad y adaptabilidad y son especialmente Ãºtiles en aplicaciones web.

### 8.2 Principios maestros (checklist de examen)

| Ãmbito | Principios |
|---|---|
| **Proceso** | 1. Ser Ã¡gil (economÃ­a de acciÃ³n, simplicidad, concisiÃ³n). 2. Calidad en cada etapa (condiciÃ³n de salida). 3. Estar listo para adaptar (no dogma). 4. Formar un equipo eficaz (personas, respeto, confianza, autoorganizaciÃ³n). |
| **PrÃ¡ctica** | 1. Divide y vencerÃ¡s. 2. PlaneaciÃ³n interactiva/iterativa. 3. AbstracciÃ³n. 4. Coherencia/consistencia. 5. Bajo acoplamiento. 6. Buscar patrones. 7. MÃºltiples perspectivas (datos, funciÃ³n, comportamiento). |
| **ComunicaciÃ³n** | 1. Escuchar. 2. Prepararse antes de comunicarse. 4. Cara a cara con representaciones de apoyo. 8. Dibujar si algo no estÃ¡ claro. |
| **PlaneaciÃ³n** | Entender el alcance; comprender metas/objetivos antes de planear; involucrar a los participantes; negociar prioridades y restricciones. |
| **Modelado** | 7. Elaborar software, no modelos (rendimientos decrecientes). 9. Si algo no estÃ¡ claro, confiar en el instinto. PropÃ³sito explÃ­cito por modelo; modelos Ãºtiles, no perfectos. |
| **CodificaciÃ³n** | PreparaciÃ³n (entender problema + herramientas); programaciÃ³n (entender arquitectura + lÃ³gica condicional simple); estÃ¡ndares locales. |
| **Pruebas** | 1. Rastreabilidad a requerimientos. 2. Planear antes de codificar. 3. Pareto 80/20. 4. De lo pequeÃ±o a lo grande. 5. No exhaustividad. |
| **Despliegue** | 1. Manejar expectativas. 2. Ensamblar y probar paquete completo. 3. RÃ©gimen de apoyo. 4. Materiales de aprendizaje. 5. Corregir defectos conocidos antes de entregar. |

### 8.3 Todas las cifras y datos concretos

| Dato | Valor | Fuente |
|---|---|---|
| Dominios de aplicaciÃ³n del software | **7** | F2 |
| Actividades estructurales genÃ©ricas | **5** (comunicaciÃ³n, planeaciÃ³n, modelado, construcciÃ³n, despliegue) | FC |
| Actividades sombrilla | **8** | FC |
| Diferencias de adaptaciÃ³n del proceso | **9** | FC |
| CaracterÃ­sticas que diferencian software de hardware | **4** | F2 |
| Diferencia de fallas de hardware/software | Curva de tina vs. curva real con picos y deterioro | F2 |
| Usuarios web, ejemplo de carga impredecible | **100 (lunes) â†’ 10 000 (jueves)**, "varios Ã³rdenes de magnitud" | F3 |
| Disponibilidad demandada por Web Apps | **24 horas Ã— 365 dÃ­as** (100 % no razonable, pero exigido) | F3 |
| Historia de las Web Apps | **1990â€“1995** (hipertexto); luego Web 2.0 | F3 |
| Principio de Pareto en pruebas | **80 % de errores en 20 % de componentes** | FA, MI, M2 |
| Heredado: preocupaciÃ³n desde | **dÃ©cada de 1960** | F2 |
| DefiniciÃ³n de heredado citada | **Kayani, Fard y cols. (1999)** | F2 |
| Razones de reingenierÃ­a de heredados | **4** | F2, M2 |
| Atributos de Web Apps | **11 en F3** (8 agrupados en M2) | F3, M2 |
| Principios de prueba | **5** | FA |
| Principios de despliegue | **5** | FA |
| DuraciÃ³n de una FTR | **menos de 2 horas** | M2 |
| Ejemplo de riesgo | **ID R01-V3, P = 70 %, impacto CrÃ­tico, 28/08/2026** | M2 |
| FÃ³rmula de exposiciÃ³n | **ER = P Ã— C** | M2 |
| Ãndice de rendimiento del calendario | **IRC = CPTR / CPTC** | M2 |
| Ãndice de rendimiento del costo | **IRCS = CPTR / CRTR** | M2 |
| Tipo de puntos de funciÃ³n | **5**: EE, SE, CE, ALI, AIE + FAV | M2 |
| 4 P de la administraciÃ³n | **Personal, Producto, Proceso, Proyecto** | M2 |
| Preguntas W5HH | **7 canÃ³nicas (6 listadas en el archivo)** | M2 |
| Pasos de reingenierÃ­a de software | **5** | M2 |
| EdiciÃ³n de Pressman citada | **7.Âª ediciÃ³n** | M2 |
| "Escoge dos de tres" | rÃ¡pido / bien hecho / barato | F1 |
| Componentes estÃ¡ndar de hardware | tornillos y circuitos integrados: "sÃ³lo dos de los miles" | F2 |
| Factor de ajuste de valor | FAV (pondera puntos de funciÃ³n) | M2 |

### 8.4 Citas textuales breves (reunidas para memorizar)

1. "el software ha muerto... no estÃ¡ muerto, estÃ¡ vivo y en desarrollo... no estÃ¡ muerto al menos como lo conocimos" â€” F1.
2. "puedes tenerlo rÃ¡pido o bien hecho o barato, escoge dos de estas caracterÃ­sticas" â€” F1.
3. "la ingenierÃ­a de software estÃ¡ formada por un proceso, un conjunto de mÃ©todos, prÃ¡cticas y un arreglo de herramientas" â€” F1.
4. "desde la perspectiva del usuario el producto final es la informaciÃ³n resultante que de algÃºn modo hace mejor el mundo en el que vive" â€” F1.
5. "mÃ¡s vale que estÃ© bien hecho" â€” F1.
6. "el software tiene un papel dual es un producto y al mismo tiempo es el vehÃ­culo para entregar un producto" â€” F2.
7. "el software no se desgasta pero si se deteriora" â€” F2.
8. "no hay refacciones para el software" â€” F2.
9. "la Ãºnica respuesta razonable es hacer nada al menos hasta que el sistema heredado tenga un cambio significativo" â€” F2.
10. "todo debe operar entre sÃ­ y cooperar con cada uno de los demÃ¡s" â€” F2.
11. "el lunes tal vez la utilicen 100 personas el jueves quizÃ¡ 10,000" â€” F3.
12. "las 24 horas de los 365 dÃ­as del aÃ±o" â€” F3.
13. "un proceso no es una prescripciÃ³n rÃ­gida... por el contrario es un enfoque adaptable" â€” FC.
14. "cada iteraciÃ³n produce un incremento del software... un subconjunto de caracterÃ­sticas y funcionalidades generales" â€” FC.
15. "Un proceso define quiÃ©n hace quÃ©, cuÃ¡ndo y cÃ³mo para alcanzar cierto objetivo" â€” Jacobson, Booch, Rumbaugh (cita en FC).
16. "gran parte de la complejidad que debe doblegar es de origen arbitrario" â€” Fred Brooks (cita en FC).
17. "los principios fundamentales... un conjunto de valores y reglas que sirven como guÃ­a cuando se analiza un problema, se diseÃ±a una soluciÃ³n, se implementa y Ã©sta se prueba" â€” FA.
18. "la prÃ¡ctica de la ingenierÃ­a de software tiene un solo objetivo general entregar a tiempo software operativo de alta calidad" â€” FA.
19. "la prueba es el proceso que ejecuta un programa con el objetivo de encontrar un error" â€” FA.
20. "el 80 por ciento de todos los errores no detectados durante las pruebas se relacionan con el 20% de todos los componentes de programas" â€” FA.
21. "la ingenierÃ­a de software no es un conjunto rÃ­gido de recetas dogmÃ¡ticas... el equilibrio entre la agilidad de sus procesos y el rigor de sus prÃ¡cticas tÃ©cnicas" â€” MI.
22. "el software con fallos conocidos debe corregirse primero... nunca entregarse con la promesa de repararse en la siguiente versiÃ³n" â€” M2.

### 8.5 Glosario tÃ©cnico (para el manual)

| TÃ©rmino | Equivalencia / significado |
|---|---|
| Stakeholder | Participante: persona con algo que ver en el resultado exitoso del proyecto (gerentes, usuarios, ingenieros, soporte). |
| Umbrella activities | Actividades sombrilla: transcurren a lo largo de todo el proceso (SQA, SCM, riesgo, mediciÃ³n, revisiones, seguimiento, reutilizaciÃ³n, preparaciÃ³n de productos de trabajo). |
| SQA | Software Quality Assurance â€” Aseguramiento de la Calidad del Software. |
| SCM | Software Configuration Management â€” AdministraciÃ³n de la ConfiguraciÃ³n del Software. |
| FTR | Formal Technical Review â€” RevisiÃ³n TÃ©cnica Formal (< 2 h, lista de pendientes e informe). |
| RMMM | Risk Mitigation, Monitoring and Management â€” MitigaciÃ³n, Monitoreo y Manejo del Riesgo. |
| ER | ExposiciÃ³n al riesgo = probabilidad Ã— costo/impacto. |
| EVM / AVG | AnÃ¡lisis de Valor Ganado (CPTC, CPTR, CRTR; IRC, IRCS). |
| PF / FAV | Puntos de FunciÃ³n / Factor de Ajuste de Valor. |
| BPR | Business Process Reengineering â€” ReingenierÃ­a de Procesos de Empresa. |
| CRC | Class-Responsibility-Collaborator â€” tarjetas clase-responsabilidad-colaborador. |
| DFD / DER / PSPEC | Diagrama de Flujo de Datos / Diagrama Entidad-RelaciÃ³n / especificaciÃ³n de proceso. |
| UML | Lenguaje Unificado de Modelado: casos de uso, clases, secuencia, estados. |
| Swimlane | Diagrama de canales: divide responsabilidades entre actores/clases. |
| XP / Scrum / ASD / FDD | ProgramaciÃ³n Extrema / Scrum / Desarrollo Adaptativo de Software / Desarrollo Impulsado por CaracterÃ­sticas. |
| Product Backlog / Sprint | Lista priorizada de requerimientos / bloque de tiempo de trabajo en Scrum. |
| People-CMM | Modelo de madurez de capacitaciÃ³n del personal (atraer, motivar, conservar). |
| W5HH | Regla mnemotÃ©cnica de Boehm: Why, What, When, Who, Where, How, How much. |
| Web App | AplicaciÃ³n Web: uso intensivo de red, concurrencia, carga impredecible, disponibilidad 24/7/365, contenido sensible, evoluciÃ³n continua, inmediatez, seguridad, estÃ©tica. |
| Legacy software | Software heredado: antiguo, crÃ­tico para el negocio, a menudo de mala calidad; regla: no hacer nada salvo cambio significativo. |

### 8.6 Preguntas de repaso (propuestas, con las 4 originales de FC marcadas â˜…)

1. â˜… Â¿CuÃ¡les son los elementos de un proceso de software?
2. â˜… Â¿CuÃ¡les son las cinco actividades estructurales del proceso?
3. â˜… Â¿QuÃ© diferencias existen entre los modelos del proceso?
4. â˜… Â¿QuÃ© caracteriza a un proceso Ã¡gil?
5. Defina software segÃºn Pressman y nombre sus tres componentes.
6. Defina ingenierÃ­a de software y sus cuatro componentes (proceso, mÃ©todos, prÃ¡cticas, herramientas).
7. Explique la doble naturaleza (producto / vehÃ­culo) del software con ejemplos.
8. Dibuje y explique la curva de tina del hardware frente a la curva real de fallas del software. Â¿Por quÃ© "no se desgasta pero se deteriora"?
9. Enuncie los siete dominios del software y un ejemplo de cada uno.
10. Â¿QuÃ© es el software heredado? Â¿CuÃ¡ndo no hacer nada y cuÃ¡ndo hacer reingenierÃ­a? DÃ© las cuatro razones.
11. Enuncie los once atributos de una Web App y el ejemplo numÃ©rico de carga impredecible.
12. Diferencie: proceso / actividad / acciÃ³n / tarea, con un ejemplo de cada uno.
13. Enuncie las ocho actividades sombrilla y las nueve diferencias de adaptaciÃ³n del proceso.
14. Compare cascada, V, incremental, prototipado, espiral y concurrente.
15. Compare XP, Scrum, ASD/DAS y FDD.
16. Enuncie los principios de proceso y de prÃ¡ctica (incluidos los 4 de proceso y 6 de prÃ¡ctica de M2).
17. Enuncie los 5 principios de prueba y los 5 de despliegue. Aplique Pareto a un mÃ³dulo con 20 componentes.
18. Â¿QuÃ© es un modelo de requerimientos y cÃ³mo se traduce al modelo de diseÃ±o? Complete la tabla de las cuatro dimensiones.
19. Explique los siete conceptos fundamentales del diseÃ±o y la relaciÃ³n cohesiÃ³n/alta â†” acoplamiento/bajo.
20. Â¿QuÃ© son las 4 P? Â¿CÃ³mo se calcula ER? Â¿QuÃ© significan IRC e IRCS?
21. Describa el plan RMMM con sus tres componentes y un disparador concreto.
22. Enuncie los cinco pasos de la reingenierÃ­a de software y la diferencia con BPR.
23. Â¿Por quÃ© "el proceso debe ser Ã¡gil y adaptable"? Relacione con las aplicaciones web.

---

## 9. ApÃ©ndice â€” Marcas de tiempo de los videos (para sincronizar con el material audiovisual)

Cada archivo F1â€“F3/FA/FC termina con la leyenda "Sincronizar con el tiempo del vÃ­deo". Ãndice temÃ¡tico:

### F1 (0:08 â€“ 7:34)
| Tiempo | Tema |
|---|---|
| 0:08â€“1:45 | DiÃ¡logo: "el software ha muerto"; Web 2.0, computaciÃ³n ubicua, servidor remoto, versiÃ³n Ãºnica, actualizaciÃ³n instantÃ¡nea, errores instantÃ¡neos |
| 1:58â€“2:23 | DefiniciÃ³n de software de computadora |
| 2:30 | DefiniciÃ³n de ingenierÃ­a de software |
| 2:47â€“3:12 | Importancia del software |
| 3:12â€“3:29 | Proceso Ã¡gil y adaptable |
| 3:36â€“3:49 | Producto final: ingeniero vs. usuario |
| 4:05â€“4:28 | RÃ¡pido / bien hecho / barato; convencer a otra generaciÃ³n |
| 4:35â€“6:12 | Ley de las consecuencias inesperadas |
| 6:12â€“6:29 | Mantenimiento absorbe mÃ¡s recursos que creaciÃ³n |
| 6:36â€“7:02 | TecnologÃ­as por dominio y base amplia |
| 7:19â€“7:34 | "MÃ¡s vale que estÃ© bien hecho"; proceso + mÃ©todos + herramientas |

### F2 (0:07 â€“ 18:21)
| Tiempo | Tema |
|---|---|
| 0:07â€“1:22 | Papel dual del software |
| 1:31â€“2:51 | Cambio del medio siglo; 5 preguntas persistentes |
| 2:59â€“3:47 | DefiniciÃ³n formal de software (3 elementos) |
| 3:55â€“4:53 | CaracterÃ­stica 1: se desarrolla con intelecto; costos en ingenierÃ­a |
| 5:00â€“7:18 | CaracterÃ­stica 2: curvas de fallas y deterioro |
| 7:26â€“7:50 | CaracterÃ­stica 3: no hay refacciones |
| 7:50â€“8:59 | CaracterÃ­stica 4: componentes reutilizables |
| 9:06â€“12:58 | Siete dominios del software |
| 13:06â€“13:39 | Legado de generaciones pasadas |
| 13:39â€“15:28 | Nuevos desafÃ­os: mundo abierto, redes, fuente abierta |
| 15:28â€“18:21 | Software heredado (Kayani/Fard 1999, Liu; regla; 4 razones; evoluciÃ³n) |

### F3 (0:09 â€“ 4:09)
| Tiempo | Tema |
|---|---|
| 0:09â€“0:55 | 1990â€“1995, hipertexto, HTML, Web 2.0 |
| 0:55â€“1:18 | Mezcla de disciplinas (publicaciones/desarrollo, mercadotecnia/computaciÃ³n, comunicaciones/relaciones, arte/tecnologÃ­a) |
| 1:18â€“4:09 | Once atributos de las Web Apps (redes, concurrencia, carga, rendimiento, disponibilidad, datos, contenido sensible, evoluciÃ³n, inmediatez, seguridad, estÃ©tica) |

### FA (0:19 â€“ 7:24)
| Tiempo | Tema |
|---|---|
| 0:19â€“1:21 | DefiniciÃ³n de principios; principios de proceso (ser Ã¡gil, calidad) |
| 1:28â€“2:18 | Principios de prÃ¡ctica (divide y vencerÃ¡s; planeaciÃ³n interactiva) |
| 2:19â€“4:37 | ComunicaciÃ³n, planeaciÃ³n y modelado (zona parcialmente daÃ±ada) |
| 4:37â€“5:33 | ConstrucciÃ³n: preparaciÃ³n y programaciÃ³n |
| 5:33â€“6:32 | Pruebas: definiciÃ³n y 5 principios (Pareto) |
| 6:42â€“7:24 | Despliegue: 5 principios |

### FC (0:08 â€“ 10:01)
| Tiempo | Tema |
|---|---|
| 0:08â€“0:57 | Proceso, actividad, acciÃ³n, tarea; proceso como enfoque adaptable |
| 1:05â€“3:23 | Las cinco actividades estructurales |
| 3:39â€“4:11 | IteraciÃ³n e incrementos |
| 4:11â€“5:51 | Ocho actividades sombrilla |
| 5:51â€“7:03 | AdaptaciÃ³n del proceso (9 diferencias) |
| 7:03â€“8:12 | Modelos prescriptivos vs. Ã¡giles |
| 8:12â€“8:46 | Nota sobre participantes / stakeholder |
| 8:53â€“10:01 | Puntos clave, preguntas y citas |

---

*Fin de las notas. Cobertura: 7 archivos (973 lÃ­neas de texto fuente), organizadas en 9 bloques con tablas maestras, citas, cifras, glosario y preguntas de repaso.*
