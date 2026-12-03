# NOTAS DE ESTUDIO DETALLADAS â€” RAMO "METODOLOGÃAS" (IngenierÃ­a de Software, 4.Âº semestre)
## Corpus Sommerville / Jason Rosso: definiciones, procesos, modelos, prÃ¡cticas y casos

> Documento de trabajo exhaustivo elaborado a partir de **10 archivos de texto** (3.724 lÃ­neas en total) extraÃ­dos de transcripciones de vÃ­deo y de un informe Markdown. Conserva definiciones, cifras, nombres, procedimientos, citas textuales breves y ejemplos concretos. Todo lo que aparece entre Â«comillas latinasÂ» es **cita literal del material fuente** (se respeta la redacciÃ³n de la transcripciÃ³n; se seÃ±alan con `[sic]` o en notas las palabras dudosas). Las referencias entre corchetes tipo `[139-140]`, `[821]` son los marcadores de bibliografÃ­a del informe Markdown original; **la bibliografÃ­a a la que apuntan no estÃ¡ incluida en este conjunto de archivos**.

---

## 0. INVENTARIO Y VALORACIÃ“N DE LAS FUENTES

| # | Archivo (en `C:\desarrollo\_extraccion_temp\`) | LÃ­neas | Contenido esencial |
|---|---|---:|---|
| 1 | `...__SOMERVILLE__introIS.TXT.txt.txt` | 72 | PresentaciÃ³n del curso: propÃ³sito, tutor, objetivos, libro guÃ­a, alcance. |
| 2 | `...__SOMERVILLE__IS1.TXT.txt.txt` | 402 | TutorÃ­a 1: introducciÃ³n a la IS (cap. 1-2), definiciones, productos, Ã©tica, procesos, cuatro actividades, escalabilidad, refactorizaciÃ³n, case study de entornos virtuales. |
| 3 | `...__SOMERVILLE__IS2.TXT.txt.txt` | 480 | TutorÃ­a 2: cap. 2-3 (mÃ©todos Ã¡giles, plan vs. Ã¡gil, XP, administraciÃ³n y escalamiento de proyectos) y cap. 4 (ingenierÃ­a de requerimientos: funcionales/no funcionales, especificaciÃ³n, perfiles, viabilidad, administraciÃ³n del cambio, experiencia personal). |
| 4 | `...__SOMERVILLE__IS3.TXT.txt.txt` | 413 | TutorÃ­a 3: cap. 5-6 (modelado de contexto, interacciÃ³n, estructural, comportamiento; ingenierÃ­a dirigida por modelos; decisiones de arquitectura; vistas; patrones; arquitectura multiplataforma). |
| 5 | `...__SOMERVILLE__IS4.TXT.txt.txt` | 528 | TutorÃ­a 4: cap. 7-8 (diseÃ±o OO con UML, patrones de diseÃ±o, integraciÃ³n/compilaciÃ³n, configuraciÃ³n, host-target, cÃ³digo abierto y licencias, pruebas de desarrollo y de usuario, TDD, versionamiento, UX). |
| 6 | `...__SOMERVILLE__IS5.TXT.txt.txt` | 390 | TutorÃ­a 5/6: cap. 11-12 (propiedades de confiabilidad: disponibilidad, fiabilidad, protecciÃ³n, seguridad; especificaciones; documentaciÃ³n). |
| 7 | `...__SOMERVILLE__IS6.TXT.txt.txt` | 391 | **PrÃ¡cticamente duplicado del archivo 6**: difiere solo en la cabecera `FUENTE:` y en las primeras palabras de la primera lÃ­nea (`Â«uestroÂ»` vs. `Â«uenas noches bienvenidos a nuestroÂ»`). El cuerpo es idÃ©ntico. Se analiza una sola vez. |
| 8 | `...__SOMERVILLE__IS7.TXT.txt.txt` | 265 | TutorÃ­a 7: cap. 13 y 14 (redundancia y diversidad, procesos confiables, arquitecturas confiables, programaciÃ³n confiable; ingenierÃ­a de seguridad, gestiÃ³n del riesgo, diseÃ±o para seguridad, supervivencia del sistema, umbrales de desconocimiento). |
| 9 | `...__SOMERVILLE__IS8.TXT.txt.txt` | 386 | TutorÃ­a 8: cap. 15-16 (garantÃ­a de calidad y seguridad: anÃ¡lisis estÃ¡tico, pruebas de fiabilidad y seguridad, aseguramiento de procesos; reutilizaciÃ³n, frameworks, lÃ­neas de producto, SaaS, software a la medida, licencias, IoT). |
| 10 | `...__informe-ingenieria-softwareSomerville.md.txt` | 397 | Informe tÃ©cnico-educativo ya estructurado: 8 capÃ­tulos, esquemas ASCII, tablas y sÃ­ntesis crÃ­tica 2011 vs. 2018. Es la **columna vertebral conceptual** de estas notas. |

### 0.1 Advertencia crÃ­tica sobre la transcripciÃ³n
Los archivos `IS*.TXT` son transcripciones automÃ¡ticas de vÃ­deo (funciÃ³n "Buscar en el vÃ­deo") con numerosos errores de reconocimiento de voz. Para estudiar conviene leer "entre lÃ­neas". Correcciones y ambigÃ¼edades detectadas:

| Texto transcrito | InterpretaciÃ³n probable | DÃ³nde |
|---|---|---|
| Â«el doctorÂ», Â«diosque en el libroÂ» | "el autor" / "el doctor [Sommerville] dice en el libro"; el tutor llama "el doctor" al autor | IS1, IS2, passim |
| Â«ingenierÃ­a estatuaÂ» | "ingenierÃ­a [de] software" | IS1, lÃ­nea 283-285 |
| Â«ser genioÂ», Â«ingenieroÂ» | "ser ingeniero" | IS1, 189-191; IS2, 442 |
| Â«huÃ©sped-objetivoÂ», Â«desarrollo de huÃ©spedÂ» | **hostâ€“target** (mÃ¡quina de desarrollo vs. mÃ¡quina destino) | IS4, 163-175 |
| Â«doctorÂ» (en contexto de entornos controlados) | probablemente **Docker** | IS4, 336-338; IS1, 218-221 |
| Â«plastilina moshÂ» | "plastilina [que] mÃ¡s [me] funcionÃ³" | IS2, 414-416 |
| Â«esta cover flowÂ» / Â«microsoft network developersÂ» | **Stack Overflow** / **Microsoft Developer Network (MSDN)** | IS5/IS6, 79-82 |
| Â«wanna creditÂ» | **WannaCry** | IS5/IS6, 139-168 |
| centrales nucleares en IrÃ¡n, controlador de ventilaciÃ³n, firma Microsoft, propagaciÃ³n por microondas/sonido | caso del gusano **Stuxnet** (no se nombra en el texto) | IS5/IS6, 112-138 |
| Â«coronaciones de discoÂ» | probablemente "clonaciones" o "desfragmentaciones" de disco | IS5/IS6, 48-52 |
| Â«jugar a un cÃ³digo dulceÂ» | probablemente "cÃ³digo limpio" (*clean code*) | IS3, 220-223 |
| Â«conservativaÂ» (junto a Oracle/Java) | "Oracle" y la comunidad Java | IS4, 251-258 |
| Â«dos citas libres mÃ¡s aquÃ­Â» | fragmento ininteligible; contextually habla de sistemas/componentes comerciales reutilizables | IS8, 180-182 |
| Â«sabÂ» / Â«6 + mÃ¡s son los lenguajes materia primaÂ» | fragmentos ininteligibles (Â¿SAP?; Â¿"los lenguajes son la materia prima"?) | IS8, 342-344, 366-369 |

### 0.2 Convenciones
- **Negrita**: tÃ©rmino tÃ©cnico o definiciÃ³n.
- Â«CitaÂ»: texto literal (con nÃºmero de lÃ­nea de su archivo).
- **Complemento (no en los textos)**: informaciÃ³n estÃ¡ndar aÃ±adida solo para cubrir temas que el usuario pidiÃ³ (V-model, Lean, Scrum detallado), claramente separada en Â§16 para no atribuirla falsamente a Sommerville o Rosso.

---

## 1. PRESENTACIÃ“N DEL CURSO Y MARCO GENERAL (introIS)

- **PropÃ³sito**: Â«brindar un curso ingenierÃ­a software profesional de acceso libre que sirve consulta acadÃ©micaÂ» (introIS, 13-16); ademÃ¡s Â«genera el aporte social a la poblaciÃ³n en general que estÃ© interesada en desarrollar actividades tecnolÃ³gicasÂ» (17-21).
- **Tutor**: **Jason Rosso**, ingeniero de sistemas, Universidad EAN (BogotÃ¡, Colombia); tecnÃ³logo en programaciÃ³n de sistemas informÃ¡ticos de la Universidad PedagÃ³gica y TecnolÃ³gica de Colombia (UPTC); formaciÃ³n en comercio exterior, seguros y finanzas; Â«llevo seis aÃ±os en el sector tecnolÃ³gicoÂ» y Â«366Â» [sic, probablemente referido a aÃ±os/meses en el sector financiero] (introIS, 22-31).
- **Objetivos del curso** (introIS, 33-42):
  1. Â«tener una metodologÃ­a de enseÃ±anza profesionalÂ».
  2. Â«respetar las referencias visitar e abordar la norma para contrastar la realidad que se vivÃ­a al momento de la ediciÃ³n del libro [2011] con el momento actualÂ» â€” **7 aÃ±os de diferencia** (2011 â†’ 2018).
  3. Â«traer aportes experiencias de casos y casos de estudio que enriquezcan la experiencia del presente cursoÂ».
- **Libro guÃ­a**: **Ian Sommerville, *IngenierÃ­a de Software*, 9.Âª ediciÃ³n, Editorial Pearson, traducida al espaÃ±ol en Ciudad de MÃ©xico (2011)**. Â«este va a ser nuestro rigor [sic: "nuestro libro"] guÃ­aÂ» (introIS, 44-50). Se citan otras fuentes acadÃ©micas, pero este es el referente.
- **Alcance**: curso gratuito respetando derechos de autor; se solicita respetar Â«contenidos objetivos y alcancesÂ»; publicado en el canal de YouTube del doctor; comentarios abiertos para interactuar; Â«no se va a garantizar la respuesta a todos los comentariosÂ» (introIS, 53-67).
- **MotivaciÃ³n del tutor** (IS1, 233-271): Â«la academia le cuesta trabajo avanzar al mismo paso que avanza el mundoÂ»; los pensum se aprueban Â«cada dos o cada tres aÃ±osÂ» y se ejecutan Â«durante otros [cinco] aÃ±osÂ», de modo que al graduarse el estudiante tiene Â«demasiada cantidad de cosas desactualizadasÂ». Insiste en que quien ya trabaja debe formarse profesionalmente con Â«base teÃ³rica y cientÃ­ficaÂ».
- **Por quÃ© existe la IS** (IS1, 273-288): los proyectos de software Â«son muy costosos y comprometen demasiados activos de las empresasÂ»; las decisiones deben ser adecuadas Â«para no generar pÃ©rdidas para evitar problemas innecesarios como demandasÂ»; Â«por eso fue que se creÃ³ la ingenierÃ­a [de] software precisamente para defender el patrimonio de la empresaÂ».

---

## 2. DEFINICIONES FUNDACIONALES (definiciones exactas)

### 2.1 IngenierÃ­a de Software
- **DefiniciÃ³n canÃ³nica (Sommerville)**: Â«disciplina de la ingenierÃ­a que se interesa por todos los aspectos de la producciÃ³n de software, desde las primeras etapas de la especificaciÃ³n del sistema hasta el mantenimiento del mismo despuÃ©s de que se pone en operaciÃ³nÂ» [139, 143].
- **DefiniciÃ³n del tutor (matizada al mercado actual)**: Â«el desarrollo profesional de software son todas aquellas que permitan un desarrollo del proyecto de software de forma Ã¡gil escalable funcional mantenerle seguro estable que cumpla las expectativasÂ» (IS1, 14-19). AÃ±ade que es su definiciÃ³n y Â«se ajusta mÃ¡s a las condiciones de mercado [...] en las cuales la industria del software sufre un constante evoluciÃ³nÂ» (20-24).
- **DefiniciÃ³n de software del tutor**: Â«aquellos programas que pueden controlar comportamientos electrÃ³nicosÂ» (IS1, 25-27). JustificaciÃ³n: Â«todo lo que sea software tiene que con electrÃ³nicaÂ» (28-30). Ejemplos: una pantalla LCD, el control de un carro de carreras o de un juguete (31-38).
- **Origen histÃ³rico**: Â«la ingenierÃ­a software nace a finales de la dÃ©cada de los 70 impulsando los 80Â» (IS1, 39-41). Antes, Â«los programadores eran unos genios informÃ¡ticos pero cada uno haciendo las cosas como mejor le parecÃ­aÂ» (49-52); con el nacimiento de sistemas operativos (Linux, Windows) el concepto Â«empieza a desarrollarse [...] de una forma un poco mÃ¡s estructurada mÃ¡s profesionalÂ» (53-57). Los bancos tenÃ­an problemas de documentaciÃ³n y buenas prÃ¡cticas (42-48).

### 2.2 Proceso de software
- **DefiniciÃ³n exacta**: Â«conjunto coherente de actividades [interrelacionadas] cuyo fin es la producciÃ³n, especificaciÃ³n, validaciÃ³n y evoluciÃ³n de un sistema de softwareÂ» (IS1, 113-115; informe [5, 6, 171-173]). El tutor dice: Â«me gusta la definiciÃ³n del autor cuando habla de conjunto coherente de actividades para producir softwareÂ» (113-115).
- Matiz: las cuatro actividades Â«estÃ¡n enfocadas sobre todo a lo que es a nivel generalÂ» y Â«a grandes rasgos estas cuatro actividades son las principales dentro del desarrolloÂ», aunque desde 2011 hay Â«algunas cosas que se han mejorado [y] algunos servicios nuevosÂ» (IS1, 119-130).

### 2.3 Productos de software (dos grandes vertientes)
| Tipo | DefiniciÃ³n / caracterÃ­stica | Ejemplos del material |
|---|---|---|
| **Productos genÃ©ricos** | Â«Ã¡cidos [hechos] que le pueden hacer a cualquier poblaciÃ³n y no estÃ¡ enfocado si un hecho mercado sino a una poblaciÃ³n como pueden ser empresas de software general para empresas para personas para estudiantes para amas de casaÂ» (IS1, 61-69) [informe: desarrollados de forma independiente para un mercado general, 4, 142]. | Procesadores de texto, bases de datos, aplicaciones mÃ³viles masivas. |
| **Productos a la medida / personalizados** | Â«aquellos productos Ãºnicos que usan en organizaciones muy especÃ­ficasÂ» (IS1, 69-71) [informe: comisionados por un cliente particular, 141, 485]. | Controladores de dispositivos para un SO, tarjetas, frameworks desarrollados para usuarios especÃ­ficos (IS1, 72-82). |

- **ClasificaciÃ³n**: Â«lo mÃ¡s importante para poder clasificar lo [que] es tener en cuenta el tipo de entradas que tienen y el tipo de salidas que tiene [y] el tipo de procesos que hacenÂ» (IS1, 86-93). Es decir: **entradas â†’ procesos â†’ salidas**. Â«la clasificaciÃ³n de los productos de software es tan amplia que faltarÃ­a [otro] vÃ­deo para clasificarlosÂ» (94-97).

