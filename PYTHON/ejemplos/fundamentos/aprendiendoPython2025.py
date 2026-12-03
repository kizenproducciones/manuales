# ===== INTRODUCCIÓN A PYTHON =====

# Primer programa en Python
# La función 'print()' muestra texto en la consola.
print("¡Hola, mundo! ¡Bienvenido a Python!")  # Un clásico para empezar

# ===== TIPOS DE DATOS BÁSICOS EN PYTHON =====

# Python tiene varios tipos de datos fundamentales:
# - Números: Enteros (int) y Decimales (float)
# - Texto:  Cadenas (str)
# - Lógicos:  Booleanos (bool) - True o False
# - Colecciones: Tuplas (tuple), Listas (list), Diccionarios (dict), Conjuntos (set) (Tocaremos Tuplas aquí)

# Declaración de variables con diferentes tipos de datos
# Una variable es como una etiqueta que le pones a un valor para usarlo después.
x = 1.2         # float (número con decimales)
q = 1           # Entero (número entero)
p = True        # Booleano (verdadero)
y = "2"         # Cadena de texto (¡Ojo! Es texto, no número)
z = "texto"     # Cadena de texto
w = (2, 4)      # Tupla (colección ordenada e inmutable de elementos)
r = [2, 4]      # Lista (colección ordenada y mutable de elementos)
# ===== MOSTRANDO VALORES DE VARIABLES =====
print("\n# --------------------- Valores de las variables:")  # \n crea una nueva línea para separar la salida
print("x =", x)  # Imprime el nombre de la variable y su valor
print("y =", y)
print("z =", z)
print("w =", w)
print("p =", p)
print("q =", q)
print("r =", r)

# ===== IDENTIFICANDO TIPOS DE DATOS =====
# La función 'type()' nos dice qué tipo de dato tiene una variable.
print("\n# ------------------- Tipos de datos:")
print("Tipo de x:", type(x))  # Esto dirá "<class 'float'>"
print("Tipo de y:", type(y))  # Esto dirá "<class 'str'>"
print("Tipo de z:", type(z))  # Esto dirá "<class 'str'>"
print("Tipo de w:", type(w))  # Esto dirá "<class 'tuple'>"
print("Tipo de p:", type(p))  # Esto dirá "<class 'bool'>"
print("Tipo de q:", type(q))  # Esto dirá "<class 'int'>"
print("Tipo de r:", type(r))  # Esto dirá "<class 'int'>"

# ===== CONVERSIÓN ENTRE TIPOS DE DATOS =====
# A veces, necesitas cambiar un tipo de dato a otro.  ¡Pero no siempre funciona!
print("\n# -------------------- Ejemplos de conversión:")

# 'int()' intenta convertir algo a un entero.  Funciona si es un número en texto.
print("Convertir y a entero:", int(y))  # Convierte "2" a 2

# 'str()' convierte casi cualquier cosa a texto.
print("Convertir x a cadena:", str(x))  # Convierte 1.2 a "1.2"

# ¡Importante!  Solo puedes sumar números con números.
# Si quieres sumar un número con un número en texto, ¡primero conviértelo!
print("Suma de x + int(y):", x + int(y))  # Suma 1.2 + 2

# ===== OPERADORES DE ASIGNACIÓN =====
print("\n# -------------------- OPERADORES DE ASIGNACIÓN += -= *= /= %= **= //=")
# Los operadores de asignación dan valores a las variables.
x = 1.2  # El más simple: 'x' ahora vale 1.2
print("Valor inicial de x:", x)

x += 1   # Es lo mismo que: x = x + 1
print("x += 1  (Suma 1):", x)

x -= 1   # Es lo mismo que: x = x - 1
print("x -= 1  (Resta 1):", x)

x *= 2   # Es lo mismo que: x = x * 2
print("x *= 2  (Multiplica por 2):", x)

x /= 2   # Es lo mismo que: x = x / 2  (¡Cuidado!  Siempre da un float)
print("x /= 2  (Divide por 2):", x)

x %= 2   # Es lo mismo que: x = x % 2  (% es el resto de la división)
print("x %= 2  (Resto de dividir por 2):", x)

