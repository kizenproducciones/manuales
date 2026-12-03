import libreria_javv as lib
archivo=input("Introduce el nombre del archivo QR (sin extensión): ")
contenido = lib.leeQR(archivo)
print("Contenido del QR:", contenido)