### 2.4 Atributos esenciales de un buen software [143, 146-147]
1. **Mantenimiento / sustentabilidad**: Â«el software debe escribirse de tal forma que pueda evolucionar para satisfacer las necesidades cambiantes de los clientes. El cambio es inevitable debido a los entornos de negocio dinÃ¡micosÂ».
2. **Confiabilidad y seguridad**: fiabilidad, protecciÃ³n fÃ­sica/econÃ³mica ante fallos y seguridad contra accesos no autorizados.
3. **Eficiencia**: Â«no debe desperdiciar recursos del sistema (como memoria o ciclos de procesamiento CPU) e incluye velocidad de respuesta aceptableÂ» [146, 291].
4. **Aceptabilidad**: Â«utilizable, comprensible y compatible con los sistemas existentes del tipo de usuario para el que fue diseÃ±adoÂ».

### 2.5 MisiÃ³n y visiÃ³n
En mÃ©todos Ã¡giles Â«hay que tener en cuenta la misiÃ³n y visiÃ³n que tiene el software para el usuario principalÂ» y Â«la documentaciÃ³n es siempre variableÂ»; son Â«los puntos mÃ¡s importantesÂ» (IS2, 20-30). Las especificaciones de seguridad Â«deben ser siempre llevados de la mano de la misiÃ³n visiÃ³nÂ» (IS5/IS6, 297-303).

### 2.6 Ã‰tica profesional (cÃ³digo ACM/IEEE) [159-160]
Â«hay algunas que tienen unos decÃ¡logos o una serie de cÃ³digos que deben ser implementados por las personas que desarrollamos este tipo de actividadesÂ»; Â«el componente mÃ¡s delicado es la informaciÃ³n del clienteÂ» (IS1, 102-110).

| # | Principio (ACM/IEEE) | Contenido [160] |
|---|---|---|
| 1 | **PÃºblico** | Actuar consistentemente con el interÃ©s pÃºblico. |
| 2 | **Cliente y empleador** | Servir sus intereses con honesty y competencia; respetar la confidencialidad de la informaciÃ³n. |
| 3 | **Producto** | Garantizar que modificaciones y software entregado cumplan los estÃ¡ndares profesionales mÃ¡s altos. |
| 4 | **Juicio** | Mantener integridad e independencia en el juicio profesional. |
| 5 | **GestiÃ³n** | Promover un enfoque Ã©tico en la administraciÃ³n del desarrollo. |
| 6 | **ProfesiÃ³n** | Fomentar la reputaciÃ³n e integridad de la disciplina. |
| 7 | **Colegas** | Ser justos y apoyar a los compaÃ±eros de profesiÃ³n. |
| 8 | **Uno mismo** | Participar en el aprendizaje continuo y promover la prÃ¡ctica Ã©tica. |

> Regla transversal del tutor: Â«tenemos que aprender todos los dÃ­asÂ» (IS1, 184); Â«hay que aprender y seguir aprendiendo y seguir aprendiendo porque [...] la tecnologÃ­a evoluciona a pasos agigantadosÂ» (179-183).

---

## 3. INGENIERÃA DE SISTEMAS Y PERSPECTIVA SOCIOTÃ‰CNICA

| Disciplina | Enfoque | Referencia |
|---|---|---|
| **Ciencias de la computaciÃ³n** | TeorÃ­a y fundamentos matemÃ¡ticos y lÃ³gicos. | [139-140, 150] |
| **IngenierÃ­a de software (IS)** | Sentido prÃ¡ctico del desarrollo: plazos, costos, distribuciÃ³n de productos viables. | [139-140, 150] |
| **IngenierÃ­a de sistemas** | Todos los aspectos del desarrollo de sistemas complejos basados en computadoras: **hardware, diseÃ±o de procesos organizativos y polÃ­ticas, ademÃ¡s de software**. La IS es un componente especializado dentro de este proceso general. | [139-140, 151, 501] |

```
```
(esquema del informe, lÃ­neas 54-68)

- El tutor amplÃ­a el alcance interdisciplinar: Â«no solamente estÃ¡n las ciencias informÃ¡ticas tambiÃ©n hay la antropologÃ­a biologÃ­a neurologÃ­a y todo este tipo de ciencias al servicio de la ingenierÃ­aÂ» (IS3, 386-392); en UX Â«tiene componentes antropolÃ³gicos psicolÃ³gicos neurolÃ³gicos [...] inclusive tiene cosas de marketingÂ» (IS4, 475-481).

---

## 4. PROCESOS Y MODELOS DE INGENIERÃA DE SOFTWARE

### 4.1 Las cuatro actividades fundamentales [148-149, 173-174]
1. **EspecificaciÃ³n**: Â«clientes e ingenieros definen la funcionalidad del software y las restricciones de su operaciÃ³nÂ» [148].
2. **DiseÃ±o e implementaciÃ³n**: Â«conversiÃ³n de la especificaciÃ³n tÃ©cnica en un sistema de software ejecutableÂ» [148, 200].
3. **ValidaciÃ³n**: Â«comprobaciÃ³n y pruebas del software para asegurar que cumple con los requerimientos reales del clienteÂ» [149, 206].
4. **EvoluciÃ³n**: Â«modificaciÃ³n del software existente para adaptarlo a cambios de requerimientos en el negocio o el entorno de mercadoÂ» [149, 209].

El tutor las recorre asÃ­: Â«desde la toma de requerimientos las especificaciones entre lo que se quiere hacia dÃ³nde se va [...] el modelado diseÃ±o implementaciÃ³n y el lanzamiento de prototipos los temas de testeo validaciÃ³n y pruebasÂ» (IS1, 141-150).

```
       |   ESPECIFICACIÃ“N   | --------> | DISEÃ‘O E IMPLEMENTACIÃ“N   |
       | (Â¿QuÃ© debe hacer?) |          | (ConstrucciÃ³n del CÃ³digo) |
                 ^                                   |
                 |                                   v
       |     EVOLUCIÃ“N      | <-------- |        VALIDACIÃ“N         |
       | (AdaptaciÃ³n/Cambio)|          | (Pruebas del Sistema)     |
```

### 4.2 Modelo en cascada (*Waterfall*)
- **DefiniciÃ³n**: Â«considera las fases fundamentales del proceso de forma lineal y secuencial, donde cada fase debe completarse antes de pasar a la siguiente y genera documentos aprobados ("firmados")Â» [178, 180, 184].
- **Fases** [181-183]:
  1. DefiniciÃ³n de requerimientos.
  2. DiseÃ±o del sistema y del software.
  3. ImplementaciÃ³n y prueba de unidad.
  4. IntegraciÃ³n y prueba del sistema.
  5. OperaciÃ³n y mantenimiento.
- **Ventaja**: Â«facilidad de gestiÃ³n por su estructura visible basada en documentaciÃ³n claraÂ» [186].
- **Desventaja**: Â«rigidez extrema; es muy difÃ­cil y costoso responder a cambios de requerimientos que surgen a mitad del desarrolloÂ» [184, 186]. Â«Apto solo cuando los requerimientos estÃ¡n perfectamente comprendidos y son estables desde el inicioÂ» [186].
- **Contraste del tutor**: Â«los clientes [...] buscan la forma de sacar los proyectos adelante lo mÃ¡s rÃ¡pido posible [...] nunca dicen a un aÃ±o dos aÃ±os a tres aÃ±os. [...] no todos son el departamento defensa o un ministerio de seguridadÂ» (IS2, 36-48). Es decir, la cascada es apropiada para contextos contractuales rÃ­gidos, no para la mayorÃ­a del mercado.

```
[DefiniciÃ³n de Requerimientos]
       \__
          [DiseÃ±o del Sistema y Software]
                 \__
                    [ImplementaciÃ³n y Prueba de Unidad]
                           \__
                              [IntegraciÃ³n y Prueba del Sistema]
                                     \__
                                        [OperaciÃ³n y Mantenimiento]
```

### 4.3 Desarrollo incremental / evolutivo
- **DefiniciÃ³n**: Â«vincula estrechamente las actividades de especificaciÃ³n, desarrollo y validaciÃ³n de manera iterativaÂ» [187-188]. Â«El sistema se construye en base a una serie de versiones (incrementos) entregables, donde cada una agrega funcionalidad sobre la anteriorÂ» [178, 187].
- **Ventajas** [187-188]: menor costo de acomodar cambios; el cliente obtiene valor antes al usar el sistema de forma temprana. Facilita entregas parciales ("avances") con servicios modernos en lugar de infraestructura propia (IS1, 207-232).
- **Desventajas** [188-189, 258]: el proceso Â«no es visible fÃ¡cilmente para los gestores (falta de entrega regular de documentos amplios)Â»; Â«la estructura del cÃ³digo tiende a degradarse si no se realiza refactorizaciÃ³n continuaÂ».
- **Actitud recomendada**: Â«siempre se estÃ© buscando el cambio [y] mejoras aÃºn cuando se supone que funciona bienÂ» (IS1, 170-176); pero sin caer en Â«factorizar [y] rebautizar toda una desarrollo ya hechoÂ» porque Â«por tiempo y por presupuesto es muy costoso factorizar absolutamente todo un proyectoÂ» (185-205). Â«No es bueno simplemente ser mejor al pedacitoÂ» â€” mejoras incrementales sobre cÃ³digo de terceros sin reestructuraciÃ³n traumÃ¡tica (189-196).

### 4.4 IngenierÃ­a de Software Orientada a la ReutilizaciÃ³n (COTS / CBSE)
- **DefiniciÃ³n**: Â«se basa en la existencia de un conjunto significativo de componentes reutilizables (COTS / comerciales)Â» [179, 190]; Â«el desarrollo se enfoca en integrar y configurar estos componentes en lugar de programar desde ceroÂ» [179, 190, 442, 579].
- **Fases intermedias** [190-192]: anÃ¡lisis de componentes â†’ modificaciÃ³n de requerimientos â†’ diseÃ±o de sistema con reutilizaciÃ³n â†’ desarrollo e integraciÃ³n â†’ validaciÃ³n.
- **Ventajas** [194]: reducciÃ³n de costos, tiempos de entrega y riesgos tÃ©cnicos.
- **Desventajas** [194]: Â«compromisos obligatorios en requerimientos (el cliente debe adaptarse al componente)Â» y Â«pÃ©rdida de control sobre la evoluciÃ³n del sistema a largo plazoÂ».
- **CÃ³digo abierto como forma de reutilizaciÃ³n**: Â«no vale la pena reinventar la rueda no vale la pena descubrir la leche caliente [...] se hace [...] reutilizar el cÃ³digo que [terceros] han generadoÂ» (IS5/IS6, 67-72).

### 4.5 Proceso Unificado Racional (RUP)
Modelo hÃ­brido Â«estructurado en fases de negocio, que separa los flujos de trabajo (actividades tÃ©cnicas de anÃ¡lisis, diseÃ±o, etc.) del tiempoÂ» [220-221, 228].

| Fase | Meta [221-223] |
|---|---|
| **ConcepciÃ³n (*Inception*)** | Establecer el caso de negocio y valorar el retorno de inversiÃ³n. |
| **ElaboraciÃ³n** | DiseÃ±ar la arquitectura, entender el dominio del problema e identificar riesgos crÃ­ticos. |
| **ConstrucciÃ³n** | Programar, probar e integrar de forma paralela los componentes. |
| **TransiciÃ³n** | Desplegar el sistema en la comunidad de usuarios y operar en entorno real. |

### 4.6 Modelo en espiral
- En el corpus aparece **solo aplicado a la ingenierÃ­a de requerimientos**, no como paradigma general de proceso: Â«la IR se representa de forma mÃ¡s realista como un proceso cÃ­clico iterativo alrededor de una espiral en lugar de fases lineales rÃ­gidasÂ» [312-313] (ver Â§5.3).
- No aparece una descripciÃ³n de la espiral de Boehm como modelo de proyecto (riesgos, cuadrantes, prototipos) en ninguno de los 10 archivos. VÃ©ase Â§16.

### 4.7 MÃ©todos Ã¡giles, XP, Scrum y administraciÃ³n Ã¡gil (lo que realmente dicen los textos)
**Temario de la tutorÃ­a 2** (IS2, 8-15): capÃ­tulo 3 â€” Â«mÃ©todos Ã¡giles desarrollo por [plan] y desarrollo Ã¡gil programaciÃ³n extrema administraciÃ³n de un proyecto Ã¡gil [y] escalamiento de mÃ©todosÂ».

- **Plan vs. Ã¡gil**: Â«los desarrollos por plan y los desarrollos orientados por metodologÃ­as mÃ¡s Ã¡gilesÂ» (IS2, 32-34). Sobre las agendas: Â«el tema de las agendas al pie de la letra casi nunca se consigue no es comÃºn [...] porque no todos los clientes [...] buscan la forma de sacar los proyectos adelante lo mÃ¡s rÃ¡pido posibleÂ» (35-42).
- **ComunicaciÃ³n**: Â«lo mÃ¡s importante para que esto sea una realidad es la interacciÃ³n entre los usuarios y los desarrolladores [...] el canal de comunicaciÃ³n sea lineal no sea asÃ­ haya intermediarios pero que no haya un telÃ©fono rotoÂ» (IS2, 48-54).
- **ProgramaciÃ³n extrema (XP)**: Â«la programaciÃ³n extrema estÃ¡ regida por el tiempo el tiempo de entrega el tiempo de pruebas el tiempo de producciÃ³n por el tiempo en que lo mÃ¡s importante es flexible permite incorporar varias otras estrategias de desarrollo pero lo importante aquÃ­ es el tiempo es saber que se deben hacer las cosas mÃ¡s rÃ¡pidoÂ» (IS2, 56-65).
- **Scrum**: Â«creo que con lo que sÃ­ consigues con la metodologÃ­a scrum y hay otras metodologÃ­as que tocan el hierro y otros sitios que es bueno tener en cuentaÂ»; Â«la metodologÃ­a en la cual hay un [dÃ­a] de proyecto y todos los dÃ­as se van colocando las prioridades se les impone los temas importantesÂ» â€” Â«las que mÃ¡s me ha gustadoÂ» (IS2, 103-112).
- **AdministraciÃ³n de proyectos Ã¡giles**: discrepancia del tutor con el autor: Â«hoy dÃ­a muchos lenguajes de programaciÃ³n que nos permiten desarrollar cosas muy rÃ¡pido [y] hay otros que no [...] no todos tienen el mismo nivel de soporte [...] la gran cantidad de gente apoyÃ¡ndolo [...] los grandes lenguajes de programaciÃ³n [...] tienen frameworks muy poderosos [...] y software de terceros [...] que ayudan a la creaciÃ³n de proyectos de forma escalableÂ» (IS2, 65-102).
- **Escalamiento de proyectos**: Â«debe ser algo que se gestione todo el tiempo porque uno sabe en quÃ© momento puede necesitar [...] un software de un tercero para completar una actividadÂ»; ejemplo: integrar Â«un software de biometrÃ­aÂ». Â«Ese tipo de cosas controladas son las que debe administrar de una manera metÃ³dica bien documentada para que las cosas se den de una forma casi que naturalÂ» (IS2, 113-132). Â«La mayor complicaciÃ³n es integrar todas estas cosas inclusive integrar servicios de otras plataformas [...] en ambos sentidos [...] trayendo informaciÃ³n entregando informaciÃ³nÂ» (132-140). Hoy Â«ya hay github [GitLab] y otro tipo de versionadores que permiten que eso sea mÃ¡s sencilloÂ» (141-146).
- **TDD** como prÃ¡ctica Ã¡gil: ver Â§9.4.

### 4.8 Tabla comparativa consolidada de modelos

