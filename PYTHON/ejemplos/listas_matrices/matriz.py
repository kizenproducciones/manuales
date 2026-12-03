#esta matriz tiene 3 filas y 3 columnas
# y se puede recorrer como una lista de listas
# cada fila es una lista
# y cada columna es un elemento de la fila
# cada elemento de la matriz se puede acceder como matriz[fila][columna]
matriz = [
    [2, 4, 6],
    [1, 3, 5],
    [7, 9, 11]
]
# len(matriz) da la cantidad de filas.
# len(matriz[0]) da la cantidad de columnas en la primera fila.
cant_de_filas = len(matriz)
cant_de_columnas = len(matriz[0])
#recorre la matriz y muestra los elementos
for fila in range(cant_de_filas):
    for columna in range(cant_de_columnas):
        print(f"Elemento en posicion ({fila}, {columna}) = {matriz[fila][columna]}")
