numbers = [
    951, 402, 984, 651, 360, 69, 408, 319, 601, 485, 980, 507, 725, 547, 544,
    615, 83, 165, 141, 501, 263, 617, 865, 575, 219, 390, 984, 592, 236, 105, 942, 941,
    386, 462, 47, 418, 907, 344, 236, 375, 823, 566, 597, 978, 328, 615, 953, 345,
    399, 162, 758, 219, 918, 237, 412, 566, 826, 248, 866, 950, 626, 949, 687, 217,
    815, 67, 104, 58, 512, 24, 892, 894, 767, 553, 81, 379, 843, 831, 445, 742, 717,
    958, 609, 842, 451, 688, 753, 854, 685, 93, 857, 440, 380, 126, 721, 328, 753, 470,
    743, 527
]
lonMaterial_y_Practicas_Gitud_lista = len(numbers)  # Calculamos la lonMaterial_y_Practicas_Gitud una vez y la guardamos
print(f"La lista 'numbers' tiene {lonMaterial_y_Practicas_Gitud_lista} elementos.\n")

print("1. Todos los números:")
for number in numbers:
    print(number, end=",")
print("\n")

# 2.  Imprimir solo los números pares.
print("2. Números pares:")
pares = [] #Creamos una lista vacía para almacenar los números pares
for number in numbers:
    if number % 2 == 0:
        print(number, end=",")
        pares.append(number)
print(f"\nLa lista de números pares tiene {len(pares)} elementos")
print("\n")

# 3.  Imprimir solo los números impares.
print("3. Números impares:")
impares = [] #Creamos una lista vacía para almacenar los números impares
for number in numbers:
    if number % 2 != 0:
        print(number, end=",")
        impares.append(number)
print(f"\n La lista de números impares tiene {len(impares)} elementos")
print("\n")

# 4.  Imprimir los números con su índice en la lista.
print("4. Números con índices:")
for index, number in enumerate(numbers):
    print(f"Índice {index}: {number}")
print("\n")

print("4. Números con índices (sin enumerate):")
indice = 0  # Inicializamos el índice en 0
for numero in numbers:
    print(f"Índice {indice}: {numero}")
    indice = indice + 1  # Incrementamos el índice en 1 en cada iteración
print("\n")

print("4. Números con índices (con for y range):")
for indice in range(len(numbers)):
    print(f"Índice {indice}: {numbers[indice]}")
print("\n")

# 5.  Encontrar el número más grande y el más pequeño.
print("5. Mayor y menor número:")
print("Mayor:", max(numbers))
print("Menor:", min(numbers))
print("\n")

# 6.  Sumar todos los números de la lista
print("6. Suma de todos los números:")
print("Suma:", sum(numbers))
print("\n")

# 7.  Crear una nueva lista con los números mayores que 500
print("7. Números mayores que 500: [number for number in numbers if number > 500]")
mayores_que_500 = [number for number in numbers if number > 500]
print(mayores_que_500)
print(f"\nLa lista de números mayores que 500 tiene {len(mayores_que_500)} elementos")
print("\n")