| Modelo | Estructura | Ventajas | Limitaciones | CuÃ¡ndo usarlo |
|---|---|---|---|---|
| **Cascada** | Lineal y secuencial; documentos firmados al cierre de cada fase. | Visible, fÃ¡cil de gestionar. | Rigidez; cambios a mitad de camino muy costosos. | Requerimientos estables y bien entendidos; sectores regulados/defensa. |
| **Incremental / evolutivo** | Iteraciones; versiones sucesivas que aÃ±aden funcionalidad. | Menor costo de cambio; valor temprano para el usuario. | Poca visibilidad para gestores; degradaciÃ³n de cÃ³digo sin refactorizaciÃ³n. | MayorÃ­a de proyectos de mercado con cambios frecuentes. |
| **ReutilizaciÃ³n / CBSE** | Integrar y configurar componentes COTS. | Menos costo, tiempo y riesgo tÃ©cnico. | El cliente se adapta al componente; se pierde control de evoluciÃ³n. | Cuando existe un ecosistema de componentes maduros. |
| **RUP** | 4 fases de negocio + flujos de trabajo separados del tiempo. | Combina rigor y iteraciÃ³n; gestiÃ³n de riesgos. | Pesado para equipos pequeÃ±os. | Proyectos grandes y formales. |
| **Espiral (IR)** | Ciclo: factibilidad â†’ adquisiciÃ³n â†’ especificaciÃ³n â†’ validaciÃ³n. | RealimentaciÃ³n continua con el usuario. | Requiere participaciÃ³n activa del cliente. | Descubrimiento de requerimientos. |
| **Ãgil / XP / Scrum** | Iteraciones cortas, equipo cercano al usuario, pruebas constantes. | Velocidad, flexibilidad, comunicaciÃ³n directa. | Exige disciplina (TDD, integraciÃ³n continua) y cliente disponible. | Clientes que quieren entregas rÃ¡pidas (no grandes contratos gubernamentales). |

---

## 5. INGENIERÃA DE REQUERIMIENTOS (IR)

### 5.1 DefiniciÃ³n exacta
Â«La **IngenierÃ­a de Requerimientos (IR)** es el proceso de descubrir, analizar, documentar y verificar los servicios que ofrece un sistema y las restricciones operacionales del mismoÂ» [280].
DefiniciÃ³n operativa del tutor: Â«lo principal es entender el problema y entender lo que el usuario quiere [...] asÃ­ el usuario no sepa quÃ© es lo que quiere eso pasa [...] uno entender lo que el usuario pretende [y] lo que el problema va a solucionarÂ» (IS2, 234-243).

### 5.2 Dos niveles de descripciÃ³n [281-283, 301]
| Nivel | DescripciÃ³n | Audiencia |
|---|---|---|
| **Requerimientos del usuario** | Â«enunciados abstractos escritos en lenguaje natural complementados con diagramas intuitivos sobre los servicios y restricciones del sistemaÂ». | Clientes, directivos, usuarios finales [283, 287]. |
| **Requerimientos del sistema** (especificaciÃ³n funcional) | Â«descripciones detalladas y formales de la funcionalidad y restricciones del sistema que sirven como punto de partida para el diseÃ±o y desarrolloÂ»; Â«forman parte del contrato entre el comprador y el desarrolladorÂ» [282]. | Ingenieros, diseÃ±adores, desarrolladores. |

### 5.3 Funcionales y no funcionales
- **Funcionales**: Â«definen lo que el sistema debe hacer, cÃ³mo debe reaccionar a entradas particulares y cÃ³mo debe calcular ciertas operacionesÂ» [284, 286]. Ejemplo del libro: Â«el sistema enviarÃ¡ diariamente el informe a las 17:30Â» [286]. Tutor: Â«se refieren al hacer del sistema cÃ³mo se va a comportar [y] normalmente [se refiere] en los casos de usoÂ» (IS2, 165-169); Â«son los de tareas lÃ­mites y alcances que se quieren dar al sistemaÂ» (162-164).
- **No funcionales**: Â«restringen el comportamiento, la operaciÃ³n y el proceso de desarrollo del sistemaÂ» [290, 347]; Â«son aquellos que estÃ¡n por fuera el funcionamiento del sistema pero que afectan el funcionamiento del sistema [...] se integran de manera inherente pero puede ser que no sean parte del sistemaÂ» (IS2, 170-177). Tutor: Â«el consumo de recursos [afecta] el sistema [y] es inherente al sistema [porque] el sistema operativo estÃ¡ integrado con nuestra aplicaciÃ³nÂ» (177-181). Ejemplos: plataformas de soporte, visualizaciÃ³n, Â«aspectos legales [y] Ã©ticosÂ» (182-187).

| Clase de requisito no funcional | Ejemplos [290-293] |
|---|---|
| **Del producto** | Rendimiento, velocidad, confiabilidad, disponibilidad, espacio en memoria, seguridad de acceso. |
| **De la organizaciÃ³n** | PolÃ­ticas operativas, estÃ¡ndares de desarrollo (lenguajes obligatorios, IDEs). |
| **Externos** | LegislaciÃ³n de protecciÃ³n de datos, requisitos regulatorios y Ã©ticos. |

```
                                   REQUERIMIENTOS
                                         |
                  |                                             |
             FUNCIONALES                                  NO FUNCIONALES
        (Servicios y Procesos)                        (LÃ­mites y Restricciones)
                  |                                             |
         |                 |                 |                  |                  |
     De Usuario      Del Sistema       Del Producto     De la OrganizaciÃ³n     Externos
  (Natural/GrÃ¡fico) (EspecificaciÃ³n) (Rendimiento, RAM)   (EstÃ¡ndares, IDE)    (Leyes, Ã‰tica)
```

### 5.4 El proceso de IR como espiral (4 etapas) [312-317, 330-332]
1. **Estudio de factibilidad**: Â«breve anÃ¡lisis inicial para decidir si el sistema propuesto contribuye a los objetivos de la organizaciÃ³n y si es viable dentro del presupuestoÂ».
2. **AdquisiciÃ³n y anÃ¡lisis**: Â«interacciÃ³n directa con los participantes del sistema (*stakeholders*) mediante entrevistas, escenarios y etnografÃ­a para descubrir los requerimientos del dominioÂ».
3. **EspecificaciÃ³n**: Â«transcribir los requerimientos recopilados en un formato estÃ¡ndar en el Documento de Requerimientos de Software (SRS)Â» [295, 301].
4. **ValidaciÃ³n**: Â«comprobaciones sistemÃ¡ticas para verificar que los requerimientos sean realistas, consistentes, completos y verificablesÂ».

El tutor cierra con retroalimentaciÃ³n: Â«procedemos a verificar [...] simplemente tomar un proceso de realimentaciÃ³n donde yo le pregunto al usuario [...] mire esto fue lo que entendÃ­ [...] Â¿es asÃ­? y el me dice no es asÃ­Â» (IS2, 336-345).

### 5.5 EspecificaciÃ³n: documentos, claridad y ejemplos
- Â«el tÃ©rmino *specification* [es] la Ãºnica forma de unificar conceptos sobre todo en temas de ingenierÃ­aÂ»; Â«definir de forma clara sencilla y objetiva lo que se va a expresarÂ» (IS2, 188-195).
- **Ejemplo concreto del tutor**: si el usuario quiere Â«un juego que les envÃ­o al telÃ©fono mÃ³vil un mensaje textoÂ», la especificaciÃ³n debe decir: Â«el login debe ser mediante mensaje de texto enviado [al] mÃ³vil del usuarioÂ» (IS2, 196-205).
- Regla de sencillez: Â«ojalÃ¡ fueran tipo twitter 144 caracteres [pero] a veces hay requerimientos que tienen mÃ¡s cosas [...] entre mÃ¡s sencillo seamos son mÃ¡s fÃ¡ciles de usar y si es muy complicado definirlo en una sola frase hay que descomponer los elementos mÃ¡s sencillosÂ» (IS2, 206-216).
- Â«no todos los proyectos usan este tipo de documentos [...] pero sÃ­ es necesario conocerlos [y] los grandes proyectos de software segurÃ­simos los van a emplearÂ» (IS2, 219-223).

### 5.6 Manejo de perfiles y el "telÃ©fono roto"
- Â«un tema que es importantÃ­simo en ingenierÃ­a de requerimientos es entender el manejo de perfiles porque no es la misma informaciÃ³n la que necesita una persona operativa [...] una persona [ejecutiva] a una persona gerencialÂ» (IS2, 243-252). Â«El ingeniero [debe] saber diferenciar perfiles y generar procesos de informaciÃ³n que se presenten de manera personalizadaÂ» (252-256).
- Â«cada perfil necesita una informaciÃ³n diferente [y] cada perfil necesita interactuar con nuestro software de una manera diferente: el gerente necesita tomar decisiones [el] administrativo necesita presentar [formas] el operativo necesita realizar sus procesos cada uno necesita cosas diferentesÂ» (IS2, 348-357).
- Â«evitar el menor nÃºmero de intÃ©rpretes [en el] desarrollo; el usuario es preferible que no haya ninguno, pero por temas de manejo de negocio se deja por lo menos una persona que [haga] intermediaciÃ³n [y] recoge los requerimientos [y] los [lleva] al desarrolladorÂ» (IS2, 258-268). Â«El desarrollador intÃ©rprete de las ideas de negocios haga mapas y diagramas que le permiten entender este flujo de cosasÂ» (268-271).
- Â«lo mÃ¡s importante [...] determinar quÃ© es lo que se va a dar [y] a quiÃ©n va dirigidoÂ» (IS2, 361-365).

### 5.7 Viabilidad tÃ©cnica, tiempo y la regla 75/25
- Â«la ingenierÃ­a de requerimientos trata de determinar lo que es tÃ©cnicamente viable y el tiempo que se demora y eso no es fÃ¡cilÂ» (IS2, 275-279).
- Los usuarios Â«van a querer [...] el que ellos decidan o van a tomar la mejor opciÃ³n que no siempre es la que el desarrollador conoce [ni] la persona que estÃ¡ a cargo del proyecto conoceÂ»; Â«si no se tiene la persona del momento pues contratar un auditor una consultorÃ­a o alguien externo que nos pueda informarÂ» (IS2, 280-298).
- **Regla concreta del tutor**: Â«cuando se trata de desarrollar requerimientos yo [regularmente] procedido a hacer un 75 25 [es decir] setenta y cinco por ciento de tiempo desarrollando y compilando y un 25 por ciento de tiempo haciendo pruebasÂ» (IS2, 302-307).
- Â«vender mucho el grupo que manejamos en la interdisciplinariedad [y] los lÃ­mites legales y Ã©ticosÂ» (IS2, 309-313).
- Â«los mapas que utilicemos sean como un acuerdo [...] a veces se gasta mucho trabajo haciendo mapas [...] que pronto el usuario no necesita [y] lo que hacen es quemar tiempoÂ»; Â«hay que determinar bien quÃ© herramientas nos va a servir [para] presentÃ¡rselas al cliente, quien decidirÃ¡ la mejor opciÃ³nÂ» (IS2, 318-329).

### 5.8 GestiÃ³n del cambio
Â«todos los proyectos de software son susceptibles de cambio [...] todo es susceptible de cambio nada es producto terminado el mundo va cambiando los dÃ­as vertiginososÂ» (IS2, 365-373). En la administraciÃ³n de la configuraciÃ³n, Â«evaluar el impacto de coste y beneficio de los cambios propuestos en los requerimientos aprobados antes de modificarlos en el cÃ³digoÂ» [706-707].

### 5.9 "Plastilina informÃ¡tica" (aporte original del tutor)
- Â«a veces la plastilina [que] mÃ¡s [me] funcionÃ³ mejor que el documento textoÂ» (IS2, 414-416).
- Â«hay momentos en que los grÃ¡ficos del usuario me permiten desarrollar un mapa de requerimientos muy especÃ­ficos sobre las ideas que el gerente tiene: si Ã©l dibuja un carrito unas casitas unas fÃ¡bricas de muÃ±equitos [...] y unos trazos y empiezo a tomar un listado de ideas de ideas de ideas para corroborar lo que el hombre me estÃ¡ diciendoÂ» (IS2, 417-428).
- Â«hay muchas empresas que no utilizan [casos de uso] no les gusta [porque] es muy complicado el tema de casos de uso [y] presentarle documentaciÃ³n que nunca la van a leer [...] les gustan los muÃ±equitosÂ» (IS2, 434-441).
- DefiniciÃ³n: Â«a lo que yo le llamo **plastilina informÃ¡tica**: la plastilina expresa en un solo componente lo que se quiere expresar en muchas palabrasÂ» (IS3, 401-406). Ejemplo: Â«los fondos [de] WhatsApp [y] las fuentes impresionantes que no son mÃ¡s que imÃ¡genes amigables que en una sola imagen expresan muchÃ­simas ideasÂ» (IS3, 395-401).
- Beneficio: entendimiento Â«mucho mÃ¡s rÃ¡pida y libre de "telÃ©fonos rotos"Â» [20, 39, 41]; permite Â«requerimientos muy complejos con unas pocas lÃ­neas de dibujos y unas pocas lÃ­neas de escrituraÂ» (IS2, 444-447).

### 5.10 DocumentaciÃ³n: ni exceso ni ausencia
- Â«en exceso es malo [...] entre mÃ¡s concretos y precisos seamos [...] es mejorÂ» (IS5/IS6, 304-319). Referencia: Â«si nuestra documentaciÃ³n cabe en un *input* de 144 caracteres cada cosita que nosotros queremos hacer es sÃºper; si necesitamos 256 cuando los necesitamosÂ» (311-318); Twitter ampliÃ³ de 144 a 256 caracteres.
- Caso real: Â«he trabajado en proyectos donde las especificaciones tÃ©cnicas y los requerimientos son libros [...] de mil pÃ¡ginas y usted tiene que ir al Ã­ndice como desarrollador buscar el requerimiento del cual le toca [desarrollar] e ir a la pÃ¡gina correspondienteÂ» (IS5/IS6, 327-338). En esos documentos compartidos Â«se genera una anotaciÃ³n sobre las novedades que se presentaron al desarrollo del requerimiento [...] y si se cumpliÃ³ o noÂ» (340-349).
- Â«es preferible utilizar el lenguaje de ingenierÃ­a [porque] estamos en temas de ingenierÃ­aÂ» (354-358). En seguridad, en cambio, se requiere Â«por lo menos una documentaciÃ³n bien bien bien adecuadaÂ» (IS5/IS6, 270-274).

### 5.11 Experiencias concretas del tutor en requerimientos (IS2, 378-449)
- Sectores: **transporte/logÃ­stica y financiero**.
- Proyecto 1: Â«modificar completamente la imagen institucional a travÃ©s de un proyecto web [...] se genera una plantilla [...] se programÃ³ [con] contenidos dinÃ¡micosÂ».
- Proyecto 2: logÃ­stica/transporte: Â«se generaban [viajes] se generaban inspecciones [se] generaban reportes en [una] herramienta de este tipoÂ».
- Dificultad: Â«a veces la documentaciÃ³n no aparece en espaÃ±ol y mi inglÃ©s ha sido un poco irregular [...] google translate hace un trabajo fenomenal [pero] hay cosas que no son tan traducidas [y] los conceptos [...] son intraduciblesÂ» (400-409). De ahÃ­ aprendiÃ³ Â«un tema de requerimientos que me ha permitido desarrollar[los] de una manera muy rÃ¡pidaÂ» (410-414).

---

## 6. MODELADO DE SISTEMAS

