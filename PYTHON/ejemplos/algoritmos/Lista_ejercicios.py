# Ejercicio 1
contador_pares = 0

for i in range(10):
    numero = int(input(f"Ingrese el número {i+1}: "))
    if numero % 2 == 0:
        contador_pares += 1

print("Cantidad de números pares:", contador_pares)

#_________________________________________

# Ejercicio 2
suma = 0
numero = int(input("Ingrese un número (0 para terminar): "))

while numero != 0:
    suma += numero
    numero = int(input("Ingrese otro número (0 para terminar): "))

print("Suma total:", suma)

#_________________________________________

# Ejercicio 3
mayor = None

for i in range(5):
    numero = int(input(f"Ingrese el número {i+1}: "))
    if mayor is None or numero > mayor:
        mayor = numero

print("El número mayor es:", mayor)

#_________________________________________

# Ejercicio 4
numeros = []

for i in range(5):
    numero = int(input(f"Ingrese el número {i+1}: "))
    numeros.append(numero)

suma = 0
for n in numeros:
    suma += n

print("Suma de los elementos:", suma)

#_________________________________________

# Ejercicio 5
mayores = 0

for i in range(7):
    numero = int(input(f"Ingrese el número {i+1}: "))
    if numero > 10:
        mayores += 1

print("Cantidad de números mayores a 10:", mayores)

#_________________________________________

# Ejercicio 6
numeros = []

for i in range(6):
    numero = int(input(f"Ingrese el número {i+1}: "))
    numeros.append(numero)

print("Lista en orden inverso:")
for i in range(5, -1, -1):
    print(numeros[i])

#_________________________________________

# Ejercicio 7
lista = []

for i in range(8):
    numero = int(input(f"Ingrese el número {i+1}: "))
    lista.append(numero)

buscar = int(input("Ingrese un número para buscar en la lista: "))

encontrado = False
for n in lista:
    if n == buscar:
        encontrado = True
        break

if encontrado:
    print("El número está en la lista.")
else:
    print("El número no está en la lista.")

#_________________________________________

# Ejercicio 8
numeros = []

for i in range(6):
    numero = int(input(f"Ingrese el número {i+1}: "))
    numeros.append(numero)

n = len(numeros)
for i in range(n):
    for j in range(0, n - i - 1):
        if numeros[j] > numeros[j + 1]:
            numeros[j], numeros[j + 1] = numeros[j + 1], numeros[j]

print("Lista ordenada:")
print(numeros)

#_________________________________________

# Ejercicio 9
notas = []
suma = 0

for i in range(5):
    nota = float(input(f"Ingrese la nota {i+1}: "))
    notas.append(nota)
    suma += nota

promedio = suma / 5
print("Promedio:", promedio)

#_________________________________________

# Ejercicio 10
numeros = []

for i in range(5):
    numero = int(input(f"Ingrese el número {i+1}: "))
    numeros.append(numero)

ordenado = True
for i in range(4):
    if numeros[i] > numeros[i + 1]:
        ordenado = False
        break

if ordenado:
    print("La lista está ordenada de forma ascendente.")
else:
    print("La lista no está ordenada.")