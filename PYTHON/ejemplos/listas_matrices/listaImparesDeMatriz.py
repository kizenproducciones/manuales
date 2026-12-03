import random
matriz = []
minimo=3
maximo=4
numFilas=15
numColumnas=2
# Llenar la matriz 4x4 con números aleatorios de 2 díMaterial_y_Practicas_Gitos
# for i in range(4):
for i in range(numFilas):
    fila = []
    # for j in range(4):
    for j in range(numColumnas):
        # numero = random.randint(10, 199)  # Genera números enteros aleatorios entre 10 y 199
        # numero = random.randint(0,10)     # Genera números enteros aleatorios entre 0 y 10
        # numero = random.randint(5,20)       # Genera números enteros aleatorios entre 5 y 20
        numero = random.randint(minimo,maximo)       # Genera números enteros aleatorios entre 5 y 20
        fila.append(numero)
    matriz.append(fila)

# Imprimir la matriz
print(f"Matriz de {numFilas} filas y {numColumnas} columnas:")
for fila in matriz:                         # recorre cada fila de la matriz
    for columna in fila:                    # recorre cada columna de la fila
        print(f"{columna:2}", end=" ")      # Imprime el número con un ancho de 2 espacios
    print()                                 # Nueva línea al final de cada fila

#llena lista impares
lista_impares = []
for fila in matriz:                         #recorre cada fila de la matriz
    for columna in fila:                    #recorre cada columna de la fila
        if columna % 2 != 0:                # Verifica si el número es impar 
            lista_impares.append(columna)   # Agrega el número impar a la lista
        
# Imprimir la matriz 4x4 lista de impares de la matriz
print("Lista de números impares de la matriz:")
print(lista_impares)

