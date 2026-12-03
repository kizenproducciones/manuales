# FICHA RÁPIDA — METODOLOGÍAS Y CALIDAD DEL SOFTWARE

*Impresa en una hoja: repaso de 5 minutos antes de la prueba. El desarrollo completo está en `MANUAL_METODOLOGIAS.md`.*

---

## 1. Los números que siempre caen

| Concepto | Cifra |
|---|---|
| Actividades Pressman / Sommerville / sombrilla | **5 / 4 / 8** |
| Dominios del software / atributos Web Apps | **7 / 11** |
| Diferencias de adaptación del proceso | **9** |
| Pareto en pruebas | **80 % errores en 20 % componentes** |
| Carga impredecible web / disponibilidad | **100 → 10.000 usuarios** / **24×365** |
| Duración máxima de una RTF | **< 2 h** |
| MediRegion | **6 meses · 8 REQ · 3 roles · 4 fases · Must ≤ 50 %** |
| SimulaFin | **18 días · 6 iteraciones · 7 entidades · 16 CU · 15 pruebas** |
| CPM 1 / CPM 2 | **21 días A-C-F-H** / **35 días A-B-C-F-G-I-J** |
| Ej. densidad / McCabe / clínica / DRE | **4 y 6 def/KLOC** / **V(G)=5, 4 casos** / **99,79 %** / **70 %** |

## 2. Fórmulas

```
Densidad        = Defectos / KLOC
V(G)            = Decisiones + 1 = E − N + 2        (E = arcos)
MTTF            = Horas operación / N.º fallos
MTTR            = Tiempo reparación / N.º fallos
MTBF            = MTTF + MTTR
Disponibilidad  = Activo / Total × 100
DRE             = E / (E + D)                        (E = errores antes de entrega)
ER              = P × C
PERT            = (O + 4M + P) / 6
IRC             = CPTR / CPTC     (tiempo)
IRCS            = CPTR / CRTR     (presupuesto)
CPM: ES=max(EF prec.) · EF=ES+d · LF=min(LS suc.) · LS=LF−d · holgura=LS−ES
Costo error: x → 5x → 20x → 50x → 100x
```

## 3. Secuencias que hay que saber de memoria

**Proceso (Pressman):** Comunicación → Planeación → Modelado → Construcción → Despliegue
**Proceso (Sommerville):** Especificación → Diseño e implementación → Validación → Evolución
**Ingeniería de requisitos:** Elicitación → Negociación → MoSCoW → IEEE 830 → Verificación
**IR como espiral:** Factibilidad → Adquisición/análisis → Especificación → Validación
**MediRegion:** 4 fases = Conflictos → Negociación → MoSCoW → IEEE 830 + presentación
**Negociación (Pressman):** Actores/agendas → Viabilidad → Conflictos → Acuerdo *win-win*
**Reingeniería:** Inventario → Documentos → Ingeniería inversa → Reestructura → Ingeniería hacia adelante
**RMMM:** Mitigación → Monitoreo → Manejo (con disparador)

## 4. Plantilla IEEE 830 (6 campos)

```
CÓDIGO DE TRAZABILIDAD · NOMBRE · TIPO (F/RNF) · ACTOR PRINCIPAL
DESCRIPCIÓN: "El sistema DEBE [verbo] + [objeto] bajo condiciones de [restricción]. Y DEBE…"
ACEPTACIÓN: métrica cuantitativa + condición de prueba (carga/red/herramienta)
```
Prohibido: *rápido, fácil, seguro, amigable, intuitivo, eficiente*.

## 5. MoSCoW

**Must** = crítico/legal (≤ 50 %) · **Should** = importante con alternativa · **Could** = si sobra tiempo · **Won't** = v2.0.

## 6. Distinciones que confunden

- **Verificación** = ¿producto correctamente? · **Validación** = ¿producto correcto?
- **ISO 9001** = proceso · **ISO 9126/25010** = producto
- **Medida** = dato bruto · **Métrica** = relación · **Indicador** = decisión (el umbral es política)
- **MTTF vs MTBF** · **E de McCabe (arcos) vs E de DRE (errores)**
- **Requisito** = condición fija y medible · **Requerimiento** = petición formal
- **MediRegion** = nombre del proyecto (no una metodología)

## 7. Técnicas de elicitación documentadas

Observación · revisión documental · entrevistas · taller de negociación con roles · plastilina informática.
*(No inventar prototipos, brainstorm ni grupos focales: no aparecen como técnicas de elicitación en el material.)*

## 8. Modelos de proceso

**Prescriptivos:** cascada, V, incremental, prototipado, espiral, concurrente, RUP, CBSE.
**Ágiles:** XP, Scrum, ASD/DAS, FDD (+ Lean como complemento académico).
**Elección:** requisitos estables → cascada/V · cambios → incremental · metas difusas → prototipado · alto riesgo → espiral · equipo pequeño → XP/Scrum.

## 9. Calidad

Producto (Pressman) vs. proceso (Sommerville) · atributos: mantenibilidad, fiabilidad, eficiencia, usabilidad, funcionalidad, portabilidad · SQA · RTF · SCM · pruebas · CMMI · ISO.

## 10. Trampas del examen

1. Mezclar versiones de MediRegion (5 min vs 15 min; 4M/2S/1C/2W vs 3M/2S/1C/2W).
2. Responder 5 casos en McCabe cuando la cifra principal corregida es **4** (5 es la cota teórica).
3. Decir que ISO 9001 evalúa código.
4. Confundir `holgura = ES − LS` (correcto: **LS − ES**).
5. Entregar con fallos conocidos «para la versión siguiente»: prohibido.
6. Usar adjetivos no medibles en una ficha IEEE 830.
7. Olvidar que RACI tiene **un solo Accountable** por tarea.