x **= 2  # Es lo mismo que: x = x ** 2  (** es "elevado a la potencia de")
print("x **= 2 (Eleva al cuadrado):", x)

x //= 2  # Es lo mismo que: x = x // 2 (// es división entera: quita los decimales)
print("x //= 2 (División entera por 2):", x)

# ===== OPERADORES DE COMPARACIÓN =====
print("\n# -------------------- OPERADORES DE COMPARACIÓN == != > < >= <=")
# Comparan valores y dan como resultado True o False
x = 5
y = "5" #Recuerda que este es un string
print(f"x es {x} y es de tipo {type(x)}")
print(f"y es {y} y es de tipo {type(y)}")

print("x == 5:", x == 5)   # ¿x es igual a 5?  True
print("x == y:", x == int(y))   # ¿x es igual a y?  False (¡Porque son de diferente tipo!)
print("x != y:", x != y)   # ¿x es diferente de y? True
print("x > 4:", x > 4)    # ¿x es mayor que 4? True
print("x < 6:", x < 6)    # ¿x es menor que 6? True
print("x >= 5:", x >= 5)   # ¿x es mayor o igual que 5? True
print("x <= 5:", x <= 5)   # ¿x es menor o igual que 5? True

# ===== OPERADORES LÓGICOS =====
print("\n# ----------------- OPERADORES LÓGICOS and or not not a") 
# Combinan condiciones (True o False)
a = True
b = False

print("a and b:", a and b)  # AND:  Solo True si AMBOS son True (False)
print("a or b:", a or b)   # OR:   True si AL MENOS UNO es True (True)
print("not a:", not a)    # NOT:  Invierte el valor (False)
print("not b:", not b)    # (True)

#Ejemplo práctico
edad = 20
tiene_licencia = True
puede_conducir = edad >= 18 and tiene_licencia
print(f"¿Puede conducir? {puede_conducir}")

# ===== OPERADORES ARITMÉTICOS =====
print("\n# --------------- OPERADORES ARITMÉTICOS + - * / // % **")
# Hacen cálculos matemáticos
num1 = 10
num2 = 3

print("num1 + num2:", num1 + num2)   # Suma (13)
print("num1 - num2:", num1 - num2)   # Resta (7)
print("num1 * num2:", num1 * num2)   # Multiplicación (30)
print("num1 / num2:", num1 / num2)   # División (3.333...)
print("num1 // num2:", num1 // num2)  # División entera (3)
print("num1 % num2:", num1 % num2)   # Resto (1)
print("num1 ** num2:", num1 ** num2)  # Potencia (1000)

# ===== OPERADORES DE PERTENENCIA =====
print("\n# ---------------------------- OPERADORES DE PERTENENCIA in not in")
# Verifican si algo está dentro de una secuencia (lista, tupla, cadena)
frutas = ["manzana", "banana", "cereza"]

print("'banana' in frutas:", "banana" in frutas)  # True
print("'uva' in frutas:", "uva" in frutas)     # False
print("'uva' not in frutas:", "uva" not in frutas) #True

# ===== OPERADORES DE IDENTIDAD =====
print("\n# ----------------------- OPERADORES DE IDENTIDAD is is not")
# Verifican si dos variables apuntan al MISMO objeto en memoria
x = [1, 2, 3]
y = [1, 2, 3]
z = x

print("x is y:", x is y)  # False (Son listas diferentes, aunque tengan lo mismo)
print("x is z:", x is z)  # True (z apunta a la misma lista que x)
print("x is not y:", x is not y) #True
print("x is not z:", x is not z) #False

# ===== ------------------------ OPERADORES DE MEMORIA =====
print("\n# ===== ------------------------ OPERADORES DE MEMORIA 'id()'")
# Obtener la dirección de memoria de una variable.
# La función id() devuelve la "identidad" de un objeto. Este es un entero que se garantiza que es único y constante para este objeto durante su vida útil. Dos objetos con vidas no superpuestas pueden tener el mismo valor id().
print("Dirección de memoria de x:", id(x))
print("Dirección de memoria de y:", id(y))
print("Dirección de memoria de z:", id(z))