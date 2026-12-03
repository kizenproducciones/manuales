# Imprime solo números impares - 1,3,5,7,9
for x in range(10):
    # Verificar si x es par
    if x % 2 == 0:
        continue
    print(x)