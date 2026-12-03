import random

def crear_matriz_2d(filas, columnas, tipo_numeros="float"):
    """
    Crea una matriz de 2 dimensiones (lista de listas) con números aleatorios.
    :filas: Número de filas.
    :columnas: Número de columnas.
    :tipo_numeros: "float" para decimales (0-1) o "int" para enteros (1-100).
    :return: La matriz 2D generada.
    """
    matriz = []
    for _ in range(filas):                          # Bucle para las filas
        fila = []
        for _ in range(columnas):                   # Bucle para las columnas
            if tipo_numeros == "float":
                fila.append(random.random())        # Número decimal entre 0 y 1
            else:
                fila.append(random.randint(1, 100)) # Número entero entre 1 y 100
        matriz.append(fila)
    return matriz

def printMatiz2d(matriz):
    """
    Imprime una matriz de 2 dimensiones.
    :matriz: La matriz a imprimir.
    """
    print("\n Matriz 2D")
    for fila in matriz:
        print(fila)

# Ejemplo de uso de la función crear_matriz_2d decimal       
matriz_2d_decimal = crear_matriz_2d(3, 4, tipo_numeros="float")
printMatiz2d(matriz_2d_decimal)

# Ejemplo de uso de la función crear_matriz_2d entero
matriz_2d_entero = crear_matriz_2d(2, 3, tipo_numeros="int")
printMatiz2d(matriz_2d_entero)