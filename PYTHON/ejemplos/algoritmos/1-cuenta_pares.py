# Ejercicio 1: Contar pares
# Solicita al usuario 10 números enteros y muestra cuántos de ellos son pares.
numeros_input = []
for i in range(10):
    while True:
        try:
            numero = int(input(f"Ingrese el número {i + 1}: "))
            numeros_input.append(numero)
            break
        except ValueError:
            print("Por favor, ingrese un número entero válido.")

contador_pares = 0
for numero in numeros_input:
    if numero % 2 == 0:
        contador_pares += 1
print("Cantidad de números pares:", contador_pares)

        