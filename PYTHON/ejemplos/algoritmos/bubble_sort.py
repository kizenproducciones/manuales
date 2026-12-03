
#BUBLE_SORT //certamen el proximo martes entra son 4 ejercicios
# para ordenamiento de menor a mayor o de mayoor a menor dependiendo de linea 10
# tipo burbuja 
numeros=[143,58,276,91,832,319,47,105,762,63]   #Lista inicial desordenada de números enteros
n=len(numeros) 
for i in range(n):                              #Bucle externo: indica cuántas pasadas se hacen por la lista
        for j in range(0,n-i-1):                #Bucle interno: compara pares de elementos adyacentes, excluyendo los ya ordenados    
            # if numeros[j] < numeros[j+1]:     #Condición menor a mayor para verificar si se necesita intercambiar
            if numeros[j] > numeros[j+1]:       #Condición mayor a menor para verificar si se necesita intercambiar
              temp=numeros[j]                   #Guarda temporalmente el valor del elemento actual
              # print("temp:=",temp)  
              numeros[j]=numeros[j+1]           #Asigna al elemento actual el siguiente valor (más pequeño)
              numeros[j+1]=temp                 #Asigna al siguiente elemento el valor guardado en TEMP (intercambio completo)
print("lista ordeada",numeros)
# otra manera es mantener la lista sin alterarla y orenar en otra lista