# Ejercicio 9: Promedio de lista
# Solicita al usuario ingresar 5 notas. Muestra el promedio final.
limite=5
notas_input = []                                                          # inicializa la lista de notas ingresadas
for i in range(limite):                                                   # solicita al usuario notas hasta que se cumpla el límite
    nota = float(input(f"Ingrese la nota {i + 1}: "))                     # ingresa la nota
    notas_input.append(nota)                                              # agrega la nota a la lista
# recorre la lista de notas ingresadas y suma los elementos
suma = 0                                                                  # inicializa la variable suma en cero
for nota in notas_input:                                                  # recorre la lista de notas ingresadas
    suma += nota                                                          # suma la nota ingresada a la suma total
promedio = suma / limite                                                  # calcula el promedio
print(f"El promedio de las {limite} notas ingresadas es: {promedio}")     # imprime el promedio de las notas ingresadas