### 6.1 Modelado y UML
- Â«el modelado no solamente es el diseÃ±o de infraestructura y cÃ³mo van a quedar las cosas [...] el modelado es un Ã¡rea muy grande gigantescaÂ» (IS1, 376-381); Â«el modelado es algo supremamente importante desarrollarlo de una forma profesional para que los software que nosotros fabricamos sean de la mejor calidadÂ» (IS1, 386-391). Â«El modelado tiende hacia [lo que] se estÃ¡ viendo con la inteligencia artificial [y] ciencia de datosÂ» (381-385).
- **UML**: Â«el lenguaje unificado de modelado [...] es independiente del lenguaje de programaciÃ³n que se utiliza para crear software; simplemente aquÃ­ se definen clases [y] esquemas grÃ¡ficos que simularÃ­an el comportamiento del software independientemente del tipo de lenguaje de programaciÃ³nÂ» (IS4, 16-27).
- **DiseÃ±o OO**: Â«los objetos emulan entidades reales del mundo real con propiedades valores atributos [...] similares a lo que tenemos en la vida real [...] en sus atributos y caracterÃ­sticas reflejen la realidad de la lÃ³gica de negocioÂ» (IS4, 28-41). Â«Este tipo de entidades son relacionales [o] no relacionalesÂ» (36-38).
- Â«el modelado es inmenso [e] inclusive necesita profesionales especializados en modelado de comportamiento, por ejemplo de videojuegos [o] de componentes electrÃ³nicosÂ» (IS3, 371-379).

### 6.2 Cuatro perspectivas / modelos [359-376]
| Modelo | QuÃ© muestra | NotaciÃ³n / detalle del tutor |
|---|---|---|
| **Contexto** | Â«expresan el contexto en el cual debe fluir el sistema [...] similares a los diagramas de flujo [...] desde el inicio hasta el final [que son] las fronterasÂ» (IS3, 24-33). | Â«normalmente se utilizan por funciones o por casos de usoÂ» (34-37). Â«No todo el mundo lo usan [ni] a todo el mundo le gustaÂ» (32-33). |
| **InteracciÃ³n** | Â«reflejan las interacciones entre el sistema [y lo que] ya existe [...] software, base de referencia [...] ese es el producto que vamos a entregar al sistemaÂ»; Â«representan la interacciÃ³n entre sistemas [que] se dan por roles y por permisosÂ» (IS3, 39-51). | Casos de uso, casos de abuso, diagramas de secuencia [362, 375]. Â«No todos lo usan [pero] el cliente que lo necesite igual se le plasma su diagramaÂ» (52-59). |
| **Estructural** | Â«la estructura interna de nuestro sistema a partir de las clases que es donde estÃ¡n representados [los objetos en] nuestros lenguajes de programaciÃ³nÂ» (IS3, 60-66). | Diagramas de clases, asociaciones y herencia [362, 365, 376]. |
| **Comportamiento** | Â«cÃ³mo responde dinÃ¡micamente el sistema a eventos internos y externosÂ» [361-362, 376]. | Diagramas de actividades y de estados; el tutor los asocia a Â«compuertas lÃ³gicas [...] entender cÃ³mo las compuertas dan lugar a los lenguajes de programaciÃ³n haciendo apertura o cierre de contextos lÃ³gicos: [si] el control estÃ¡ prendido [o] apagado [...] si se cumple tal cosaÂ» (IS3, 107-127). |

### 6.3 El modelo de datos: vacÃ­o seÃ±alado por el tutor
- Â«el libro no toca un modelo estructural que es [...] el modelo de bases de datos [...] pero es [...] lo mÃ¡s importante para abstraer la parte mÃ¡s importante del mapa de datosÂ» (IS3, 66-75).
- Â«un mapa de datos [es] quizÃ¡s mÃ¡s importante que el modelo de [clases] [...] un proyecto mediano puede tener cien doscientas clases pero el mapa de datos es lo principal: es lo que hace que las cosas tengan sentido de almacenamientoÂ» (IS3, 76-83).
- Â«los videojuegos guardan en sus datos imÃ¡genes secuencias tiempos canciones mÃºsica arte diagramas en 3D [...] puntajes [y] perfilesÂ» (IS3, 90-95). Â«No estamos hablando solamente de bases de datos [...] saber cÃ³mo van a ser estructurados nuestros datos estÃ¡ticos y dinÃ¡micos y a partir de ahÃ­ nuestra aplicaciÃ³n va a empezar a generar otras [cosas]Â» (96-106).
- Â«si el libro no llega a presentar el tema de datos yo me busco otro material y lo presentamos porque es importante [...] entender el tema de los datosÂ» (IS3, 129-136).

### 6.4 IngenierÃ­a dirigida por modelos (MDSD): el "pero" del tutor
- Â«hacia la Ã©poca del autor eso era un boom: se creÃ­a que los entornos de desarrollo pueden generar documentos a partir de casos de uso [y] diagrama de clases [y] una modelaciÃ³n de la base de datos y si usted ha compilado todo eso le genera el cÃ³digo necesario [el] primer prototipo del cÃ³digo fuenteÂ» (IS3, 137-147).
- **Resultado real**: Â«pero ese es el pero de todos: **no funcionÃ³**Â» (148-149). Â«Visual Studio 2011 [...] ya venÃ­a sin este tipo de cosas [los] proyectos de modelado ya no los trae. NetBeans despuÃ©s de usar [eso] tampoco lo implementÃ³ [porque] el consumo de recursos era demasiado para hacer los cÃ¡lculos necesarios para generar el cÃ³digoÂ» (150-158).
- Â«los entornos de desarrollo se quedaron con lo normal que es generar una aplicaciÃ³n maestra [base] con la cual usted puede empezar a generar todos sus sistemasÂ» (159-163). Visual Studio Â«es muy poderoso hoy dÃ­a [2018]Â» (167-169).

---

## 7. ARQUITECTURA DE SOFTWARE Y PATRONES

