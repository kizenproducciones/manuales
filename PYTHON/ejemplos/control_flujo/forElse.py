for i in range(1, 10):
    if(i%15==0):
        break
    print(i)
else:
    print("esto si se imprime porque el bucle for se termina \n debido a  fallar en la condición")