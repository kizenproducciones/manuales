# Ejercicio 8: Ordenar una lista con Bubble Sort
# Pide al usuario ingresar 6 números. Luego ordénalos de menor a mayor usando Bubble Sort y
# muestra la lista ordenada.
limite=6
numeros_input = []                                                                          # inicializa la lista de números ingresados
for i in range(limite):                                                                     # solicita al usuario números enteros hasta que se cumpla el límite
    numero = int(input(f"Ingrese el número {i + 1}: "))                                     # ingresa el número
    numeros_input.append(numero)                                                            # agrega el número a la lista
# ---------- ordena la lista de números ingresados usando Bubble Sort              
for i in range(limite):                                                                     # recorre la lista de números ingresados
    for j in range(limite - 1):                                                             # recorre la lista de números ingresados
        if numeros_input[j] > numeros_input[j + 1]:                                         # verifica si el número es mayor que el siguiente
            numeros_input[j], numeros_input[j + 1] = numeros_input[j + 1], numeros_input[j] # intercambia los números
print(f"Los números ingresados ordenados de menor a mayor son: {numeros_input}")            # imprime la lista de números ingresados ordenada
