# Manual Python — Síntesis Didáctica y Práctica

> Síntesis didáctica y práctica de fundamentos de Python, control de flujo, estructuras de datos, algoritmos básicos y el mini-proyecto GPS/QR, consolidada desde materiales de Algoritmos y Programación (Semestre 1).
>
> **Metadatos del documento**
> 
> | Campo | Valor |
> |---|---|
> | Versión | 1.1 |
> | Fecha | 2026-12-03 |
> | Estado | Vigente |
> | Origen de datos | `\\192.168.0.10\server-pen\ARCHIVOS-LAB\ESTUDIOS` |
> | Fuente específica | `\\192.168.0.10\server-pen\ARCHIVOS-LAB\ESTUDIOS\02_SEMESTRES\SEMESTRE 1- ANA-ABP-COM-ALG-MAT-DES\Algoritmos_y_Programacion_Python`; `\\192.168.0.10\server-pen\ARCHIVOS-LAB\ESTUDIOS\02_SEMESTRES\SEMESTRE 1- ANA-ABP-COM-ALG-MAT-DES\RESCATE\CONTENIDOS\Coleccion_Ejercicios_y_Proyectos_Python` |

## Ficha del documento

| Campo | Detalle |
|---|---|
| Audiencia | Estudiantes y desarrolladores que inician en Python o requieren una referencia rápida consolidada. |
| Alcance | Fundamentos de Python, tipos, operadores, condicionales, bucles, listas, matrices, funciones, algoritmos clásicos, ejercicios guiados y mini-proyecto GPS/QR. |
| Prerrequisitos | Conocimientos básicos de lógica de programación. Python 3 instalado para ejecutar los ejemplos. |
| Cómo usar este manual | Leer de forma secuencial (secciones 1-16) o consultar la sección específica según necesidad. Ejecutar los scripts en `ejemplos/` para practicar. |

---

## Índice

