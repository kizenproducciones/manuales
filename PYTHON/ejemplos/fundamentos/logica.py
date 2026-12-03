# ===== OPERADORES LÓGICOS EN PYTHON =====

print("===== OPERADORES LÓGICOS EN PYTHON =====")
print("Los operadores lógicos permiten combinar expresiones booleanas.")

# Definición de variables para los ejemplos
a = True
b = False
x = 10
y = 20

print("\n1. Operador AND (y)")
print("---------------------")
print("True and True =", True and True)
print("True and False =", True and False)
print("False and True =", False and True)
print("False and False =", False and False)
print("Ejemplo práctico: x > 5 and y < 30 =", x > 5 and y < 30)

print("\n2. Operador OR (o)")
print("------------------")
print("True or True =", True or True)
print("True or False =", True or False)
print("False or True =", False or True)
print("False or False =", False or False)
print("Ejemplo práctico: x > 15 or y > 15 =", x > 15 or y > 15)

print("\n3. Operador NOT (no)")
print("-------------------")
print("not True =", not True)
print("not False =", not False)
print("Ejemplo práctico: not (x > y) =", not (x > y))

print("\n4. Combinación de operadores")
print("---------------------------")
resultado = (x > 5 and y < 30) or (x == y)
print(f"(x > 5 and y < 30) or (x == y) = {resultado}")
print("Explicación: (True and True) or False = True or False = True")

print("\n5. Cortocircuito en operadores lógicos")
print("------------------------------------")
print("En 'and', si el primer valor es False, el segundo no se evalúa")
print("En 'or', si el primer valor es True, el segundo no se evalúa")

# Demostración de cortocircuito
def funcion_ejemplo():
    print("Esta función fue ejecutada")
    return True

print("\nDemostración de cortocircuito con 'or':")
resultado = True or funcion_ejemplo()  # La función no se ejecutará
print("Resultado:", resultado)

print("\nSin cortocircuito:")
resultado = False or funcion_ejemplo()  # La función sí se ejecutará
print("Resultado:", resultado)

print("\n6. Operadores lógicos en estructuras de control")
print("--------------------------------------------")
edad = 25
tiene_licencia = True

if edad >= 18 and tiene_licencia:
    print("Puede conducir")
else:
    print("No puede conducir")

print("\n7. Tabla de verdad completa")
print("-------------------------")
print("| A     | B     | A and B | A or B | not A |")
print("|-------|-------|---------|--------|-------|")
print("| True  | True  | True    | True   | False |")
print("| True  | False | False   | True   | False |")
print("| False | True  | False   | True   | True  |")
print("| False | False | False   | False  | True  |")
