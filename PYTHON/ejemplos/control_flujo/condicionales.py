# ===== EJERCICIOS DE CONDICIONALES BÁSICOS =====

# Ejercicio 3.1: Mayor de Edad
print("\n===== Ejercicio 3.1: Mayor de Edad =====")
print("Objetivo: Determinar si una persona es mayor de edad usando if, else y >=")

edad = int(input("Introduce tu edad: "))
if edad >= 18:
    print("Eres mayor de edad.")
else:
    print("Eres menor de edad.")


# Ejercicio 3.2: Nota Aprobatoria
print("\n===== Ejercicio 3.2: Nota Aprobatoria =====")
print("Objetivo: Clasificar una nota usando if, elif y else")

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


# Ejercicio 3.3: Par o Impar
print("\n===== Ejercicio 3.3: Par o Impar =====")
print("Objetivo: Determinar si un número es par o impar usando if, else y %")

numero = int(input("Introduce un número entero: "))
if numero % 2 == 0:
    print(f"El número {numero} es par.")
else:
    print(f"El número {numero} es impar.")


# Ejercicio 3.4: Calculadora Menú
print("\n===== Ejercicio 3.4: Calculadora Menú =====")
print("Objetivo: Crear una calculadora simple con menú usando if, elif y else")

print("Operaciones disponibles:")
print("1. Sumar")
print("2. Restar")
print("3. Multiplicar")
print("4. Dividir")

opcion = int(input("Selecciona una operación (1-4): "))
num1 = float(input("Introduce el primer número: "))
num2 = float(input("Introduce el segundo número: "))

if opcion == 1:
    resultado = num1 + num2
    print(f"Resultado de la suma: {num1} + {num2} = {resultado}")
elif opcion == 2:
    resultado = num1 - num2
    print(f"Resultado de la resta: {num1} - {num2} = {resultado}")
elif opcion == 3:
    resultado = num1 * num2
    print(f"Resultado de la multiplicación: {num1} * {num2} = {resultado}")
elif opcion == 4:
    if num2 == 0:
        print("Error: No se puede dividir entre cero.")
    else:
        resultado = num1 / num2
        print(f"Resultado de la división: {num1} / {num2} = {resultado}")
else:
    print("Opción no válida. Debes seleccionar un número del 1 al 4.")
