# Manual SQL — Síntesis Didáctica y Práctica

Manual de referencia y práctica para SQL en Oracle, con fundamentos, consultas, modelamiento, DDL/DML y transacciones.

> **Metadatos del documento**
> - **Versión:** 1.0
> - **Fecha:** 2026-12-03
> - **Estado:** Vigente
> - **Origen de datos:** `\\192.168.0.10\server-pen\ARCHIVOS-LAB\ESTUDIOS`
> - **Fuente específica:** `\\192.168.0.10\server-pen\ARCHIVOS-LAB\ESTUDIOS\04_MANUALES\MANUALSQLFINAL` (incluye `MANUAL.sql`, `KZ-manualSQL.sql`, `CODIGOestudioSQL`, PDFs de Funciones/Joins, consultas de práctica, scripts de BD y materiales rescatados por OCR).

## Ficha del documento

| Campo | Detalle |
|---|---|
| Audiencia | Estudiantes, técnicos y desarrolladores que estudian o consultan SQL en Oracle. |
| Alcance | Síntesis estructurada de materiales de estudio SQL, orientada a Oracle con conceptos aplicables a SQL en general. |
| Prerrequisitos | Conocimientos básicos de bases de datos; acceso a un entorno Oracle/SQL para practicar. |
| Cómo usar este manual | Leer en orden para aprendizaje progresivo o ir directamente a la sección requerida mediante el índice. |

## Índice