- [Ficha del documento](#ficha-del-documento)
- [1. Cómo usar este manual](#1-cómo-usar-este-manual)
  - [Ejemplos en las fuentes](#ejemplos-en-las-fuentes)
- [2. Qué es Python y cómo ejecutarlo](#2-qué-es-python-y-cómo-ejecutarlo)
  - [2.1 Características clave](#21-características-clave)
  - [2.2 Ejecutar un script](#22-ejecutar-un-script)
  - [2.3 Primer programa](#23-primer-programa)
- [3. Variables y tipos de datos](#3-variables-y-tipos-de-datos)
  - [3.1 Tipos básicos](#31-tipos-básicos)
  - [3.2 Conocer el tipo](#32-conocer-el-tipo)
  - [3.3 Tipado dinámico y reasignación](#33-tipado-dinámico-y-reasignación)
  - [3.4 Type hints (sugerencia de tipo)](#34-type-hints-sugerencia-de-tipo)
- [4. Entrada, salida y conversión de tipos](#4-entrada-salida-y-conversión-de-tipos)
  - [4.1 Salida: `print()`](#41-salida-print)
  - [4.2 Entrada: `input()`](#42-entrada-input)
  - [4.3 Conversión de tipos](#43-conversión-de-tipos)
  - [4.4 Error típico](#44-error-típico)
- [5. Operadores](#5-operadores)
  - [5.1 Aritméticos](#51-aritméticos)
  - [5.2 Asignación](#52-asignación)
  - [5.3 Comparación](#53-comparación)
  - [5.4 Lógicos](#54-lógicos)
  - [5.5 Pertenencia e identidad](#55-pertenencia-e-identidad)
- [6. Condicionales](#6-condicionales)
  - [6.1 `if / else`](#61-if-else)
  - [6.2 `if / elif / else`](#62-if-elif-else)
  - [6.3 Reglas importantes](#63-reglas-importantes)
  - [6.4 Ejemplo: par o impar](#64-ejemplo-par-o-impar)
  - [6.5 Ejemplo: calculadora con menú](#65-ejemplo-calculadora-con-menú)
- [7. Bucles](#7-bucles)
  - [7.1 `for` con `range()`](#71-for-con-range)
  - [7.2 `for` recorriendo una lista](#72-for-recorriendo-una-lista)
  - [7.3 `for` con índice](#73-for-con-índice)
  - [7.4 `while`](#74-while)
  - [7.5 ¿Cuándo usar `for` o `while`?](#75-cuándo-usar-for-o-while)
- [8. Control de bucles: break, continue, else](#8-control-de-bucles-break-continue-else)
  - [8.1 `break`](#81-break)
  - [8.2 `continue`](#82-continue)
  - [8.3 `else` en bucles](#83-else-en-bucles)
- [9. Listas](#9-listas)
  - [9.1 Operaciones básicas](#91-operaciones-básicas)
  - [9.2 Recorrer y filtrar](#92-recorrer-y-filtrar)
  - [9.3 Patrón de acumulador](#93-patrón-de-acumulador)
  - [9.4 Patrón de contador](#94-patrón-de-contador)
  - [9.5 Búsqueda en lista](#95-búsqueda-en-lista)
  - [9.6 Invertir una lista (lógica manual)](#96-invertir-una-lista-lógica-manual)
- [10. Matrices (listas de listas)](#10-matrices-listas-de-listas)
  - [10.1 Crear una matriz con bucles anidados](#101-crear-una-matriz-con-bucles-anidados)
  - [10.2 Recorrer e imprimir](#102-recorrer-e-imprimir)
  - [10.3 Acceso por índices](#103-acceso-por-índices)
  - [10.4 Usos típicos en los ejercicios](#104-usos-típicos-en-los-ejercicios)
- [11. Funciones](#11-funciones)
  - [11.1 Partes](#111-partes)
  - [11.2 Ejemplo práctico](#112-ejemplo-práctico)
  - [11.3 Buenas prácticas](#113-buenas-prácticas)
- [12. Algoritmos clásicos: Bubble Sort y búsqueda](#12-algoritmos-clásicos-bubble-sort-y-búsqueda)
  - [12.1 Bubble Sort (ordenamiento burbuja)](#121-bubble-sort-ordenamiento-burbuja)
  - [12.2 Búsqueda lineal](#122-búsqueda-lineal)
  - [12.3 Verificar si una lista está ordenada](#123-verificar-si-una-lista-está-ordenada)
- [13. Ejercicios guiados](#13-ejercicios-guiados)
  - [13.1 Contar números pares](#131-contar-números-pares)
  - [13.2 Sumar hasta ingresar 0](#132-sumar-hasta-ingresar-0)
  - [13.3 Encontrar el mayor](#133-encontrar-el-mayor)
  - [13.4 Sumar elementos de una lista](#134-sumar-elementos-de-una-lista)
  - [13.5 Contar mayores a 10](#135-contar-mayores-a-10)
  - [13.6 Mostrar lista en orden inverso](#136-mostrar-lista-en-orden-inverso)
  - [13.7 Buscar un número en una lista](#137-buscar-un-número-en-una-lista)
  - [13.8 Ordenar una lista (Bubble Sort)](#138-ordenar-una-lista-bubble-sort)
  - [13.9 Promedio de notas](#139-promedio-de-notas)
  - [13.10 Verificar si la lista está ordenada ascendentemente](#1310-verificar-si-la-lista-está-ordenada-ascendentemente)
- [14. Mini-proyecto: GPS QR](#14-mini-proyecto-gps-qr)
  - [14.1 Objetivo](#141-objetivo)
  - [14.2 Estructura típica](#142-estructura-típica)
  - [14.3 Ejemplo: flujo principal (`main.py`)](#143-ejemplo-flujo-principal-mainpy)
  - [14.4 Ejemplo: crear y leer QR](#144-ejemplo-crear-y-leer-qr)
  - [14.5 Dependencias observadas en fuentes](#145-dependencias-observadas-en-fuentes)
  - [14.6 Configuración de BD (referencial)](#146-configuración-de-bd-referencial)
- [15. Persistencia de datos en Python](#15-persistencia-de-datos-en-python)
  - [15.1 Mapa mental](#151-mapa-mental)
  - [15.2 Archivos de texto con `open` y `with`](#152-archivos-de-texto-con-open-y-with)
  - [15.3 Rutas con `pathlib`](#153-rutas-con-pathlib)
  - [15.4 CSV](#154-csv)
  - [15.5 JSON (objetos y configuraciones)](#155-json-objetos-y-configuraciones)
  - [15.6 SQLite con `sqlite3` (CRUD básico)](#156-sqlite-con-sqlite3-crud-básico)
  - [15.7 ORM con SQLAlchemy (visión práctica)](#157-orm-con-sqlalchemy-visión-práctica)
  - [15.8 Patrón simple de repositorio](#158-patrón-simple-de-repositorio)
  - [15.9 Buenas prácticas y checklist](#159-buenas-prácticas-y-checklist)
  - [15.10 ¿Qué persistencia elegir?](#1510-qué-persistencia-elegir)
- [16. Buenas prácticas y errores comunes](#16-buenas-prácticas-y-errores-comunes)
  - [16.1 Buenas prácticas](#161-buenas-prácticas)
  - [16.2 Errores comunes](#162-errores-comunes)
  - [16.3 Nota sobre codificación](#163-nota-sobre-codificación)
- [17. Chuleta rápida](#17-chuleta-rápida)
- [18. Referencias a fuentes](#18-referencias-a-fuentes)
  - [Fuentes base (UNC)](#fuentes-base-unc)
  - [Materiales consultados para esta regeneración](#materiales-consultados-para-esta-regeneración)
  - [Limitaciones](#limitaciones)
- [Control de cambios](#control-de-cambios)
- [Nota de mantenimiento y origen](#nota-de-mantenimiento-y-origen)

---
## 1. Cómo usar este manual

- **Empieza por lo básico:** secciones 2–5.
- **Domina la lógica:** condicionales y bucles (6–8).
- **Trabaja con datos:** listas y matrices (9–10).
- **Organiza código:** funciones (11).
- **Piensa como algoritmo:** ordenamiento, búsqueda y ejercicios (12–13).
- **Aplica en proyecto:** GPS QR (14).

### Ejemplos en las fuentes

Las colecciones incluyen scripts para practicar. En la carpeta `Coleccion_Ejercicios_y_Proyectos_Python` se encuentran, entre otros:

```text
Scripts_Sueltos/           aprendiendoPython2025.py, logica.py, condicionales.py,
                           cicloFor.py, break.py, continue.py, whileElse.py, forElse.py,
                           listas.py, lista_facil.py, matriz.py, matriz2X3.py, matriz3X3.py
Ejercicios_Matrices/       creaMatriz2d.py, matriz.py, listaImparesDeMatriz.py, ...
Ejercicios_BubbleSort/     bubble_sort.py, letras_ordenadas_bubb.py, sort.py
Ejercicios_Python_AnaPro/  1-cuenta_pares.py ... 10-verifica_list_ord.py, Lista_ejercicios.py
Proyecto_GPS_QR/           main.py, crea_qr.py, lee_qr.py, graba_ubicacion.py, config.py, ...
```

---

## 2. Qué es Python y cómo ejecutarlo

![Flujo de ejecución y aprendizaje en Python](./img/flujo_python.svg)

*Cómo leer el diagrama: avanza de fundamentos a proyectos; cada capa se apoya en la anterior.*

- **Para qué sirve:** orientar el estudio y la práctica.
- **Cuándo usarlo:** al iniciar o planificar el recorrido de aprendizaje.
- **Error común:** copiar código avanzado sin entender lo básico.

### 2.1 Características clave

| Característica | Qué significa |
|---|---|
| **Alto nivel** | Sintaxis cercana al lenguaje humano; abstrae detalles de bajo nivel. |
| **Interpretado** | El intérprete ejecuta el código; facilita probar y depurar. |
| **Tipado dinámico** | No necesitas declarar el tipo; Python lo determina en ejecución. |
| **Multiparadigma** | Soporta estilos imperativo, orientado a objetos y funcional. |
| **Multiplataforma** | Funciona en Windows, Linux, macOS, etc. |

### 2.2 Ejecutar un script

```bash
python mi_script.py
```

En Windows, según la instalación, también puede ser `py mi_script.py`.

### 2.3 Primer programa

```python
print("¡Hola, mundo! Bienvenido a Python!")
```

`print()` muestra información en la consola.

---

## 3. Variables y tipos de datos

Una **variable** es un nombre que referencia un valor.

```python
x = 1.2         # float
q = 1           # int
p = True        # bool
y = "2"         # str (texto, no número)
z = "texto"     # str
w = (2, 4)      # tuple
r = [2, 4]      # list
```

### 3.1 Tipos básicos

| Tipo | Ejemplo | Descripción |
|---|---|---|
| `int` | `10` | Entero |
| `float` | `3.14` | Decimal |
| `str` | `"hola"` | Cadena de texto |
| `bool` | `True`, `False` | Lógico |
| `list` | `[1, 2, 3]` | Colección ordenada y mutable |
| `tuple` | `(1, 2)` | Colección ordenada e inmutable |
| `dict` | `{"a": 1}` | Pares clave-valor |
| `set` | `{1, 2}` | Colección no ordenada sin duplicados |

### 3.2 Conocer el tipo

```python
print(type(x))  # <class 'float'>
print(type(y))  # <class 'str'>
```

### 3.3 Tipado dinámico y reasignación

```python
numero = 5        # int
numero = "cinco"  # ahora str (válido en Python, pero hay que usarlo con cuidado)
```

Python permite cambiar el tipo al reasignar, pero conviene mantener coherencia para evitar errores.

### 3.4 Type hints (sugerencia de tipo)

```python
nombre: str = "Juan"
edad: int = 30
altura: float = 1.75
activo: bool = True
```

Los type hints documentan la intención; no obligan por sí solos en tiempo de ejecución.

---

## 4. Entrada, salida y conversión de tipos

### 4.1 Salida: `print()`

```python
print("Hola")
print("x =", x)
print(f"La suma es {resultado}")  # f-string
```

Las f-strings son la forma moderna y legible de insertar valores en texto.

### 4.2 Entrada: `input()`

```python
nombre = input("Introduce tu nombre: ")
```

> **Importante:** `input()` siempre devuelve `str`. Si necesitas número, convierte.

### 4.3 Conversión de tipos

```python
edad = int(input("Introduce tu edad: "))
nota = float(input("Introduce tu nota: "))
texto = str(1.2)
```

| Función | Convierte a | Ejemplo |
|---|---|---|
| `int()` | Entero | `int("2") -> 2` |
| `float()` | Decimal | `float("3.5") -> 3.5` |
| `str()` | Texto | `str(10) -> "10"` |
| `bool()` | Booleano | `bool(0) -> False` |

### 4.4 Error típico

```python
x = 1.2
y = "2"
# x + y        # TypeError: no se puede sumar float + str
x + int(y)     # Correcto: 3.2
```

---

## 5. Operadores

### 5.1 Aritméticos

| Operador | Operación | Ejemplo | Resultado |
|---|---|---:|---:|
| `+` | Suma | `10 + 3` | `13` |
| `-` | Resta | `10 - 3` | `7` |
| `*` | Multiplicación | `10 * 3` | `30` |
| `/` | División | `10 / 3` | `3.333...` |
| `//` | División entera | `10 // 3` | `3` |
| `%` | Módulo/resto | `10 % 3` | `1` |
| `**` | Potencia | `10 ** 3` | `1000` |

### 5.2 Asignación

```python
x = 5
x += 1   # x = x + 1
x -= 1   # x = x - 1
x *= 2   # x = x * 2
x /= 2   # x = x / 2
x %= 2   # x = x % 2
x **= 2  # x = x ** 2
x //= 2  # x = x // 2
```

### 5.3 Comparación

| Operador | Significado |
|---|---|
| `==` | Igual |
| `!=` | Distinto |
| `>` | Mayor que |
| `<` | Menor que |
| `>=` | Mayor o igual |
| `<=` | Menor o igual |

Devuelven `True` o `False`.

### 5.4 Lógicos

| Operador | Regla | Ejemplo |
|---|---|---|
| `and` | Verdadero si ambos son verdaderos | `edad >= 18 and tiene_licencia` |
| `or` | Verdadero si al menos uno es verdadero | `x > 15 or y > 15` |
| `not` | Invierte el valor | `not True -> False` |

**Cortocircuito:**
- En `and`, si el primer operando es `False`, el segundo no se evalúa.
- En `or`, si el primer operando es `True`, el segundo no se evalúa.

### 5.5 Pertenencia e identidad

```python
frutas = ["manzana", "banana"]
"banana" in frutas      # True
"uva" not in frutas     # True

a = [1, 2, 3]
b = [1, 2, 3]
c = a
a == b   # True (mismo contenido)
a is b   # False (objetos distintos)
a is c   # True (mismo objeto)
```

---

## 6. Condicionales

Permiten ejecutar código según una condición.

### 6.1 `if / else`

```python
edad = int(input("Introduce tu edad: "))
if edad >= 18:
    print("Eres mayor de edad.")
else:
    print("Eres menor de edad.")
```

### 6.2 `if / elif / else`

```python
nota = float(input("Introduce tu nota (0-10): "))
if nota < 0 or nota > 10:
    print("Error: La nota debe estar entre 0 y 10.")
elif nota < 5:
    print("Suspenso")
elif nota < 7:
    print("Aprobado")
elif nota < 9:
    print("Notable")
else:
    print("Sobresaliente")
```

### 6.3 Reglas importantes

- La condición debe evaluar a `True` o `False`.
- La indentación (espacios/tab) define el bloque; en Python es obligatoria.
- `elif` permite evaluar múltiples casos en orden.
- El primer caso verdadero se ejecuta; los demás se omiten.

### 6.4 Ejemplo: par o impar

```python
numero = int(input("Introduce un número entero: "))
if numero % 2 == 0:
    print(f"El número {numero} es par.")
else:
    print(f"El número {numero} es impar.")
```

### 6.5 Ejemplo: calculadora con menú

```python
print("1. Sumar")
print("2. Restar")
print("3. Multiplicar")
print("4. Dividir")

opcion = int(input("Selecciona una operación (1-4): "))
num1 = float(input("Primer número: "))
num2 = float(input("Segundo número: "))

if opcion == 1:
    print(f"Resultado: {num1 + num2}")
elif opcion == 2:
    print(f"Resultado: {num1 - num2}")
elif opcion == 3:
    print(f"Resultado: {num1 * num2}")
elif opcion == 4:
    if num2 == 0:
        print("Error: No se puede dividir entre cero.")
    else:
        print(f"Resultado: {num1 / num2}")
else:
    print("Opción no válida.")
```

---

## 7. Bucles

Los bucles repiten instrucciones.

### 7.1 `for` con `range()`

```python
for i in range(5):
    print(i)  # 0, 1, 2, 3, 4
```

Formas de `range`:

| Forma | Genera | Ejemplo |
|---|---|---|
| `range(n)` | 0 hasta n-1 | `range(5)` -> 0..4 |
| `range(inicio, fin)` | inicio hasta fin-1 | `range(1, 5)` -> 1..4 |
| `range(inicio, fin, paso)` | con salto | `range(0, 10, 2)` -> 0,2,4,6,8 |

### 7.2 `for` recorriendo una lista

```python
numeros = [951, 402, 984]
for numero in numeros:
    print(numero)
```

### 7.3 `for` con índice

```python
for index, number in enumerate(numbers):
    print(f"Índice {index}: {number}")
```

Alternativa con `range(len(...))`:

```python
for indice in range(len(numbers)):
    print(f"Índice {indice}: {numbers[indice]}")
```

> Prefiere `enumerate` cuando necesites índice y valor; es más legible.

### 7.4 `while`

Repite mientras la condición sea verdadera.

```python
count = 0
while count < 5:
    print(count)
    count += 1
```

### 7.5 ¿Cuándo usar `for` o `while`?

| Usa `for` cuando... | Usa `while` cuando... |
|---|---|
| Sabes cuántas iteraciones hay | No sabes cuántas iteraciones habrá |
| Recorres una secuencia/lista | Dependes de una condición dinámica |
| Usas un rango definido | Esperas una señal de término (ej. ingresar 0) |

---

## 8. Control de bucles: break, continue, else

### 8.1 `break`

Termina el bucle inmediatamente.

```python
count = 0
while True:
    print(count)
    count += 1
    if count >= 5:
        break
```

### 8.2 `continue`

Salta a la siguiente iteración.

```python
for x in range(10):
    if x % 2 == 0:
        continue
    print(x)  # imprime impares
```

### 8.3 `else` en bucles

El `else` de un bucle se ejecuta cuando el bucle termina normalmente (sin `break`).

```python
count = 0
while count < 5:
    print(count)
    count += 1
else:
    print("el valor de count alcanzó %d" % count)
```

Otro ejemplo con `for`:

```python
for i in range(1, 10):
    if i % 15 == 0:
        break
    print(i)
else:
    print("Esto se imprime porque el for terminó sin break.")
```

---

## 9. Listas

Una lista es una colección ordenada y mutable.

```python
numeros = [10, 20, 30]
vacia = []
```

### 9.1 Operaciones básicas

| Operación | Ejemplo | Resultado |
|---|---|---|
| Acceder | `numeros[0]` | `10` |
| Último | `numeros[-1]` | `30` |
| Agregar | `numeros.append(40)` | `[10,20,30,40]` |
| Largo | `len(numeros)` | `4` |
| Suma | `sum(numeros)` | `100` |
| Máximo | `max(numeros)` | `40` |
| Mínimo | `min(numeros)` | `10` |

### 9.2 Recorrer y filtrar

```python
pares = []
for number in numbers:
    if number % 2 == 0:
        pares.append(number)
```

Comprensión de listas (forma compacta):

```python
mayores_que_500 = [number for number in numbers if number > 500]
```

### 9.3 Patrón de acumulador

```python
suma = 0
for n in numeros:
    suma += n
print("Suma total:", suma)
```

### 9.4 Patrón de contador

```python
contador_pares = 0
for i in range(10):
    numero = int(input(f"Ingrese el número {i+1}: "))
    if numero % 2 == 0:
        contador_pares += 1
```

### 9.5 Búsqueda en lista

```python
encontrado = False
for n in lista:
    if n == buscar:
        encontrado = True
        break
```

### 9.6 Invertir una lista (lógica manual)

```python
for i in range(5, -1, -1):
    print(numeros[i])
```

También existe `numeros[::-1]` o `list(reversed(numeros))`, pero el recorrido manual ayuda a entender índices.

---

## 10. Matrices (listas de listas)

Una matriz 2D en Python se representa comúnmente como una lista de listas.

```python
matriz = [
    [1, 2, 3],
    [4, 5, 6]
]
```

### 10.1 Crear una matriz con bucles anidados

```python
import random

def crear_matriz_2d(filas, columnas, tipo_numeros="float"):
    """Crea una matriz 2D con números aleatorios."""
    matriz = []
    for _ in range(filas):
        fila = []
        for _ in range(columnas):
            if tipo_numeros == "float":
                fila.append(random.random())
            else:
                fila.append(random.randint(1, 100))
        matriz.append(fila)
    return matriz
```

### 10.2 Recorrer e imprimir

```python
def imprimir_matriz(matriz):
    for fila in matriz:
        print(fila)
```

### 10.3 Acceso por índices

- `matriz[f][c]` accede a la fila `f`, columna `c`.
- Primer índice: fila; segundo: columna.
- `len(matriz)` da la cantidad de filas.
- `len(matriz[0])` da la cantidad de columnas de la primera fila (si es rectangular).

```python
cant_de_filas = len(matriz)
cant_de_columnas = len(matriz[0])
for fila in range(cant_de_filas):
    for columna in range(cant_de_columnas):
        print(f"Elemento ({fila}, {columna}) = {matriz[fila][columna]}")
```

### 10.4 Usos típicos en los ejercicios

- Generar matrices aleatorias.
- Buscar valores pares/impares.
- Recorrer filas y columnas con `for` anidados.
- Imprimir la matriz en formato legible.

---

## 11. Funciones

Una función agrupa código reutilizable.

```python
def saludar(nombre):
    return f"Hola, {nombre}"
```

### 11.1 Partes

- `def`: define la función.
- Nombre: describe la acción.
- Parámetros: datos de entrada.
- Cuerpo: lógica indentada.
- `return`: devuelve un resultado (opcional).

### 11.2 Ejemplo práctico

```python
def crear_matriz_2d(filas, columnas, tipo_numeros="float"):
    """Crea una matriz 2D con números aleatorios."""
    matriz = []
    for _ in range(filas):
        fila = []
        for _ in range(columnas):
            if tipo_numeros == "float":
                fila.append(random.random())
            else:
                fila.append(random.randint(1, 100))
        matriz.append(fila)
    return matriz
```

### 11.3 Buenas prácticas

- Un nombre claro: `calcular_promedio`, no `cp`.
- Una responsabilidad principal por función.
- Validar entradas cuando corresponda.
- Usar docstring para explicar propósito, parámetros y retorno.

---

## 12. Algoritmos clásicos: Bubble Sort y búsqueda

### 12.1 Bubble Sort (ordenamiento burbuja)

Bubble Sort compara pares de elementos adyacentes y los intercambia si están en el orden incorrecto. Repite pasadas hasta que la lista queda ordenada.

```python
numeros = [143, 58, 276, 91, 832, 319, 47, 105, 762, 63]
n = len(numeros)

for i in range(n):
    for j in range(0, n - i - 1):
        if numeros[j] > numeros[j + 1]:  # cambiar a < para descendente
            temp = numeros[j]
            numeros[j] = numeros[j + 1]
            numeros[j + 1] = temp

print("Lista ordenada:", numeros)
```

Variante Pythonica (intercambio en una línea):

```python
if numeros[j] > numeros[j + 1]:
    numeros[j], numeros[j + 1] = numeros[j + 1], numeros[j]
```

**Ideas clave:**
- El bucle externo controla las pasadas.
- El bucle interno compara adyacentes; `n - i - 1` evita revisar la parte ya ordenada.
- Para ordenar de mayor a menor, invierte la comparación.

### 12.2 Búsqueda lineal

Recorre la lista hasta encontrar el valor buscado.

```python
lista = [4, 8, 15, 16, 23, 42]
buscar = 16
encontrado = False

for n in lista:
    if n == buscar:
        encontrado = True
        break

if encontrado:
    print("El número está en la lista.")
else:
    print("El número no está en la lista.")
```

### 12.3 Verificar si una lista está ordenada

```python
ordenado = True
for i in range(len(numeros) - 1):
    if numeros[i] > numeros[i + 1]:
        ordenado = False
        break
```

---

## 13. Ejercicios guiados

Los ejercicios siguientes sintetizan la colección `Ejercicios_Python_AnaPro/Lista_ejercicios.py` y variantes relacionadas. Son patrones base; en clase se pueden extender con validaciones y funciones.

### 13.1 Contar números pares

```python
contador_pares = 0
for i in range(10):
    numero = int(input(f"Ingrese el número {i+1}: "))
    if numero % 2 == 0:
        contador_pares += 1
print("Cantidad de números pares:", contador_pares)
```

### 13.2 Sumar hasta ingresar 0

```python
suma = 0
numero = int(input("Ingrese un número (0 para terminar): "))
while numero != 0:
    suma += numero
    numero = int(input("Ingrese otro número (0 para terminar): "))
print("Suma total:", suma)
```

### 13.3 Encontrar el mayor

```python
mayor = None
for i in range(5):
    numero = int(input(f"Ingrese el número {i+1}: "))
    if mayor is None or numero > mayor:
        mayor = numero
print("El número mayor es:", mayor)
```

### 13.4 Sumar elementos de una lista

```python
numeros = []
for i in range(5):
    numeros.append(int(input(f"Ingrese el número {i+1}: ")))
suma = 0
for n in numeros:
    suma += n
print("Suma de los elementos:", suma)
```

### 13.5 Contar mayores a 10

```python
mayores = 0
for i in range(7):
    numero = int(input(f"Ingrese el número {i+1}: "))
    if numero > 10:
        mayores += 1
print("Cantidad de números mayores a 10:", mayores)
```

### 13.6 Mostrar lista en orden inverso

```python
numeros = []
for i in range(6):
    numeros.append(int(input(f"Ingrese el número {i+1}: ")))
for i in range(5, -1, -1):
    print(numeros[i])
```

### 13.7 Buscar un número en una lista

```python
lista = []
for i in range(8):
    lista.append(int(input(f"Ingrese el número {i+1}: ")))
buscar = int(input("Ingrese un número para buscar: "))
encontrado = any(n == buscar for n in lista)
print("El número está en la lista." if encontrado else "El número no está en la lista.")
```

### 13.8 Ordenar una lista (Bubble Sort)

```python
numeros = []
for i in range(6):
    numeros.append(int(input(f"Ingrese el número {i+1}: ")))
n = len(numeros)
for i in range(n):
    for j in range(0, n - i - 1):
        if numeros[j] > numeros[j + 1]:
            numeros[j], numeros[j + 1] = numeros[j + 1], numeros[j]
print("Lista ordenada:", numeros)
```

### 13.9 Promedio de notas

```python
notas = []
suma = 0
for i in range(5):
    nota = float(input(f"Ingrese la nota {i+1}: "))
    notas.append(nota)
    suma += nota
print("Promedio:", suma / 5)
```

### 13.10 Verificar si la lista está ordenada ascendentemente

```python
numeros = []
for i in range(5):
    numeros.append(int(input(f"Ingrese el número {i+1}: ")))
ordenado = True
for i in range(len(numeros) - 1):
    if numeros[i] > numeros[i + 1]:
        ordenado = False
        break
print("Ordenada ascendentemente." if ordenado else "No está ordenada.")
```

---

## 14. Mini-proyecto: GPS QR

El proyecto `Proyecto_GPS_QR` integra varios conceptos: entrada/salida, funciones, módulos, archivos/JSON, generación/lectura de códigos QR, y (en variantes) persistencia en base de datos.

### 14.1 Objetivo

Registrar ubicaciones asociadas a datos de fecha/hora y coordenadas, apoyándose en códigos QR y utilidades de una librería local (`libreria_javv`).

### 14.2 Estructura típica

| Archivo | Rol |
|---|---|
| `main.py` | Flujo principal: obtiene fecha/hora/ubicación y graba registro. |
| `crea_qr.py` | Pide un enlace y nombre, genera un QR. |
| `lee_qr.py` | Lee el contenido de un archivo QR. |
| `graba_ubicacion.py` | Permite registrar ubicaciones en un bucle. |
| `config.py` | Configuración de BD (host, puerto, usuario, password, database). |
| `libreria_javv.py` | Funciones utilitarias compartidas (fecha, hora, GPS/IP, QR, archivos, BD). |
| `instalando.txt` | Notas de instalación de dependencias. |

### 14.3 Ejemplo: flujo principal (`main.py`)

```python
import libreria_javv

dd, mm, yyyy = libreria_javv.obtenerFecha()
hh, mn, ss, ms = libreria_javv.obtenerHora()
lat, lon = libreria_javv.obtener_ubicacion_ip()
ubicacion = libreria_javv.elijeUbicacion()
if ubicacion:
    libreria_javv.limpiarPantalla()
    libreria_javv.grabaRegistro(dd, mm, yyyy, hh, mn, ss, ms, lat, lon, ubicacion)
```

### 14.4 Ejemplo: crear y leer QR

```python
# crea_qr.py
import libreria_javv as lib
link = input("Introduce el link que deseas convertir a QR: ")
archivo = input("Introduce el nombre del archivo QR (sin extensión): ")
if lib.creaQR(link, archivo):
    print(f"Código QR creado exitosamente en {archivo}.png")
```

```python
# lee_qr.py
import libreria_javv as lib
archivo = input("Introduce el nombre del archivo QR (sin extensión): ")
contenido = lib.leeQR(archivo)
print("Contenido del QR:", contenido)
```

### 14.5 Dependencias observadas en fuentes

Según `instalando.txt` y estructura del proyecto:

```bash
python --version
pip install --upgrade pip
pip install requests
pip install mysql-connector-python
pip install qrcode[pil]
pip install opencv-python pyzbar
```

> **Nota:** Algunas dependencias aplican solo al proyecto GPS/QR (QR, BD, requests). Los ejercicios básicos no las requieren.

### 14.6 Configuración de BD (referencial)

```python
DB_CONFIG = {
    'host': 'localhost',
    'port': 3306,
    'user': 'root',
    'password': '',
    'database': 'gpsqr'
}
```

En entornos reales, no hardcodear credenciales; usar variables de entorno o archivos de configuración excluidos del control de versiones.

---

## 15. Persistencia de datos en Python

![Persistencia en Python](./img/persistencia_python.svg)

*Cómo leer el diagrama: compara formatos según estructura y necesidad de consulta.*

- **Para qué sirve:** elegir el formato correcto de almacenamiento.
- **Cuándo usarlo:** al guardar datos, configuraciones o resultados.
- **Error común:** elegir formato por comodidad y no por el tipo de dato/consulta.

![Infografía: persistencia en Python](./img/infografia_persistencia_python.svg)

*Infografía didáctica: opciones de persistencia en Python y criterios de selección.*

La **persistencia** permite conservar datos cuando el programa termina: archivos, formatos estructurados o bases de datos.

### 15.1 Mapa mental

| Tipo | Herramienta | Ideal para |
|---|---|---|
| Texto plano | `open`, `pathlib` | Logs, notas, configuración simple |
| CSV | `csv` | Tablas simples, intercambio con Excel |
| JSON | `json` | Objetos/dicts/listas, configs, APIs |
| Binario | `pickle` (con cuidado), `struct` | Datos internos; evitar `pickle` con datos no confiables |
| Base de datos local | `sqlite3` | CRUD, consultas, integridad, varios registros |
| ORM | `SQLAlchemy` | Aplicaciones con modelos y relaciones |

### 15.2 Archivos de texto con `open` y `with`

`with` cierra el archivo automáticamente, incluso si hay error.

```python
from pathlib import Path

ruta = Path("datos") / "nota.txt"
ruta.parent.mkdir(parents=True, exist_ok=True)

# Escribir (sobrescribe)
with ruta.open("w", encoding="utf-8") as f:
    f.write("Hola persistencia\n")

# Agregar
with ruta.open("a", encoding="utf-8") as f:
    f.write("Otra línea\n")

# Leer
with ruta.open("r", encoding="utf-8") as f:
    for linea in f:
        print(linea.strip())
```

Modos comunes: `r` leer, `w` escribir, `a` anexar, `x` crear exclusivo, `b` binario (`rb`, `wb`).

### 15.3 Rutas con `pathlib`

```python
from pathlib import Path

base = Path(__file__).resolve().parent
archivo = base / "datos" / "personas.json"
print(archivo.exists())
print(archivo.suffix)  # .json
```

> Prefiere `pathlib` sobre concatenar strings de rutas; es más legible y portable.

### 15.4 CSV

```python
import csv
from pathlib import Path

ruta = Path("personas.csv")
personas = [
    {"id": 1, "nombre": "Ana", "edad": 25},
    {"id": 2, "nombre": "Luis", "edad": 31},
]

# Escribir
with ruta.open("w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["id", "nombre", "edad"])
    writer.writeheader()
    writer.writerows(personas)

# Leer
with ruta.open("r", newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        print(row["nombre"], int(row["edad"]))
```

### 15.5 JSON (objetos y configuraciones)

```python
import json
from pathlib import Path

ruta = Path("personas.json")
personas = [{"id": 1, "nombre": "Ana", "edad": 25}]

# Serializar/guardar
ruta.write_text(json.dumps(personas, ensure_ascii=False, indent=2), encoding="utf-8")

# Cargar/deserializar
if ruta.exists():
    datos = json.loads(ruta.read_text(encoding="utf-8"))
    print(datos)
```

Manejo de errores:

```python
try:
    datos = json.loads(texto)
except json.JSONDecodeError as e:
    print(f"JSON inválido: {e}")
```

> `pickle` puede serializar objetos Python, pero **no es seguro** con datos no confiables y no es portable entre lenguajes. Prefiere JSON para intercambio.

### 15.6 SQLite con `sqlite3` (CRUD básico)

`sqlite3` viene en la biblioteca estándar de Python.

```python
import sqlite3
from pathlib import Path

con = sqlite3.connect(Path("app.db"))
con.row_factory = sqlite3.Row  # acceso por nombre de columna
try:
    cur = con.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS persona (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            edad INTEGER NOT NULL
        )
    """)

    # INSERT parametrizado (evita SQL injection)
    cur.execute("INSERT INTO persona(nombre, edad) VALUES (?, ?)", ("Ana", 25))
    con.commit()

    # SELECT
    cur.execute("SELECT id, nombre, edad FROM persona WHERE edad >= ?", (18,))
    for row in cur.fetchall():
        print(dict(row))

    # UPDATE / DELETE
    cur.execute("UPDATE persona SET edad = ? WHERE id = ?", (26, 1))
    cur.execute("DELETE FROM persona WHERE id = ?", (99,))
    con.commit()
except sqlite3.Error as e:
    con.rollback()
    print(f"Error SQLite: {e}")
finally:
    con.close()
```

#### Transacciones

```python
with sqlite3.connect("app.db") as con:  # commit automático al salir sin error
    con.execute("BEGIN")
    con.execute("INSERT INTO persona(nombre,edad) VALUES (?,?)", ("Luis", 30))
    con.execute("INSERT INTO persona(nombre,edad) VALUES (?,?)", ("Marta", 28))
```

### 15.7 ORM con SQLAlchemy (visión práctica)

Para proyectos más grandes, un ORM mapea clases a tablas.

```python
# pip install sqlalchemy
from sqlalchemy import String, create_engine, select
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column

class Base(DeclarativeBase):
    pass

class Persona(Base):
    __tablename__ = "persona"
    id: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(100))
    edad: Mapped[int]

engine = create_engine("sqlite:///app.db", echo=False)
Base.metadata.create_all(engine)

with Session(engine) as session:
    session.add(Persona(nombre="Ana", edad=25))
    session.commit()
    personas = session.scalars(select(Persona).where(Persona.edad >= 18)).all()
```

> Aprende primero `sqlite3` y SQL; luego ORM para productividad y mantenimiento.

### 15.8 Patrón simple de repositorio

```python
import json
from pathlib import Path

class PersonaRepoJSON:
    def __init__(self, ruta: str | Path):
        self.ruta = Path(ruta)

    def cargar(self) -> list[dict]:
        if not self.ruta.exists():
            return []
        return json.loads(self.ruta.read_text(encoding="utf-8"))

    def guardar(self, personas: list[dict]) -> None:
        self.ruta.write_text(json.dumps(personas, ensure_ascii=False, indent=2), encoding="utf-8")
```

Separar persistencia de la lógica/UI facilita pruebas y cambios de formato.

### 15.9 Buenas prácticas y checklist

- Usa `with` para archivos y conexiones.
- Define `encoding="utf-8"` explícitamente.
- Parametriza SQL (`?` en sqlite3); **nunca** concatenes entrada de usuario en SQL.
- Valida datos al cargar (tipos, campos, rangos).
- Maneja excepciones: `FileNotFoundError`, `PermissionError`, `json.JSONDecodeError`, `sqlite3.Error`.
- Usa `pathlib` y rutas portables.
- Para escrituras críticas, considera escritura atómica (temp + replace).
- No guardes credenciales en código; usa variables de entorno.

### 15.10 ¿Qué persistencia elegir?

| Escenario | Recomendación |
|---|---|
| Config simple / intercambio | JSON |
| Log | Texto con append |
| Tabla simple | CSV |
| CRUD local con consultas | SQLite |
| App multiusuario/servidor | PostgreSQL/MySQL/SQL Server + ORM/API |
| Datos no confiables | Evitar `pickle` |

---
## 16. Buenas prácticas y errores comunes

### 15.1 Buenas prácticas

- **Nombres descriptivos:** `contador_pares`, `crear_matriz_2d`.
- **Indentación consistente:** 4 espacios por nivel.
- **Validar entradas:** comprobar rangos, división por cero, conversiones.
- **Funciones pequeñas:** una responsabilidad clara.
- **Evitar duplicación:** extraer lógica repetida a funciones.
- **Probar con casos borde:** 0, negativos, listas vacías, entradas inválidas.

### 15.2 Errores comunes

| Error | Causa | Corrección |
|---|---|---|
| `TypeError` al sumar `str` + `int` | `input()` devuelve texto | Convertir con `int()`/`float()` |
| `IndexError` | Índice fuera de rango | Verificar `len()` y límites |
| Bucle infinito | Condición nunca se vuelve falsa | Actualizar variable de control / usar `break` |
| Comparación incorrecta | Usar `=` en vez de `==` | `=` asigna, `==` compara |
| División por cero | No validar denominador | Verificar antes de dividir |
| Mojibake/encoding | Mezclar codificaciones | Guardar y leer archivos en UTF-8 |

### 15.3 Nota sobre codificación

Este manual está guardado en **UTF-8**. Si ves caracteres extraños en archivos fuente antiguos, es probable que estén en otra codificación o dañados; al regenerar contenido, normalizar a UTF-8.

---

## 17. Chuleta rápida

```python
# Salida / entrada
print("Hola")
nombre = input("Nombre: ")
edad = int(input("Edad: "))

# Condicional
if edad >= 18:
    print("Mayor")
elif edad >= 0:
    print("Menor")
else:
    print("Inválida")

# for / while
for i in range(5):
    print(i)

n = 0
while n < 5:
    n += 1

# break / continue
for x in range(10):
    if x == 3:
        continue
    if x == 8:
        break
    print(x)

# Lista
nums = [3, 1, 2]
nums.append(4)
print(len(nums), sum(nums), min(nums), max(nums))

# Matriz
matriz = [[1, 2], [3, 4]]
print(matriz[0][1])  # 2

# Función
def suma(a, b):
    return a + b
```

---

## 18. Referencias a fuentes

### Fuentes base (UNC)

- `\\192.168.0.10\server-pen\ARCHIVOS-LAB\ESTUDIOS\02_SEMESTRES\SEMESTRE 1- ANA-ABP-COM-ALG-MAT-DES\Algoritmos_y_Programacion_Python`
- `\\192.168.0.10\server-pen\ARCHIVOS-LAB\ESTUDIOS\02_SEMESTRES\SEMESTRE 1- ANA-ABP-COM-ALG-MAT-DES\RESCATE\CONTENIDOS\Coleccion_Ejercicios_y_Proyectos_Python`

### Materiales consultados para esta regeneración

- `Coleccion_Ejercicios_y_Proyectos_Python\describeAPP.txt`
- `Coleccion_Ejercicios_y_Proyectos_Python\Scripts_Sueltos\aprendiendoPython2025.py`
- `Coleccion_Ejercicios_y_Proyectos_Python\Scripts_Sueltos\condicionales.py`
- `Coleccion_Ejercicios_y_Proyectos_Python\Scripts_Sueltos\cicloFor.py`
- `Coleccion_Ejercicios_y_Proyectos_Python\Scripts_Sueltos\logica.py`
- `Coleccion_Ejercicios_y_Proyectos_Python\Scripts_Sueltos\break.py`
- `Coleccion_Ejercicios_y_Proyectos_Python\Scripts_Sueltos\continue.py`
- `Coleccion_Ejercicios_y_Proyectos_Python\Scripts_Sueltos\whileElse.py`
- `Coleccion_Ejercicios_y_Proyectos_Python\Scripts_Sueltos\forElse.py`
- `Coleccion_Ejercicios_y_Proyectos_Python\Ejercicios_Matrices\creaMatriz2d.py`
- `Coleccion_Ejercicios_y_Proyectos_Python\Ejercicios_Matrices\matriz.py`
- `Coleccion_Ejercicios_y_Proyectos_Python\Ejercicios_BubbleSort\bubble_sort.py`
- `Coleccion_Ejercicios_y_Proyectos_Python\Ejercicios_Python_AnaPro\Lista_ejercicios.py`
- `Coleccion_Ejercicios_y_Proyectos_Python\Proyecto_GPS_QR\main.py`
- `Coleccion_Ejercicios_y_Proyectos_Python\Proyecto_GPS_QR\crea_qr.py`
- `Coleccion_Ejercicios_y_Proyectos_Python\Proyecto_GPS_QR\lee_qr.py`
- `Coleccion_Ejercicios_y_Proyectos_Python\Proyecto_GPS_QR\graba_ubicacion.py`
- `Coleccion_Ejercicios_y_Proyectos_Python\Proyecto_GPS_QR\config.py`
- `Coleccion_Ejercicios_y_Proyectos_Python\Proyecto_GPS_QR\instalando.txt`
- `C:\desarrollo\SINTESIS\PYTHON\Manual_Python.md` (solo como referencia de estructura/cobertura; no se copió contenido dañado)

### Limitaciones

- Algunas fuentes originales presentan daños de codificación (mojibake); los ejemplos se reconstruyeron con texto limpio y lógica fiel a los scripts.
- No se ejecutaron los scripts del proyecto GPS/QR en este entorno; la sección del proyecto se basa en inspección estática.
- La fuente `Algoritmos_y_Programacion_Python` contiene además material PSeInt y evaluaciones; se priorizó el contenido Python solicitado.
- Los PDFs (`Semana_07Caracteristicas_de_Python.pdf`, guías/evaluaciones) no se transcribieron íntegramente; se usaron como contexto de cobertura cuando aplicó.

---


## Infografía de síntesis analítica

![Infografía de síntesis analítica: Python y Persistencia](./img/infografia_sintesis_analitica_python.svg)

*Infografía didáctica de síntesis analítica: contexto, constantes, variables, relaciones, funciones, procesos, resultados y tests/pruebas.*


## Control de cambios

| Versión | Fecha | Descripción |
|---|---|---|
| 1.1 | 2026-12-03 | Se agrega sección completa de persistencia (archivos, pathlib, CSV, JSON, SQLite, ORM, buenas prácticas). |
| 1.0 | 2026-12-03 | Normalización profesional y trazabilidad de origen. |

## Nota de mantenimiento y origen

- **Origen de datos:** `\\192.168.0.10\server-pen\ARCHIVOS-LAB\ESTUDIOS`
- **Fuente específica:** `\\192.168.0.10\server-pen\ARCHIVOS-LAB\ESTUDIOS\02_SEMESTRES\SEMESTRE 1- ANA-ABP-COM-ALG-MAT-DES\Algoritmos_y_Programacion_Python`; `\\192.168.0.10\server-pen\ARCHIVOS-LAB\ESTUDIOS\02_SEMESTRES\SEMESTRE 1- ANA-ABP-COM-ALG-MAT-DES\RESCATE\CONTENIDOS\Coleccion_Ejercicios_y_Proyectos_Python`
- Este manual se mantiene como documento de referencia derivado de las fuentes indicadas. Ante actualizaciones en el origen, revisar y versionar este archivo preservando el historial en la sección de control de cambios.