### 7.1 Cinco componentes para las decisiones de diseÃ±o arquitectÃ³nico
| # | Componente | Desarrollo del tutor |
|---|---|---|
| 1 | **Rendimiento** | Velocidad/capacidad de respuesta. |
| 2 | **Consumo de recursos** | Memoria RAM, cachÃ©, *buffer*: Â«por una mala prÃ¡ctica se pueden generar problemasÂ» (IS3, 184-186; IS4, 125-135). |
| 3 | **Seguridad** | Â«vulnerabilidad [y] protecciÃ³n [de] accesos a sistemas operativos [y] servidoresÂ»; decidir Â«mÃ¡quina virtual [o] servidor dedicado [o] mÃ¡quina compartida [o] hosting compartido que la protejaÂ»; **cadenas de custodia**: Â«documentos escritos en los cuales se registra algo que queda en consignaciÃ³n y en protecciÃ³n [puede ser] una base de datos [o] un discoÂ» (IS3, 186-201). |
| 4 | **Disponibilidad** | Â«no es mÃ¡s que tener un plan B en caso de que el plan A fallaÂ» (IS3, 202-204). |
| 5 | **Mantenibilidad** | Â«la posibilidad [de descomponer] en componentes pequeÃ±osÂ»; Â«el autor sugiere descomponer las cosas en programas pequeÃ±os pero a veces no se puedeÂ» (IS3, 205-210). Visual Studio/.NET Framework 4.7 permite Â«meter mÃ©todos dentro de mÃ©todosÂ» (C# 7), lo que mejora la mantenibilidad; Â«el concepto actual se llama [cÃ³digo limpio, transcrito como] "cÃ³digo dulce"Â» (211-223). |

> Â«digamos que el curso no estÃ¡ orientado hacia programaciÃ³n sino a las decisiones que toma un ingenieroÂ» (IS3, 223-227).

### 7.2 Vistas
Â«simplemente se hace referencia a la interfaz grÃ¡fica [que] puede ser la pantalla de su celular [...] la pantalla de la impresora [...] una tostadora conectada a internet [porque] hoy dÃ­a tenemos el **internet de las cosas**Â» (IS3, 228-238). Â«Los routers tienen una interfaz grÃ¡fica tipo web [se] ingresa por el navegador [a] la puerta de enlace y allÃ­ hace su gestiÃ³nÂ» (238-243). Â«Lo importante es que todas tengan una interacciÃ³n con el usuarioÂ» (244-247).

### 7.3 Patrones arquitectÃ³nicos
Â«estructuras recurrentes [y] hay muchÃ­simos tipos [...] los investigadores [y] desarrolladores de lenguajes procuran generar **frameworks** que permitan el **multi paradigma**: orientado a objetos, estructurado, orientado a eventos, orientado a servicios, multicapaÂ» (IS3, 248-265).

#### MVC (Modeloâ€“Vistaâ€“Controlador) [405-406]
| Componente | Responsabilidad |
|---|---|
| **Modelo** | Â«Encapsula el estado de la aplicaciÃ³n y la lÃ³gica de negocioÂ». |
| **Vista** | Â«Renderiza y gestiona la visualizaciÃ³n de los datos al usuarioÂ». |
| **Controlador** | Â«Gestiona la interacciÃ³n del usuario (teclado, mouse) y notifica cambios a la Vista y el ModeloÂ». |

```
                      |     CONTROLADOR     |
                      /                           (Acciones de  /                       \ (SelecciÃ³n
        Usuario)    /                         \  de Vista)
                   v                           v
          |   MODELO   | -----------------> |   VISTA    |
```
(informe, lÃ­neas 231-241)

#### Arquitectura en capas [406, 409, 411]
Â«Organiza los componentes del sistema en capas independientes, donde cada una depende exclusivamente de los servicios ofrecidos por la capa inmediatamente inferiorÂ». **Ventaja**: Â«localiza los cambios; es altamente portable y favorece el desarrollo incrementalÂ».

```
                                | (Llamadas de Servicio)
                                v
                                |
                                v
                                |
                                v
```
(informe, lÃ­neas 248-267)

> El Ã­ndice del informe (lÃ­nea 27) tambiÃ©n anuncia **repositorio** y **cliente-servidor** entre los patrones, pero el cuerpo del informe y las tutorÃ­as no los desarrollan. VÃ©ase Â§16.

### 7.4 EstandarizaciÃ³n de la comunicaciÃ³n entre aplicaciones
Â«no todas las aplicaciones hablan el mismo lenguaje [...] debe haber un mÃ©todo que nos permita comunicarnos entre aplicaciones y esos mÃ©todos deben ser regulados [y] atendidos por personal experto [y] mantenidos [y] aceptados para descripciÃ³n estandarizadaÂ» (IS3, 275-290). Â«Los servicios web [se] estandarizan a travÃ©s de la metodologÃ­a SOAP o XML y otro tipo de cosasÂ» (290-295). En las fuentes tambiÃ©n se citan REST y JSON en el apartado SOA (Â§12.10). Â«Si no cada uno harÃ­a lo que quisiera y volverÃ­amos al problema de la dÃ©cada de los 70 y de los 80Â» (296-302).

### 7.5 Arquitectura multiplataforma actual (modelo del tutor, IS3, 303-364)
- Â«el **framework** [marco de trabajo] lo envuelve todo [y] debe [tener] una cantidad de librerÃ­as que le permitan desde resolver un problema de vistas hasta un problema de rendimiento hasta visualizar lo que se estÃ¡ consumiendo en tiempo realÂ».
- **Tres componentes principales**:
  1. **Datos**: Â«base de datos, conectores, modelos y todo esto se refiere a datosÂ». **Regla**: Â«yo jamÃ¡s recomiendo que las clases [...] dedicadas al modelo hagan cÃ¡lculos [...] lo pueden hacer pero no lo deben hacer [...] hay una lÃ³gica de negocio para eso [y] hay unas extensiones para eso [...] los controladores hacen el cÃ¡lculo sobre los modelos porque el modelo es solamente la representaciÃ³n de la base de datosÂ» (324-342).
  2. **Controladores / *helper* / vistas**: Â«es todo lo que tiene que ver con la parte grÃ¡fica [...] la vista se ejecuta en un controlador y el *helper* ayuda a manipular ciertas cosas que a la vista le generan dinamismo [componentes dinÃ¡micos]Â» (343-350).
  3. **IntegraciÃ³n**: Â«integraciones con fuera [y] con dentro [y] con software de terceros [...] la lÃ³gica de negocio [y] las extensiones son totalmente lÃ³gicasÂ» (351-356).
- Â«esta arquitectura tal vez dure mucho tiempo [y] es la que estÃ¡ mandandoÂ» (361-364).

### 7.6 Cadena de custodia
Aparece en dos sentidos: (a) protecciÃ³n de informaciÃ³n/documentos Â«consignados y en protecciÃ³nÂ», y (b) registro de evidencia y logs de seguridad: Â«en este tema de la cadena de custodia de este tipo de informaciÃ³n debemos tener todo absolutamente todo documentado y toda la mayor cantidad de informaciÃ³n que se pueda guardarÂ» (IS7, 223-231).

---

## 8. DISEÃ‘O E IMPLEMENTACIÃ“N

### 8.1 Proceso de diseÃ±o estructurado OO [425-433]
1. Â«Comprender y definir el contexto y las fronteras externas del sistemaÂ».
2. Â«DiseÃ±ar la arquitectura globalÂ».
3. Â«Identificar los objetos lÃ³gicos principales en el dominio del negocioÂ».
4. Â«Desarrollar los modelos de diseÃ±o detalladosÂ».
> Â«el diseÃ±o y la implementaciÃ³n estÃ¡n intrÃ­nsecamente entrelazadosÂ» [425, 447].

### 8.2 Patrones de diseÃ±o (cap. 7 del libro)
- Â«[el autor] nos refleja muchas formas de solucionar nuestros problemas [...] vamos a la altura de la pÃ¡gina 186 [a] 190 a partir de la cual se ve en muchas formas de solucionar inconvenientes [y] muchas formas de diseÃ±arÂ» (IS4, 44-57).
- Â«algunas atienden a la teorÃ­a de las buenas prÃ¡cticas de programaciÃ³n, otras no, pero todas estÃ¡n inmersas en el tipo de posibilidades reales que se tienen con el lenguaje de programaciÃ³n y de las cosas que se necesitan resolverÂ» (50-57).
- Â«las buenas prÃ¡cticas de programaciÃ³n se adquieren con la experiencia y el estudioÂ» (58-59). DetrÃ¡s de cada lenguaje Â«siempre [hay] algÃºn equipo de investigaciÃ³n que crea el lenguaje [y] le genera el ensamblado [y] aporta la organizaciÃ³n internacional correspondiente para que revise los comportamientosÂ» (61-73); los investigadores Â«siempre estarÃ¡n resolviendo cosas del cÃ³digo para que a los programadores les sea mÃ¡s fÃ¡cil desarrollar, a los arquitectos diseÃ±ar, al integrador compilarÂ» (80-91).

### 8.3 IntegraciÃ³n, compilaciÃ³n y roles
- Con Â«equipos grandes [...] mÃ¡s de dos personas, tres o cuatro [...] y plataformas de integraciÃ³nÂ» se hacen comentarios y se integra Â«todo lo que estÃ¡ compilado [y] que compita bien [es decir] que baja [en] erroresÂ» (IS4, 92-104).
- Â«la labor de compilar todo esto [y] de integrar [y] unificar ramas de desarrollo [...] se deben manejar por una persona que sea como experto en ese tipo de cosasÂ» (104-113). Debe Â«verificarlo y compilar siempre con el Ã¡nimo de verificar que las cosas fueron hechas bien [y] hacer unas pruebas bÃ¡sicas del entorno de desarrolloÂ» (114-122).
- Â«el software es un tema electrÃ³nico y el tema electrÃ³nico puede generar cosas como [...] saturaciÃ³n de la memoria RAM, saturaciÃ³n de la cachÃ©, saturaciÃ³n del buffer [...] por una mala prÃ¡cticaÂ» (IS4, 123-135).
- Â«siempre verificar, teniendo en cuenta la reutilizaciÃ³n del cÃ³digo [y] la administraciÃ³n de la configuraciÃ³n [...] y el desarrollo del [sistema] huÃ©sped-objetivoÂ» (135-141).

### 8.4 ReutilizaciÃ³n, configuraciÃ³n y host-target
| Concepto | DefiniciÃ³n del tutor / informe |
|---|---|
| **ReutilizaciÃ³n de cÃ³digo** | Â«crear librerÃ­as [y] vendedores de negocios de las librerÃ­as y las pueden utilizar inclusive otros desarrolladores [...] en el equipo de desarrolloÂ» (IS4, 141-148); Â«evitar duplicar el cÃ³digo [...] una consulta, un cÃ¡lculo, un proceso se utiliza varias veces [y se escribe] una sola vez [con] parÃ¡metros diferentesÂ» (IS8, 108-121). |
| **AdministraciÃ³n de la configuraciÃ³n** | Â«todo aquello que se refiere a la forma como va a estar configurado el software [...] para un solo tipo de usuario [o] para muchos tipos de roles, quÃ© tipo de permisos, quÃ© tipo de atributos [...] no hacen parte de la generaciÃ³n de cÃ³digo fuente sino ya de la administraciÃ³n [...] para que el usuario lo use y lo configure a sus necesidadesÂ» (IS4, 148-162). |
| **Desarrollo huÃ©sped-objetivo (hostâ€“target)** | Â«el software suele desarrollarse en una mÃ¡quina potente equipada con IDEs avanzados, compiladores y editores UML (**HuÃ©sped/Host**), pero luego se traslada para su ejecuciÃ³n en una mÃ¡quina fÃ­sica independiente de destino (**Objetivo/Target**)Â» [443, 445-449]. Â«cuando el cliente estÃ¡ utilizando un dispositivo especÃ­fico, los esfuerzos de desarrollo necesarios [buscan] que ese tipo de dispositivos [y] sistemas operativos lo usen y no generen erroresÂ» (IS4, 169-175). Para sistemas embebidos se usan **simuladores** de hardware [445]. |

### 8.5 CÃ³digo abierto, derechos de autor y licencias (IS4, 182-283)
- Â«todo [...] cÃ³digo [que] llega a un compilador y lo convierte en cÃ³digo mÃ¡quina [...] al generar derechos de autor [y] propiedad intelectual, es decisiÃ³n personal o decisiÃ³n de la compaÃ±Ã­a [...] determinar las diferentes usos y atributos que se le van a dar a los tÃ©rminos de la licencia, los lÃ­mites y todo aquello que se puede hacerÂ» (182-201).
- **Dilema central (cita)**: Â«si lo deja muy libre se pierde la autorÃ­a principal y si lo deja muy cerrado no hay participaciÃ³n no hay aporte de la comunidad de desarrolladoresÂ» (202-207). Â«Es una temÃ¡tica que genera controversia [aunque] hoy dÃ­a ya no genera tantaÂ» (207-210).
- **Casos concretos**: Microsoft Â«liberÃ³ cÃ³digo fuente [en 2015] y generÃ³ [una] comunidad [de] desarrolladores que integran [...] proyectos de *open source* que fueran buenos como por ejemplo hoy dÃ­a [Node.js, ] Angular y otro tipo de [frameworks] de JavaScript que permiten un desarrollo web mucho mÃ¡s Ã¡gilÂ» (211-239); Â«compraron GitHubÂ» (213-216). Â«Ellos cobran [por] el entorno de desarrollo [Visual Studio]Â» (246-250). Oracle/Java Â«contratÃ³ un equipo de expertos investigadores que le aportaron [para] aquellas cosas que pronto pueden generar retrasos en las operaciones lÃ³gicasÂ» (258-264).
- Â«hay muchas formas de licenciar un software [...] hay muchas formas [como GPL] porque lo importante es que los tÃ©rminos los definamos claramente para que nuestro software sea lo que debe serÂ» (277-283).
- ConclusiÃ³n: Â«dejar algunas cosas a nivel cooperativo como aporte de la sociedad y otras cosas cobrarlas; sino no tendrÃ­a sentido [si] no aporta a la comunidad [y] si no se generan ingresos directosÂ» (268-277).

---

## 9. PRUEBAS DE SOFTWARE (V&V)

### 9.1 PropÃ³sito y los tres entornos
- Â«los entornos para la ingenierÃ­a software son tres tipos de desarrollo [y] entorno de pruebas [y entorno de] producciÃ³nÂ» (IS4, 288-293). Â«Las pruebas en los ambientes que se generen [deben] ser lo mÃ¡s parecido al entorno producciÃ³n a donde se vaya a colocar el producto terminadoÂ» (293-298).
- Ejemplo: Â«si es un videojuego debemos simular una consola [y] tener los dispositivos que emulen lo que vamos a necesitar; si es un controlador de algÃºn electro [...] debemos generar un control sobre su comportamientoÂ» (298-309). Â«Al tener esta emulaciÃ³n lo mÃ¡s idÃ©ntica posible se supera una de las brechas que se han tenido siempre entre desarrolladores y administradores [de] sistemasÂ» (309-314).
- **Brecha histÃ³rica**: Â«el desarrollador [desarrollaba] y [lo] envÃ­a[ba] a producciÃ³n y allÃ¡ el seÃ±or de la infraestructura [veÃ­a] como un nuevo [lo] pone a producir [y] cuÃ¡ntos recursos le asigna [y] si generaba fallos lo devuelve al desarrollador [...] empiezan a truncar los desarrollos y la entrega de proyectosÂ» (314-333). Hoy se supera Â«con temas como [Docker] y otro tipo de cosas que pueden hacer pruebas [en] ambientes controlados muy pequeÃ±os, generando imÃ¡genesÂ» (334-342).
- Â«lo mÃ¡s importante de todo este tipo de pruebas es llegar a generar satisfacciÃ³n en el usuarioÂ» (344-346).

### 9.2 Niveles de prueba [460-468]
| Nivel | QuiÃ©n lo ejecuta | QuÃ© verifica |
|---|---|---|
| **Pruebas de unidad** | Equipo de desarrollo | Â«el comportamiento de las clases y funciones aisladasÂ» [207, 462]. |
| **Pruebas de componentes** | Equipo de desarrollo | Â«conjuntos de unidades acopladas e interfacesÂ» [207, 462]. |
| **Pruebas de sistema** | Equipo de desarrollo | Â«las interacciones globales del sistema completoÂ» [206-207]. |
| **Versiones de prueba (*release testing*)** | Â«Un equipo de pruebas independiente para validar el sistema final antes de distribuirloÂ» [460]. | Sistema completo. |
| **Pruebas de usuario / aceptaciÃ³n** | Cliente final | Â«certificar si el sistema estÃ¡ listo para producciÃ³nÂ» [460, 467-468]; operaciones de creaciÃ³n, modificaciÃ³n, eliminaciÃ³n y actualizaciÃ³n de registros/archivos (IS4, 414-428). |
| **Alfa** | Usuarios Â«en el sitio del propio desarrolladorÂ» [208, 467]. | â€” |
| **Beta** | Â«Entrega del sistema preliminar a clientes potenciales externos para probar en producciÃ³n realÂ» [208, 467]. | â€” |

- **VerificaciÃ³n vs. validaciÃ³n**: Â«el sistema cumpla con sus especificaciones tÃ©cnicas (**VerificaciÃ³n**) y con las expectativas del negocio (**ValidaciÃ³n**)Â» [206, 769].

### 9.3 Pruebas constantes, contratadas y de terceros
- Â«el desarrollo dirigido a prueba [...] el tema de estar probando constantemente lo que se estÃ¡ haciendo es desgastante pero es mÃ¡s efectivo que solo [diseÃ±ar y] compilar [completo]Â» (IS4, 351-356). Â«Lo importante es hacer pruebas constantes [...] no cansarse de hacer pruebas porque **el testeo constante es en donde se va a determinar los errores y los fallos**Â» (369-373).
- Â«cuando se hacen agregaciones de [...] terceros de otras empresas [el] producto terminado se lo pueden estar entregando a una empresa especialista, por ejemplo en diseÃ±o [o] en [seguridad]" (356-366). Â«Los *frameworks* ya vienen probados [y] comprobados [...] lo Ãºnico que hay que hacer con los ensamblados es enseÃ±arlos a determinar las cosasÂ» (380-389).
- **Servicios contratados**: Â«puedo contratar un servicio que me [evalÃºe] vulnerabilidad [y] ataques de denegaciÃ³n de servicio [y] estrÃ©s [y] convergencia, digamos con el millÃ³n de consultas a este software durante una hora [y] miramos a ver quÃ© pasa [y] entregan sus reportes y sus anÃ¡lisisÂ» (IS4, 401-413).
- **Versionamiento**: Â«controlar el cÃ³digo fuente de lo que se libera [y] verificar que lo que se entrega cumple con lo que se pidiÃ³Â» (390-395); servicios de control de versiones permiten Â«devolver[se] al cambio [previo] [...] hacer combinaciones [merge] [y] trabajar sobre ramas *branch*Â» (395-400).

### 9.4 Desarrollo Dirigido por Pruebas (TDD)
Â«Es un enfoque del diseÃ±o Ã¡gil (pionero en **ProgramaciÃ³n Extrema - XP**) donde **las pruebas automatizadas se programan antes de escribir el propio cÃ³digo de producciÃ³n** [105, 114, 465]. El cÃ³digo se desarrolla incrementalmente; si el cÃ³digo pasa las pruebas, se refactoriza de inmediatoÂ» [465, 468].

### 9.5 Pruebas de usuario y experiencia de usuario (UX)
- Â«las pruebas de usuario son aquellas que se hacen de manera unitaria para interactuar el producto con el usuario para saber si [...] la creaciÃ³n [y] la modificaciÃ³n [y] eliminaciÃ³n [y] actualizaciÃ³n de [...] registros, archivos o cualquier otro tipo de cosas corresponde a lo que se tieneÂ» (IS4, 414-428).
- Â«que las personas [interactÃºen con el software] miren a ver quÃ© falla [y] en quÃ© se puede quedar, obviamente agregando los datos correspondientes y nosotros habiendo desarrollado una experiencia de usuario correctaÂ» (428-435).
- Â«el concepto de experiencia del usuario es muy grande y la usabilidad tiene que ver muchoÂ» (435-439). Â«Estamos en una Ã©poca donde [...] todo el software [debe] ser bonito, ser agradable, ser bello, tener cosas amigablesÂ» (439-444); Â«han cambiado mucho desde 2011 [...] las escuelas de diseÃ±oÂ» (444-448). Ejemplos citados: Apple/Steve Jobs, Android, Windows Phone, Â«gamepadÂ»; Â«han trabajado de la mano de expertos para desarrollar una experiencia adecuadaÂ» (469-474).
- Â«tiene componentes antropolÃ³gicos psicolÃ³gicos neurolÃ³gicos [...] inclusive tiene cosas de marketingÂ» (475-481).

### 9.6 Lectura recomendada sobre *testing* temprano (IS4, 482-506)
Â«hay una lectura de un muchacho espaÃ±ol [sobre] el *testing* temprano: caracterÃ­sticas, ventajas e inconvenientes y algunas experiencias reales de la **Universidad de Extremadura, en la escuela politÃ©cnica [...] en la facultad de ciencias informÃ¡ticas** [y] entrega un trabajo de grado [en una URL]Â». El tutor la recomienda: Â«[lo] hace de una forma tan interesante que los resultados son muy interesantes [...] enriquecerse con la experiencia de otros por lo que hayan documentado otras personasÂ».

---

## 10. CONFIABILIDAD, DISPONIBILIDAD, PROTECCIÃ“N Y SEGURIDAD

### 10.1 Propiedades de confiabilidad (cap. 11)
Â«la **disponibilidad y fiabilidad [y] protecciÃ³n y seguridad** son parte de las propiedades de la confiabilidad, asÃ­ tal cual como aparecen en pantalla [en] el libroÂ» (IS5/IS6, 12-21).

### 10.2 Disponibilidad y fiabilidad
- Â«cuando estamos hablando de un sistema real que estÃ¡ en producciÃ³n hay muchas formas de que el sistema colapse [y] genere errores de servidor como el 404 [o] el 500 [...] o los errores 400Â» (IS5/IS6, 22-29).
- Â«el tema de seguridad y confiabilidad es un tema Ã¡lgido muy fuerte tanto asÃ­ que pareciera ser un software que vive a nuestro softwareÂ» (31-34).
- Â«empresas como IBM, Microsoft y algunas veces Google han tenido la gentileza de crear servicios que permiten que nuestras aplicaciones corran en modo crÃ­tico sin caerse [...] una inteligencia artificial que detecta cuando una aplicaciÃ³n estÃ¡ caÃ­da o estÃ¡ a punto de caerse entonces le asigna mÃ¡s recursos [...] genera [clonaciones de] disco para que las bases de datos generen mÃ¡s recursos [...] todo esto en tiempo realÂ» (35-56). Â« Hay servicios generados para evitar caÃ­dasÂ» y Â«uno es mejor que otro dependiendo de lo que estemos buscandoÂ» (53-55).

### 10.3 ProtecciÃ³n
- Â«hoy dÃ­a [...] es muy complicado no utilizar *frameworks* o librerÃ­as o clases o cÃ³digo de terceros que no estÃ©n dentro de nuestro sistemaÂ» (IS5/IS6, 57-63) â€” se reutiliza para Â«agilizar funciones [...] ya estÃ¡n hechasÂ» (64-72).
- Riesgo: Â«ese cÃ³digo de terceros tiene problemas de compatibilidad con algunas plataformas y eso genera errores no esperadosÂ» (74-77); hay soporte Â«en plataformas como [Stack Overflow] o como [MSDN] [...] donde se comparte conocimiento entre desarrolladoresÂ» (78-83); a veces Â«toca generar las soluciones desde nuestro propio cÃ³digo: quÃ© fue lo que pasÃ³ hasta encontrar [y] buscar el error [y] resolverÂ» (84-87).
- RecomendaciÃ³n: Â«procurar utilizar compiladores y entornos de desarrollo que ya tengan [...] herramientas que permitan determinar el origen de los problemas de una manera un poco mÃ¡s completaÂ» (88-94).

### 10.4 Seguridad: casos concretos (IS5/IS6, 95-193)
- Â«actualmente los lenguajes de programaciÃ³n, *frameworks*, sistemas operativos y todo tipo de componentes asociados a la aplicaciÃ³n [...] hacen un conjunto de cosas que protegen [...] la informaciÃ³n [y] los recursos fÃ­sicosÂ» (97-108).
- **Caso Stuxnet (no nombrado)**: Â«en [...] centrales nucleares en IrÃ¡n fueron afectadas por un controlador de ventilaciÃ³n [de] fabricante [Microsoft] [...] la persona que hizo el atentado redujo la ventilaciÃ³n y la refrigeraciÃ³n de las plantas nucleares [con] intenciÃ³n de generar una catÃ¡strofeÂ» (112-125). Â«Estos tipos de software [no] se trasladaban ni siquiera a travÃ©s de los cables [sino] a travÃ©s de microondas [y] a travÃ©s del sonido [y] van de equipo en equipo [...] utilizando una firma que le pertenece a Microsoft [y] simulando algÃºn *driver* del sistema operativo nativo Windows donde se controlaban los mecanismos de refrigeraciÃ³nÂ» (126-138).
- **Caso WannaCry**: Â«se quedaban encriptados los sistemas operativos y afectÃ³ a muchas empresas sobre todo hospitales [donde] los presupuestos son crÃ­ticos y no se pueden dar el lujo de estar cambiando en tecnologÃ­a constantementeÂ» (139-148). Â«Los controladores de los equipos mÃ©dicos [y] de los rayos X [y] las ecografÃ­as [solo funcionan en] sistemas operativos antiguosÂ» (149-157); Â«Microsoft despertÃ³ a su equipo de [soporte para] XP [y] de todas formas dio soporte a muchos de esos hospitales para evitar el colapsoÂ» (158-163). Â«De todas formas hicieron un daÃ±o significativo [porque] se perdieron bases de datos [y] volver a reinstalar cosas [implicÃ³] perder informaciÃ³nÂ» (164-168).
- Â«la amenaza desconocida es muy grande y no sabemos por quÃ© dispositivos nos pueden atacar [...] el software engaÃ±a el procesador [y] engaÃ±a al antivirus o al software que analiza las amenazas [...] comportamientos anÃ³malos que pueden ser engaÃ±adosÂ» (169-188). Â«Hay que tomar [medidas] de protecciÃ³n [...] para proteger aplicaciones [e] informaciÃ³nÂ» (189-193).
- **Riesgo en Internet de las cosas mÃ©dica**: dispositivos conectados a internet Â«para enviar datos de manera remota, por ejemplo imÃ¡genes diagnÃ³sticas [y] controlar aparatos [...] en sala de cuidados intensivos donde se verifican [los] signos vitales [...] para que puedan detectar signos vitales anormales o seÃ±ales de alarma y dar una respuesta mientras llega el mÃ©dico tratanteÂ» (214-231). Â«Nos falta una mente perversa; [el] especialista en seguridad es una persona que debe estar buscando las conflictividades dentro del sistema; no es fÃ¡cil, es desgastanteÂ» (232-238).

### 10.5 Especificaciones de seguridad y protecciÃ³n
| EspecificaciÃ³n | Contenido |
|---|---|
| **Reglas escritas** | Â«al escribir las reglas definimos claramente lo que se debe hacer y esto de generar especificaciones hace parte mÃ¡s del diseÃ±o de sistemas, pero estamos hablando aquÃ­ [de] ingenierÃ­a requerimientosÂ» (IS5/IS6, 194-205). |
| **Riesgos conocidos y desconocidos** | Â«hay muchas formas como los fabricantes de lenguajes [y] entornos [y] sistemas operativos estÃ¡n trabajando el tema de seguridad, pero las amenanzas hoy dÃ­a son grandesÂ» (206-214). |
| **EspecificaciÃ³n de la protecciÃ³n** | Â«no sÃ³lo se refiere a la protecciÃ³n de datos [e] informaciÃ³n [y] estructura de la base de datos [...] tambiÃ©n se refiere a la forma como se va a proteger la vida e integridad del ser humano, sus bienes, sus activosÂ»; Â«deben ser determinadas desde el principio sobre todo cuando son software que comprometen vida [y] saludÂ» (240-253). |
| **EspecificaciÃ³n de fidelidad** | Â«aparece el tema de permitido / no permitido [y] roles [...] y ahÃ­ es donde la letra del documento tÃ©cnico de especificaciones pasa al cÃ³digo fuenteÂ» (254-263). |
| **EspecificaciÃ³n formal** | Â«el documento [donde] bien se consigna esa informaciÃ³nÂ»; Â«a la par que se va generando la documentaciÃ³n se va generando la verificaciÃ³n [...] en seguridad por lo menos una documentaciÃ³n bien bien bien adecuadaÂ» (265-281). |
| **Comprobaciones** | Â«acerca de los ingresos no permitidos sobre cosas que ya se [evaluaron] desde el desarrollo [y] que el cÃ³digo fuente o los *frameworks* o la red [permiten]Â» (291-297). |

### 10.6 Redundancia, diversidad y respaldo (cap. 13, IS7)
- Â«cuando leemos en el libro hallamos bÃ¡sicamente una palabra que se llama **respaldo**Â» (21-25); Â«por fuera del *backup*, la rÃ©plica [y] prueba [y] desarrollo y otro tipo de entornos donde nos podemos hallarÂ» (25-28).
- Â«el respaldo es aquello que hace que una aplicaciÃ³n sea confiable, es decir la capacidad de responder en momentos crÃ­ticosÂ» (28-31).
- Â«hay sistemas basados en inteligencias artificiales que pueden determinar momentos crÃ­ticos de operaciÃ³n de una aplicaciÃ³n y generar los diferentes respaldos [...] ya hay servicios que se encargan de hacer este tipo de cosas por nosotros con servidores muy poderososÂ» (36-48). Â«Pero a pesar de eso es bueno tener nuestras propias metodologÃ­as [para] garantizar un trabajo adicionalÂ» (49-52).
- **Citas clave**: Â«lo que no estÃ¡ escrito simplemente no se cuenta y solamente lo que estÃ¡ escrito y bien documentado de una manera adecuada es lo que realmente se puede estimar para decir que es un proceso confiableÂ» (54-59). Â«En el mundo de los sistemas puede pasar cualquier cosa en cualquier momentoÂ» (60-64): Â«las cosas mÃ¡s raras [y] extraÃ±as se pueden presentar en desarrollo [...] estÃ¡n compilando [y] algo funciona y dentro de una hora ya no sirveÂ» (65-70). Â«La tecnologÃ­a de los sistemas estÃ¡ basada en cÃ¡lculos de procesador y esos cÃ¡lculos en algÃºn momento pueden fallarÂ» (71-79).

### 10.7 Arquitecturas de sistemas confiables
- Â«hablamos de la **continuidad operativa a pesar de todo**: mecanismos de respaldo [y] de soporte en caso de falla [de] hardware [...] tener un compromiso con las actividades operativas y llegar a un nivel de soportar la operaciÃ³n a pesar de [todo]Â» (81-90).
- Â«no solo estÃ¡n basadas en el software, tambiÃ©n estÃ¡n basadas en el hardware y no podemos omitir ningÃºn detalle del cual tengamos conocimiento para escribirlo en un diseÃ±o propioÂ» (90-97).
- Â«los proveedores [...] tienen una serie de robots que ya cambian un disco daÃ±ado en tiempo real sin caer [las] aplicaciones [ni] cargar bases de datos [...] simplemente clonan [o] cargan en memoria [una] gigantesca cantidad de informaciÃ³n como puede ser un disco entero [...] y despuÃ©s van a disco duro para evitar caÃ­das de operaciÃ³n y todo esto se hace en tiempo realÂ» (98-111).

### 10.8 ProgramaciÃ³n confiable
- Â«no caer en la tentaciÃ³n de decir este lenguaje es mejor que este [otro], este *framework* es mejor que el otro [y] esta librerÃ­a es mejor que la otraÂ» (113-121); Â«siempre va a pasar porque este tipo de cosas estÃ¡n en constante evoluciÃ³n [...] todo el tiempo [hay] una vertiginosa corriente de cambios [...] se piensan, se hacen, se implementan, se les da soporte, [se] crecen, [y] despuÃ©s nacen otras cosas que los reemplazanÂ» (121-132).
- Â«lo importante es utilizar herramientas **maduras** que ya hayan pasado [por] el proceso de uso de temas crÃ­ticos [y] cosas complejas y que [...] sigan en constante evoluciÃ³n y que tengan una **comunidad fuerte** que lo respalde y les dÃ© soporteÂ» (133-140).

### 10.9 IngenierÃ­a de seguridad (cap. 14, IS7, 141-237)
- Temas: Â«ingenierÃ­a de seguridad y **gestiÃ³n del riesgo**, diseÃ±ado para la seguridad y **supervivencia del sistema**, y los **umbrales de desconocimiento**Â» (141-147).
- **Umbrales de desconocimiento**: Â«no conocemos la cantidad de posibles atacantes que pueden resultar de poner nuestro sistema [en] producciÃ³n, bien sea por envidia [o] porque la informaciÃ³n que tenemos es vital [y] crucial [o] porque la competencia es duraÂ» (147-159); Â«se desconocen las nuevas formas de atacar [y] se desconocen a los atacantes [y] las nuevas metodologÃ­as [...] el universo [electrÃ³nico] es muy vasto y [...] el software que utiliza para controlar este tipo de dispositivos es muy vastoÂ» (160-174).
- Â«para [la] seguridad informÃ¡tica es recomendable siempre estar en contacto con comunidades [...] de seguridad [y] de *hackers* para estar al tanto de noticias y diferentes temas [y] lo puede hacer con un perfil diferente al que se usarÃ­a dentro de la empresaÂ» (174-184). Â«La idea es aprender y desaprenderÂ» (185).
- Â«**los atacantes pueden ser internos o externos** y ese es un umbral impresionante del riesgo, muy grandeÂ» (192-196).
- **Control y registro**: Â«todas [...] las herramientas informÃ¡ticas [y] sistemas de informaciÃ³n [...] deben manejar un tema de el mayor control posible sobre las acciones del usuario y un registro lo mÃ¡s completo posible sobre esas acciones; no sÃ³lo es limitar accesos [...] generemos [logs] de errores, de fallos, de acciones [...] que permitan que las aplicaciones crezcan y sean controladas [y] se sepa quiÃ©n hizo quÃ© en quÃ© momento y cuÃ¡ndoÂ» (197-214).
- **Supervivencia del sistema**: Â«cuando hablamos de un software [...] crucial para la empresa [...] este software y sus componentes, su informaciÃ³n, sus bases de datos deben estar lo mÃ¡s seguras posibles y en este tema de la cadena de custodia [...] debemos tener todo absolutamente todo documentadoÂ» (215-230).
- **Cifra concreta**: Â«he manejado bases de datos que llegan hasta 12 [terabytes] en un mes solo manejando las excepciones y [los] erroresÂ» (230-234). Â«AsÃ­ toca, asÃ­ tocaÂ» (237).

### 10.10 CapÃ­tulo 15: garantÃ­a de calidad y seguridad (IS8, 12-98)
| Tema | Contenido |
|---|---|
| **AnÃ¡lisis estÃ¡tico** | Â«verifica el comportamiento de los componentes y de los recursos que se tienen a la mano; no es fÃ¡cil, se necesita una habilidad matemÃ¡tica muy grande y una capacidad de cÃ³mputo enorme porque [...] por el lado de los componentes es por donde ingresan los ataques de seguridad. Analizando quÃ© tipo de cosas hace una aplicaciÃ³n [y] la cantidad de cosas matemÃ¡ticas que hace [vemos] por dÃ³nde se filtran [las] peores [brechas] de seguridadÂ» (19-34). |
| **Pruebas de fiabilidad** | Â«hablan acerca de la funcionalidad pero tambiÃ©n de los elementos abstractos de la aplicaciÃ³n, es decir de aquellos componentes que reflejan los objetos que identifican nuestras entidadesÂ» (34-42). Â«La programaciÃ³n orientada a objetos ha hecho una labor grandiosa para este tipo de cosasÂ» (42-45). Â«A veces toca utilizar [...] interacciones [y] en las interacciones es donde mÃ¡s [fallan las] funciones [de] seguridadÂ» (46-52). |
| **Pruebas de seguridad** | Â«hoy dÃ­a se habla de seguridad en doble sentido [...] las aplicaciones [necesitan] mensajes de texto, llamadas, comprobaciÃ³n geomÃ©trica [y] otro tipo de cosas [...] canales VPN y otro tipo de tÃ©cnicas para evitar la vulneraciÃ³n de sitiosÂ» (53-63). Â«Nunca determinar dÃ³nde se va a vulnerar un sistema [...] lo que sÃ­ puede [ser] fÃ¡cil de utilizar [es] lo mejor que tengamos a la mano para proteger nuestra aplicaciÃ³nÂ» (64-69). |
| **Aseguramiento de procesos** | Â«los procesos son [importantes] sobre todo en paÃ­ses como este [Colombia] [por] el tema de certificados, tÃ­tulos [y] acreditaciones [...] eso nos garantiza que el trabajo sea bien hecho, [pero] no garantiza que las cosas se desarrollen bienÂ» (70-84). Â«Lo importante es que las personas sepan quÃ© es lo que estÃ¡n haciendo [y] sean capaces de soportar su actividad de manera tÃ©cnica y por escritoÂ» (86-90). Â«**NingÃºn profesional puede dar garantÃ­a** [de] [todo] [...] sobre todo en sistemas donde a veces las cosas como se ven no son lo que deberÃ­a serÂ» (91-98). |

---

## 11. EVOLUCIÃ“N Y MANTENIMIENTO DEL SOFTWARE

### 11.1 Leyes de Lehman [482-484]
| Ley | Enunciado |
|---|---|
| **1.Âª â€” Cambio continuo** | Â«Un programa usado en un entorno del mundo real debe cambiar de manera constante, de lo contrario, se volverÃ¡ progresivamente inÃºtilÂ». |
| **2.Âª â€” Complejidad creciente** | Â«A medida que el software evoluciona, su estructura interna tiende a degradarse y volverse mÃ¡s compleja, a menos que se invierta esfuerzo en mantenerla simple (refactorizaciÃ³n)Â». |
| **4.Âª â€” Estabilidad organizacional** | Â«La tasa de desarrollo a largo plazo es aproximadamente constante e independiente de los recursos dedicados, debido a las restricciones de comunicaciÃ³n y burocracias de la organizaciÃ³nÂ». |

```
                [Mantenimiento Preventivo / RefactorizaciÃ³n]
                                      |
                                      v
 | SISTEMA ORIGINAL | --> | CAMBIOS DE ADAPTACIÃ“N  | --> | SISTEMA EVOLUADO |
 |   (VersiÃ³n N)    |     |  Y PARCHES DE BUGS     |     |  (VersiÃ³n N+1)   |
                                      |
                                      v
                   [DegradaciÃ³n de la Estructura de CÃ³digo]
```

### 11.2 Tipos de mantenimiento [485, 490]
1. **ReparaciÃ³n de fallas (*bugs*)**: correcciÃ³n de errores de cÃ³digo o diseÃ±o identificados en producciÃ³n.
2. **AdaptaciÃ³n de plataforma**: modificaciÃ³n para nuevos sistemas operativos, procesadores o navegadores.
3. **ImplementaciÃ³n de nuevos requerimientos**: extensiÃ³n de funcionalidad ante nuevas demandas del negocio o competidores.

### 11.3 RefactorizaciÃ³n: criterio prÃ¡ctico (IS1, 177-206)
- Â«siempre se estÃ© buscando el cambio [y] mejoras aÃºn cuando se supone que funciona bien, es algo que debe ser la actitud de todas las personas que trabajamos en la tecnologÃ­aÂ».
- Â«una persona que [...] es aquella persona que lee el cÃ³digo que haya hecho un tercero [y] que le agrega pequeÃ±os pedacitos de mejoras pero **no reestructura toda la aplicaciÃ³n de manera traumÃ¡tica** [...] eso es algo muy complicado sobre todo de darle soporteÂ».
- Â«por tiempo y por presupuesto es muy costoso factorizar absolutamente todo un proyecto, pero sÃ­ se puede hacer mucho mejor hoy en dÃ­aÂ» (202-206).

### 11.4 Escalabilidad y ciclo de vida
- Â«la escalabilidad es el crecimiento a mediano y largo plazo [...] los software regularmente tienen un ciclo de vida [y] cambian porque las condiciones de mercado y las actualizaciones [y] mejoras en otro tipo de productos y procesos [...] hacen que sea necesario cambiar y eso es buenoÂ» (IS1, 157-169).
- Â«todo es susceptible de cambio [y] todo es susceptible de hacerlo mejorÂ» (IS2, 375-377).

---

## 12. TEMAS AVANZADOS Y REUTILIZACIÃ“N (caps. 16 y afines)

### 12.1 Panorama de la reutilizaciÃ³n (IS8, 99-125)
Â«generar funciones, mÃ©todos o diferente tipo de objetos que hagan cÃ¡lculos que estÃ©n dentro del proyecto y que puedan ser utilizados por diferentes Ã¡reas o componentes, pero siempre con el mismo fin: **evitar duplicar el cÃ³digo**Â». Â«Si sabemos que una consulta, un cÃ¡lculo, un proceso se utiliza varias veces, [se escribe] una sola vez [con] parÃ¡metros diferentes de entradasÂ». Â«Esto [se] ve mucho en programaciÃ³n orientada a objetos y a serviciosÂ» [123-124].

### 12.2 Marco temporal y cifras del tutor (IS8, 125-154)
- Â«en el 2011 cuando se escribiÃ³ este libro los *frameworks* no estÃ¡n tan avanzados como estÃ¡n hoy [2018] [y] las aplicaciones mÃ³viles [tampoco]Â» (126-131).
- Â«Microsoft en aquella Ã©poca tenÃ­a su framework bajo licencia y tiene libre [y] hoy solo cobra por [el] entorno de desarrollo; Google tiene libre inclusive es *open source*Â» (131-138).
- Â«los motores de base de datos [se] empezaron a trabajar con [NoSQL, transcrito como "un se cual no sÃ© cuÃ¡l"]: las relaciones estÃ¡n dadas en la aplicaciÃ³n mÃ¡s no en la base de datos [...] con [JSON] [...] bases poderosamente rÃ¡pidas [para] aplicaciones grandÃ­simas como por ejemplo Facebook, [Twitter y Google]Â» (138-148).
- **Cifras Literales del texto** (conservar tal cual, con advertencia de transcripciÃ³n): Â«Facebook que tiene casi 2 billones de personas [sic, probablemente "2 mil millones"], Twitter que tiene unos 400 millones de personas [y] Google que tiene no sÃ© los 3 mil 500 millones de usuarios a la fechaÂ» (149-154).

### 12.3 LÃ­neas de producto y catalogaciÃ³n
- Â«hay muchas formas de catalogar el software: [si] es escritorio, [si] es mÃ³vil, [si] es [web], [si] es una aplicaciÃ³n [de otras tecnologÃ­as] [...] bÃ¡sicamente para catalogar una aplicaciÃ³n [lo importante] es la cantidad de tecnologÃ­as que tocan y tambiÃ©n [...] que pueda ser **escalable a lo largo de tiempo** [y] tenga un crecimiento adecuadoÂ» (156-170).
- Â«[se mueren] muchÃ­simos proyectos de software [...] porque no tuvieron los desarrolladores o la gente que metiÃ³ su tiempo [con] visiÃ³n de crecimiento [para] utilizar las tecnologÃ­as en el momentoÂ» (171-177).
- Â«hay sistemas comerciales que permiten ser reutilizados [...] [estos] sistemas permiten escalar y generar cÃ³digo fuente agregando *plugins* [...] la dinÃ¡mica es diferente pero se ajustaÂ» (178-191).

### 12.4 Software como servicio (*SaaS*) y software a la medida
- Â«hoy en dÃ­a existe el concepto de **software como servicio**; [si] software es servicio entonces podemos [...] desarrollar un servicio [y] hacer algo a la medidaÂ» (193-208).
- **Cita clave**: Â«cuando uno toca un componente de un software y lo ajusta a sus necesidades **ya estÃ¡ haciendo software a la medida** y no es un componente en el marco de trabajoÂ» (209-213). Ejemplo: Â«tocar [Office] y le cambiaron componentes [de] cÃ¡lculo [y] personalizaciÃ³n, o [agregar] una funciÃ³n de ecuaciones diferenciales [...] lo usarÃ­a yo [y] serÃ­a a mi medidaÂ» (213-224).
- Â«todo el software que uno ve que habla de una empresa [o] de una persona natural o jurÃ­dica va a hablar siempre de software a la medida [y] software personalizadoÂ» (232-238).
- Â«hay muchas herramientas estandarizadas para hacer inteligencia artificial [y] estÃ¡n las galerÃ­as [y] observar, pero igual toca empezar a ajustarlas a mi negocio [y] a lo que yo verdaderamente necesito: estÃ¡ ahÃ­ muy linda y todo pero no me sirveÂ» (245-253).

### 12.5 Licencias y decisiones a largo plazo
- Â«[Es] una discusiÃ³n [entre] el software libre y el software [propietario] [...] no es desgastar[se] lo social a la hora de terminar haciendo herramientas: el propietario intelectual de la herramienta [decide] quÃ© hace con su herramienta [y] la deja libre [y] vende las partes [y] cobra por elloÂ» (261-271). Â«Lo importante es que la decisiÃ³n que se tome sea la correcta a largo plazoÂ» (276-278).
- Â«no podemos estar pensando en software cortoplacistas [...] creamos un software que tenga un modo [rÃ­gido] pero lo hacemos con esa limitante porque no puede trabajar en diferentes escenarios [ni] llegar a una tecnologÃ­a mÃ¡s reciente [...] nuestros [software] va a morir en algÃºn [momento] porque a diario las cosas cambianÂ» (278-291).

### 12.6 Internet de las cosas: ejemplo integral (IS8, 292-339)
- Â«hoy dÃ­a se estÃ¡ hablando del internet de las cosas: de pronto nuestra aplicaciÃ³n tiene que estar conectada a las [cosas]. Yo tengo un supermercado y le digo a los clientes que descarguen mi aplicaciÃ³n [y que] digiten esta URL en su electrodomÃ©stico [con] el teclado digital [...] y con eso yo voy a estar pendiente [y] usted me dirÃ¡ quÃ© tipo de cosas quiere que yo le envÃ­e [...] por ejemplo [que] se le ha acabado [un producto]: se le ha acabado la leche [y] las verduras y [yo genero] una notificaciÃ³n a su celularÂ» (292-312).
- Â«estÃ¡n integradas en internet otro tipo de microcomponentes [y] microprocesadores que no son los procesadores de un computador normal [...] aunque estÃ¡n conectados a internet son limitados al uso que se le quiere darÂ» (312-323).
- Â«la idea es que nuestra aplicaciÃ³n utilice *frameworks* de la mejor tecnologÃ­a posible para que problemas como interconexiÃ³n [e] interoperabilidad [e] integraciÃ³n [...] sean solucionables sin la necesidad de hacer grandes modificaciones al software; si nuestro sistema se extendiÃ³ a otras nacionalidades [y] paÃ­ses que tengamos la capacidad de extenderlo [...] sin que eso sea traumÃ¡ticoÂ» (324-339).

### 12.7 TecnologÃ­as, costos y lenguajes (IS8, 340-376)
- Â«hoy tengo el presupuesto [y] hay tecnologÃ­as que son mÃ¡s econÃ³micas [y] no todo el mundo puede comprarlas [...] hay otro tipo de software que son totalmente gratis [y] todo tipo de software son licenciados [...] [permiten] crear aplicaciones robustas y escalablesÂ» (340-350).
- Â«hay empresas que despuÃ©s de haber empezado con un framework crearon el propio porque ya se dieron cuenta de que no podÃ­an hacerlo [con Ã©l] porque tienen el presupuesto para hacerloÂ» (350-355); Â«Google [...] creÃ³ su propio lenguaje de programaciÃ³n, el **Go**, y crean aplicaciones de diferente Ã­ndole [...] y estÃ¡n creando con Java muchÃ­simas cosasÂ» (355-362).
- Â«[Microsoft] estÃ¡ metiendo [un] lenguaje de programaciÃ³n para integrar cosas [...] que superan lo que se puede hacer con Visual Basic [con] microcontroladores [...] pero con esteroidesÂ» (369-376).

### 12.8 Glosario de temas avanzados del informe [452, 601, 614-627, 649-661]
| Concepto | DefiniciÃ³n |
|---|---|
| **CBSE** (IngenierÃ­a de Software Basada en Componentes) | Â«Desarrollo de sistemas mediante la composiciÃ³n de componentes independientes y reutilizables que cumplen con un **modelo de componentes estÃ¡ndar** (ej. EJB, .NET, WebServices)Â» [452, 601]. |
| **SOA** (Arquitectura Orientada a Servicios) | Â«ConstrucciÃ³n de aplicaciones distribizadas utilizando **servicios Web** independientes expuestos de manera programÃ¡tica mediante protocolos estÃ¡ndar (ej. SOAP, XML, REST)Â» [625-627]. |
| **SaaS** | Â«Modelo de distribuciÃ³n donde las aplicaciones se ejecutan en servidores remotos y se proporciona acceso basado en Web (clientes ligeros en navegadores) [...] enfoque de multitenencia y alta escalabilidadÂ» [614, 620, 622]. |
| **AOSE** (Orientada a Aspectos) | Aborda la **dispersiÃ³n** (*scattering*) y el **enredo** (*tangling*) de **requerimientos transversales** (*cross-cutting concerns*) como seguridad o autenticaciÃ³n [649, 661]. |
| â†’ *Aspecto* | Â«Encapsula una competencia transversal que puede aplicarse en varios lugaresÂ» [649, 748]. |
| â†’ *Punto de enlace (join point)* | Â«Punto de ejecuciÃ³n del cÃ³digo central donde puede tejerse un aspecto (ej. la llamada a un mÃ©todo de base de datos)Â» [649, 657]. |
| â†’ *Punto de corte (pointcut)* | Â«PatrÃ³n que define un conjunto de puntos de enlaceÂ» [649, 658]. |
| â†’ *Consejo (advice)* | Â«El cÃ³digo de acciÃ³n que implementa la funcionalidad del aspectoÂ» [658]. |
| â†’ *Tejedor (weaver)* | Â«Compilador automatizado que teje los aspectos en la lÃ³gica del cÃ³digo centralÂ» [649, 748]. |

---

## 13. GESTIÃ“N DE PROYECTOS, MÃ‰TRICAS Y CALIDAD

### 13.1 PlaneaciÃ³n y gestiÃ³n
Â«La gestiÃ³n de proyectos garantiza que el software se entregue a tiempo, dentro del presupuesto y cumpliendo los estÃ¡ndares de calidad esperadosÂ» [667-668]. Â«Las decisiones que se tomen deben ser adecuadas para no generar pÃ©rdidas [ni] problemas innecesarios como demandasÂ» (IS1, 276-283).

### 13.2 COCOMO II (*Constructive Cost Model*) [635-642]
Â«Modelo matemÃ¡tico algorÃ­tmico estructurado que utiliza fÃ³rmulas calibradas basadas en datos empÃ­ricos e histÃ³ricos de proyectos previos para estimar el esfuerzo y el calendario necesarios para completar el desarrolloÂ».

| Modelo de estimaciÃ³n | Momento | Base |
|---|---|---|
| **ComposiciÃ³n de aplicaciÃ³n** | Fases iniciales (RAD / base de datos / lenguajes de *scripting*). | Â«Se basa en puntos de aplicaciÃ³nÂ» [638, 640]. |
| **DiseÃ±o temprano** | EstimaciÃ³n intermedia. | Â«Basada en requerimientos generales y opciones de diseÃ±o inicialesÂ» [639-640]. |
| **Posarquitectura** | EstimaciÃ³n detallada y precisa. | Â«Calibrada una vez que la arquitectura del sistema ha sido definida formalmenteÂ» [640-642]. |

### 13.3 AdministraciÃ³n de la ConfiguraciÃ³n (CM) [681, 705-710]
Â«Controla la evoluciÃ³n del software mediante procedimientos y herramientas automatizadas para gestionar las versiones y el cambio en los entregablesÂ».
- **AdministraciÃ³n del cambio**: Â«evaluar el impacto de coste y beneficio de los cambios propuestos en los requerimientos aprobados antes de modificarlos en el cÃ³digoÂ» [706-707].
- **GestiÃ³n de versiones**: Â«controlar las versiones de cada archivo de cÃ³digo fuente (ej. Subversion, CVS)Â» [690, 720]; permite la **ramificaciÃ³n** (*branching*) para desarrollo paralelo y la posterior **combinaciÃ³n** (*merging*) [708-709]. En 2018: GitHub, GitLab y Atlassian (Jira/Confluence) [22, 23, 64].
- **ConstrucciÃ³n del sistema (*build*)**: Â«compilar, configurar y vincular todos los archivos de cÃ³digo para generar un sistema ejecutableÂ» [707, 710].
- **Versionamiento del tutor**: Â«controlar el cÃ³digo fuente de lo que se libera [y] verificar que lo que se entrega cumple con lo que se pidiÃ³Â» (IS4, 390-395).

### 13.4 CMMI â€” Modelo de Madurez de Procesos [722, 732-736]
Â«La calidad del producto final estÃ¡ Ã­ntimamente influenciada por la calidad del proceso utilizado para su diseÃ±o y desarrolloÂ» [657, 722]. Escala de **6 niveles (0-5)**:

| Nivel | Nombre | CaracterÃ­stica |
|---|---|---|
| 0 | **Incompleto** | Â«Al menos no se satisface una de las metas especÃ­ficas del procesoÂ». |
| 1 | **Realizado** | Â«Se satisfacen las metas bÃ¡sicas y se comunica el alcance del trabajo al equipoÂ». |
| 2 | **Gestionado** | Â«Se establecen polÃ­ticas que definen cuÃ¡ndo debe usarse cada proceso, con planes documentados y monitorizaciÃ³n formalÂ». |
| 3 | **Definido** | Â«El proceso estÃ¡ institucionalizado de manera uniforme e independiente a lo largo de toda la organizaciÃ³nÂ». |
| 4 | **Gestionado cuantitativamente** | Â«Control matemÃ¡tico de calidad basado en mÃ©tricas estadÃ­sticas precisas del procesoÂ». |
| 5 | **Optimizado** | Â«Mejora continua mediante anÃ¡lisis causal de raÃ­z de defectos y refinamiento automÃ¡tico de procesosÂ». |

> Contraste del tutor sobre certificaciones: Â«eso nos garantiza que el trabajo sea bien hecho, [pero] no garantiza que las cosas se desarrollen bien [...] lo importante es que las personas sepan quÃ© es lo que estÃ¡n haciendo [y] sean capaces de soportar su actividad de manera tÃ©cnica y por escritoÂ» (IS8, 76-90).

### 13.5 MÃ©tricas y cifras â€” tabla de consulta rÃ¡pida
| Cifra | Significado | Fuente |
|---:|---|---|
| **7 aÃ±os** | Diferencia entre la ediciÃ³n del libro (2011) y las tutorÃ­as (2018). | introIS, 37-41; informe [10, 822] |
| **6 aÃ±os** | Experiencia del tutor en el sector tecnolÃ³gico. | introIS, 30-32 |
| **4 actividades** | EspecificaciÃ³n, diseÃ±o e implementaciÃ³n, validaciÃ³n, evoluciÃ³n. | IS1, 116-130; [173-174] |
| **5 fases** | Cascada: requerimientos, diseÃ±o, implementaciÃ³n/prueba, integraciÃ³n, operaciÃ³n/mantenimiento. | [181-183] |
| **4 fases** | RUP: concepciÃ³n, elaboraciÃ³n, construcciÃ³n, transiciÃ³n. | [221-223] |
| **8 principios** | CÃ³digo Ã©tico ACM/IEEE. | [159-160] |
| **4 niveles** | Pruebas de desarrollo: unidad, componentes, sistema (+ release, + usuario/alfa/beta). | [460-468] |
| **75 % / 25 %** | Reparto de tiempo del tutor: desarrollo/compilaciÃ³n vs. pruebas. | IS2, 302-307 |
| **144 â†’ 256 caracteres** | Regla prÃ¡ctica para redactar requerimientos/documentaciÃ³n concisos (Twitter). | IS2, 206-212; IS5/6, 311-318 |
| **100-200 clases** | TamaÃ±o tÃ­pico de un proyecto mediano frente a la importancia del mapa de datos. | IS3, 78-82 |
| **1.000 pÃ¡ginas** | Ejemplo real de documentos de especificaciones tÃ©cnicas. | IS5/6, 327-338 |
| **1.000.000 de peticiones / 1 hora** | Prueba de estrÃ©s contratada. | IS4, 404-410 |
| **12 TB / mes** | Base de datos de excepciones y errores manejada por el tutor. | IS7, 231-234 |
| **6 niveles (0-5)** | CMMI. | [732] |
| **3 modelos** | COCOMO II: composiciÃ³n de aplicaciÃ³n, diseÃ±o temprano, posarquitectura. | [638-642] |
| **5 componentes** | Decisiones de arquitectura: rendimiento, recursos, seguridad, disponibilidad, mantenibilidad. | IS3, 181-210 |
| **3 entornos** | Desarrollo, pruebas, producciÃ³n. | IS4, 288-293 |
| **3 tipos de mantenimiento** | Bug fixing, adaptaciÃ³n, nuevos requerimientos. | [485, 490] |
| **~2.000 M / 400 M / 3.500 M** | Usuarios citados de Facebook / Twitter / Google (transcripciÃ³n dudosa). | IS8, 149-154 |

---

## 14. LÃNEA DE TIEMPO COMPARATIVA 2011 vs. 2018 (aporte central del informe)

| Tema | Panorama 2011 (libro) | Realidad 2018 (tutor) |
|---|---|---|
| **Control de versiones** | TFS / sistemas locales, Subversion, CVS [22, 690, 720]. | GitHub, GitLab, Jira/Confluence estandarizados globalmente; colaboraciÃ³n distribuida asÃ­ncrona [22, 23, 64]. |
| **Respaldo y continuidad** | Servidores de respaldo rÃ­gidos; *backup*, rÃ©plica, diversidad [90]. | IBM Cloud, Microsoft Azure, Google Cloud con IA y robots que clonan discos y asignan CPU/RAM **en tiempo real sin caÃ­da** [72-73, 80, 90]. |
| **Pruebas** | Entornos de prueba separados; despliegue a producciÃ³n con fricciÃ³n entre desarrolladores e infraestructura [314-333]. | Docker y entornos controlados pequeÃ±os con imÃ¡genes; pruebas contratadas de vulnerabilidad/estrÃ©s [334-342, 401-413]. |
| **Datos y monitoreo** | Excepciones como flujos simples. | Bases de excepciones de hasta **12 TB/mes** en el sector financiero [93, 96]. |
| **CÃ³digo abierto** | Microsoft todavÃ­a percibida como "el malo de la pelÃ­cula". | Microsoft liberÃ³ .NET en 2015 y comprÃ³ GitHub; Angular, Node.js, VS Code; modelo de negocio centrado en entorno de desarrollo y licencias [211-250]. |
| **Arquitectura** | Patrones clÃ¡sicos (MVC, capas). | *Frameworks* multi-paradigma, JSON/NoSQL, SaaS, IoT, microcontroladores conectados; imposiciÃ³n de estÃ¡ndares SOAP/XML/REST [138-153, 248-265, 292-339]. |
| **Modelado** | MDSD / generaciÃ³n de cÃ³digo desde UML como "boom". | Â«No funcionÃ³Â»: Visual Studio 2011 y NetBeans abandonaron los proyectos de modelado por consumo de recursos [137-163]. |

**SÃ­ntesis educativa del informe** [396-397]: Â«La IngenierÃ­a de Software profesional requiere un sano equilibrio entre **la disciplina teÃ³rica estructurada** del libro guÃ­a de Ian Sommerville y **la flexibilidad prÃ¡ctica orientada al valor de negocio** resaltada por Jason Rosso. El Ã©xito del ingeniero moderno radica en comprender los flujos formales de proceso pero sabiendo aplicar la "plastilina informÃ¡tica" cuando el proyecto requiera agilidad de entendimiento inmediato con el cliente.Â»

---

## 15. ÃNDICE DE CITAS TEXTUALES SELECCIONADAS (para memorizar o usar en exÃ¡menes)

1. Â«todo lo que sea software tiene que con electrÃ³nicaÂ» â€” IS1, 28-30.
2. Â«conjunto coherente de actividades para producir softwareÂ» â€” IS1, 113-115.
3. Â«por tiempo y por presupuesto es muy costoso factorizar absolutamente todo un proyectoÂ» â€” IS1, 202-204.
4. Â«el canal de comunicaciÃ³n sea lineal [...] pero que no haya un telÃ©fono rotoÂ» â€” IS2, 50-54.
5. Â«la programaciÃ³n extrema estÃ¡ regida por el tiempo el tiempo de entrega el tiempo de pruebas el tiempo de producciÃ³nÂ» â€” IS2, 57-60.
6. Â«todos los dÃ­as se van colocando las prioridadesÂ» (Scrum) â€” IS2, 109-111.
7. Â«el login debe ser mediante mensaje de texto enviado [al] mÃ³vil del usuarioÂ» â€” IS2, 200-205.
8. Â«setenta y cinco por ciento de tiempo desarrollando y compilando y un 25 por ciento de tiempo haciendo pruebasÂ» â€” IS2, 302-307.
9. Â«todo es susceptible de cambio nada es producto terminadoÂ» â€” IS2, 366-369.
10. Â«a veces la plastilina [que] mÃ¡s [me] funcionÃ³ mejor que el documento textoÂ» â€” IS2, 414-416.
11. Â«la plastilina expresa en un solo componente lo que se quiere expresar en muchas palabrasÂ» â€” IS3, 403-406.
12. Â«yo jamÃ¡s recomiendo que las clases [...] dedicadas al modelo hagan cÃ¡lculosÂ» â€” IS3, 329-336.
13. Â«la disponibilidad no es mÃ¡s que tener un plan B en caso de que el plan A fallaÂ» â€” IS3, 202-204.
14. Â«el modelo es solamente la representaciÃ³n de la base de datosÂ» â€” IS3, 339-342.
15. Â«los objetos emulan entidades reales del mundo real con propiedades valores atributosÂ» â€” IS4, 28-35.
16. Â«las buenas prÃ¡cticas de programaciÃ³n se adquieren con la experiencia y el estudioÂ» â€” IS4, 58-59.
17. Â«el software es un tema electrÃ³nico [...] saturaciÃ³n de la memoria RAM [y] de la cachÃ© [y] del bufferÂ» â€” IS4, 123-135.
18. Â«si lo deja muy libre se pierde la autorÃ­a principal y si lo deja muy cerrado no hay participaciÃ³nÂ» â€” IS4, 202-207.
19. Â«el testeo constante es en donde se va a determinar los errores y los fallosÂ» â€” IS4, 370-373.
20. Â«lo mÃ¡s importante de todo este tipo de pruebas es llegar a generar satisfacciÃ³n en el usuarioÂ» â€” IS4, 344-346.
21. Â«no vale la pena reinventar la rueda no vale la pena descubrir la leche calienteÂ» â€” IS5/IS6, 67-70.
22. Â«al escribir las reglas definimos claramente lo que se debe hacerÂ» â€” IS5/IS6, 198-203.
23. Â«el exceso de documentaciÃ³n genera problemasÂ» â€” IS5/IS6, 350-351.
24. Â«lo que no estÃ¡ escrito simplemente no se cuentaÂ» â€” IS7, 54-56.
25. Â«en el mundo de los sistemas puede pasar cualquier cosa en cualquier momentoÂ» â€” IS7, 60-64.
26. Â«los atacantes pueden ser internos o externos y ese es un umbral impresionante del riesgoÂ» â€” IS7, 192-196.
27. Â«se sepa quiÃ©n hizo quÃ© en quÃ© momento y cuÃ¡ndoÂ» â€” IS7, 210-214.
28. Â«ningÃºn profesional puede dar garantÃ­aÂ» â€” IS8, 92-94.
29. Â«evitar duplicar el cÃ³digo [...] una sola vez [con] parÃ¡metros diferentes de entradasÂ» â€” IS8, 108-121.
30. Â«cuando uno toca un componente [...] y lo ajusta a sus necesidades ya estÃ¡ haciendo software a la medidaÂ» â€” IS8, 209-213.
31. Â«la decisiÃ³n que se tome sea la correcta a largo plazoÂ» â€” IS8, 276-278.

---

## 16. TEMAS SOLICITADOS QUE NO ESTÃN DESARROLLADOS EN LOS TEXTOS (complemento acadÃ©mico â€” NO atribuible a Sommerville/Rosso en este corpus)

> Esta secciÃ³n existe para que el manual sea completo frente a la lista de temas pedida. **No aparece en los 10 archivos**; se ofrece como esquema estÃ¡ndar de referencia, debidamente marcado.

### 16.1 Modelo V (*Verification and Validation*)
- DefiniciÃ³n estÃ¡ndar: extensiÃ³n de la cascada en la que cada fase de desarrollo tiene una fase de verificaciÃ³n simÃ©trica, formando una "V". Las fases descendentes (requerimientos â†’ diseÃ±o de sistema â†’ diseÃ±o detallado â†’ codificaciÃ³n) se emparejan con las ascendentes (pruebas de unidad â†’ integraciÃ³n â†’ prueba de sistema â†’ aceptaciÃ³n).
- RelaciÃ³n con el corpus: las fases de prueba sÃ­ aparecen (Â§9.2), pero **el diagrama en V y su terminologÃ­a no mencionan en los textos**.

### 16.2 Scrum detallado
- El corpus solo alude a Â«un dÃ­a de proyectoÂ» y a Â«todos los dÃ­as se van colocando las prioridadesÂ» (Â§4.7). No describe **roles** (Product Owner, Scrum Master, equipo), **ceremonias** (Sprint, Daily Scrum, revisiÃ³n, retrospectiva) ni **artefactos** (Product Backlog, Sprint Backlog, incremento).
- Esquema estÃ¡ndar: ciclos de 1-4 semanas (*sprints*), backlog priorizado por valor de negocio, daily de 15 minutos, revisiÃ³n con el cliente, retrospectiva del equipo.

### 16.3 Lean Software Development
- **No aparece en ningÃºn archivo**. Esquema estÃ¡ndar: siete principios (eliminar desperdicios, ampliar el aprendizaje, decidir lo mÃ¡s tarde posible, entregar lo mÃ¡s rÃ¡pido posible, empoderar al equipo, construir calidad desde el inicio, ver el todo). Origen en *Lean Manufacturing* (Toyota) y popularizaciÃ³n en software por Mary y Tom Poppendieck (2003).

### 16.4 Modelo en espiral como paradigma general
- El corpus solo usa "espiral" para el proceso de requerimientos (Â§5.4). La espiral de **Barry Boehm (1988)** es un modelo de riesgo: cada vuelta incluye determinaciÃ³n de objetivos, identificaciÃ³n y resoluciÃ³n de riesgos, desarrollo/validaciÃ³n y planeaciÃ³n de la siguiente iteraciÃ³n; adecuado para proyectos grandes, costosos y con incertidumbre alta.
- **No atribuir a Sommerville/Rosso** porque no estÃ¡ en los textos.

### 16.5 XP prÃ¡ctica (mÃ¡s allÃ¡ de "regido por el tiempo")
- El corpus nombra XP y TDD, pero no enumera las prÃ¡cticas canÃ³nicas: *pair programming*, integraciÃ³n continua, refactorizaciÃ³n, releases pequeÃ±os, propiedad colectiva del cÃ³digo, estÃ¡ndares de codificaciÃ³n, cliente *in-site*, juegos de planeaciÃ³n.

### 16.6 MÃ©tricas de cÃ³digo y de proyecto
- Los textos solo ofrecen COCOMO II, CMMI y las cifras de Â§13.5. No hay mÃ©tricas de complejidad ciclomÃ¡tica, lÃ­neas de cÃ³digo (LOC), acoplamiento/cohesiÃ³n, *velocity*, *burn-down* ni tasa de defectos. Estas son complementos habituales de un manual de MÃ©tricas de Software.

---

## 17. CHECKLIST DE REPASO (preguntas que el corpus permite responder)

1. Â¿CuÃ¡l es la diferencia entre IS, ciencias de la computaciÃ³n e ingenierÃ­a de sistemas? Â¿DÃ³nde queda el hardware y por quÃ©?
2. Defina "proceso de software" con las palabras del autor y nombre las cuatro actividades genÃ©ricas.
3. Compare cascada e incremental: fases, ventajas, desventajas y tipo de cliente apto.
4. Â¿Por quÃ© el tutor prefiere SCRUM/Ã¡gil sobre las agendas rÃ­gidas? Cite el "telÃ©fono roto".
5. Â¿QuÃ© es XP y cÃ³mo se relate con TDD? Â¿QuÃ© porcentaje de tiempo dedica el tutor a pruebas?
6. Diferencie requerimientos funcionales y no funcionales; dÃ© un ejemplo de cada uno y las tres clases de no funcionales.
7. Dibuje de memoria la espiral de ingenierÃ­a de requerimientos (4 etapas).
8. Â¿QuÃ© es la "plastilina informÃ¡tica" y quÃ© problema resuelve frente a los documentos de 1.000 pÃ¡ginas?
9. Enuncie los cuatro modelos de Sommerville (contexto, interacciÃ³n, estructura, comportamiento) y las notaciones UML asociadas. Â¿QuÃ© modelo falta en el libro segÃºn el tutor y por quÃ© es importante?
10. Â¿QuÃ© pasÃ³ con la ingenierÃ­a dirigida por modelos en Visual Studio 2011 y NetBeans?
11. Liste las cinco decisiones arquitectÃ³nicas y explique "plan B", "cadena de custodia" y "componentes pequeÃ±os".
12. En MVC, Â¿quiÃ©n notifica cambios a quiÃ©n? Â¿Por quÃ© el modelo no debe hacer cÃ¡lculos segÃºn el tutor?
13. Diferencie host y target; mencione el rol del simulador.
14. Explique el dilema licenciamiento libre vs. cerrado con la cita del tutor y los casos Microsoft 2015 / GitHub / Angular.
15. Enumere los tres entornos y los niveles de prueba (unidad, componente, sistema, release, alfa, beta). Defina verificaciÃ³n vs. validaciÃ³n.
16. Â¿QuÃ© es el anÃ¡lisis estÃ¡tico y por quÃ© es difÃ­cil? Mencione las pruebas de fiabilidad y seguridad del cap. 15.
17. Relacione disponibilidad, fiabilidad, protecciÃ³n y seguridad con la "confiabilidad"; explique los errores 404/500/400 y el papel de la IA en la nube.
18. Narre los casos Stuxnet y WannaCry tal como los cuenta el tutor y extraiga la lecciÃ³n de seguridad.
19. Enuncie las leyes de Lehman 1, 2 y 4 y los tres tipos de mantenimiento.
20. Defina CBSE, SOA, SaaS y AOSE con sus tÃ©rminos (join point, pointcut, advice, weaver, scattering, tangling).
21. Â¿CuÃ¡les son los tres modelos de estimaciÃ³n de COCOMO II? Â¿QuÃ© mide el nivel 4 de CMMI?
22. Construya una tabla 2011 vs. 2018 con al menos cinco filas (versionamiento, nube, pruebas, datos, cÃ³digo abierto).
23. Â¿QuÃ© problemas de interconexiÃ³n plantea el ejemplo del supermercado/IoT y cÃ³mo se resuelven segÃºn el tutor?
24. Identifique los temas del temario (V, Lean, Scrum detallado) que NO estÃ¡n en las fuentes y por quÃ© se han marcado como complemento.

---

**Fin del documento.** Notas construidas Ã­ntegramente a partir de los 10 archivos indicados; las secciones 16 y las aclaraciones entre corchetes son las Ãºnicas adiciones editoriales y estÃ¡n seÃ±aladas como tales.