- [Ficha del documento](#ficha-del-documento)
- [1. Cómo usar este manual](#1-cómo-usar-este-manual)
  - [Convenciones](#convenciones)
  - [Scripts incluidos en el workspace](#scripts-incluidos-en-el-workspace)
- [2. Esquema de práctica: BD Empleados](#2-esquema-de-práctica:-bd-empleados)
  - [Tablas principales](#tablas-principales)
  - [Relación conceptual](#relación-conceptual)
  - [Estructura base (resumen)](#estructura-base-resumen)
  - [Inspeccionar estructura](#inspeccionar-estructura)
- [3. Fundamentos de SELECT](#3-fundamentos-de-select)
  - [3.1 Ecosistema y reglas de sintaxis](#31-ecosistema-y-reglas-de-sintaxis)
  - [3.2 Seleccionar todo](#32-seleccionar-todo)
  - [3.3 Seleccionar columnas específicas](#33-seleccionar-columnas-específicas)
  - [3.4 Eliminar duplicados con DISTINCT](#34-eliminar-duplicados-con-distinct)
  - [3.5 DUAL: tabla de prueba](#35-dual:-tabla-de-prueba)
- [4. Aritmética, alias y concatenación](#4-aritmética-alias-y-concatenación)
  - [4.1 Jerarquía aritmética](#41-jerarquía-aritmética)
  - [4.2 Alias de columna](#42-alias-de-columna)
  - [4.3 Concatenación y literales](#43-concatenación-y-literales)
- [5. Filtrado con WHERE](#5-filtrado-con-where)
  - [5.1 Operadores de comparación](#51-operadores-de-comparación)
  - [5.2 BETWEEN (inclusivo)](#52-between-inclusivo)
  - [5.3 IN](#53-in)
  - [5.4 LIKE y comodines](#54-like-y-comodines)
  - [5.5 Nulos en filtros](#55-nulos-en-filtros)
  - [5.6 Precedencia lógica](#56-precedencia-lógica)
  - [5.7 Reglas de strings y fechas](#57-reglas-de-strings-y-fechas)
- [6. Ordenamiento con ORDER BY](#6-ordenamiento-con-order-by)
  - [Opciones](#opciones)
  - [Ordenar por varias columnas](#ordenar-por-varias-columnas)
  - [Ordenar por alias o expresión](#ordenar-por-alias-o-expresión)
- [7. Funciones de una sola fila](#7-funciones-de-una-sola-fila)
  - [7.1 Funciones de carácter](#71-funciones-de-carácter)
  - [7.2 Funciones numéricas](#72-funciones-numéricas)
  - [7.3 Funciones de fecha](#73-funciones-de-fecha)
- [8. Conversión de datos](#8-conversión-de-datos)
  - [8.1 Conversión implícita vs explícita](#81-conversión-implícita-vs-explícita)
  - [8.2 Funciones de conversión](#82-funciones-de-conversión)
  - [8.3 Elementos comunes de formato de fecha](#83-elementos-comunes-de-formato-de-fecha)
  - [8.4 Formato numérico](#84-formato-numérico)
  - [8.5 Formato RR (años de 2 dígitos)](#85-formato-rr-años-de-2-dígitos)
- [9. Nulos y lógica condicional](#9-nulos-y-lógica-condicional)
  - [9.1 El problema del NULL](#91-el-problema-del-null)
  - [9.2 Funciones de manejo de nulos](#92-funciones-de-manejo-de-nulos)
  - [9.3 CASE (ANSI SQL)](#93-case-ansi-sql)
  - [9.4 DECODE (Oracle)](#94-decode-oracle)
- [10. Unión de tablas (JOIN)](#10-unión-de-tablas-join)
  - [10.1 Producto cartesiano (qué evitar)](#101-producto-cartesiano-qué-evitar)
  - [10.2 Equijoin (sintaxis Oracle clásica)](#102-equijoin-sintaxis-oracle-clásica)
  - [10.3 JOIN SQL:1999 (recomendado)](#103-join-sql:1999-recomendado)
  - [10.4 Outer JOINs](#104-outer-joins)
  - [10.5 Self Join](#105-self-join)
  - [10.6 Non-Equijoin](#106-non-equijoin)
  - [10.7 Resumen de JOINs](#107-resumen-de-joins)
- [11. Lenguaje de definición de datos (DDL)](#11-lenguaje-de-definición-de-datos-ddl)
  - [11.1 CREATE TABLE](#111-create-table)
  - [11.2 Constraints](#112-constraints)
  - [11.3 ALTER TABLE](#113-alter-table)
  - [11.4 DROP](#114-drop)
  - [11.5 Otros objetos DDL](#115-otros-objetos-ddl)
- [12. Lenguaje de manipulación de datos (DML)](#12-lenguaje-de-manipulación-de-datos-dml)
  - [12.1 INSERT](#121-insert)
  - [12.2 UPDATE](#122-update)
  - [12.3 DELETE](#123-delete)
  - [12.4 Buenas prácticas DML](#124-buenas-prácticas-dml)
- [13. Agrupación y filtrado de grupos: GROUP BY / HAVING](#13-agrupación-y-filtrado-de-grupos:-group-by-having)
  - [13.1 Funciones de agregación comunes](#131-funciones-de-agregación-comunes)
  - [13.2 GROUP BY](#132-group-by)
  - [13.3 HAVING](#133-having)
  - [13.4 WHERE vs HAVING](#134-where-vs-having)
- [14. Subconsultas](#14-subconsultas)
  - [14.1 Subconsulta en WHERE](#141-subconsulta-en-where)
  - [14.2 Subconsulta con IN](#142-subconsulta-con-in)
  - [14.3 Subconsulta en FROM (vista en línea)](#143-subconsulta-en-from-vista-en-línea)
  - [14.4 Subconsulta correlacionada](#144-subconsulta-correlacionada)
  - [14.5 Buenas prácticas](#145-buenas-prácticas)
- [15. Operaciones entre conjuntos](#15-operaciones-entre-conjuntos)
  - [Reglas](#reglas)
- [16. Transacciones](#16-transacciones)
  - [Comandos principales](#comandos-principales)
  - [Buenas prácticas](#buenas-prácticas)
- [17. Orden lógico de ejecución](#17-orden-lógico-de-ejecución)
  - [Implicancias prácticas](#implicancias-prácticas)
- [18. Errores comunes y buenas prácticas](#18-errores-comunes-y-buenas-prácticas)
  - [Errores comunes](#errores-comunes)
  - [Buenas prácticas](#buenas-prácticas)
- [19. Ejercicios de práctica](#19-ejercicios-de-práctica)
  - [Bloque A — Filtros y ordenamiento](#bloque-a-filtros-y-ordenamiento)
  - [Bloque B — Rangos, fechas y patrones](#bloque-b-rangos-fechas-y-patrones)
  - [Pistas rápidas](#pistas-rápidas)
  - [Notas sobre los ejercicios](#notas-sobre-los-ejercicios)
- [20. Chuleta rápida](#20-chuleta-rápida)
- [21. Apéndices](#21-apéndices)
  - [Apéndice A — Plantilla mental para escribir consultas](#apéndice-a-plantilla-mental-para-escribir-consultas)
  - [Apéndice B — Checklist de calidad](#apéndice-b-checklist-de-calidad)
  - [Apéndice C — Fuentes revisadas y limitaciones](#apéndice-c-fuentes-revisadas-y-limitaciones)
  - [Apéndice D — Mapa rápido de sentencias](#apéndice-d-mapa-rápido-de-sentencias)
- [Control de cambios](#control-de-cambios)

## 1. Cómo usar este manual

- **Si estás empezando:** lee en orden las secciones 2 a 6.
- **Si necesitas transformar datos:** ve a funciones (7), conversión (8) y nulos/lógica (9).
- **Si necesitas combinar tablas:** ve a JOINs (10).
- **Si estás diseñando o modificando tablas:** ve a DDL (11) y DML (12).
- **Si necesitas resumir datos:** ve a agrupación (13), subconsultas (14) y conjuntos (15).
- **Para repasar antes de una prueba o trabajo:** usa errores comunes (18), ejercicios (19) y chuleta (20).

### Convenciones

| Convención | Significado |
|---|---|
| `SELECT`, `WHERE` | Palabras clave SQL |
| `tabla.columna` | Notación calificada |
| `'texto'` | Literal de texto/fecha en SQL |
| `"Alias"` | Alias con espacios o mayúsculas/minúsculas preservadas |
| `DUAL` | Tabla dummy de Oracle para evaluar expresiones |
| `NULL` | Ausencia de valor; no es 0 ni espacio |

### Scripts incluidos en el workspace

En `SINTESIS/SQL/scripts/` se conservan scripts de práctica:

- `scripts/Crea_BDempleados.sql` — crea tablas y restricciones.
- `scripts/Carga_BDempleados.sql` — inserta datos de ejemplo.
- `scripts/consultas_ejercicios.sql` — consultas y ejercicios de práctica.

> **Nota:** Los scripts son material de apoyo. Antes de ejecutarlos en un entorno real, revisa si las tablas ya existen y si el motor/dialecto corresponde a Oracle.

---

## 2. Esquema de práctica: BD Empleados

La mayoría de ejemplos usa el esquema de empleados/departamentos presente en la fuente.

### Tablas principales

| Tabla | Propósito | Claves / relaciones relevantes |
|---|---|---|
| `EMPLEADOS` | Datos de personas | PK `EMPLEADO_ID`; FK `JEFE_ID` a `EMPLEADOS`; FK `CARGO_ID` a `CARGOS`; FK `DEPARTAMENTO_ID` a `DEPARTAMENTOS` |
| `DEPARTAMENTOS` | Áreas de la empresa | PK `DEPARTAMENTO_ID`; FK `LUGAR_ID` a `LUGARES` |
| `CARGOS` | Definición de cargos y rangos salariales | PK `CARGO_ID` |
| `LUGARES` | Ubicación física | PK `LUGAR_ID`; FK `PAIS_ID` a `PAISES` |
| `PAISES` | País/región | PK `PAIS_ID` |
| `GRADOS_CARGOS` | Rangos de salario por grado | `GRADO_NIVEL`, `SALARIO_BAJO`, `SALARIO_ALTO` |

### Relación conceptual

```text
PAISES 1---N LUGARES 1---N DEPARTAMENTOS 1---N EMPLEADOS N---1 CARGOS
                                          \
                                           N---1 EMPLEADOS (jefe, self join)

GRADOS_CARGOS se usa típicamente con NON-EQUIJOIN por rango salarial.
```

### Estructura base (resumen)

```sql
-- EMPLEADOS
EMPLEADO_ID      NUMBER(6,0)   NOT NULL  -- PK
NOMBRE           VARCHAR2(20)
APELLIDO         VARCHAR2(25)  NOT NULL
EMAIL            VARCHAR2(25)  NOT NULL
FONO             VARCHAR2(20)
FECHA_ING        DATE          DEFAULT sysdate NOT NULL
CARGO_ID         VARCHAR2(10) -- FK -> CARGOS
SALARIO          NUMBER(8,2)
COMISION_PORC    NUMBER(2,2)
JEFE_ID          NUMBER(6,0)  -- FK -> EMPLEADOS
DEPARTAMENTO_ID  NUMBER(4,0)  -- FK -> DEPARTAMENTOS
```

### Inspeccionar estructura

```sql
DESC empleados;
```

`DESC` muestra nombre de columna, si acepta nulos y tipo de dato (`NUMBER`, `VARCHAR2`, `DATE`, etc.).

---

## 3. Fundamentos de SELECT

![Flujo de una consulta SELECT](./img/flujo_select_sql.svg)

*Cómo leer el diagrama: organiza mentalmente la consulta por cláusulas; esto ayuda a evitar errores lógicos.*

- **Para qué sirve:** escribir consultas SQL correctas y legibles.
- **Cuándo usarlo:** al construir consultas con filtros, agrupaciones u orden.
- **Error común:** confundir el orden de escritura con el orden lógico de procesamiento.

### 3.1 Ecosistema y reglas de sintaxis

| Elemento | Rol |
|---|---|
| **Oracle Database** | Motor donde residen las tablas y datos. |
| **Entorno SQL (por ejemplo, SQL*Plus/APEX/cliente SQL)** | Lugar donde se ejecutan sentencias SQL. |
| **Sentencia SQL** | Instrucción formal para consultar o manipular datos. |

**Reglas prácticas:**

- SQL no suele ser sensible a mayúsculas/minúsculas en palabras clave (`select` = `SELECT`), pero conviene mantener consistencia.
- Las cláusulas se escriben en líneas separadas para legibilidad.
- Una sentencia puede ocupar varias líneas; las palabras clave no deben cortarse.
- Convención recomendada: palabras clave en mayúsculas, nombres de tablas/columnas en minúsculas o según el esquema.
- Los literales de texto y fechas dependen de formato/configuración; en comparaciones conviene ser explícito.

### 3.2 Seleccionar todo

```sql
SELECT *
FROM departamentos;
```

- `*` proyecta todas las columnas.
- Útil para explorar; en consultas reales conviene nombrar columnas.

### 3.3 Seleccionar columnas específicas

```sql
SELECT departamento_id, dept_nombre
FROM departamentos;
```

Seleccionar solo lo necesario reduce ruido y facilita leer el resultado.

### 3.4 Eliminar duplicados con DISTINCT

```sql
SELECT DISTINCT cargo_id
FROM empleados;
```

- `DISTINCT` elimina filas duplicadas del resultado.
- Se coloca inmediatamente después de `SELECT`.
- Aplica a la combinación completa de columnas seleccionadas.

### 3.5 DUAL: tabla de prueba

```sql
SELECT ROUND(45.926, 2), TRUNC(45.926, 2), MOD(1600, 300)
FROM DUAL;
```

`DUAL` permite evaluar funciones o cálculos sin consultar una tabla de negocio.

---

## 4. Aritmética, alias y concatenación

### 4.1 Jerarquía aritmética

Orden de evaluación:

1. Paréntesis `()`
2. Multiplicación `*` y división `/`
3. Suma `+` y resta `-`

```sql
SELECT apellido,
       salario,
       salario + 300,
       12 * salario + 100,
       (12 * salario) + 100
FROM empleados;
```

> **Nota:** `12 * salario + 100` no es lo mismo que `12 * (salario + 100)`.

### 4.2 Alias de columna

```sql
SELECT nombre AS "Primer Nombre",
       salario * 12 "Salario Anual"
FROM empleados;
```

- `AS` es opcional.
- Usa comillas dobles `"..."` cuando el alias tiene espacios, caracteres especiales o requiere preservar mayúsculas/minúsculas.
- Los alias ayudan en reportes y pueden usarse en `ORDER BY`.

### 4.3 Concatenación y literales

```sql
SELECT nombre || ' ' || apellido AS "Nombre Completo",
       email || '@empresa.cl' AS "Email Corporativo"
FROM empleados;
```

- `||` concatena cadenas en Oracle.
- Literales de texto van entre comillas simples `'...'`.
- `CONCAT(str1, str2)` también concatena, pero solo dos valores.

---

## 5. Filtrado con WHERE

`WHERE` restringe filas antes de que se presente el resultado final.

```sql
SELECT *
FROM empleados
WHERE salario >= 10000
  AND cargo_id = 'IT_PROG';
```

### 5.1 Operadores de comparación

| Operador | Significado | Ejemplo |
|---|---|---|
| `=` | Igual | `departamento_id = 90` |
| `<>` | Distinto | `departamento_id <> 90` |
| `>`, `<`, `>=`, `<=` | Comparaciones | `salario <= 3000` |
| `BETWEEN a AND b` | Rango inclusivo | `salario BETWEEN 2500 AND 3500` |
| `IN (lista)` | Pertenencia a lista | `jefe_id IN (100, 101, 201)` |
| `LIKE` | Patrón de texto | `apellido LIKE 'S%'` |
| `IS NULL` | Es nulo | `jefe_id IS NULL` |
| `IS NOT NULL` | No es nulo | `comision_porc IS NOT NULL` |

### 5.2 BETWEEN (inclusivo)

```sql
SELECT *
FROM empleados
WHERE salario BETWEEN 2500 AND 3500;
```

Equivale a `salario >= 2500 AND salario <= 3500`.

### 5.3 IN

```sql
SELECT nombre, jefe_id
FROM empleados
WHERE jefe_id IN (100, 101, 201);
```

Más legible que múltiples `OR`.

### 5.4 LIKE y comodines

| Comodín | Significado | Ejemplo | Coincide |
|---|---|---|---|
| `%` | Cero o muchos caracteres | `'S%'` | Empieza con S |
| `_` | Exactamente un carácter | `'_o%'` | Segunda letra es `o` |

```sql
SELECT nombre
FROM empleados
WHERE nombre LIKE 'S%';

SELECT apellido
FROM empleados
WHERE apellido LIKE '_o%';
```

### 5.5 Nulos en filtros

```sql
SELECT apellido
FROM empleados
WHERE jefe_id IS NULL;

SELECT apellido, comision_porc
FROM empleados
WHERE comision_porc IS NOT NULL;
```

> **Regla crítica:** no uses `= NULL` ni `<> NULL`. Un `NULL` representa desconocido/ausente; se evalúa con `IS NULL` o `IS NOT NULL`.

### 5.6 Precedencia lógica

Orden de evaluación:

1. Operadores de comparación
2. `NOT`
3. `AND`
4. `OR`

```sql
-- AND se evalúa antes que OR
SELECT apellido, cargo_id, salario
FROM empleados
WHERE cargo_id = 'SA_REP'
   OR cargo_id = 'AD_PRES'
  AND salario > 15000;
```

Para evitar ambigüedad, usa paréntesis:

```sql
SELECT apellido, cargo_id, salario
FROM empleados
WHERE (cargo_id = 'SA_REP' OR cargo_id = 'AD_PRES')
  AND salario > 15000;
```

### 5.7 Reglas de strings y fechas

- **Strings:** en Oracle, la comparación de texto suele ser sensible a mayúsculas/minúsculas según configuración; en los ejemplos fuente se usa la forma exacta (`'Whalen'`).
- **Fechas:** evita depender de formatos implícitos. Para comparaciones robustas, usa `TO_DATE`.

```sql
SELECT apellido, fecha_ing
FROM empleados
WHERE fecha_ing = TO_DATE('07-06-1994', 'DD-MM-YYYY');
```

---

## 6. Ordenamiento con ORDER BY

`ORDER BY` se ejecuta al final de la consulta.

```sql
SELECT apellido, salario
FROM empleados
ORDER BY salario DESC;
```

### Opciones

| Opción | Efecto |
|---|---|
| `ASC` | Ascendente (por defecto) |
| `DESC` | Descendente |

### Ordenar por varias columnas

```sql
SELECT apellido, departamento_id, salario
FROM empleados
ORDER BY departamento_id ASC, salario DESC;
```

### Ordenar por alias o expresión

```sql
SELECT empleado_id, apellido, salario * 12 AS "Renta Anual"
FROM empleados
ORDER BY "Renta Anual";
```

---

## 7. Funciones de una sola fila

Las funciones de una sola fila:

- Actúan sobre cada fila retornada.
- Aceptan argumentos y devuelven un valor por fila.
- Pueden anidarse.
- Pueden recibir columnas, literales o expresiones.

### 7.1 Funciones de carácter

#### Mayúsculas/minúsculas

| Función | Descripción | Ejemplo | Resultado |
|---|---|---|---|
| `LOWER` | Minúsculas | `LOWER('SQL Course')` | `sql course` |
| `UPPER` | Mayúsculas | `UPPER('sql')` | `SQL` |
| `INITCAP` | Inicial mayúscula por palabra | `INITCAP('buenos dias')` | `Buenos Dias` |

#### Manipulación de cadenas

| Función | Descripción | Ejemplo | Resultado esperado |
|---|---|---|---|
| `CONCAT(a,b)` | Une dos strings | `CONCAT('Hello','World')` | `HelloWorld` |
| `SUBSTR(str,m,n)` | Extrae desde posición `m`, `n` caracteres | `SUBSTR('HelloWorld',1,5)` | `Hello` |
| `LENGTH(str)` | Largo | `LENGTH('HelloWorld')` | `10` |
| `INSTR(str,sub)` | Posición de subcadena | `INSTR('HelloWorld','W')` | `6` |
| `LPAD(str,n,ch)` | Rellena a la izquierda | `LPAD(salario,10,'*')` | `*****24000` |
| `RPAD(str,n,ch)` | Rellena a la derecha | `RPAD(salario,10,'*')` | `24000*****` |
| `TRIM(...)` | Recorta caracteres extremos | `TRIM('H' FROM 'HelloWorld')` | `elloWorld` |
| `REPLACE(str,busca,reempl)` | Reemplaza patrón | `REPLACE('Jack and Jue','J','Bl')` | `Black and Blue` |

```sql
SELECT UPPER(apellido),
       INITCAP(nombre),
       LENGTH(apellido),
       INSTR(apellido, 'a')
FROM empleados;
```

### 7.2 Funciones numéricas

| Función | Descripción | Ejemplo | Resultado |
|---|---|---|---|
| `ROUND(n, d)` | Redondea a `d` decimales | `ROUND(45.926, 2)` | `45.93` |
| `TRUNC(n, d)` | Trunca a `d` decimales | `TRUNC(45.926, 2)` | `45.92` |
| `MOD(m, n)` | Resto de división | `MOD(1600, 300)` | `100` |

```sql
SELECT ROUND(45.926, 2),
       TRUNC(45.926, 2),
       MOD(1600, 300)
FROM DUAL;
```

> **Diferencia clave:** `ROUND` redondea; `TRUNC` corta sin redondear.

### 7.3 Funciones de fecha

| Función | Descripción |
|---|---|
| `SYSDATE` | Fecha/hora actual del sistema |
| `MONTHS_BETWEEN(d1,d2)` | Meses entre dos fechas |
| `ADD_MONTHS(d,n)` | Suma meses calendario |
| `NEXT_DAY(d,'día')` | Próximo día indicado |
| `LAST_DAY(d)` | Último día del mes |
| `ROUND(d, fmt)` | Redondea fecha |
| `TRUNC(d, fmt)` | Trunca fecha |

```sql
SELECT SYSDATE,
       MONTHS_BETWEEN(SYSDATE, fecha_ing) / 12 AS "Anios",
       LAST_DAY(fecha_ing) AS "Ultimo dia mes"
FROM empleados;
```

#### Aritmética con fechas

- `fecha + n` / `fecha - n`: suma/resta días.
- `fecha1 - fecha2`: diferencia en días.
- Sumar horas: `fecha + (horas/24)`.

---

## 8. Conversión de datos

### 8.1 Conversión implícita vs explícita

- **Implícita:** Oracle intenta convertir tipos automáticamente en algunos contextos.
- **Explícita:** tú controlas la conversión; es más segura y clara.

### 8.2 Funciones de conversión

| Función | Convierte | Uso típico |
|---|---|---|
| `TO_CHAR(valor, fmt)` | Fecha/número a texto | Reportes, formato |
| `TO_DATE(char, fmt)` | Texto a fecha | Comparar/insertar fechas |
| `TO_NUMBER(char, fmt)` | Texto a número | Cálculos |

```sql
SELECT TO_CHAR(fecha_ing, 'DD "de" Month, YYYY') AS fecha_formateada,
       TO_CHAR(salario, '$99,999.00') AS salario_formateado
FROM empleados;
```

```sql
SELECT TO_DATE('31-12-2024', 'DD-MM-YYYY')
FROM DUAL;
```

### 8.3 Elementos comunes de formato de fecha

| Elemento | Significado |
|---|---|
| `YYYY` | Año completo |
| `YY` | Año de 2 dígitos |
| `RR` | Año de 2 dígitos con lógica de siglo |
| `MM` | Mes numérico |
| `MON` | Mes abreviado |
| `MONTH` | Mes completo |
| `DD` | Día del mes |
| `DAY` | Día de la semana |
| `DY` | Día abreviado |
| `HH24:MI:SS` | Hora 24h:min:seg |

### 8.4 Formato numérico

| Elemento | Significado |
|---|---|
| `9` | Dígito |
| `0` | Fuerza cero |
| `$` | Símbolo dólar |
| `L` | Símbolo moneda local |
| `.` | Punto decimal |
| `,` | Separador de miles |

### 8.5 Formato RR (años de 2 dígitos)

`RR` ayuda a interpretar años con dos dígitos según el contexto de siglo. Como regla general:

- `00-49` tiende a interpretarse como siglo actual.
- `50-99` tiende a interpretarse como siglo anterior.

> **Buena práctica:** cuando sea posible, usa año de 4 dígitos (`YYYY`) y `TO_DATE` explícito.

---

## 9. Nulos y lógica condicional

### 9.1 El problema del NULL

`NULL` significa valor ausente/desconocido. No es lo mismo que cero ni que espacio en blanco.

| Valor | Qué es | Ejemplo |
|---|---|---|
| `0` | Valor numérico real | `comision_porc = 0` |
| `' '` | Cadena con espacio | `apellido = ' '` |
| `NULL` | Ausencia de valor | `comision_porc IS NULL` |

Cualquier operación aritmética con `NULL` produce `NULL`.

```sql
SELECT salario, comision_porc, salario * comision_porc AS bono
FROM empleados;
-- Si comision_porc es NULL, bono será NULL.
```

### 9.2 Funciones de manejo de nulos

| Función | Qué hace | Ejemplo |
|---|---|---|
| `NVL(expr, valor)` | Reemplaza NULL por valor | `NVL(comision_porc, 0)` |
| `NVL2(expr, no_nulo, nulo)` | Devuelve según si es NULL | `NVL2(comision_porc, 'Con comisión', 'Sin comisión')` |
| `NULLIF(a,b)` | NULL si son iguales; si no, `a` | `NULLIF(LENGTH(nombre), LENGTH(apellido))` |
| `COALESCE(a,b,c,...)` | Primer valor no nulo | `COALESCE(comision_porc, salario, 10)` |

```sql
SELECT apellido,
       NVL(comision_porc, 0) AS comision,
       NVL2(comision_porc, 'SAL+COM', 'SAL') AS tipo
FROM empleados;
```

### 9.3 CASE (ANSI SQL)

```sql
SELECT apellido,
       CASE cargo_id
         WHEN 'IT_PROG' THEN 1.10 * salario
         WHEN 'ST_CLERK' THEN 1.15 * salario
         ELSE salario
       END AS "Revision Salarial"
FROM empleados;
```

- Estándar SQL: portable.
- Puede usar forma simple (`CASE columna WHEN...`) o buscada (`CASE WHEN condición THEN...`).

### 9.4 DECODE (Oracle)

```sql
SELECT apellido,
       DECODE(cargo_id,
              'IT_PROG', 'Programador',
              'SA_REP',  'Vendedor',
              'Otro') AS puesto
FROM empleados;
```

- Propio de Oracle.
- Útil para mapeos simples; `CASE` suele ser más legible y portable.

---

## 10. Unión de tablas (JOIN)

![JOINs en SQL](./img/join_visual.svg)

*Cómo leer el diagrama: los círculos representan tablas; el tipo de JOIN decide qué filas se conservan.*

- **Para qué sirve:** combinar datos relacionados entre tablas.
- **Cuándo usarlo:** al consultar entidades relacionadas por claves.
- **Error común:** olvidar la condición `ON` o no entender la diferencia entre INNER y LEFT JOIN.

Los JOIN combinan filas relacionadas de varias tablas. **Regla de oro:** evita el producto cartesiano incluyendo una condición de unión válida.

### 10.1 Producto cartesiano (qué evitar)

Se produce cuando falta o es inválida la condición de unión.

```sql
-- MAL: genera todas las combinaciones posibles
SELECT *
FROM empleados, departamentos;
```

### 10.2 Equijoin (sintaxis Oracle clásica)

```sql
SELECT e.apellido, d.dept_nombre
FROM empleados e, departamentos d
WHERE e.departamento_id = d.departamento_id;
```

Funciona, pero la sintaxis SQL:1999 es más clara para separar unión y filtro.

### 10.3 JOIN SQL:1999 (recomendado)

#### INNER JOIN / JOIN ON

```sql
SELECT e.apellido, d.dept_nombre, l.ciudad
FROM empleados e
JOIN departamentos d ON e.departamento_id = d.departamento_id
JOIN lugares l       ON d.lugar_id = l.lugar_id;
```

- `ON` permite condiciones explícitas y claras.
- Es la forma más común y robusta.

#### NATURAL JOIN

```sql
SELECT department_name, city
FROM departments
NATURAL JOIN locations;
```

- Une automáticamente por columnas con el mismo nombre.
- **Precaución:** puede unir por columnas no deseadas si comparten nombre. Úsalo solo cuando el esquema lo haga seguro.

#### JOIN USING

```sql
SELECT e.apellido, d.dept_nombre
FROM empleados e
JOIN departamentos d USING (departamento_id);
```

- Útil cuando la columna común tiene el mismo nombre.
- No califiques la columna del `USING` con alias de tabla.

### 10.4 Outer JOINs

| Tipo | Qué devuelve |
|---|---|
| `LEFT OUTER JOIN` | Todas las filas de la izquierda + coincidencias de la derecha |
| `RIGHT OUTER JOIN` | Todas las filas de la derecha + coincidencias de la izquierda |
| `FULL OUTER JOIN` | Todas las filas de ambas tablas, con NULL donde no hay match |

```sql
SELECT e.apellido, d.dept_nombre
FROM empleados e
LEFT OUTER JOIN departamentos d
  ON e.departamento_id = d.departamento_id;
```

Este ejemplo incluye empleados sin departamento.

### 10.5 Self Join

Une una tabla consigo misma. Caso clásico: empleado y su jefe.

```sql
SELECT e.apellido AS "Empleado",
       m.apellido AS "Jefe"
FROM empleados e
JOIN empleados m ON e.jefe_id = m.empleado_id;
```

### 10.6 Non-Equijoin

Une tablas por rango o condición distinta de igualdad.

```sql
SELECT e.apellido, e.salario, g.grado_nivel
FROM empleados e
JOIN grados_cargos g
  ON e.salario BETWEEN g.salario_bajo AND g.salario_alto;
```

### 10.7 Resumen de JOINs

| JOIN | Condición | Cuándo usar |
|---|---|---|
| `INNER JOIN ... ON` | Igualdad/condición explícita | Caso general |
| `NATURAL JOIN` | Columnas con mismo nombre | Rápido, pero con cuidado |
| `JOIN ... USING` | Columna común nombrada | Nombres iguales controlados |
| `LEFT/RIGHT/FULL OUTER` | Incluye no coincidentes | Reportes completos |
| `SELF JOIN` | Tabla con sí misma | Jerarquías (jefe-empleado) |
| `NON-EQUIJOIN` | Rango/desigualdad | Bandas/rangos |
| `CROSS JOIN` | Sin condición | Producto cartesiano intencional (raro) |

---

## 11. Lenguaje de definición de datos (DDL)

DDL define o modifica la estructura de la base de datos.

### 11.1 CREATE TABLE

```sql
CREATE TABLE empleados
(
  empleado_id     NUMBER(6,0)   NOT NULL,
  nombre          VARCHAR2(20),
  apellido        VARCHAR2(25)  NOT NULL,
  email           VARCHAR2(25)  NOT NULL,
  fono            VARCHAR2(20),
  fecha_ing       DATE          DEFAULT sysdate NOT NULL,
  cargo_id        VARCHAR2(10),
  salario         NUMBER(8,2),
  comision_porc   NUMBER(2,2),
  jefe_id         NUMBER(6,0),
  departamento_id NUMBER(4,0)
);
```

| Tipo | Uso en el esquema |
|---|---|
| `NUMBER(p,s)` | IDs, salarios, comisiones |
| `VARCHAR2(n)` | Texto variable |
| `CHAR(n)` | Texto fijo (por ejemplo `PAIS_ID`) |
| `DATE` | Fechas |

- `NOT NULL`: obliga a tener valor.
- `DEFAULT`: valor por defecto, por ejemplo `sysdate`.

### 11.2 Constraints

| Constraint | Propósito | Ejemplo |
|---|---|---|
| `PRIMARY KEY` | Identificador único, no nulo | `empleado_id` |
| `FOREIGN KEY` | Integridad referencial | `departamento_id` referencia `departamentos` |
| `NOT NULL` | Obliga a tener valor | `apellido NOT NULL` |
| `UNIQUE` | Evita duplicados | email único |
| `CHECK` | Valida condición | `salario > 0` |

```sql
ALTER TABLE empleados
  ADD CONSTRAINT empleado_id_pk PRIMARY KEY (empleado_id);

ALTER TABLE empleados
  ADD CONSTRAINT emp_dept_id_fk
  FOREIGN KEY (departamento_id)
  REFERENCES departamentos(departamento_id);
```

### 11.3 ALTER TABLE

`ALTER TABLE` modifica una tabla existente: agregar columnas, constraints, renombrar, etc.

```sql
ALTER TABLE empleados
  ADD (fecha_termino DATE);
```

### 11.4 DROP

```sql
DROP TABLE empleados;
```

> **Precaución:** `DROP TABLE` elimina la tabla y sus datos (según el motor y opciones). Usar con extremo cuidado.

### 11.5 Otros objetos DDL

| Objeto | Propósito | Ejemplo |
|---|---|---|
| `CREATE INDEX` | Optimiza búsquedas | Índice sobre `empleados(departamento_id)` |
| `CREATE VIEW` | Tabla virtual basada en consulta | Vista de empleados por departamento |
| `CREATE SEQUENCE` | Generador de números | IDs secuenciales |
| `CREATE SYNONYM` | Alias de objeto | Nombre alternativo para tabla/vista |

---

## 12. Lenguaje de manipulación de datos (DML)

DML modifica los datos dentro de las tablas.

### 12.1 INSERT

```sql
INSERT INTO empleados
  (empleado_id, nombre, apellido, email, fono, fecha_ing, cargo_id, salario, comision_porc, jefe_id, departamento_id)
VALUES
  (149, 'Eleni', 'Zlotkey', 'EZLOTKEY', '011.44.1344.429018',
   TO_DATE('29-JAN-2000', 'DD-MON-YYYY'), 'SA_MAN', 10500, 0.2, 100, 80);
```

- Lista columnas explícitamente para mayor claridad y robustez.
- Usa `TO_DATE` para fechas.
- Respeta PK, FK, `NOT NULL` y otras constraints.

### 12.2 UPDATE

```sql
UPDATE empleados
SET salario = salario * 1.10,
    comision_porc = NVL(comision_porc, 0)
WHERE cargo_id = 'IT_PROG';
```

> **Advertencia:** un `UPDATE` sin `WHERE` modifica todas las filas.

### 12.3 DELETE

```sql
DELETE FROM empleados
WHERE empleado_id = 178;
```

> **Advertencia:** un `DELETE` sin `WHERE` elimina todas las filas de la tabla.

### 12.4 Buenas prácticas DML

- Antes de `UPDATE` o `DELETE`, ejecuta un `SELECT` con el mismo `WHERE`.
- Haz cambios sensibles dentro de una transacción cuando el motor lo permita.
- Verifica el impacto en claves foráneas.
- No asumas que una fecha en texto será interpretada correctamente; usa `TO_DATE`.

---

## 13. Agrupación y filtrado de grupos: GROUP BY / HAVING

Las funciones de grupo operan sobre conjuntos de filas y devuelven un resultado por grupo.

### 13.1 Funciones de agregación comunes

| Función | Descripción |
|---|---|
| `COUNT(*)` | Cuenta filas |
| `COUNT(col)` | Cuenta valores no nulos |
| `SUM(col)` | Suma |
| `AVG(col)` | Promedio |
| `MAX(col)` | Máximo |
| `MIN(col)` | Mínimo |

### 13.2 GROUP BY

```sql
SELECT departamento_id, COUNT(*) AS cantidad_empleados, AVG(salario) AS salario_promedio
FROM empleados
GROUP BY departamento_id;
```

- Toda columna en `SELECT` que no sea agregación debe estar en `GROUP BY`.
- `GROUP BY` agrupa filas con valores comunes.

### 13.3 HAVING

```sql
SELECT cargo_id, COUNT(*) AS cantidad
FROM empleados
GROUP BY cargo_id
HAVING COUNT(*) > 1;
```

- `WHERE` filtra filas antes de agrupar.
- `HAVING` filtra grupos después de agrupar.

### 13.4 WHERE vs HAVING

| Cláusula | Filtra | Cuándo |
|---|---|---|
| `WHERE` | Filas | Antes de `GROUP BY` |
| `HAVING` | Grupos | Después de `GROUP BY` |

```sql
SELECT departamento_id, AVG(salario) AS promedio
FROM empleados
WHERE salario > 3000
GROUP BY departamento_id
HAVING AVG(salario) > 8000;
```

---

## 14. Subconsultas

Una subconsulta es una consulta dentro de otra consulta.

### 14.1 Subconsulta en WHERE

```sql
SELECT apellido, salario
FROM empleados
WHERE salario > (SELECT AVG(salario) FROM empleados);
```

### 14.2 Subconsulta con IN

```sql
SELECT apellido, departamento_id
FROM empleados
WHERE departamento_id IN (
  SELECT departamento_id
  FROM departamentos
  WHERE lugar_id = 1700
);
```

### 14.3 Subconsulta en FROM (vista en línea)

```sql
SELECT depto, promedio
FROM (
  SELECT departamento_id AS depto, AVG(salario) AS promedio
  FROM empleados
  GROUP BY departamento_id
)
WHERE promedio > 8000;
```

### 14.4 Subconsulta correlacionada

Se ejecuta en relación con la fila de la consulta externa.

```sql
SELECT e.apellido, e.salario, e.departamento_id
FROM empleados e
WHERE e.salario > (
  SELECT AVG(e2.salario)
  FROM empleados e2
  WHERE e2.departamento_id = e.departamento_id
);
```

### 14.5 Buenas prácticas

- Usa subconsultas cuando simplifiquen la lógica; si un JOIN es más claro y eficiente, prefiérelo.
- Cuidado con subconsultas que retornan múltiples filas cuando el operador espera una sola (`=`, `>`, `<`).
- Nombra subconsultas en `FROM` con alias claros.

---

## 15. Operaciones entre conjuntos

Las operaciones de conjunto combinan resultados de dos o más `SELECT` compatibles.

| Operador | Resultado | Duplicados |
|---|---|---|
| `UNION` | Filas de ambas consultas | Elimina |
| `UNION ALL` | Filas de ambas consultas | Conserva |
| `INTERSECT` | Filas comunes | Elimina |
| `MINUS` | Filas de la primera que no están en la segunda | Elimina |

```sql
SELECT apellido
FROM empleados
WHERE departamento_id = 90
UNION
SELECT apellido
FROM empleados
WHERE departamento_id = 80;
```

### Reglas

- Misma cantidad de columnas en cada `SELECT`.
- Tipos de datos compatibles por posición.
- Los nombres de columna del resultado suelen tomarse del primer `SELECT`.
- `ORDER BY`, si se usa, va al final de toda la operación.

---

## 16. Transacciones

Una transacción agrupa operaciones DML que deben confirmarse o revertirse como unidad lógica.

### Comandos principales

| Comando | Efecto |
|---|---|
| `COMMIT` | Confirma cambios permanentemente |
| `ROLLBACK` | Revierte cambios no confirmados |
| `SAVEPOINT` | Marca un punto intermedio |
| `ROLLBACK TO SAVEPOINT` | Revierte hasta un punto intermedio |

```sql
SAVEPOINT antes_update;

UPDATE empleados
SET salario = salario * 1.05
WHERE departamento_id = 20;

-- Si algo sale mal:
ROLLBACK TO antes_update;

-- Si todo está bien:
COMMIT;
```

### Buenas prácticas

- Confirma solo cuando la unidad de trabajo esté completa.
- Usa `SAVEPOINT` en procesos largos o sensibles.
- Comprende el comportamiento de autocommit de tu herramienta/cliente; no todos se comportan igual.

---

## 17. Orden lógico de ejecución

Aunque escribas `SELECT ... FROM ... WHERE ...`, el motor procesa conceptualmente en otro orden.

```text
1. FROM / JOIN      -> obtiene y combina tablas
2. WHERE            -> filtra filas
3. GROUP BY         -> agrupa
4. HAVING           -> filtra grupos
5. SELECT           -> proyecta columnas/expresiones
6. ORDER BY         -> ordena resultado final
```

### Implicancias prácticas

- `WHERE` no puede usar alias definidos en `SELECT` en muchos escenarios; `ORDER BY` sí suele poder.
- Filtrar temprano con `WHERE` reduce el volumen a procesar.
- Los cálculos con `NULL` deben manejarse antes de esperar resultados numéricos.

---

## 18. Errores comunes y buenas prácticas

### Errores comunes

| Error | Síntoma | Corrección |
|---|---|---|
| `= NULL` | No devuelve filas esperadas | Usar `IS NULL` |
| Falta condición de JOIN | Producto cartesiano | Agregar `ON`/`USING`/condición válida |
| `AND/OR` sin paréntesis | Lógica incorrecta | Agrupar con `()` |
| Comparar fechas como texto ambiguo | Resultados inconsistentes | Usar `TO_DATE` con formato |
| Aritmética con NULL | Resultado NULL | Usar `NVL/COALESCE` |
| Usar `*` en producción | Exceso de datos | Seleccionar columnas necesarias |
| `UPDATE/DELETE` sin `WHERE` | Afecta todas las filas | Probar antes con `SELECT` |
| `NOT IN` con subconsulta que retorna NULL | Resultado inesperado | Considerar `NOT EXISTS` o filtrar NULL |

### Buenas prácticas

- **Nombra columnas** explícitamente en reportes y código.
- **Usa alias claros** para columnas calculadas.
- **Formatea SQL**: una cláusula importante por línea.
- **Califica columnas** con alias de tabla en JOINs (`e.apellido`).
- **Prefiere SQL:1999 JOINs** (`JOIN ON`) sobre joins por coma.
- **Trata nulos conscientemente**: define regla de negocio.
- **Valida con casos borde**: nulos, fechas límite, duplicados.
- **Comenta intención**, no lo obvio.

---

## 19. Ejercicios de práctica

Los siguientes ejercicios provienen de los materiales fuente (adaptados y normalizados). Usa el esquema `EMPLEADOS`.

### Bloque A — Filtros y ordenamiento

1. Mostrar apellido, nombre y departamento de empleados que ingresaron el `07-JUN-1994`.
2. Mostrar apellido, nombre y salario de empleados con salario mensual mayor a 16000.
3. Mostrar email, fono y cargo de empleados cuyo apellido sea `Taylor`.
4. Mostrar nombre, apellido y salario de empleados con salario entre 2500 y 3500.
5. Mostrar nombre, apellido y salario de empleados cuyo salario sea 17000, 6000 o 3500.
6. Mostrar nombre y `cargo_id` de empleados sin jefe.
7. Mostrar apellido y `cargo_id` de empleados cuyo cargo no sea `IT_PROG`, `ST_CLERK` ni `SA_REP`.
8. Mostrar `empleado_id`, apellido y salario anual como `RENTA ANUAL`, ordenado por renta anual.
9. Mostrar apellido, departamento y salario, ordenado por departamento ascendente y salario descendente.
10. Mostrar apellido y salario de empleados que ganan más de 12000.

### Bloque B — Rangos, fechas y patrones

11. Mostrar apellido, nombre y número de departamento del empleado 176.
12. Mostrar apellido y salario de empleados cuyo salario no esté en el rango 5000 a 12000.
13. Mostrar apellido, cargo y fecha de ingreso entre `20-02-1998` y `01-05-1998`, ordenado por fecha.
14. Mostrar apellido y departamento de empleados de departamentos 20 y 50, ordenados alfabéticamente.
15. Mostrar apellido como `EMPLEADO` y salario como `SALARIO MENSUAL` para salarios entre 5000 y 12000 en departamentos 20 o 50.
16. Mostrar apellido y fecha de ingreso de empleados que ingresaron en 1994.
17. Mostrar apellido, salario y comisión de empleados que ganan comisión, ordenado por salario y comisión descendente.
18. Mostrar apellidos con la letra `a` en el tercer lugar.
19. Mostrar apellidos que tengan una `a` y una `e`.
20. Mostrar apellido, cargo y salario donde cargo sea `SA_REP` o `ST_CLERK` y salario no sea 2500, 3500 ni 7000.
21. Mostrar nombre, apellido, salario y comisión de empleados con comisión del 20%.

### Pistas rápidas

```sql
-- 1
WHERE fecha_ing = TO_DATE('07-06-1994', 'DD-MM-YYYY');

-- 5
WHERE salario IN (17000, 6000, 3500);

-- 6
WHERE jefe_id IS NULL;

-- 12
WHERE salario NOT BETWEEN 5000 AND 12000;

-- 13
WHERE fecha_ing BETWEEN TO_DATE('20-02-1998', 'DD-MM-YYYY')
                    AND TO_DATE('01-05-1998', 'DD-MM-YYYY')
ORDER BY fecha_ing ASC;

-- 16 (preferible)
WHERE fecha_ing >= TO_DATE('01-01-1994', 'DD-MM-YYYY')
  AND fecha_ing <  TO_DATE('01-01-1995', 'DD-MM-YYYY');

-- 18
WHERE apellido LIKE '__a%';

-- 19
WHERE apellido LIKE '%a%'
  AND apellido LIKE '%e%';

-- 21
WHERE comision_porc = 0.2;
```

### Notas sobre los ejercicios

- La fuente incluye variantes para fechas (por ejemplo, `LIKE '%1994'`, `EXTRACT`, o rango con `TO_DATE`). Para portabilidad y claridad, el rango con `TO_DATE` suele ser preferible.
- En el ejercicio 12, la consigna dice "no esté en el rango"; la solución correcta es `NOT BETWEEN 5000 AND 12000` (o equivalente con `<`/`>`), no `NOT IN (5000,12000)`.

---

## 20. Chuleta rápida

```sql
-- Estructura
DESC tabla;

-- Proyección
SELECT col1, col2 FROM tabla;
SELECT DISTINCT col FROM tabla;

-- Alias y cálculo
SELECT salario * 12 AS "Anual" FROM empleados;
SELECT nombre || ' ' || apellido AS "Nombre Completo" FROM empleados;

-- Filtros
WHERE col = 'X'
WHERE col <> 'X'
WHERE col BETWEEN 1 AND 10
WHERE col IN ('A', 'B')
WHERE col LIKE 'S%'
WHERE col IS NULL

-- Orden
ORDER BY col DESC, col2 ASC;

-- Caracter
UPPER() LOWER() INITCAP() SUBSTR() LENGTH() INSTR()
TRIM() LPAD() RPAD() REPLACE() CONCAT()

-- Numéricas
ROUND(n,d) TRUNC(n,d) MOD(m,n)

-- Fechas
SYSDATE MONTHS_BETWEEN() ADD_MONTHS() NEXT_DAY() LAST_DAY()

-- Conversión
TO_CHAR() TO_DATE() TO_NUMBER()

-- Nulos / lógica
NVL() NVL2() NULLIF() COALESCE() CASE ... END DECODE()

-- Joins
FROM a JOIN b ON a.id = b.id
FROM a LEFT OUTER JOIN b ON a.id = b.id
FROM a JOIN b USING (id)

-- Agregación
SELECT depto, COUNT(*), AVG(salario)
FROM empleados
GROUP BY depto
HAVING COUNT(*) > 1;

-- Subconsulta
SELECT apellido FROM empleados
WHERE salario > (SELECT AVG(salario) FROM empleados);

-- Conjuntos
SELECT ... UNION SELECT ...
SELECT ... UNION ALL SELECT ...
SELECT ... INTERSECT SELECT ...
SELECT ... MINUS SELECT ...

-- DML
INSERT INTO t (c1,c2) VALUES (v1,v2);
UPDATE t SET c1 = v1 WHERE ...;
DELETE FROM t WHERE ...;

-- Transacción
COMMIT;
ROLLBACK;
SAVEPOINT p1;
ROLLBACK TO p1;
```

---

## 21. Apéndices

### Apéndice A — Plantilla mental para escribir consultas

1. **¿Qué necesito mostrar?** → `SELECT`
2. **¿De dónde salen los datos?** → `FROM` / `JOIN`
3. **¿Qué filas me interesan?** → `WHERE`
4. **¿Necesito agrupar?** → `GROUP BY` / `HAVING`
5. **¿En qué orden lo quiero ver?** → `ORDER BY`

### Apéndice B — Checklist de calidad

- [ ] La consulta responde exactamente la pregunta.
- [ ] No hay producto cartesiano accidental.
- [ ] Los nulos están tratados según la regla de negocio.
- [ ] Las fechas usan conversión explícita cuando corresponde.
- [ ] Los alias son claros.
- [ ] `UPDATE`/`DELETE` tienen `WHERE` verificado.
- [ ] El resultado está ordenado si el usuario lo espera.

### Apéndice C — Fuentes revisadas y limitaciones

**Fuentes de texto/SQL leídas:**

- `MANUAL.sql`
- `KZ-manualSQL.sql`
- `CODIGOestudioSQL`
- `consultasSQLjanvera.txt`
- `Crea BDempleados.sql`
- `Carga BDempleados.sql` (listado en fuente; contenido de carga también presente en `CODIGOestudioSQL`)
- `consultas_ejercicios.sql` (copia en workspace)

**Materiales presentes pero no extraídos como texto completo en esta regeneración:**

- `3- Funciones.pdf`
- `4- Joins.pdf`
- `MANUALSQL.txt.pdf`
- `SQL_Engineering_Blueprint.pdf`
- `consultasSQLjanvera.txt.pdf`
- `senteciasMap.png`
- `Cómo_extraer_datos_precisos_con_SQL.m4a`

> **Limitación:** Los PDF, imagen y audio no fueron transcritos completamente en este entorno. La regeneración se basó principalmente en los archivos SQL/TXT legibles, que contienen el núcleo de esquema, consultas, funciones, joins, ejercicios y ejemplos. Si necesitas incorporar contenido exclusivo de esos PDFs/imágenes, conviene extraer su texto/OCR en una pasada específica.

### Apéndice D — Mapa rápido de sentencias

| Categoría | Elementos |
|---|---|
| Consulta | `SELECT`, `FROM`, `WHERE`, `GROUP BY`, `HAVING`, `ORDER BY` |
| Operadores | `=`, `<>`, `>`, `<`, `>=`, `<=`, `BETWEEN`, `IN`, `LIKE`, `IS NULL` |
| Lógica | `AND`, `OR`, `NOT` |
| Formato/proyección | `DISTINCT`, alias, `||`, expresiones aritméticas |
| Funciones | carácter, numéricas, fecha, conversión, nulos, condicionales |
| Joins | `INNER`, `LEFT/RIGHT/FULL OUTER`, `NATURAL`, `USING`, self, non-equijoin |
| DDL | `CREATE`, `ALTER`, `DROP`, constraints |
| DML | `INSERT`, `UPDATE`, `DELETE` |
| Transacciones | `COMMIT`, `ROLLBACK`, `SAVEPOINT` |

---

*Manual regenerado en UTF-8 a partir de los materiales fuente de `MANUALSQLFINAL`, con normalización de formato y corrección de defectos de codificación presentes en versiones anteriores.*

---


## Infografía de síntesis analítica

![Infografía de síntesis analítica: SQL / Bases de Datos](./img/infografia_sintesis_analitica_sql.svg)

*Infografía didáctica de síntesis analítica: contexto, constantes, variables, relaciones, funciones, procesos, resultados y tests/pruebas.*


## Control de cambios

| Versión | Fecha | Descripción |
|---|---|---|
| 1.1 | 2026-12-03 | Mejora didáctica: diagramas SVG de flujo SELECT y JOINs, bloques de lectura/uso/error común y normalización de imagen final a Markdown. |
| 1.0 | 2026-12-03 | Normalización profesional y trazabilidad de origen. |

> **Nota de mantenimiento:** Este manual conserva el contenido técnico original, con mejoras de formato, navegación y trazabilidad. Origen de datos: `\\192.168.0.10\server-pen\ARCHIVOS-LAB\ESTUDIOS`. Conservar rutas y nombres de scripts referenciados en `scripts/`.
